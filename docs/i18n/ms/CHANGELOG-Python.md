# Log perubahan – Steam Idle Automation (Aplikasi desktop)

> 🌍 [English](../../CHANGELOG-Python.md) · Bahasa Melayu

Versi yang tiada di sini tidak mengandungi perubahan pada program ini.

## [4.1.4] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Ditambah – Demo kekal di luar dan ada kotak sendiri
- **Aplikasi, alat dan demo berasingan:** di semua tempat yang dahulunya dipilih bersama, kini setiap satu ada kotak sendiri. Demo dimatikan secara lalai, dan nota kecil muncul apabila sesuatu menghidupkannya.
- **Semakan sebenar:** data Steam sendiri yang menyatakan apa itu demo, bukan namanya. Selagi demo dimatikan, tiada satu pun mendapat masa bermain, walau bagaimana pun ia dimulakan. Tajuk yang tidak dinyatakan Steam juga menunggu, dan anda nampak bilangannya.
- **Pakej percuma:** setiap pakej disemak sama ada demo sebelum ditambah.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Dibaiki – Program tidak lagi tersekat
- **Tiada lagi kebuntuan:** sejak v4.0.0, simpulan hidup dan pemuatan gambar permainan boleh saling menunggu selama-lamanya. Tetingkap membeku, pemproses bekerja hampir 100 %, dan aplikasi telefon menyangka PC di luar talian. Kini tiada yang saling menunggu.
- **Simpulan dimatikan kerana ini?** Kini boleh dihidupkan semula.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Ditambah – Beli kad yang kurang: siapkan set yang telah dimulakan dan lihat kesannya pada tahap Steam anda
- **Siapkan dahulu yang telah dimulakan:** senarai kini hanya menunjukkan apa yang masih kurang untuk lencana seterusnya bagi setiap set, jadi 22 kad setiap set tinggal segenggam. Kiraan hingga tahap lencana yang dipilih hanya satu ketikan jauhnya.
- **Susun ikut kemahuan anda:** kad kurang paling sedikit, termurah, paling banyak dimainkan atau mengikut nama, kini di telefon juga.
- **Hasilnya:** halaman ini menyatakan berapa lencana, dan lebih kurang berapa wang, yang diperlukan untuk tahap Steam seterusnya, serta berapa XP yang diberi oleh semua set terbuka bersama-sama. Set yang lengkap dan kad yang masih boleh jatuh percuma dikira berasingan.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Ditambah – Simpulan hidup pada gambaran keseluruhan
- **Sekali pandang sudah tahu apa yang berjalan:** setiap permainan yang berjalan ialah titik cahaya yang menyusuri dawai keluli, jingga untuk jam main dan biru untuk pencapaian. Titik hijau bergerak selagi pakej percuma sedang ditambah. Selagi ada yang berjalan, simpulan itu sendiri berayun di ruang; jika tiada, ia pegun seperti keluli sejuk dan tidak menggunakan kuasa pengkomputeran.
- **Berita baharu sebagai cahaya:** setiap pencapaian baharu menghantar gelang cahaya biru melalui seluruh simpulan, setiap pakej percuma baharu gelang hijau.
- **Pilihan anda:** dalam tetapan di bawah “Reka bentuk”, simpulan boleh bergerak, pegun atau dimatikan. Dalam tetingkap kecil ia berpindah ke jubin “Sedang berjalan”, jadi senarai tidak kehilangan satu baris pun.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Dibaiki – Beli kad yang kurang: PC membaca harga semua set
- **Semuanya, bukan sepuluh yang pertama sahaja:** PC kini membaca harga semua set yang sesuai sedikit demi sedikit, sama ada telefon dibuka atau tidak. PC bertanya cukup perlahan untuk Steam, jadi senarai yang panjang mengambil masa beberapa jam. Selepas dimulakan semula, PC menyambung dari tempat ia berhenti.
- **Harga lama kekal kelihatan bersama tarikhnya:** dahulu harga itu hilang selepas enam jam dan kembali menjadi “harga tidak diketahui”. Troli tetap tidak pernah diisi mengikut harga lama; PC bertanya kepada Steam sekali lagi dahulu.
- **Anda nampak sejauh mana kemajuannya:** PC dan telefon menunjukkan contohnya “120 daripada 507” dan memberitahu sebab sesuatu harga masih tiada.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Dibaiki – Tetingkap kekal dalam capaian apabila monitor dimatikan dan dihidupkan
- **Kembali ke tempatnya:** apabila monitor dimatikan atau dihidupkan, Windows melempar tetingkap ke sana sini. Kira-kira tiga saat selepas semuanya tenang, program meletakkannya semula di tempat asal, pada monitor yang sama.
- **Bar tajuk kekal di skrin:** sesetengah halaman menjadikan tetingkap lebih tinggi daripada monitor, dan tetingkap itu membesar ke atas sehingga bar tajuk tidak dapat dicapai lagi. Kini tiada halaman yang boleh berbuat demikian.
- **F11 yang ditekan lama dikira sekali:** dahulu kekunci itu bertukar sehingga 31 kali sesaat antara skrin penuh dengan tetingkap, dan bar tugas turut berkelip.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Ditambah – Dua belas perkara kecil daripada tetingkap lama sudah kembali
- **Bertanya sebelum menyakitkan:** “Padam profil daftar masuk” kini bertanya dahulu. Dan jika anda memadam katalog Steam, soalannya memberitahu lebih awal bahawa memuatkannya lagi mengambil masa kira-kira setengah jam.
- **Bersuara apabila perlu:** jika tetapan tidak dapat disimpan, satu mesej kekal hingga berjaya, dan program mencuba lagi setiap minit. Log kini memberitahu apabila satu larian memasuki keadaan siap sedia, dan mengapa satu permulaan masih menunggu harga atau masa tamat.
- **Free Packages:** matikan “Guna carian gedung Steam” di bawah “Jenis”, dan hanya senarai SteamDB yang anda tampal diproses. Di bawah senarai anda melihat baris mana yang ada di skrin.
- **Penjelasan dan satu kekunci:** petunjuk kembali ada pada butang mula, untuk sandaran, dalam carian gedung dan di atas ikon tray. Kekunci Delete mengeluarkan permainan daripada senarai main, dan log mencatat lebih banyak perubahan lagi.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Ditambah – Anda menetapkan berapa pakej rawak disemak selepas penolakan
- **Pakej rawak untuk disemak selepas penolakan:** selepas penolakan, 1, 2, 3, 5 atau 10 pakej rawak menentukan, atau sebanyak yang diperlukan hingga satu berjaya. Nilai awalnya 2. Anda menemuinya di Tetapan › Free Packages.
- **Satu suis, bukan tiga:** “Hingga satu berjaya” terus mencuba juga semasa jeda, dengan jarak masa yang semakin panjang daripada 1 hingga 10 minit dan sentiasa dengan pakej lain. Ia menggantikan ujian lama semasa jeda, selangnya dan langkau automatik selepas gagal.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Dibaiki – Satu pakej yang ditolak tidak lagi menahan semua pakej percuma yang lain
- **Baris gilir bergerak lagi:** jika Steam menolak satu pakej, program bertanya kali kedua tentang sebabnya, tiba di halaman daftar masuk dan menyangka itulah had pengaktifan Steam. Kini jawapan pertama Steam yang dikira. Selepas penolakan, dua pakej rawak menentukan: jika satu lulus, hanya pakej yang ditolak diketepikan; jika tidak, program berhenti seketika. Setiap semakan memilih pakej yang lain.
- **Kata-kata Steam sendiri sudah kembali:** pakej menunjukkan apa yang sebenarnya dikatakan Steam. Jika produk asas tiada, pakej terus beralih ke “Dilangkau”, tanpa jeda.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Dibaiki – Skrin penuh mempunyai jalan keluar yang kelihatan, dan start kedua tidak membuka program kedua
- **Pintu dengan gagang:** selepas F11, butang maksimumkan hanya bertukar antara skrin penuh dan tetingkap maksimum. Kini bar tajuk memaparkan “Keluar daripada skrin penuh”. Esc, klik berganda, butang maksimumkan, dan menarik bar tajuk juga membawa keluar, kembali ke saiz sebelumnya.
- **Satu sudah cukup:** jika program sudah berjalan, start berikutnya memunculkan tetingkapnya ke depan, bukan membuka program kedua yang menjalankan permainan yang sama sekali lagi. Jika program itu sedang ditutup, yang baru menunggu. Log kini mencatat siapa yang memulakannya dan bagaimana tetingkap berubah.
- **Tidak mengecil lagi:** tetingkap yang ditutup semasa dimaksimumkan kehilangan kira-kira 16 piksel setiap kali program dimulakan. Kini saiznya tetap.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Diubah – Setiap senarai memenuhi tetingkap, berapa pun saiznya
- **Tiada lagi ruang kosong:** setiap senarai besar kini mencapai tepi bawah, di Masa bermain, Pencapaian, Free Packages, dan semua halaman lain, pada setiap saiz tetingkap. Sebelumnya halaman terpenuh menentukan tinggi yang lain, dan ruang di bawahnya terbiar.
- **Zoom tetap di dalam bingkai:** lebih besar atau lebih kecil hanya mengubah baris, teks, dan gambar. Bingkai senarai tidak bergerak. Baris tetap tidak pernah terpotong.
- **Berkurang tiga pilihan:** tinggi yang sama, senarai mana yang berkongsi tinggi, dan jumlah baris tetap sudah dipadam. Nilai lama dalam tetapan anda tidak berpengaruh lagi.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Dibaiki – Kemas kini senyap mengekalkan pintasan desktop, Setup yang gagal mengatakannya
- **Desktop anda tetap seperti adanya:** semasa Setup Windows berjalan tanpa tetingkap, contohnya daripada skrip atau pengurus pakej, kemas kini tidak lagi memadam pintasan desktop. Pintasan yang anda padam sendiri juga tidak muncul lagi. Kemas kini dari dalam program tidak pernah mempunyai masalah ini.
- **Gagal disebut gagal:** jika pemasangan tidak berjaya, Setup Windows tanpa tetingkap kini berakhir dengan kod ralat, bukan melaporkan kejayaan. Tetingkap Setup di Linux melakukan perkara yang sama.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Ditambah – Dadu fon: fon lain setiap beberapa minit, jam, hari, minggu, atau bulan
- **Kejutan dijadualkan:** dengan “Tukar fon secara rawak” di “Fon”, tetingkap mengundi fon baru setiap 20 minit, setiap 3 hari, atau sebulan sekali, terpulang anda. Awalnya ciri ini mati.
- **Peraturannya daripada anda:** pilih fon mana yang ikut (lalai, kegemaran, yang ada di PC ini, atau semua), jenisnya, dan sama ada semuanya bertukar, hanya tajuk, atau setiap bahagian sendiri-sendiri. Tiada fon yang muncul dua kali sebelum semua mendapat bahagian giliran.
- **Selalu ada jalan pulang:** “Kembalikan fon saya” di pemberitahuan, di menu tray, atau Ctrl+Shift+F terus mengembalikan fon milik anda. Butang-butang itu selalu ditulis dengan fon biasa, malah jika dadunya mendapat hieroglif.
- **Tidak mengganggu:** hanya fon yang boleh menulis bahasa anda yang ikut, tiada yang dimuat turun daripada internet, dan pertukaran menunggu selama anda menaip, menatal, atau menjawab pertanyaan. Idling sama sekali tidak terjejas.
- **Cuba fon dengan teks anda sendiri:** di “Fon”, teks uji anda boleh dipaparkan di setiap baris senarai (“Juga dalam senarai”), dengan contoh siap guna untuk huruf dan aksara yang serupa seperti 0 dan O. Beri bintang pada yang terbaik.
- **Halaman tersendiri:** tetapan sekarang diakhiri dengan “Fon” dan di bawahnya “Bahasa”. Bahasa diambil dan dipadam terus di sana, tanpa tetingkap lain, dan dialek akan mempunyai senarai sendiri.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Ditambah – Bahasa dan fon hanya bergantung pada foldernya
- **Letak, dan terus ada:** letak fail bahasa di `languages` atau fon di `fonts`, dan anda boleh memilihnya selepas program dimulakan lagi. Padam, dan ia hilang. Tiada lagi yang perlu diubah.
- **Ada yang kurang bukan masalah:** yang rosak atau tiada dilangkau tanpa sepatah kata, hanya log yang mencatatnya. Jika bahasa yang dipilih tiada, program menggunakan bahasa Inggeris, jika tiada juga bahasa apa pun yang dijumpai; jika fon tiada, digunakan fon standard. Program malah tetap mulai apabila kedua-dua folder kosong.
- **Setiap fail menjelaskan dirinya sendiri:** fail bahasa menyebut nama, arah tulisan, dan format angkanya. Senarai pusatnya sudah tiada, jadi satu fail tidak dapat menjatuhkan yang lain.
- **Fail milik anda tetap ada:** Setup, kemas kini, dan muat turun tidak menyentuhnya. Jika anda mengubah fail bahasa daripada program, versi anda disimpan dalam folder data sebelum kemas kini menukarnya.
- **Terus ke folder:** “Urus bahasa” mempunyai butang baru “Buka folder”. Bahasa sekarang urut abjad, dengan bahasa Inggeris paling atas.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Ditambah – Pelanjutan pelayar: nilai pasaran di halaman Steam
- **Berapa nilai barang anda:** di carian pasaran dan dalam inventori anda, tanda kecil pada setiap item menunjukkan berapa yang anda terima selepas kos dan berapa banyak yang anda miliki. Nilainya diambil daripada yang sudah diketahui program, jadi halaman penuh pun tidak menambah satu permintaan pun ke Steam. "≈" bermaksud nilai anggaran daripada senarai seluruh pasaran.
- **Item yang halamannya terbuka:** harga, yang anda terima selepas kos, jumlah yang anda miliki, perubahan selama 30 hari dan setahun, julat setahun terakhir, dan jualan 24 jam terakhir.
- **Inventori anda:** halaman inventori menunjukkan berapa item yang anda miliki dan berapa hasilnya selepas kos.
- **Lencana:** di halaman lencana, satu klik mengambil kos kad yang kurang untuk tahap berikutnya dan untuk tahap tertinggi. Butang berikutnya membuka halaman pembelian milik Steam sendiri, mengandungi kad-kad itu.
- **Hanya melihat:** pelanjutan tidak pernah membeli, menjual, atau mengesahkan apa pun, itu anda lakukan sendiri di Steam. Setiap bahagian boleh dimatikan, dan anda memilih jumlah mana yang dipaparkan pada tanda dan bermula daripada jumlah berapa tanda itu muncul.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Dibaiki – Bahasa tetap ada, mod di pemacu yang dicabut tidak hilang, program mula dengan boleh dipercayai
- **Fail bahasa yang rosak ke tepi:** program kemudian mengambil bahasa baik berikutnya, tidak memaparkan celah. Satu muat turun yang gagal tidak lagi menahan yang lain, sebuah ralat dilaporkan sekali dan tidak berulang-ulang, dan memadam bahasa yang sedang dipaparkan pada skrin tidak lagi membuat tetingkap ranap.
- **“Program untuk permainan anda” tidak lagi tersekat:** satu program yang tidak mahu mula tidak lagi menghentikan yang lain, dan program yang baru menutup dimulakan lagi untuk permainan berikutnya. Sejarah yang dikosongkan tetap kosong. Di Linux, pintasan dan skrip mudah juga boleh mula.
- **Pemacu yang dicabut bukan bermaksud hilang:** “Mod Workshop” tidak lagi melaporkan mod anda hilang hanya kerana sebuah pemacu tiada. Satu mod yang tidak muat atau tidak dapat dibaca tidak lagi mengakhiri penyalinan bakinya.
- **“Fon” tidak melupakan apa pun:** fon dengan tanda apostrof di namanya berfungsi, fon di pemacu yang dicabut tetap terpilih, dan cakera yang penuh tidak lagi menghilangkan senarai fon yang sudah dimuatkan.
- **Fail yang sedang digunakan hanya sedang digunakan:** jika “Timbunan memalukan”, “Buku harian bermain”, “Muat turun Steam”, atau sejarah bermain seketika tidak dapat membaca failnya, sandaran yang lebih lama tidak lagi dipasang sebagai gantinya. Di Windows, tetingkap lebih jarang menunggu semasa sesuatu sedang disimpan.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Ditambah – Pilih fon anda: 60 disertakan, lebih daripada 1,800 lagi sesuai permintaan
- **Setiap bahagian dengan fonnya sendiri:** di “Paparan” → “Fon” anda memilih dengan apa teks, tajuk, senarai, dan kod ditulis. Tetingkapnya terus berubah, dan satu klik mengembalikan fon yang biasa.
- **Senarai yang sanggup menghadapi ribuan:** setiap nama ditulis dengan fonnya sendiri, malah sebelum anda memuatkannya. Cari dan tapis menurut jenis, asal, dan tulisan, dan cuba ayat anda sendiri dalam saiz apa pun.
- **Muatkan hanya yang anda suka:** 60 keluarga fon datang bersama program. Lebih daripada 1,800 fon percuma daripada Google Fonts boleh dimuatkan satu demi satu dengan “Muatkan”, selalu disemak dan dengan lesennya.
- **Koleksi anda sendiri:** dengan “Folder sendiri” anda menunjukkan folder fon anda kepada program. Folder itu hanya dibaca, tiada yang diubah atau disalin di dalamnya.
- **Tiada kotak kosong:** apa yang tidak dapat ditulis sebuah fon, seperti Arab, Hindi, atau Jepun, ditulis oleh fon lain yang sesuai. Untuk 19 tulisan, fon Noto kecil ikut serta kalau-kalau sistem anda tidak mempunyai.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Dibaiki – Catatan tidak pernah ditulis ganti, dan tiada launcher yang kehilangan permainannya
- **Tiada yang menulis ganti catatan anda:** sebelum “Catatan permainan” menyimpan, ia melihat apa yang sekarang ada dalam fail. Jika PC lain atau telefon anda sudah mengubah catatan itu sementara masa, program mengatakannya dan teks anda tetap ada dalam tetingkap.
- **Tertutup bermaksud tersimpan:** tetingkap sebuah catatan baru menutup selepas catatannya benar-benar tersimpan. Fail yang seketika sedang digunakan atau akaun Steam lain tidak lagi membuat anda kehilangan teks, dan teksnya tidak pernah berakhir dalam akaun yang salah.
- **Peringatan mengira dengan betul:** mod tidur dan jam yang diubah tidak lagi merosakkan masa bermain, dan catatan yang anda tulis semula dipaparkan lagi.
- **Satu fail rosak tidak menghentikan siapa pun:** jika sebuah launcher mempunyai fail yang tidak dapat dibaca, “Permainan daripada gedung lain” tetap memaparkan semuanya daripada fail lain dan mengekalkan bakinya daripada terakhir kali. Hingga sekarang semua permainan daripada launcher itu boleh hilang.
- **Hanya khabar baru yang jadi khabar:** launcher yang dibaca untuk pertama kali, cara membandingkan yang lain, atau PC kedua dengan folder yang sama tidak lagi membawa mesej tentang permainan yang sudah anda miliki bertahun-tahun.
- **Tersembunyi tetap tersembunyi:** permainan tersembunyi tidak lagi muncul di “Permainan daripada gedung lain” jika hanya berasal daripada pustaka keluarga atau pustaka anda masih dimuatkan. Jam dipaparkan dengan satu angka di belakang koma, jadi setengah jam bukan lagi “0 jam”.

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Dibaiki – Steam Cloud benar-benar disalin, dan jumlah pemain tahu apa yang biasa
- **Salinan benar-benar datang sendiri:** siapa pun yang membuka “Simpanan permainan di Steam Cloud” setiap beberapa hari berterusan menangguhkan penyalinan automatik. Dan selepas ralat, penghentian, atau program ditutup, penyalinan sekarang diteruskan selepas beberapa jam atau semasa mula berikutnya, bukan baru berhari-hari kemudian.
- **Satu halaman rosak tidak menghentikan siapa pun:** jika Steam tidak dapat memaparkan fail sebuah permainan, semua yang lain tetap disalin. Dan jika Steam merombak halamannya, program tidak lagi mengaku mempunyai salinan lengkap.
- **Dua akaun, dua folder:** jika dua akaun di satu PC memiliki permainan yang sama, masing-masing mendapat folder sendiri. Hingga sekarang yang satu boleh menolak simpanan permainan yang lain keluar daripada versi-versi lama.
- **Nama pelik, folder dalam:** fail dengan umlaut atau ruang di alamatnya hingga dengan selamat, begitu juga laluan yang sangat panjang di Windows.
- **Tiada penantian tanpa akhir:** pemacu rangkaian yang tidak pernah menjawab tidak lagi membuat PC tetap menyala. Dan permainan yang anda buka selagi Steam masih ditanya sekarang memaparkan failnya, bukan senarai kosong.
- **“Jumlah pemain” belajar malah jika jarang menyemak:** dengan semakan setiap lima hari atau lebih jarang, jumlah yang biasa tidak pernah diketahui. Permainan tanpa jawapan tidak lagi menahan semua yang lain, dan permainan yang bangun daripada sifar berdiri di paling atas.
- **Mati bermaksud mati:** jika anda mematikan “Jumlah pemain” di tengah semakan, semakannya terus berakhir. Pustaka besar tidak lagi menghentikan tetingkap semasa menyimpan, dan tiada yang hilang apabila anda keluar.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Dibaiki – Pilihan pelancaran tetap utuh, kata laluan tetap tersembunyi, dan tiada DLC yang terlepas
- **Kata laluan tetap di PC:** “Pilihan pelancaran” sekarang juga menyembunyikannya dari telefon jika kata laluan itu ada di dalam tanda petik tunggal, selepas titik koma, atau di dalam alamat web.
- **Menambah hanya menambah yang kurang:** templat dengan `-novid -nojoy` tidak lagi meletakkan `-novid` dua kali di sana. Pemboleh ubah seperti `PROTON_LOG=1` tetap di paling depan, jika tidak permainannya tidak akan mula.
- **Tiada yang terpadam kerana silap:** jika anda menyunting beberapa permainan dengan pilihan pelancaran yang berbeza dan menekan OK pada baris kosong, semuanya tetap seperti asal. Membuang sesuatu tidak lagi menyentuh permainan yang tidak pernah memilikinya.
- **Terus siap:** pilihan pelancaran juga terbuka sebelum pustaka anda dimuatkan. Apa yang anda ubah di Steam sendiri disedari malah selagi perubahan lain masih menunggu.
- **“DLC permainan anda” di pelayan:** tanpa tetingkap, halaman itu selalu mengatakan tiada sambungan ke Steam. Sekarang DLC anda juga dipaparkan di sana.
- **Setiap DLC dikira:** permainan dengan lebih daripada 500 DLC dahulu terpotong, Train Simulator mempunyai hampir 900. Dan dengan ribuan diskaun, tetingkap tidak lagi diam bersaat-saat.
- **Tiada alarm palsu:** jika anda menukar negara gedung, tidak lagi setiap DLC dilaporkan sebagai diskaun baru. Pilihan yang anda ubah di tengah semakan tidak lagi dilupakan.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Dibaiki – Idle selalu kembali selepas muat turun, dan “Hentikan semuanya” mencapai setiap pertanyaan kepada Steam
- **Memberi jalan selalu berakhir:** jika sebuah folder Steam berhenti menjawab, contohnya pemacu rangkaian yang dimatikan, idle boleh dijeda selamanya. Sekarang masa terlama yang anda tetapkan selalu berlaku.
- **“Muat turun Steam” lebih sedikit melangkau:** kemas kini kecil yang mula dan selesai di antara dua semakan sekarang muncul dalam senarai. Permainan yang anda abaikan tetap dikira apabila program menyemak sama ada Steam sibuk, dan jam yang diundurkan tidak lagi mengacaukan kelajuannya.
- **Pilihan terus berlaku:** mematikan pengawasan juga mengakhiri pemberian jalan dan tidak lagi membuat PC tetap menyala. Lama penyimpanan senarai terus berlaku, dan “Semak sekarang” memaparkan hasilnya malah selagi pengawasan mati.
- **“Hentikan semuanya” mencapai semuanya:** sekarang juga menghentikan pertanyaan untuk “Tidak dijual lagi”. Mengubah pilihan lain tidak lagi memulakan kembali pertanyaan untuk tahap Steam anda. Selagi anda bertukar akaun atau luar talian, gedung dibiarkan tenang.
- **“Tidak dijual lagi” lebih jarang bertanya:** jika gedung melangkau sebuah permainan dalam jawapannya, permainan itu ditanya lagi paling cepat selepas satu jam, bukan setiap 30 saat. Gedung yang hanya mengenali beberapa permainan anda tidak lagi disangka sudah berubah.
- **Catatan tetap ada:** jika sebuah permainan sebentar hilang daripada pustaka anda, hari hilangnya daripada gedung disimpan selama 90 hari.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Dibaiki – “Almari trofi” terisi tanpa mod pencapaian, dan “Timbunan memalukan” tahu laju anda yang sebenarnya
- **“Almari trofi” tidak lagi kosong terus:** dahulu ia hanya mengenali permainan yang pencapaiannya sudah dikira mod pencapaian. Sekarang ia bertanya tentang setiap permainan, dan permainan yang baru-baru ini anda mainkan ditanya lagi di setiap semakan.
- **Yang pertama juga dikira:** pencapaian pertama sebuah permainan, dan semua yang ada dalam permainan yang baru anda mula, sekarang muncul di antara yang terbaru dan di mesej. Sebelumnya hanya permainan yang sudah mempunyai satu pencapaian.
- **Lebih sedikit alarm palsu:** satu permainan yang tidak dijawab Steam tidak lagi membuat profil anda kelihatan peribadi. Pustaka kosong tidak lagi mengosongkan almari, dan permainan dengan lima puluh pencapaian di 0.0 % tidak lagi menyembunyikan yang lain.
- **“Hentikan semuanya” tetap berlaku:** mengubah sebuah pilihan tidak lagi memulakan kembali pertanyaan kepada Steam. Apa yang sudah dibaca sebelum dihentikan tetap dilaporkan.
- **“Timbunan memalukan” mengasingkan akaun:** jika anda menukar SteamID selagi senarai dibaca, jam daripada satu akaun tidak lagi berakhir di catatan akaun lain.
- **Laju yang lebih jujur:** apa yang anda mainkan di Steam Deck atau PC lain sekarang dikira untuk “Timbunan memalukan”. Permainan yang baru disertakan terus mendapat masa tamatnya, dan masa yang anda taip selagi senarai dibaca tidak lagi hilang.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Dibaiki – “Kosongkan ruang” dan “Buku harian bermain” mengatakan perkara yang sama, dan tiada yang pergi tanpa pertanyaan
- **Jam betul-betul yang sama di mana-mana:** “Kosongkan ruang”, “Buku harian bermain”, dan “Main apa hari ini?” sekarang mengurangi idle dengan cara yang sama. Permainan yang di-idle sejak pustaka dimuatkan dahulu mempunyai terlalu sedikit jam sebenar, atau kelihatan seperti baru sahaja dimainkan.
- **Dimainkan dahulu, di-idle kemudian:** Steam hanya menyimpan tarikh terakhir. “Kosongkan ruang” sekarang bertanya ke buku harian bila anda benar-benar bermain, jadi permainan seperti itu tidak lagi disyorkan sebagai tidak tersentuh.
- **Selalu ada pertanyaan dahulu:** kedua-dua senarai permainan dipasang sekarang bertanya sebelum menghantar apa pun ke Steam, malah jika ada sandaran. Sandaran simpanan permainan yang tidak lengkap tidak lagi dianggap sandaran. Steam sendiri tetap bertanya selepas itu.
- **“Hentikan semuanya” tetap berlaku:** halaman yang terbuka di telefon tidak lagi terus memulakan pembacaan lagi. Senarai yang lebih lama daripada sepuluh minit dibaca lagi apabila anda melihatnya, dan pustaka yang dikenal Steam dengan dua nama dikira satu kali.
- **Buku harian** menemui akaun anda malah jika baru diketahui kemudian, terus membuang sesi yang terlalu lama, dan mengisi dirinya sebaik sahaja pustaka dimuatkan.
- **Telefon:** telefon yang tidak boleh melihat sebuah halaman juga tidak dapat lagi menekan butangnya. Ini berlaku untuk “Kosongkan ruang”, “Buku harian bermain”, simpanan permainan, tangkapan skrin, tahap Steam, semakan Steam, harga, dan senarai hajat.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Dibaiki – Salinan tangkapan skrin yang lebih selamat dan semakan Steam yang lebih lembut
- **Tiada yang pernah ditukar:** salinan ditulis di sebelah tempatnya, dibandingkan dengan yang asal, dan baru selepas itu mendapat namanya. Jika program lain meletakkan fail dengan nama itu di sana pada masa yang sama, kedua-duanya tetap ada.
- **Satu gambar rosak tidak menghentikan apa pun:** tangkapan skrin yang tidak dapat dibaca, atau permainan yang foldernya menolak fail, tidak lagi menahan gambar daripada permainan lain. Pemacu yang penuh sekarang disebut sebagai alasannya.
- **Foldernya:** “Salin lagi yang hilang” memastikan dahulu bahawa foldernya boleh dicapai sebelum melupakan apa pun. Folder di dalam folder milik Steam sendiri juga dikenali jika menggunakan nama lain, contohnya melalui pautan.
- **Semakan Steam bertanya dengan lembut:** ada jeda di antara setiap dua permintaan. Jika Steam mengatakan itu terlalu banyak, alamat itu dibiarkan selama 15 minit, malah jika anda memulakan semakan secara manual.
- **Semakan kedua** hanya bertanya tentang yang meragukan, bukan semuanya lagi. Pertanyaan yang dihentikan di tengah jalan tidak lagi dianggap “Steam mengubah sesuatu”.
- **“Hentikan semuanya”** membuat semakan Steam tetap berhenti malah jika anda mengubah salah satu pilihannya tepat selepas itu.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Dibaiki – Simpanan permainan yang tetap selamat
- **Disemak sebelum dikira:** setiap sandaran yang selesai dibaca lagi sebelum disimpan. Sandaran yang kosong atau rosak tidak lagi terlepas sebagai sandaran, dan fail yang tidak dapat dibaca disebutkan namanya.
- **Pemulihan itu semua atau tidak sama sekali:** sandarannya disemak dahulu, dan simpanan permainan anda baru ditukar selepas setiap fail siap. Cakera yang penuh tidak lagi meninggalkan anda dengan setengah simpanan permainan.
- **Pembersihan:** sandaran yang baru dibuat selalu tetap ada, sandaran yang tidak lengkap tidak lagi menolak keluar yang lengkap, dan dua akaun Steam di satu PC tidak lagi saling menolak keluar sandarannya.
- **Mematikan dan memindahkan:** PC baru tidur atau mati selepas permainan yang baru anda mainkan disandarkan, dan selagi folder sandaran sedang dalam perjalanan ke tempat lain, sandaran baru menunggu.
- **“Hentikan semuanya”** sekarang juga mengakhiri penyandaran yang anda mula secara manual, selepas permainan yang sedang dikerjakan. Semakan tahap Steam anda yang dihentikan tidak lagi mula kembali setengah minit kemudian.
- **Harga hajat:** permainan yang dikongsi percuma dilaporkan, hajat yang dipasang sebelum harga pertama mengekalkan nilainya, dan selepas negara ditukar anda mendengar tentang tawaran lagi. Senarai hajat yang panjang mendapat harga terendah untuk setiap permainan.
- **Tahap Steam:** jika akaun lain sedang masuk di laman web Steam, kadnya tidak lagi tercampur dengan tahap anda.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Dibaiki – Berhenti ya tetap berhenti
- **Pengawal kad:** permainan yang anda hentikan secara manual atau dengan “Hentikan semuanya” sekarang benar-benar berehat hingga ada kad lagi. Sebelumnya, pengawal boleh terus memulakannya lagi.
- **“Hentikan semuanya” dan keluar** sekarang juga mengakhiri semakan 100 % yang hilang dan pembacaan harga yang dibayar. Semakan yang terpotong ditambah kemudian nanti, tidak dianggap selesai, dan mesej tentang tarikh akhir bayaran balik tidak lagi hilang.
- **Menukar akaun Steam:** harga yang dibayar dan kad berbaki daripada satu akaun tidak lagi muncul dalam akaun lain, dan status anda di mata rakan dikembalikan sebelum Steam ditutup.
- **Perlindungan bayaran balik:** jika pengawal kad diteruskan selepas pertukaran akaun, ia tetap membiarkan permainan yang masih boleh anda kembalikan.
- **Mesej yang jujur:** jika pengawal kad melangkau permainan, ia tidak lagi mengatakan bahawa semua kad sudah terkumpul.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Dibaiki – Jualan tidak lagi terputus
- **Menjual inventori:** selagi barang-barangmu sedang dipasang di pasaran, PC tetap menyala, kemas kini menunggu, dan keluar bertanya dahulu. Sebelum anda menukar akaun Steam, jualannya diakhiri dengan betul.
- **Baki masa jualan:** kiraannya diam selagi anda menjeda jualan atau perlu mengesahkan tawaran dahulu. Sebelumnya, masanya terus berkurang.
- **Permainan tersembunyi tidak masuk mesej:** berita dan 100 % yang hilang tidak lagi menyebutnya, dan angka pada butang sesuai dengan senarainya.
- **Pencapaian rakan:** rakan yang menyembunyikan jamnya dibaca lagi secara lengkap, jadi pencapaian baru muncul. Jawapan kosong daripada Steam tidak lagi dianggap “tanpa pencapaian”.
- **Berita:** kiriman lama boleh dikembalikan menjadi belum dibaca, juga dengan ribuan kiriman.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Dibaiki – Log perubahan kembali memaparkan teks yang betul
- **Selepas beralih daripada 5.x yang lama:** tetingkap log perubahan memaparkan teks versi lama yang dahulu mempunyai nombor sama. Program sekarang mengenali baki seperti itu sendiri dan memuatkan teks yang betul. Kemas kini automatik juga tidak lagi tetap mati kerana catatan lama yang tertinggal.
- **Petunjuk “dipaparkan dalam bahasa Inggeris”** sekarang hanya muncul pada versi yang memang ada bahagiannya dalam bahasa Inggeris.
- **Butang baru “Padam dan buat semula”** di bawah senarai versi: hanya memadam teks log perubahan yang tersimpan kemudian memuatkannya lagi. Tetapan dan masa bermain tidak disentuh, dan tanpa internet teks lama tetap ada.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Ditambah – Pelanjutan pelayar: harga dan harga terendah di halaman gedung
- **Harga dan harga terendah:** di halaman gedung permainan yang belum anda miliki, kotaknya memaparkan harga hari ini, harga terendah sepanjang masa beserta harinya, dan sejauh mana bezanya. Di harga terendah, kotaknya menjadi hijau. Ini perlu kunci IsThereAnyDeal percuma milik anda sendiri dalam tetapan harga program.
- **Tanpa kunci:** kotaknya menunjukkan harga terendah yang dilihat program sendiri, dan sejak bila program memantaunya. Program tidak mengaku bahawa itu yang terendah sepanjang masa.
- **Boleh ditetapkan:** matikan dalam program atau di pelanjutan, paparkan juga untuk permainan yang anda miliki, dan pilih berapa dekat dengan harga terendah kotaknya menjadi hijau.
- **Mata wang:** harga dalam zloty, franc, dolar Kanada, dan banyak lagi sekarang dikenali apa adanya, tidak lagi disangka euro atau dolar AS.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Dibaiki – Rancangan masa bermain tidak lagi tersekat
- **Blok dengan “Seperti dalam senarai main”:** jika senarai main mengejar harga per jam atau tamatnya sebuah permainan, bloknya menunggu selamanya dan tiada yang mula. Sekarang bloknya berjalan, dan tetapan memaparkan pilihan yang sesuai.
- **Sasaran baru berlaku untuk setiap permainan:** selepas jamnya dinaikkan, rancangannya ditukar, atau dadunya dibaling lagi, permainan yang sudah melalui tetap “selesai”. Sekarang permainan itu diteruskan hingga sasaran yang baru.
- **Aplikasi telefon versi lama dan baris arahan:** mengubah jam hanya mengubah jam. Sebelumnya itu boleh mengubah sebuah blok menjadi jenis lain.
- **Tanpa tetingkap (pelayan):** rancangan dari telefon dengan harga sebagai sasaran sekarang terus memuatkan harganya.
- **Kalkulator kejar-mengejar:** pautan Steam dengan “=” di dalamnya diterima.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Keselamatan – Penemuan keselamatan disemak dan celah ditutup
- **Folder (Linux):** laluan relatif di `XDG_CONFIG_HOME` atau `XDG_DATA_HOME` sekarang diabaikan, seperti kata standardnya. Sebelumnya, tetapan dan kunci boleh berakhir dalam folder mana pun tempat program dimulakan.
- **Laluan dari luar:** folder daripada pemboleh ubah sistem, folder Steam, dan pustaka Steam sekarang melepasi satu semakan bersama yang hanya menerima laluan lengkap. Data anda tetap di tempatnya.
- **Pelayar daftar masuk (Linux, macOS):** sebelum masuk, hanya pelayar daftar masuk baki milik program ini yang ditutup. Sebelumnya, program lain dengan laluan yang serupa di arahannya juga boleh kena.
- **AppImage:** baris arahan memulakan dirinya lagi hanya daripada fail `.AppImage` yang sebenarnya.
- **Plugin Steam Deck:** dua celah yang dilaporkan di sebuah alat build sudah ditutup. Pluginnya sendiri tidak berubah.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Ditambah – Senarai dengan saiz sama di setiap mod, dan hanya baris utuh
- **Satu saiz:** senarai Masa bermain, Pencapaian, dan Free Packages sekarang mempunyai tinggi yang tepat sama, jadi tiada yang melompat apabila anda berpindah. Jika mahu, ini berlaku untuk semua halaman dengan senarai besar.
- **Zoom yang mengunci:** setiap langkah memaparkan tepat satu baris lebih banyak atau lebih sedikit, dan barisnya mengisi senarai. Tiada lagi baris yang terpotong separuh di bahagian bawah, berapa pun saiz tetingkapnya.
- **Baris demi baris:** tatalan selalu berhenti pada baris utuh, sekarang juga selepas bar tatal diseret. Akhir senarai juga berupa baris utuh.
- **Ditetapkan di satu tempat:** *Tetapan → Paparan → Saiz senarai dan baris utuh*. Di sana anda juga memilih jumlah baris tetap untuk semua mod, baris per langkah zoom, dan baris per takuk roda.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Diubah – Pemburu kedudukan: kedudukan dan jam dalam satu senarai, dan kad angka di atas
- **Satu senarai, bukan dua:** kedudukan berikutnya dan sasaran dalam jam ada dalam satu senarai, disusun menurut jam. Setiap baris memaparkan kedudukan dan jamnya sebelah-menyebelah. Untuk sasaran seperti 20,000 jam anda juga melihat kedudukan mana yang dicapai (≈ = anggaran).
- **Lebih mudah dibaca menyamping:** setiap baris kedua dilorek, dan baris di bawah tetikus menonjol. *Tetapan → Pemburu kedudukan → Beri lorekan pada senarai tempat dan sasaran* menawarkan baris, lajur, kedua-duanya, atau tiada.
- **Ringkasan dahulu:** kad dengan gelaran, jumlah masa bermain, nilai akaun, dan pencapaian sekarang berdiri di atas pemburu kedudukan. Ini boleh dimatikan (*Paparkan kad angka di atas pemburu kedudukan*).
- **Anggaran lebih baik:** kenaikan yang cepat atau lambat tidak lagi mengacaukan kedudukan di dekat 100 besar, dan setiap baris menggunakan laju yang dipaparkan di atas senarai.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Ditambah – Pembantu penyiapan: langkah demi langkah melepasi tetapan terpenting
- **Pada awal pertama** pembantu mengajukan satu pertanyaan setiap kali, dalam sembilan langkah pendek: bahasa, akaun Steam, masa bermain, paparan, telefon, AI, gambar, dan apa yang berlaku apabila tetingkap ditutup. Cadangan yang bagus sudah dipilih atau ditandakan “disyorkan”.
- **Tiada yang wajib:** “Langkau” menutupnya bila-bila masa, dan semuanya boleh diubah nanti dalam tetapan. Yang sudah menggunakan program tidak diganggu. Anda menemuinya lagi bila-bila masa dalam tetapan di bawah “Umum”.
- **Bahasa Arab:** lingkaran pilihan sekarang ada di kanan, dan teksnya tidak lagi terpotong.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Diubah – Kawalan telefon: semuanya di satu halaman yang jelas, dengan satu kod QR
- **Tiga langkah dari atas ke bawah:** aktifkan, pilih di mana anda mahu menggunakan telefon, gandingkan. Telefon yang sudah digandingkan ada tepat di bawahnya. Semua yang jarang digunakan dikelompokkan di “Lanjutan”.
- **“Hanya di rumah” atau “Di rumah dan di luar”:** Cloudflare bukan lagi dunia kedua di sebelah Wi-Fi anda, melainkan tambahan di atasnya. Di rumah semuanya tetap berjalan melalui Wi-Fi.
- **Satu kod QR, bukan dua:** halaman selalu memaparkan yang sesuai dengan pilihan anda. Dengan “Di rumah dan di luar” anda mengimbasnya sekali, kemudian telefon berpindah sendiri antara Wi-Fi dan peti mel.

## [2.8.8] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Diubah – Pemburu kedudukan: kira detik ringkas, sasaran kedua, dan jumlah dalam hari
- **Kira detik tanpa kotak:** masa hingga sasaran berikutnya sekarang ditulis seperti jumlah masa bermain, sebagai satu baris ringkas: 3 hari · 21 jam · 47 min · 49 saat. Seluruh areanya lebih ringkas.
- **Dua sasaran sekali gus:** di sebelah sasaran berikutnya, kira detik kedua berjalan ke sasaran yang jauh, 100,000 jam kecuali anda mengubahnya (*Tetapan → Pemburu kedudukan → Sasaran kedua di sebelahnya, dalam jam*, 0 = mati). Dalam tetingkap sempit kedua-duanya tersusun atas-bawah.
- **Jumlahnya dalam hari:** di bawah jumlah masa bermain anda membaca “= jumlah 730.4 hari”. Itu masa yang sama yang ditukar, bukan untuk ditambah. Jika mahu, angkanya dipecah menjadi hari, jam, minit, dan saat, atau dimatikan (*Ubah jumlah masa bermain menjadi hari di bawahnya*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Ditambah – Pelanjutan pelayar yang menunjukkan di halaman Steam hingga mana sebuah permainan di sini
- **Kotak di halaman permainan:** di gedung, di komuniti, dan di halaman kad dagangan anda melihat jam, sasaran, pencapaian, dan sama ada permainannya sedang berjalan. Satu klik memulakan atau menghentikannya. Jika permainan itu ada dalam senarai percuma anda, kotaknya mengatakan itu.
- **Tanda kecil pada gambar:** di carian, dalam senarai, dan di halaman awal, setiap permainan daripada pustaka anda membawa jamnya. ▶ = berjalan, ✓ = sasaran tercapai.
- **Ikon di pelayar:** menunjukkan berapa permainan yang sedang berjalan. Klik untuk melihatnya, menghentikannya satu demi satu, dan memulakan atau menghentikan masa bermain.
- **Cara mendapatkannya:** Tetapan → Pelanjutan pelayar → “Siapkan pelanjutan” menunjukkan ketiga langkahnya. Ini berfungsi di Chrome, Edge, Brave, Opera, Vivaldi, dan Firefox. Pelanjutannya belum ada di gedung pelayar, jadi anda memuatkannya daripada sebuah folder; selepas program dikemas kini, pelanjutan mengemas kini dirinya sendiri. Firefox melupakannya semasa ditutup.
- **Peribadi:** pelanjutan hanya bercakap dengan program di PC yang sama, dengan kuncinya sendiri. Pelanjutan tidak melihat kata laluan mahupun daftar masuk Steam anda dan tidak dapat membuka pencapaian. Jika anda mahu, pelanjutan hanya boleh melihat.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Dibaiki – Setup tidak lagi menyerah kerana program yang sudah berakhir
- **Sisa-sisa tidak menghentikan Setup:** kadang-kadang Windows menyimpan program yang sudah berakhir dalam senarainya hingga mula semula berikutnya. Setup mencuba menutupnya, tidak dapat, dan berhenti tanpa mengubah apa pun. Sekarang Setup menyedari bahawa programnya sudah berakhir dan meneruskan.
- **Kegagalan kelihatan seperti kegagalan:** halaman terakhir sekarang memaparkan tanda silang, mengatakan “Gagal”, bukan “Selesai”, dan menyebut alasannya serta apa yang perlu dilakukan.
- **Nama fail lebih pendek:** muat turun tidak lagi memuatkan “Python-Tkinter” di namanya. Hanya dua fail kemas kini yang mengekalkannya, kerana versi lama mencarinya. Halaman keluaran memaparkannya tanpa nama itu.
- **Pemasangan baru** masuk ke folder “Steam Idle Automation”. Yang sudah ada tetap di tempatnya.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Dibaiki – Satu entri di bar tugas dan menu Start Windows
- **Tiada lagi baki dalam tetapan bar tugas:** entri seperti “SteamIdleAutomation.exe.sia-old7” dipadam. Entri itu berasal daripada kemas kini tetingkap lama. Entri program lain tidak disentuh.
- **Ikonnya tetap aktif:** jika anda mengaktifkannya dalam tetapan bar tugas dan Windows melupakannya, program mengaktifkannya lagi. Jika anda mematikannya, ia tetap mati. Tetapan baru: “Jaga ikon tetap aktif dalam tetapan bar tugas”.
- **Satu pintasan, bernama “Steam Idle Automation”:** tiada lagi “Python/Tkinter” di menu Start, di desktop, dan di “Aplikasi yang dipasang”. Salinan yang dipasang menukar namanya sendiri. Anda memadam pemasangannya melalui “Aplikasi yang dipasang”.
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Dibaiki – Mod pemusnahan diri di Mac
- **Memori Mac kembali:** amaran merah dan log sekarang memaparkan memori kosong dan jumlah serta beban pemproses di Mac juga. Sebelumnya hanya ada tanda asing, dan had “Brek kecemasan” tidak pernah berfungsi.
- **Selepas ranap:** aplikasi sekarang juga menyedari di Mac sama ada seluruh komputer dimulakan semula atau hanya aplikasinya yang ranap.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Ditambah – Steam Replay di imbas balik tahunan
- **Halaman keenam, “Steam Replay”:** Imbas balik tahunan sekarang juga memaparkan apa yang dikira Steam sendiri: jam, permainan, pencapaian, hari berturut-turut, jam per bulan, dan permainan yang paling banyak dimainkan, di sebelah apa yang dicatat aplikasi.
- **Tiada yang ditaksir:** Steam mengira dari 1 Januari hingga 14 Disember di semua peranti anda, aplikasi hanya yang dimulakannya di PC ini. Halamannya mengatakan itu. Jika Steam tidak memberi angka, halaman memberitahu anda alasannya, dan sebuah butang membuka Replay di halaman Steam sendiri.
- **Catatan jujur:** Pembacaannya diuji dengan Replay awam betul-betul. Replay peribadi perlu daftar masuk Steam atau kunci Web API anda; itu sejauh ini hanya diuji dengan Steam simulasi.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Dibaiki – Tajuk yang salah dalam tetapan
- **Nama yang betul sudah kembali:** “Telefon yang digandingkan” sempat bernama “Sejarah harga”, dan “Masuk ke Steam dengan telefon” bernama “Senarai main”, masing-masing dengan penjelasan yang salah. Dua bahagian aplikasi menggunakan nama internal yang sama untuk teks yang berbeza.
- **Tidak dapat berlaku lagi:** ujian baru menemui nama internal yang digunakan dua kali.
- **Mod pemusnahan diri:** apabila anda menutup amaran merah, kunci mulanya terus dibuang. Hingga sekarang kunci itu bertahan hingga tetingkapnya selesai memudar.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Ditambah – Tukar kad dagangan yang berlebihan dengan rakan
- **“Tukar kad” dalam inventori:** Aplikasi membandingkan kad berlebihan anda dengan inventori awam rakan-rakan anda dan memaparkan pertukaran satu lawan satu, selalu permainan yang sama dan jenis yang sama. Anda boleh menambah orang lain dengan pautan pertukaran mereka.
- **Hanya melihat:** Aplikasi tidak pernah menghantar, menerima, atau mengesahkan tawaran. Aplikasi memaparkan senarai yang tepat dan membuka halaman pertukaran Steam di pelayar anda; anda sendiri yang menyusun, menghantar, dan mengesahkan tawarannya. Mesej untuk sembang siap disalin.
- **“Tukar kad” dalam tetapan:** Apa yang boleh didapat masing-masing, berapa salinan yang ditinggalkan, kad foil, lencana yang selesai, had harga, permainan yang dilangkau, dan jeda antara dua inventori. Dalam tetingkap yang sempit, inventori sekarang memaparkan senarai, bukan tab yang terpotong.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Dibaiki – Ranap jarang ditemui apabila tetingkap dibuka atau ditutup
- **Memori dikemas di tempat yang betul, selalu:** Sejak 2.2.8 hanya thread yang menggambar tetingkap yang mengemas memori selama tetingkap terbuka. Semasa mula dan semasa menutup, thread lain masih boleh melakukannya dan membongkar tetingkap yang bukan miliknya. Sekarang peraturannya berlaku dari tetingkap pertama hingga benar-benar selesai.
- **Kenapa ini penting untuk kemas kini:** Selagi versi lama menutup, ia menyerahkan tugas ke versi baru. Ranap pada masa itu boleh menghentikan serah terimanya.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Ditambah – Senarai pantauan dengan alarm harga untuk pasaran Steam
- **“Senarai pantauan” dalam inventori:** Masukkan item dengan klik kanan, daripada inventori anda atau daripada seluruh pasaran, atau melalui pautan halaman pasaran. Untuk masing-masing anda memilih harga hajat terendah dan tertinggi, kenaikan atau penurunan dalam peratus, julat masa, dan jarak semakannya sendiri.
- **Hanya memberitahu anda:** Alarm tidak pernah membeli atau menjual apa pun dan bertanya kepada Steam tanpa daftar masuk anda. Alarm berbunyi sekali, siap lagi jika harganya sudah kembali, dan hingga di PC serta telefon. Di jam tenang alarm menunggu hingga jamnya melalui.
- **“Alarm harga” dalam tetapan:** Sekerap mana menyemak, harga mana yang dikira, berapa semakan berturut-turut yang diperlukan, peringatan, jam tenang, dan jeda antara dua pertanyaan. Semasa beban berat, alarm menjadi perlahan sendiri.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Set pencapaian dengan sasaran
- **Tab “Set”:** Klik kanan sebuah permainan → pencapaian → “Set”. Setiap kemas kini, DLC, atau kelas yang disenaraikan Steam sebagai set mendapat barisnya sendiri dengan bar kemajuan, apa yang masih berbaki, dan apa yang tak boleh dicapai.
- **Satu sasaran per set:** 50%, angka biasa, atau 0 untuk membiarkan sebuah set. “Buka hingga sasaran” membuka tepat sebanyak itu, secara lalai yang paling umum dahulu.
- **Pusingan mematuhinya:** Sebaik sahaja setiap set mencapai sasarannya, permainan ditandakan dan tempatnya diberikan ke permainan berikutnya. Sasaran baru membukanya lagi.
- **Juga secara manual:** Pencapaian daripada DLC yang kurang dan yang diarkibkan ditandakan 🧩 dan dilangkau apabila anda membukanya sendiri, seperti yang sudah dilakukan pusingan automatik.
- **Hasil yang jujur:** Program menyemak lagi selepas menyimpan dan memberitahu berapa yang dilangkau, ditolak, atau ditarik kembali oleh Steam.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Ditambah – Simpanan permainan daripada permainan yang bukan daripada Steam, simpanan registry yang lebih selamat
- **Permainan yang bukan daripada Steam:** Tab *Simpanan permainan* sekarang juga menemui simpanan daripada permainan yang anda tambah sendiri ke Steam dan daripada permainan dalam folder yang anda sebutkan. Program mencarinya dalam pangkalan data Ludusavi (kira-kira 2,700 permainan yang tiada di Steam, ditambah yang juga ada di tempat lain).
- **Permainan sendiri:** Untuk semua yang tidak dikenal senarai mana pun, masukkan nama dan pilih folder atau failnya. Menyandarkan dan memulihkan berfungsi seperti untuk permainan lain. Seluruh pemacu dan folder seperti Documents ditolak.
- **Simpanan registry dipulihkan dengan selamat:** Sebelum pemulihan, kunci registry yang ada sekarang juga disandarkan, dan pertanyaannya menyenaraikan kunci-kuncinya. Hanya kunci yang ditetapkan pangkalan data untuk permainan ini yang ditulis; semua yang lain di sandaran tetap di luar. Jika satu bahagian daripada sandaran rosak, tiada yang diubah sama sekali.
- **Tiada lagi nilai setengah-setengah:** Permainan Unity menyimpan beberapa angka dalam bentuk yang tidak biasa, yang dahulu terpotong separuh di sandaran. Sekarang disimpan byte demi byte. Pilihan baru: juga kunci untuk semua pengguna, kekalkan nilai yang lebih baru atau pulihkan tepat, had saiz. Simpanan registry daripada permainan yang berjalan melalui Proton di Linux belum dirangkumi.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Dibaiki – Tetingkap diam walaupun hanya latar belakang yang sibuk
- **Free Packages:** Halamannya membaca senarai pakej Steam yang panjang berulang kali dalam tetingkap itu sendiri. Sekarang itu berlaku di latar belakang, dan hanya apabila Steam mengubah senarainya.
- **Inventori dan statistik:** Harga selepas kos dikira sekali per harga, bukan sekali per baris. Statistiknya dikira di sebelah tetingkap.
- **Tiada permainan yang hilang semasa kemas kini:** Jika Windows atau alat pembersih mengosongkan folder sementara, beberapa permainan tidak dapat diserahkan ke versi baru. Sekarang foldernya dibuat lagi begitu sahaja.
- **Log menyebut pelakunya:** Jika tetingkap tidak menjawab lebih daripada 1.5 saat, log juga mencatat bahagian program lain mana yang sedang sibuk.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Dibaiki – “19 belum dimuatkan”, walhal semuanya sudah ada
- **Dikira dengan betul:** Pakej daripada aliran terus dan DLC percuma ada dalam senarai, tetapi tiada di angka *dimuatkan*. Jadi halaman meminta pakej yang tidak dapat dimuatkan dengan klik apa pun. Sekarang semua yang ada dalam senarai dikira, dan sesuatu baru kurang jika cariannya memang belum selesai.
- ***Muatkan SEMUA* menjawab:** Selama pakej ditambah atau program menunggu Steam, mengkliknya tidak memaparkan apa pun. Sekarang sebuah mesej pendek memberitahu hasilnya.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Baru – Setiap permainan membawa serta DLC percumanya
- **Permainan dahulu, DLC tepat di belakangnya:** Setiap kali sebuah permainan ditambah, program bertanya tentang ke Steam mana DLC-nya yang percuma dan meletakkannya pada baris gilir berikutnya. Jadi permainan asasnya sudah ada, dan “perlu permainan dasar” tidak lagi menulis ganti mereka.
- **Permainan yang sudah anda miliki:** Semuanya dijejaki di latar belakang, dan lagi selepas 14 hari. Yang dijumpai muncul dalam senarai dengan jumlah pencapaiannya. Apa pun yang berbayar disingkirkan.
- **Percuma, tetapi hanya melalui Steam:** Beberapa DLC percuma tidak mempunyai pakej di web, jadi hanya Steam sendiri yang boleh menambahnya. Senarai menyimpannya di *Dilangkau*, klik kanan membukanya di Steam, dan jika diminta program melakukannya sendiri.
- **Pilihan anda:** Sembilan pilihan di kotak baru *DLC percuma untuk permainan anda*: permainan yang mana, apa yang masuk ke depan, apa yang ditambah tanpa *Mula*, pemberitahuan, dan sekerap mana mencari lagi.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Dibaiki – Tersekat di 244 daripada 1001: bakinya milik sebuah DLC
- **Prosesnya jalan terus:** Steam tidak membuka pencapaian daripada DLC yang tiada dalam akaun anda, dan program tetap mengetik pintu masing-masing. Sekarang program bertanya dahulu ke Steam, melepasinya, menandakan permainannya selepas semua yang lain selesai, dan memberikan tempatnya ke permainan berikutnya. Pencapaian yang diarkibkan pembangun juga dilangkau.
- **“DLC yang kurang”:** Butang di atas senarai pencapaian memaparkan setiap DLC seperti itu dengan permainannya, jumlah pencapaian, dan harganya. Yang percuma terbuka di Steam dengan satu klik; program tidak pernah membeli atau menambah apa pun sendiri.
- **Kembali dengan sendirinya:** Sebaik sahaja DLC-nya ada dalam akaun, 10 minit selepas anda membukanya di Steam, atau selepas 7 hari, permainannya berbaki lagi. Semua ini boleh disesuaikan atau dimatikan.
- **Tiada jeda selepas penolakan:** Jika Steam menolak sebuah pencapaian, program tidak lagi menunggu sebelum yang berikutnya.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Ditambah – Sejarah harga seluruh pasaran
- **“Sejarah harga seluruh pasaran” (mati secara lalai):** Memuatkan berapa harga kira-kira 460,000 item sejak masing-masing ada: item anda sendiri dahulu, perlahan-lahan dan tanpa daftar masuk anda. Itu perlu kira-kira enam hingga tujuh minggu masa berjalan dan kira-kira setengah gigabait; program mengira kedua-duanya sebelum mula. Pemuatan diteruskan selepas setiap mula semula, boleh dijeda, dan menunggu selama inventori anda atau senarai pasaran sedang dimuatkan. Liputan, susunan, julat masa, kelajuan, dan saiz adalah pilihan.
- **“Sekerap mana dikemas kini”:** Item anda sendiri (setiap hari) dan seluruh pasaran (setiap 7 hari, dahulu 30) sekarang masing-masing mempunyai jarak masanya, dari harian hingga tahunan atau hanya manual. Sebelum seluruh pasaran dimuatkan setiap hari, program memberi amaran kepada anda dengan angka: kira-kira 14 GB muat turun sebulan.
- **Dimuatkan sekali, diteruskan percuma:** Selepas itu, setiap kemas kini senarai pasaran menambah harga yang baru. Paparan pasaran mempunyai lajur 30 hari, dan diagram terbuka tanpa bertanya lagi ke Steam.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Diubah – Semua tetapan cache di satu tempat
- **Semuanya di bawah Tetapan → “Cache & katalog Steam”:** Pilihan untuk inventori, sejarah, harga pasaran, himpunan permainan, ProtonDB, masa tamat, peratusan pencapaian, keluarga, papan pendahulu, ping, dan gambar dahulu tersebar di halaman dan tetingkap lain. Semuanya sudah pindah ke sini, disusun menurut topik; semua nilai anda tetap seperti asal.
- **Cepat dijumpai:** Butang di bahagian atas melompat ke setiap topik. “Cari tetapan” juga menemui sejarah item anda, dan sebuah hasil terus membawa anda ke tempatnya.
- **Sejarah lebih mudah dimuatkan:** Di sebelah pilihannya ada butang untuk membukanya, untuk membaca inventori sekarang, dan untuk memuatkan sejarah harga. Tempat-tempat lama tetap mempunyai butang yang menuju tetapan cache.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Dibaiki – Tersekat selagi inventori dimuatkan
- **Tiada lagi diam di tempat:** Dengan inventori besar, tetingkap boleh berhenti bersaat-saat, berulang kali, selagi harga atau sejarah harga dimuatkan. Pengisian senarai sekarang kira-kira 14 kali lebih cepat dalam pengukuran kami dengan 1,137 baris, dan tiada yang dikira selagi halaman lain terbuka.
- **Pasaran Steam mengatakan kenapa ia menunggu:** Ia berhenti sebentar selagi inventori anda bertanya kepada Steam, tetapi hanya memaparkan “Bertanya kepada Steam permainan mana yang mempunyai pasaran”. Sekarang ia mengatakan bahawa ia sedang menunggu dan tiada yang hilang.
- **Terus disambung selepas mula semula:** Ia terus diteruskan daripada tempat yang tersimpan, tanpa meminta senarai permainan lagi.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Tetapan lebih jelas:** “Muatkan semuanya lagi sendiri” sekarang bernama “Kemas kini automatik”, untuk pasaran Steam dan untuk himpunan. Mengemas kini tidak memadam apa pun di sana. “Item daripada 1 permainan” juga tinggal sejarah. Kad pasaran juga mengatakan permainan mana yang sedang dibaca: ia bermula daripada Steam sendiri.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Ditambah – Buku catatan untuk inventori
- **Setiap item mempunyai sejarah (mati secara lalai):** Sebaik sahaja diaktifkan, setiap pembacaan inventori mencatat dengan tarikh dan masa apa yang baru, hilang, bertambah, berkurang, lebih mahal, atau lebih murah. Permainan yang inventorinya tidak diberikan Steam tidak dianggap hilang. Masa sebelum ciri ini diaktifkan tidak dapat ditambah kemudian.
- **“Sejarah”:** Paparan baru menyenaraikan semua perubahan; “Apa yang ada pada suatu hari” menunjukkan apa yang anda miliki pada hari mana pun dan berapa nilainya ketika itu. Klik kanan sebuah item dan pilih “Jumlah dan harga dari semasa ke semasa” untuk diagram, senarai, dan eksport CSV-nya.
- **Anda yang memilih berapa lama:** 3, 7, 14, atau 30 hari, 3 atau 6 bulan, 1 tahun, semuanya, atau jumlah hari anda sendiri; untuk semua item atau untuk satu sahaja. Masa yang lebih pendek bertanya dahulu sebelum entri lama dipadam. Inventori boleh dibaca sendiri setiap 24 jam, jadi tiada hari yang terlepas.
- **Diagram** harga dan nilai sekarang juga menawarkan 3, 7, dan 14 hari serta 6 bulan.

### Dibaiki – Ranap yang jarang ditemui
- **Mencari tersekat boleh menyebabkan ranap:** Sejak v2.3.9 log mencatat di mana tetingkap tersangkut. Melihat ke sana boleh menahan bahagian tetingkap yang baru setengah tergambar terlalu lama, dan program boleh ranap. Sekarang ia hanya ikut membaca.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Dibaiki – Tetingkap menunggu cache
- **Log perubahan tanpa jeda:** Catatannya sudah ada dalam cache sejak awal, tetapi untuk membukanya perlu menunggu hingga bahagian lain daripada program selesai menyimpan senarai besar, yang boleh makan masa bersaat-saat tidak lama selepas mula. Sekarang dibaca di sebelah tetingkap.
- **Membaca tidak lagi beratur di belakang menyimpan:** Ini berlaku untuk setiap senarai dalam cache, seperti harga, pakej, dan pustaka.
- **Log mengatakan di mana ia tersangkut:** Jika tetingkap tidak menjawab lebih daripada 1.5 saat, log mencatat apa yang sedang ia kerjakan.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Ditambah – Inventori mengingat semuanya
- **Isi dan harga tetap ada:** Halaman Inventori terus terbuka dengan apa yang terakhir diketahuinya, malah luar talian atau tanpa daftar masuk. Harga lama menjadi kelabu, bukan hilang. Tiada yang pernah dijual dengan harga lama; Steam selalu ditanya lagi dahulu.
- **“Sejarah harga”:** Klik kanan sebuah item untuk diagramnya dengan jumlah yang terjual, lajur trend 30 hari, dan eksport sebagai CSV. “Nilai dari semasa ke semasa” menunjukkan berapa nilai inventori anda hari demi hari.
- **“Seluruh pasaran” (mati secara lalai):** Memasukkan kira-kira 460,000 item dengan harga dan tawaran ke cache dan membuatnya boleh dicari. Program bertanya perlahan-lahan dan tanpa daftar masuk anda, mengingat hingga di mana, dan boleh dijeda. Semua hadnya adalah pilihan.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Dibaiki – Dijumpai dalam log penggunaan sehari-hari
- **Fail yang sedang digunakan tidak lagi dianggap rosak:** Jika pengimbas virus atau program penyegerakan menahan fail tetapan sebentar, program beralih ke salinan sandaran yang lebih lama. Sekarang ia menunggu sebentar dan membaca failnya lagi.
- **Permainan yang ditolak Steam:** Tanpa lesen dalam akaun anda, permainan itu gagal sebagai ralat di setiap pusingan. Jika Steam menolak satu permainan dua kali walhal sedang dalam talian, permainan itu sekarang dilangkau untuk sementara dan ditanya lagi nanti.
- **Inventori dan pasaran:** Jika Komuniti Steam tidak mengenali daftar masuk anda, halaman inventori sekarang memaparkan butang yang membawa anda ke sana. Program juga tidak lagi menunggu hingga 20 saat berulang-ulang.
- **Pembantu acara:** Selepas permainan terakhir pada baris gilir, ia memberi Steam masa sebentar untuk menambah item jualan murahnya sebelum berhenti untuk hari itu.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Diubah – Hanya satu tetingkap
- **Tetingkap klasik sudah pergi:** Tetingkap itu digambar dengan Tkinter, yang tersekat-sekat. Siapa pun yang menggunakannya mendapat tetingkap baru (Qt) selepas kemas kini tanpa melakukan apa pun; tetapan dan permainan yang berjalan tetap ada. Anda boleh kembali dengan versi lama dalam tetingkap kemas kini, atau dengan keluaran perpisahan.
- **Sekarang ada dalam tetingkap baru juga:** Butang untuk kunci IsThereAnyDeal percuma, “32/32 penuh” di bahagian atas, petunjuk jika panjang kunci API salah, mesej jika penyimpanan gagal, dan lebih banyak baris dalam log.
- **Ranap jarang ditemui tepat selepas mula:** Memori sekarang hanya dikemas di thread yang menggambar tetingkap, tidak pernah di tengah-tengah menggambar. Itu punca yang paling mungkin.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Dibaiki – Carian pakej
- **Pakej lama hilang:** Semasa katalog pakej lengkap untuk pertama kalinya, carian pakej boleh terus memaparkan pakej yang sudah usang. Sekarang pakej itu terus hilang.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Dibaiki
- **Tetapan dalam tetingkap baru:** pilihan di bawah blok *Lanjutan* yang dilipat ikut hilang bersamanya, contohnya jadual cache. Sekarang kelihatan lagi.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Ditambah – Tapis senarai masa bermain
- **Tab di atas senarai masa bermain:** *Semua*, *Berbaki*, *Selesai*, dan *Dilangkau*, masing-masing dengan jumlah permainannya, tepat seperti Pencapaian dan Free Packages. Dalam tetingkap klasik dan tetingkap baru.
- **Selalu terus:** permainan yang mencapai sasarannya pindah sendiri dari *Berbaki* ke *Selesai*. Susunan yang dipilih tetap, dan Masa bermain serta Pencapaian masing-masing mengingat tabnya sendiri.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Ditambah – Pencahayaan PC dengan warna tetingkap
- **Papan kekunci, tetikus, kipas, dan memori ikut serta:** semuanya memaparkan warna bergerak yang sama dengan cahaya berjalan dalam tetingkap, seirama dengannya. Komet yang lambat meluncur dari lampu ke lampu, bukan melompat.
- **Dua jalan, tanpa memasang apa pun:** melalui OpenRGB jika anda sudah menggunakannya (hidupkan “SDK Pelayan” di sana), jika tidak melalui Windows Dynamic Lighting, yang hanya berfungsi selagi tetingkap ada di depan.
- **Pencahayaan lama kembali:** apabila anda mematikannya, apabila program ditutup, dan, selepas ranap, semasa mula berikutnya. Warnanya tidak pernah ditulis ke memori peranti.
- **Lalainya mati, dengan banyak pilihan:** kesan, warna, arah, kelajuan, kecerahan, satu cahaya melepasi semua peranti atau satu pusingan penuh di masing-masing, hanya selagi permainan berjalan, dan tandakan untuk setiap peranti. Di kedua-dua tetingkap.
- Percubaan: belum diuji dengan peranti RGB betul-betul. Berfungsi atau tidak di tempat anda, tolong beritahu kami di GitHub issue.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Ditingkatkan – Tetingkap baru berjalan lancar
- **Reka bentuk dan halaman:** reka bentuk baru tidak lagi membekukan tetingkap. Yang anda lihat terus berubah, bakinya menyusul. Halaman dan menu terbuka tanpa animasi lambat, dan kumpulan tetapan yang besar tersusun sedikit demi sedikit.
- **Cahaya berjalan:** komet yang lambat sekarang meluncur merata, tidak lagi tersekat-sekat.
- **Senarai:** semua permainan yang berjalan berwarna hijau. Klik di ruang kosong memadam tandanya, dan tanda tetap pada permainannya semasa senarai memanjang atau memendek. Enter membuka permainan yang ditandakan, menu permainan mengatakan jika sebuah lesen tiada, dan penyalinan AppID disahkan.
- **Tests:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Ditingkatkan – Tetingkap dahulu, yang lain menyusul
- **Tetingkap tidak lagi tersekat selepas mula:** halaman tetapan yang tersembunyi dahulu disusun di setiap mula dan menyekat tetingkap selama pustaka dibaca. Sekarang itu berlaku apabila anda membuka halamannya. Dalam ujian dengan pustaka 8 saat, tersekat terlama turun daripada 8 saat menjadi setengah saat (Linux).
- **Satu demi satu:** permainan yang berjalan dan ringkasan datang lebih dahulu. Daftar masuk Steam, katalog Steam, dan semakan profil menyusul satu demi satu. Pustaka juga tidak lagi menunggu hingga 20 saat untuk pelayar tak kelihatan yang mengemas kini daftar masuk. Anda boleh memilih *Semuanya sekali gus* dan menetapkan jedanya di “Umum” (tetingkap baru) atau “Tambahan” (tetingkap klasik).
- **Dibaiki – mula tepat sebelum kemas kini hilang:** jika anda menekan Mula dan program dimulakan semula untuk kemas kini selagi pustaka masih dibaca, versi baru tidak tahu tentang itu. Sekarang ia memulakan pusingannya. Selepas kemas kini, pustaka dibaca sekali, bukan dua kali.
- **Dibaiki – tetingkap yang ditutup sekarang benar-benar berakhir:** di satu PC, program tetingkap klasik tertinggal tak kelihatan selepas ditutup dan menahan 2 GB selama berjam-jam. Sekarang ia berakhir tepat selepas menyimpan, seperti tetingkap baru.
- **Tests:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Ditingkatkan – Seperempat memori
- **RAM jauh lebih sedikit:** dengan seluruh katalog Steam (317,000 aplikasi) tetingkap perlu 1,393 MB, sekarang 331 MB (diukur di Linux).
- **Anda yang memilih:** di “Cache & katalog Steam” ada *Automatik*, *Semuanya di RAM*, dan *Hanya bahagian aktif* (210 MB dalam ujian yang sama). *Automatik* menyimpan semuanya bermula daripada RAM dipasang 24 GB; hadnya dan jumlah aplikasi yang tetap tinggal boleh ditetapkan. Dengan *Hanya bahagian aktif*, carian gedung dengan filter perlu beberapa saat.
- **Proses permainan yang lebih ringan:** proses kecil untuk setiap permainan tidak lagi memuatkan tetapan. Dengan 32 permainan sekali gus, itu boleh tahan terasa.
- **Tests:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Dibaiki
- **Tetingkap baru dan mod pelayan:** menjawab “Ya” untuk mengakhiri mod pelayan yang berjalan tidak melakukan apa pun selain mengaku sudah berakhir. Sekarang mod itu benar-benar berakhir.

## [2.0.1] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Dibaiki – Qt
- **Tetingkap baru (Qt) jauh lebih jarang tersekat:** pekerjaan latar belakang sekarang menyingkir selagi tetingkap menggambar.
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Ditambah – Imbas balik tahunan
- **Fail pekerja PC anda:** butang *Imbas balik tahunan* di halaman statistik membuka fail dengan lima halaman: Kad tidak hadir, Giliran, Tugas, Anugerah, Rujukan. Setiap halaman boleh disimpan sebagai gambar.
- **Hanya yang terbukti:** yang dikira adalah pusingan yang tercatat dan masa pembukaan daripada Steam, tiada yang ditaksir, dan tertulis sejak hari apa datanya ada. Pada awal pertama, pusingan lama dibaca daripada log program sendiri. Jika ada beberapa akaun Steam, itu dilangkau, kerana log tidak mengatakan pusingan siapa itu.
- **Enam pilihan:** contohnya jumlah permainan dalam senarai, menyembunyikan nama permainan, atau ayat biasa dan bukannya kelipan mata.
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Dibaiki – Senarai cache
- Klik pada *Nama tag* atau *Nama dan versi Workshop* dalam senarai cache kembali memaparkan untuk apa cache itu, bukan tidak memaparkan apa pun.
- **Tests:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Dibaiki – Tetingkap tetap di monitornya
- **Selepas kemas kini selagi dikecilkan:** tetingkap kecil boleh terbuka di monitor utama selepas itu. Sekarang tetingkap itu diletakkan di tempatnya sebelum dikecilkan.
- **Dipindah atau disembunyikan:** tetingkap dimaksimumkan yang dipindah ke monitor lain dengan Win + Shift + butang anak panah terbuka di sana lain kali, dan tetingkap yang disembunyikan di sebelah jam mengekalkan tempat terakhirnya.
- **Tests:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Dibaiki – Masa bermain dikira satu kali
- **Selepas berhenti atau jeda:** sebuah pusingan tidak lagi ditambah ke jam yang sudah dikemas kini Steam. Sebelumnya, permainan seperti itu disangka selesai dan dilangkau semasa mula berikutnya, hingga program dimulakan semula.
- **Tests:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Diubah – Tetingkap baru yang kemas dengan zoom
- **Setiap tugas mempunyai entri menu sendiri:** *Masa bermain*, *Pencapaian*, dan *Free Packages* sekarang berdiri sebelah-menyebelah, dikelompokkan di bawah *Idle*, *Permainan*, dan *Hasil*. Menunya memaparkan namanya dan berapa permainan yang berjalan.
- **Pindah ya benar-benar pindah:** klik pada *Pencapaian* tidak lagi membiarkan senarai masa bermain yang lama tetap berdiri selagi program sibuk. Kotak carian berdiri di atas lajurnya lagi.
- **Zoom:** besarkan atau kecilkan senarai dengan butang di sebelah carian, Ctrl + roda tetikus, atau Ctrl + dan Ctrl − (70–250 %). Seluruh tetingkap juga boleh dibesarkan (80–200 %, selepas mula semula).
- **Tetapan seperti di Windows:** ringkas, di tengah, dan dibahagi ke lima area, bukan direntangkan ke seluruh skrin. Kemas kini mempunyai halamannya sendiri.
- **Tests:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Baru – Nombor baris di setiap senarai permainan
- **Angka di paling kiri:** senarai *Masa bermain* dan *Pencapaian* sekarang mengira barisnya, seperti yang sudah dilakukan Free Packages: angka ringkas yang menunjukkan tempat mana dalam senarai yang sedang anda lihat selagi menatal. Kiraannya mula lagi daripada 1 selepas setiap susunan, tab, atau carian baru.
- **Hanya penunjuk:** angkanya tidak menyusun apa pun; susunannya tetap berasal daripada menu. Klik pada “#” tidak mengubah apa pun, dan kotak carian di atasnya di Free Packages, yang tiada gunanya, sudah hilang.
- **Boleh dimatikan:** pilihan baru dalam tetapan kedua-dua tetingkap, disimpan sebagai `row_numbers` di `config.json`.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

- **Tests:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Dibaiki – Tetingkap baru lancar dan memaparkan senarainya
- **Filter memaparkan permainannya lagi:** *Berbaki*, *Selesai*, dan filter lain di Pencapaian tetap kosong semasa diklik. *Free Packages*, pengurus penyimpanan, dan pasaran mempunyai ralat yang sama. Sekarang satu perubahan hanya perlu beberapa perseratus saat.
- **Tatalan dibina semula:** satu luncuran yang terus mengikuti roda dan tidak pernah lebih lama apabila program sibuk. Touchpad dan roda yang berputar bebas juga meluncur. Baris digambar sekali, kemudian hanya dianjak.
- **Gambar sudah ada sebelum anda datang:** gambar tersimpan dari seluruh pustaka dibaca ke memori selepas mula. Yang kurang diambil secara senyap daripada Steam.
- **Masa bermain dan Pencapaian terus bertukar,** dan jawapan lambat daripada Steam selepas permainan yang gagal tidak lagi menahan tetingkap.
- **Boleh disesuaikan:** rasa luncurannya, baris yang digambar, membaca lebih dahulu, mengambil lebih dahulu, dan memori untuk gambar (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` di `config.json`).
- **Tests:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Dibaiki – Tetingkap kecil
- **Tetingkap baru:** dalam tetingkap yang sempit, barisan butang diteruskan pada baris kedua, panel filter terlipat, dan nama permainan tetap terbaca, bukan mengecil menjadi tiga huruf.
- **Tetingkap klasik:** baris status di bawah dan butang import SteamDB terdorong keluar daripada gambar dan sekarang kelihatan lagi. Barisan butang diteruskan pada baris kedua, dan filter *Free Packages* terlipat menjadi satu baris dalam tetingkap yang rendah (klik pada tajuknya membukanya).
- **Baris arahan dan pelayan:** perubahan pada tetapan keluarga dan sasaran juga diperhatikan selagi pustaka dimuatkan.
- **Tests:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Diubah – Tetingkap baru (Qt)
- **Lancar dan modern:** program terbuka dengan tetingkap baru. Senarai bergolek lancar dan berhenti pada baris utuh, dan paparannya sama di Windows, macOS, dan Linux. Setiap halaman dan setiap pilihan sudah ikut pindah.
- **Reka bentuk dan cahaya berjalan:** reka bentuk siap guna atau warna anda sendiri, dan cahaya berwarna yang berjalan mengelilingi tetingkap, kad, atau jadual. Semuanya boleh disesuaikan dan dimatikan.
- **Tanpa overlay grafik:** tetingkap menggambar tanpa Direct3D dan OpenGL, jadi MSI Afterburner dan RivaTuner tidak ikut campur.
- **Tetingkap klasik masih ada untuk sekarang:** *Tetingkap klasik* di kiri bawah memulakan semula program dengannya, *Tetingkap baru (Qt)* dalam tetapannya membawa anda kembali. Permainan yang berjalan tetap berjalan.
- **Perlu diketahui:** muat turunnya lebih besar kerana Qt ikut di dalamnya. Di mana tetingkap baru tidak dapat terbuka (contohnya di macOS sebelum 14), tetingkap klasik terbuka dengan sendirinya.
- **Dibaiki – selepas jeda:** jika program berhenti sebentar kerana anda sedang bermain, peranti lain sedang digunakan, atau jadual menyuruhnya, permainan yang dijeda terus berakhir lagi selepas mula semula dan keluar daripada pusingan. Sekarang permainan itu diteruskan.
- **Tests:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Dibaiki – Mula semula selepas kemas kini
- **Tetingkap boleh terus digunakan:** katalog gedung dan senarai harga dibaca di latar belakang. Sebelumnya, program boleh memaparkan “tidak bertindak balas” selama kira-kira sepuluh saat selepas mula.
- **Permainan yang berjalan tidak lagi dipaparkan sebagai berhenti:** hingga versi baru mengambil alihnya, tertulis “sedang diambil alih”. *Mula* tetap terkunci selama itu, jadi tiada permainan yang berjalan dua kali.
- **Monitor yang betul:** tetingkap yang dimaksimumkan terbuka di monitor tempatnya asal, bukan di monitor utama.
- **Tests:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Ditambah – Baris arahan & mod pelayan
- **Taip, bukan klik:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config`, dan lain mengawal program yang berjalan, dengan `--json` dan kod keluar untuk skrip.
- **Mod pelayan:** `steam-idle serve` berjalan tanpa tetingkap sama sekali, dengan tetapan, jadual, jeda, kawalan telefon, dan akses AI yang sama. Ia menunggu Steam, menjeda apabila Steam hilang, dan berhenti dengan bersih.
- **Image Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` dengan Steam dan tetingkap pelayar untuk masuk. Anda masuk sendiri. Masuk dan idle di dalam container belum diuji dengan akaun sebenar.
- **Boleh disesuaikan:** kumpulan tetapan baru *Baris arahan & mod pelayan* (`cli_*`, `server_*` di `config.json`). Pencapaian perlu `--yes` setiap kali.
- **Tests:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Dibaiki – Roda tetikus menatal dua tetingkap sekali gus
- **Hanya tetingkap di bawah tetikus yang bergolek:** dengan tab *Tetapan* terbuka, memutar roda tetikus dalam tetingkap kedua (simpanan permainan, pencapaian, senarai, dialog apa pun) juga menatal halaman tetapan di belakangnya. Halaman tetapan mendengarkan setiap pergerakan roda di seluruh program. Sekarang ia hanya bergolek semasa tetikus ada di atas halaman itu sendiri; kotak teks atau senarai di dalam halaman yang masih boleh bergolek mengekalkan rodanya, dan senarai pilihan atau kotak angka tidak lagi menggerakkan halaman selagi nilainya berubah.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Dibaiki – Tetingkap membeku semasa “Cari kemas kini”
- **Tiada lagi beku:** jika Windows tidak membenarkan program menulis ke foldernya sendiri (biasanya pemasangan untuk semua pengguna di Program Files), *Cari kemas kini* – dan semakan automatik setiap 6 jam – membekukan seluruh tetingkap sebaik sahaja versi baru dijumpai. Permainan yang di-idle berjalan terus di latar belakang hingga program ditutup. Puncanya adalah ujian menulis daripada pengemas kini lalai: Windows menjawab “akses ditolak”, dan fungsi fail sementara Python membacanya sebagai “nama ini sudah digunakan” kemudian mencuba nama berikutnya – hingga kira-kira dua bilion kali. Ujian itu sekarang menulis satu fail percubaan biasa dan terus menjawab.
- **Penting untuk 1.3.8–1.4.3:** pasang 1.4.4 sekali dengan `…-Windows-Setup.exe` daripada halaman keluaran; tetingkap kemas kini versi lama akan membeku lagi.
- **Tests:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Ditambah – Program bercakap 17 bahasa
- **15 bahasa baru:** Perancis, Sepanyol, Itali, Portugis (Brazil), Belanda, Poland, Rusia, Ukraine, Turki, Jepun, Cina (Mudah), Cina (Tradisional), Korea, Arab, dan Hindi bergabung dengan Inggeris dan Jerman – seluruh teks program yang berjumlah kira-kira 1,530, dengan placeholder yang sama (sebuah ujian menyemak semuanya).
- **Mengikuti bahasa sistem:** *Tetapan → Bahasa* mula dengan *Automatik / Sistem* (disyorkan). Program kemudian menggunakan bahasa paparan Windows (di macOS/Linux bahasa sistem) dan beralih ke bahasa Inggeris jika bahasa itu bukan salah satu daripada 17. Bahasa apa pun juga boleh dipilih secara manual; `config.json` menyimpannya sebagai `language` (kosong = automatik). Perubahan berlaku selepas mula semula, dan program mengatakannya.
- **Angka dan teks Steam sesuai:** bahasa yang menulis 1,5 mendapat koma perpuluhan, dan halaman Steam serta nama pencapaian diminta dalam bahasa yang dipilih (bahasa Hindi menggunakan bahasa Inggeris, kerana Steam tidak mempunyai bahasa Hindi).
- Bahasa Arab dipaparkan dari kiri ke kanan, kerana Tkinter tidak mempunyai susun letak kanan-ke-kiri. Program Flutter masih bercakap bahasa Inggeris dan Jerman.
- **Tests:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Tiada perubahan tersendiri – lihat [log perubahan bersama](CHANGELOG.md).
- **Tests:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Ditambah – Simpan seluruh katalog Steam ke cache, cache dalam foldernya sendiri
- **Seluruh katalog Steam (pilihan, lalainya mati):** *Tetapan → Simpan seluruh katalog Steam ke cache* memuatkan senarai aplikasi dan jumlah pencapaian **setiap aplikasi di Steam** (kunci Web API + SteamID64) dan menjalankan semakan profil Steam (“Steam is learning about this permainan”) untuk setiap permainan dengan pencapaian – permainan anda sendiri lebih dahulu. Permainan baru jadi sudah dikenal semasa tiba. Disimpan, disusun 0 hingga ∞, di `steam_catalog.json`.
- **Kemas kini atau buat semula:** *Kemas kini katalog* hanya bertanya tentang aplikasi yang baru dan berubah (juga automatik sekali sehari); *Buat semula katalog …* memadam `steam_catalog.json` dan `profile_features_cache.json` selepas bertanya dan bermula daripada sifar. Semakan profil lengkap yang pertama perlu kira-kira dua hari di latar belakang (satu halaman gedung setiap 2.5 saat), selepas itu hanya permainan baru yang ditambah.
- **Free Packages** menggunakan kembali jumlah pencapaian daripada katalog dan tidak lagi bertanya tentangnya ke Steam.
- **Folder cache:** setiap cache sekarang tinggal dalam foldernya sendiri, berasingan daripada tetapan dan kemajuan – lalainya `<data folder>\cache`, folder lain apa pun boleh dipilih dalam tetapan. Cache yang sudah ada pindah ke sana satu kali, tiada yang ditulis ganti atau dimuatkan lagi; kemas kini aplikasi tidak pernah menyentuhnya. Kedua-dua program menggunakan folder yang sama (kunci `cache_dir` di `config.json`).
- **Tests:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Ditambah – Muat turun Windows ARM64 native
- **Windows ARM64:** muat turun baru untuk laptop ARM (contohnya Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Tetingkapnya berjalan sebagai kod ARM64 native, bukan di emulasi x64 milik Windows.
- **Bahagian Steam tetap x64:** Valve hanya menyediakan pustaka Steam (`steam_api64.dll`) untuk x64, dan program ARM64 tidak dapat memuatkannya. Jadi worker kecil untuk setiap permainan tetap x64 dan berjalan di emulasi Windows, tepat seperti Steam sendiri di laptop ARM. Ia ikut di dalam muat turun ARM64 sebagai `steam_worker_x64.exe`.
- **Kemas kini tetap ARM64:** versi ARM64 hanya mengemas kini ke fail ARM64, versi x64 tidak pernah mengambilnya.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI membina kedua-dua program pada mesin Windows ARM64 sebenar

## [1.1.7] – 2026-12-20

### Diubah – Setiap fail JSON boleh dibaca dan tersusun
- **Disusun A hingga Z, 0 hingga tak terhingga:** setiap fail data yang ditulis program (tetapan, senarai permainan selesai, semakan profil Steam, cache gedung, harga …) sekarang menyenaraikan entrinya dalam susunan baca: nama menurut abjad, AppID menurut nilai (9 sebelum 10 sebelum 100). Permainan yang baru disemak diletakkan di tempatnya, bukan ditambah pada akhir.
- **Boleh dibaca di mana-mana:** semua fail JSON sekarang menggunakan susun letak yang mudah dibaca dengan satu entri per baris, tiada lagi yang berupa satu baris tanpa akhir. Fail log tetap seperti asal.
- **Susunan yang mempunyai maksud tetap:** senarai yang susunannya penting (peraturan koleksi, susunan carian, garis masa) mengekalkannya. Senarai AppID (senarai pengecualian, AppID tambahan, pengecualian jeda) disimpan tersusun.
- **Sama di kedua-dua aplikasi:** Python dan Flutter menulis fail yang tepat sama. Fail yang sudah ada disusun semasa disimpan berikutnya.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` diperluas

## [1.1.6] – 2026-12-20

### Ditambah – Setiap keluaran mempunyai pakej
- **Pakej untuk setiap keluaran:** workflow *Record a deployment* sekarang juga menyemak sama ada versinya mempunyai pakej di ghcr.io. Jika belum ada, ia membinanya satu kali daripada tag versi itu dan menerbitkannya. Hanya 0.0.3 yang belum ada; semua keluaran lain sudah mempunyai.
- **Deployment untuk setiap keluaran:** semua 111 keluaran, daripada 0.0.3 hingga 1.1.4, sekarang dicatat sebagai deployment GitHub yang memaut ke halaman keluarannya.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Diubah – Fail .exe Windows tidak lagi kelihatan seperti malware bagi Microsoft Defender
- **Bootloader sendiri:** pembelajaran mesin Microsoft Defender menyebut Portable v1.1.4 sebagai “Trojan” – alarm palsu. Puncanya adalah bootloader PyInstaller siap guna (pembongkar kecil pada awal .exe), yang digunakan ribuan sampel malware secara identik, byte demi byte. Setiap keluaran sekarang mengkompil bootloader-nya sendiri daripada kod sumber, dan sebuah semakan menghentikan keluaran jika yang standard menyelinap masuk lagi.
- **Butiran fail:** setiap .exe Windows sekarang menyebut penerbitnya (Rheinwolf), produk, versi, dan hak cipta (klik kanan → *Sifat* → *Butiran*).
- **FAQ:** apa yang perlu dilakukan jika Defender atau pengimbas virus lain melaporkan programnya.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Ditambah – Peta jalan lengkap, setiap keluaran menjadi deployment
- **Peta jalan lengkap lagi:** peta jalan di README (Inggeris dan semua 16 terjemahan) menyenaraikan setiap versi yang dikeluarkan lagi, daripada 0.0.2 hingga 1.1.4. Ujian baru memastikan tiada versi yang boleh dikeluarkan tanpa baris peta jalannya.
- **Deployment:** setiap keluaran yang selesai sekarang dicatat sebagai deployment GitHub (environment *release*) yang memaut ke halaman keluarannya – baru selepas semua fail dimuat naik. Versi yang lebih lama boleh dicatat dengan workflow baru *Record a deployment*.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Ditambah – Semakan profil Steam: dijelaskan dalam tetapan + mula semula
- **Tetapan memaparkan semakannya:** di bawah *Seperti profil Steam* ada baris terus yang mengatakan sudah hingga mana (contohnya *1,514 daripada 2,600 permainan disemak – sedang berjalan, baki paling lama kira-kira 45 minit*; jika selesai: berapa yang dikira, berapa yang dilangkau Steam, berapa yang tidak mempunyai halaman gedung), ditambah penjelasan mudah kenapa angkanya mula sebagai anggaran dan menjadi tepat permainan demi permainan.
- **Mula semula semakan …** (bertanya dahulu) memadam `profile_features_cache.json` sepenuhnya, termasuk sandarannya, dan menyemak setiap permainan lagi – untuk semasa angkanya kelihatan salah atau semakannya berhenti dengan ralat. Semakan yang masih berjalan akan berhenti dan tidak dapat menulis kembali fail lamanya.
- **Dibaiki – Angka profil Steam terlalu tinggi:** jalan pintas “lebih daripada 100 pencapaian” dan “Kad dagangan Steam” dianggap “dikira pada profil” – salah untuk permainan lama (“18+”: 5,000 pencapaian, “Deuterium Wars”: kad, kedua-duanya dilangkau Steam). Halaman gedung setiap permainan sekarang dibaca; cache lama melupakan jawapan “dikira”-nya satu kali dan menyemaknya lagi.
- **Tests:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Ditambah – Tetap berjalan di sebelah jam + ingatan tetingkap
- **Apa yang dilakukan X:** *Tetapan → Tambahan → Butang X tetingkap*: tanya setiap kali, tetap berjalan di sebelah jam, atau keluar. Pertanyaannya mempunyai *Ingat pilihan saya*.
- **Ikon di sebelah jam (area pemberitahuan):** klik kiri = ringkasan kecil dengan warna aplikasi (Masa bermain, Pencapaian, Free Packages dengan status, bar kemajuan, angka, dan baki masa), klik berganda = buka tetingkap, klik kanan = menu dengan status, *Buka tetingkap*, mula/hentikan Masa bermain dan Pencapaian, dan *Keluar*. Tooltip memaparkan ringkasan satu baris. Pilihan: butang kecilkan juga menyembunyikan ke sana. Bercakap terus dengan Windows, tanpa pakej tambahan.
- **Ingatan tetingkap:** monitor, posisi, saiz, dan dimaksimumkan/skrin penuh (**F11**) kembali semasa mula berikutnya. Jika monitor itu sudah tiada, tetingkap terbuka di monitor utama, bukan di luar skrin.
- **Autostart *dikecilkan*** masuk ke sebelah jam jika ikonnya digunakan.
- **Tests:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Dibaiki – *Sambungkan Claude Desktop* dengan versi Claude Desktop yang lebih baru
- **Kembali ke fail yang betul:** versi Claude Desktop yang lebih baru memindahkan datanya ke `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Butangnya masih menulis ke folder lama, yang hanya meninggalkan catatan “sudah pindah”, jadi Claude tidak pernah melihat programnya. Sekarang ia menemui folder baru (terus atau melalui catatan itu) dan menulis di sana; sebaik sahaja Claude sudah pindah, folder lama dibiarkan.
- **“Bersambung” mengatakan yang sebenarnya:** entri lama dalam folder yang tidak lagi dibaca Claude tidak lagi dianggap bersambung.
- 🔒 Tetap hanya fail bernama `claude_desktop_config.json`, dalam folder `Claude` atau dalam folder `claude_<id>` yang berada terus di dalam `Claude-Data`. Daripada catatan itu hanya nama foldernya yang diambil, tidak pernah laluannya.
- **Tests:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Ditambah – Pembantu AI (MCP)
- **Pembantu AI (MCP):** Program bercakap **MCP** (Model Context Protocol), standard terbuka yang difahami Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio, dan banyak lagi. Satu antara muka untuk setiap AI – tiada yang perlu antara muka sendiri.
- *Tetapan → Pembantu AI (MCP) → Benarkan pembantu AI.* Klik **Sambungkan Claude Desktop** – atau **Aplikasi AI lain…**, pilih aplikasi anda, dan salin teks yang dipaparkannya.
- **Selalu (baca sahaja):** status ketiga mod dengan baki masa · carian dalam senarai besar (ribuan permainan) menurut nama, status, kemajuan, jam, atau pencapaian yang berbaki · statistik sebuah senarai · mencari satu permainan di mana sahaja · log (rahsia ditapis) · peristiwa (pusingan selesai, sasaran tercapai, pakej ditambah) · buku panduan ini dalam 17 bahasa.
- **Hanya dengan *Benarkan kawalan*:** mula/hentikan Masa bermain, Pencapaian, dan Free Packages · muat semula pustaka · permainan sekali gus · mula/hentikan satu permainan. Untuk pencapaian, AI juga perlu *ya* daripada anda di sembang: AI perlu bertanya dahulu.
- 🔒 Hanya mendengarkan di **127.0.0.1** – tiada apa pun di rangkaian anda atau di internet yang boleh mencapainya. Perlu **kuncinya sendiri** (bukan kod telefon). 10 kunci salah menguncinya selama satu minit. Tidak pernah memberikan kunci Steam Web API, cookie daftar masuk, kod telefon, atau rahsianya. Baris log ditapis.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Ditambah – Jumlah pencapaian seperti profil Steam
- **Dua kiraan, masing-masing boleh dihidupkan atau dimatikan:** *Seluruh pustaka* menjumlahkan setiap pencapaian daripada setiap permainan yang anda miliki (seperti sebelumnya). *Seperti profil Steam* mengeluarkan permainan yang halaman gedungnya bertuliskan “Steam is learning about this permainan” – Steam tidak mengiranya di angka pencapaian dan permainan selesai pada profil, itulah sebabnya profil memaparkan lebih sedikit. Kedua suis ada dalam tetapan di sebelah *Buka secara semula jadi*; *Kenapa dua angka?* menjelaskannya secara terperinci.
- **Bagaimana aplikasi mengetahuinya:** lebih daripada 100 pencapaian atau Kad dagangan Steam selalu dikira; jika tidak, halaman gedungnya dibaca satu kali (satu halaman setiap 2 saat, jadi Steam tidak pernah menyekat) dan diingat di `profile_features_cache.json` (digunakan bersama oleh kedua-dua program).
- **Tests:** 9 ujian baru (`test_profile_features.py`), 579 secara keseluruhan.

## [1.0.8] – 2026-12-20

### Ditambah – Sasaran gabungan: permainan berbayar menurut harga, bakinya menurut masa bermain
- **Mod sasaran baru *Gabungan*:** permainan dengan harga di-idle hingga sasaran harga per jamnya (contohnya 0.00 €/jam), sedangkan permainan percuma, lesen percuma, aplikasi, alat, dan permainan tanpa harga di-idle hingga sasaran masa bermain tetap – kedua-duanya dalam satu pusingan.
- **Mula dengan selamat:** selagi harga masih dimuatkan tiada yang mula; dengan sasaran masa bermain 0 hanya permainan dengan harga yang di-idle.
- **Tukar sasaran di tengah pusingan:** berpindah antara masa bermain tetap, tanpa akhir, harga per jam, dan gabungan (atau mengubah jam atau sasaran €/jam) selagi Masa bermain berjalan sekarang bertanya dahulu. Selepas jawapan ya, baris gilirnya disusun semula dan permainan berjalan yang baki masanya berubah terus mula semula dengan baki masa baru – masa yang sudah dijalani tetap dikira.
- **Tests:** 6 ujian baru (`test_price_target.py`, `test_live_retarget.py`), 570 secara keseluruhan.

## [1.0.7] – 2026-12-20

### Ditambah – Jumlah baki masa untuk ketiga mod
- **Satu masa selesai untuk semuanya:** Baris baru *Jumlah baki masa (semua mod)* di bahagian atas ringkasan memberitahu anda berapa lama hingga Free Packages sudah menuntut semuanya, setiap pencapaian terbuka, dan setiap permainan mencapai sasaran jamnya. Mode-modenya berjalan sebelah-menyebelah, jadi ini bukan jumlah daripada ketiga baki masa, melainkan saat mod paling lambat selesai – *penghalang*-nya, disebut tepat di sebelah tarikhnya.
- **Sengaja serentak:** permainan yang dituntut tiba dengan kelajuan Free Packages yang terukur, permainan dengan pencapaian dibuka dahulu dan di-idle selepas itu, Pencapaian dan Masa bermain mengekalkan hadnya masing-masing dan berkongsi 32 tempat milik Steam. Rentak harian anda mengubah masa berjalan menjadi tarikh betul-betul. Jika tiada yang berjalan, ia mempratonton langkah Free Packages yang anda tandakan. Arahkan tetikus ke sana untuk pengiraan langkah demi langkah.
- **Tests:** 13 ujian baru (`test_total_eta.py`, kes yang dikongsi dengan program Flutter), 564 secara keseluruhan.

## [1.0.6] – 2026-12-20

### Diubah – halaman Tetapan menggunakan lebar skrin besar
- **Hingga tiga lajur:** dalam tetingkap lebar (mula kira-kira 2100 px, contohnya skrin 32" dalam skrin penuh) tab Tetapan memaparkan kumpulannya dalam tiga lajur, mula kira-kira 1300 px dalam dua, di bawah itu dalam satu seperti sebelumnya. Kumpulan mana yang ada pada lajur mana sudah tetap, jadi tiada yang melompat-lompat.
- **Barisan diteruskan, bukan terpotong:** barisan butang dan kotak isian yang tidak lagi muat pada lajur yang lebih sempit diteruskan pada baris berikutnya, dan teks petunjuk yang panjang mengikuti lebar lajur.
- **Tests:** 3 ujian baru (`test_settings_layout.py`), 551 secara keseluruhan.

## [1.0.5] – 2026-12-19

### Dibaiki – “sesi berakhir” walhal anda sudah masuk
- **Tiada lagi "sesi tamat tempoh" palsu:** selepas kira-kira 30 tuntut dalam beberapa minit, Steam menjawab yang berikutnya dengan menghantarnya ke halaman daftar masuk – walhal daftar masuknya sendiri baik-baik sahaja (semakannya mengatakan *sudah masuk* setiap kali). Aplikasi menganggap itu sesi yang tamat tempoh, mengemas kininya berulang kali, dan akhirnya meminta cookie baru. Sekarang aplikasi menyemak daftar masuknya: sudah masuk, tetapi dihantar ke halaman daftar masuk = had pengaktifan Steam, jadi masa jeda biasa dimulakan dan sesinya dibiarkan.

### Diubah – Free Packages hanya menuntut pakej
- **Tiada lagi siri automatik:** *Mula* di Free Packages sekarang hanya menuntut pakej – dengan jeda dan, jika dihidupkan, pusingan tanpa akhir yang mengambil pakej berikutnya selepas jeda. Suis *Muat semula pustaka*, *Buka pencapaian*, dan *Idle masa bermain* sudah hilang: Pencapaian dan Masa bermain dimulakan di tabnya masing-masing, dan Free Packages tidak lagi mengambil alihnya. Tetapan lama dimatikan automatik.
- **Tests:** 7 ujian baru (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 secara keseluruhan.

## [1.0.4] – 2026-12-19

### Dibaiki – Setiap keluaran mengandungi tepat versinya sendiri
- **Keluaran membina commit yang betul:** setiap tugas build sebuah keluaran sekarang mengambil tepat commit yang memulakannya. Sebelumnya, sebuah tugas mengambil apa pun yang ditunjuk `main` semasa ia mula, jadi pull request yang digabungkan di tengah build boleh berakhir di bawah nombor versi sebelumnya, atau sebuah versi terlepas (v1.0.0 tidak mendapat muat turun kerana ini).
- **Tests:** 3 ujian baru (`test_release_workflow.py`), 541 secara keseluruhan.

## [1.0.3] – 2026-12-19

### Dibaiki – pakej ditambah dalam susunan yang dipaparkan senarai
- **Yang kelihatan paling atas diambil lebih dahulu:** dengan *Pengimbasan gedung: terbaru* dan senarai yang disusun menurut pencapaian, penuntut mengambil tajuk terbaru (sering kali tanpa jumlah pencapaian yang diketahui, jadi jauh di bawah senarai) sementara bahagian atas senarai tidak pernah bergerak. Sekarang pakej diambil tepat dalam susunan yang dipaparkan senarai: tajuk di paling atas disemak, ditambah, dan meninggalkan senarai *Berbaki*, kemudian yang berikutnya naik.
- **Tests:** 3 ujian baru (`test_claim_follows_view.py`), 538 secara keseluruhan.

## [1.0.2] – 2026-12-19

### Dibaiki – Penyimpanan tahan ranap, kedua-dua program sekali gus
- **Tiada lagi fail yang hilang atau setengah tertulis:** setiap fail data (tetapan, permainan selesai, sejarah pakej percuma, cache, sijil kawalan telefon …) ditulis ke fail sementara dengan nama unik, disemak, dan baru selepas itu dipasang menggantikan yang lama. Ranap, elektrik padam, atau cakera penuh tetap meninggalkan versi sebelumnya.
- **Pembaikan automatik:** versi baik terakhir tetap ada sebagai `<file>.bak`. Fail yang rosak dipulihkan daripadanya semasa mula, yang rosak disimpan sebagai `<file>.corrupt`, dan program memberitahu anda.
- **Python dan Flutter pada masa yang sama:** menyimpan hanya menulis tetapan yang anda ubah dan mengekalkan apa yang sementara itu diubah program lain (tetapan yang sama: yang disimpan kebelakangan menang); senarai permainan selesai digabungkan.
- **Penyimpanan yang gagal dipaparkan:** cakera penuh atau tiadanya akses tulis sekarang memberi mesej yang jelas, bukan gagal secara senyap.
- **Lebih banyak rahsia disembunyikan dalam log:** token dan kod penggandingan kawalan telefon serta kunci IsThereAnyDeal juga disamarkan.
- **Keluaran hanya dengan ujian hijau:** sebuah keluaran baru dibina selepas semua ujian Python dan Flutter lulus.
- **Dokumen:** pengantar, banner, dan tajuk README dibaiki di semua 17 bahasa; halaman wiki *Data dan privasi* menjelaskan penyimpanan yang selamat.
- **Tests:** 35 ujian baru (simpanan selamat, keserasian tetapan dengan program Flutter menggunakan data ujian bersama, teks antara muka, AppId Setup), 535 secara keseluruhan.

## [1.0.1] – 2026-12-19

### Diubah – Design Alpha: senarai fail yang disalin, bukan lingkaran berputar
- **Setup Design Alpha – senarai fail terus:** di halaman pemasangan, Setup Design Alpha sekarang memaparkan setiap fail yang baru sahaja disalin, dalam senarai yang ikut bergolek, dengan pembilang (*123 fail disalin*). Komet yang berputar-putar sudah pergi. Setup biasa tidak berubah.
- **Tests:** ujian Setup dikemas kini, 500 secara keseluruhan.

## [1.0.0] – 2026-12-19

### Dibaiki – Early Access tidak dikenali, jeda yang salah
- **Early Access sekarang dikenali:** 0.9.8 masih menulis "no free SubID" untuk Idle Medieval Tavern. Alasannya: setiap halaman gedung Steam membawa peraturan gaya yang menyebut kotak pembelian, malah semasa halamannya tidak mempunyai kotak pembelian sama sekali, dan semakannya menganggap itu kotak betul-betul. Sekarang hanya kotak pembelian betul-betul yang dikira, jadi senarainya mengatakan *Early Access tanpa pilihan pembelian – tidak lagi dijual ke pemain baru*. Semasa `/api/appdetails` tidak tahu apa-apa tentang sebuah aplikasi (permainan yang dipadam daripada gedung), halaman gedungnya sendiri juga dibaca, bukan lagi "tiada halaman gedung untuk akaun anda".
- **Playtest tertutup:** Gridiron, NightSpawn, dan halaman serupa hanya menawarkan *Request access* – senarainya sekarang mengatakan *playtest tertutup – hanya melalui "Request access" di halaman gedung*.
- **Steam yang memutuskan tentang had, bukan pembilang kami:** pembilang sendiri (kira-kira 30 per 90 minit) hanya meneka had Steam; penambahan manual dan aplikasi lain boleh membuatnya mendahului kenyataan (tertulis 32/30 walhal menambah secara manual masih boleh). Semasa pembilang mengatakan "penuh", pakej berikutnya tetap dicuba: jika Steam menerimanya, sejak ketika itu Steam yang memutuskan hingga Steam sendiri melaporkan hadnya; baru selepas itu masa jeda dimulakan.
- **Tests:** 8 ujian baru (`test_store_page_reason_real.py`), 500 secara keseluruhan.

## [0.9.9] – 2026-12-19

### Diubah – Setup yang lebih pintar, paparan baru pilihan
- **Program yang berjalan ditutup dahulu:** sebelum memasang, Setup Windows menyemak sama ada program berjalan daripada folder pemasangannya dan bertanya sama ada perlu ditutup. Ia menutupnya dengan lembut dahulu (seperti mengklik X, jadi idle berhenti dengan bersih), dan dengan tegas jika masih berjalan selepas 6 saat. Salinan portable di tempat lain tetap berjalan.
- **Pintasan desktop semasa kemas kini:** kemas kini sekarang memaparkan kotak semak *Kekalkan pintasan desktop*, bertanda jika pintasannya ada di desktop anda. Hilangkan tandakannya dan pintasannya dipadam. Setup gabungan melakukan perkara yang sama untuk kedua-dua program.
- **Design Alpha:** Setup tambahan `…-Setup-Design-Alpha.exe` dengan paparan gelap baru (gambar latar, halaman selamat datang, muncul perlahan, animasi selama pemasangan). Ia memasang program yang tepat sama.
- **Tests:** 5 ujian Setup baru (`test_combo_installer.py`), 492 secara keseluruhan; larian percubaan Windows kini turut menyemak penutupan dan pintasan.

## [0.9.8] – 2026-12-19

### Diubah – Alasan jelas untuk setiap tajuk tanpa lesen percuma
- **Alasan jelas, bukan “tiada SubID percuma”:** jika sebuah halaman gedung tidak menawarkan apa pun untuk ditambah, senarainya sekarang mengatakan kenapa: *berbayar (17,49€, -75%)* untuk permainan yang hanya didiskaunkan atau sedang akhir minggu percuma, *Early Access tanpa pilihan beli – tidak dijual lagi ke pemain baru*, *ditarik daripada jualan*, *belum dikeluarkan (segera hadir)*, *percuma dimainkan hanya melalui klien Steam*, atau *tiada pilihan beli di halaman gedung – dipadam daripada gedung atau tidak dijual di wilayah anda*. Tajuk berbayar masuk ke kumpulan *berbayar* dan disemak lagi selepas seminggu. Entri yang dilangkau sebelumnya mengekalkan teks lamanya hingga anda menggunakan *Cuba lagi yang dilangkau*.
- **Tests:** 10 ujian baru (`test_no_free_sub_reason.py`), 487 secara keseluruhan.

## [0.9.7] – 2026-12-19

### Dibaiki – Pembilang semasa mencari, tetingkap di monitor yang betul
- **Pembilang selama carian berjalan:** *Dimuatkan / Jumlah* memaparkan jumlah dari Steam dengan *~* hingga setiap halaman dimuatkan (Steam hanya menganggarkannya), dan *berbaki* hanya mengira tajuk yang sudah dimuatkan – angka yang sama dengan tab *Berbaki*, contohnya *10,530 berbaki · ~13,104 belum dimuatkan*. Sebelumnya, tajuk yang belum dimuatkan dikira sebagai berbaki (23,634, bukan 10,530). Baris kemajuannya berbunyi *Dimuatkan: 11,600 / ~24,704*.
- **Tetingkap terbuka di monitor yang betul:** tetingkap tambahan (dialog muat semula, sejarah, pembersihan lesen …) dan kotak mesej terbuka di tengah tetingkap program, di monitor yang sama. Sebelumnya Windows meletakkannya di kiri atas monitor utama – dengan program skrin penuh di monitor kedua, itu kelihatan seperti ranap.
- **Tests:** 8 ujian baru (`test_dialog_place_and_counts.py`), 477 secara keseluruhan.

## [0.9.6] – 2026-12-19

### Diubah – Cuba lagi pencapaian yang dilindungi
- **Butang cuba lagi dipindah:** *Cuba lagi yang dilindungi* tidak lagi duduk di antara tab Pencapaian seperti tab tambahan. Ia hanya muncul di tab *Disemak – dilindungi*, berasingan dan tanpa angka: *🔁 Cuba lagi ▾* membuka menu dengan *Semua tajuk terlindungi (n)*. Satu tajuk kembali ke *Berbaki* dengan klik kanan › *🔁 Cuba lagi tajuk terlindungi ini*.
- **Tests:** 4 ujian baru (`test_retry_protected_menu.py`), 469 secara keseluruhan.

## [0.9.5] – 2026-12-19

### Diubah – Cache Free Packages boleh dibaca
- **Fail cache yang mudah dibaca:** `free_cache.json` (carian Free Packages) dan `appdetails_cache.json` (harga, permainan dasar) sekarang disimpan sebagai senarai yang kemas: menjorok, satu entri per baris, bukan satu baris tanpa akhir. Anda boleh membukanya di editor teks mana pun dan menatal ke bawah. Fail yang sudah ada menjadi mudah dibaca semasa disimpan berikutnya (carian apa pun atau *🔄 Muat semula*). Program membaca kedua-dua susun letak.
- **Tests:** 3 ujian baru (`test_readable_json.py`), 465 secara keseluruhan.

## [0.9.4] – 2026-12-19

### Ditambah – Cuba lagi pencapaian yang dilindungi, muat semula Free Packages yang sesungguhnya, serlahan baris
- **Cuba lagi yang dilindungi:** tab Pencapaian mempunyai butang baru *🔁 Cuba lagi yang dilindungi (n)*, seperti *Cuba lagi yang dilangkau* di Free Packages. Butang ini menghantar setiap tajuk daripada *Disemak – dilindungi* kembali ke *Berbaki*, dan pusingan Pencapaian berikutnya menyemaknya lagi dengan senarai Steam sekarang. Pencapaian yang ditandakan Steam sebagai dilindungi (hanya pelayan) tetap tidak dapat dibuka oleh alat apa pun – mencuba lagi membantu jika sebuah permainan dikemas kini atau sesuatu gagal sebelumnya.
- **🔄 Muat semula benar-benar bermula daripada sifar:** dialog pendek bertanya tentang apa yang dipadam: cache carian (senarai, jumlah, jumlah pencapaian), cache butiran aplikasi (harga, permainan dasar), yang dilangkau automatik (berbayar, permainan dasar tiada, tiada pakej percuma …), dan, jika anda mahu, yang anda langkau sendiri secara manual. Pilihannya diingat. Tajuk yang sudah ditambah selalu tetap ada. Pembilangnya bermula daripada 0 dan bertambah lagi selama seluruh gedung dicari. *⚡ Muatkan SEMUA* sebaliknya mengekalkan semuanya dan hanya meneruskan daripada tempat carian terakhir berhenti.
- **Serlahan baris hilang:** mengklik di mana sahaja di luar senarai (di atasnya, pada butang, dalam senarai lain) atau di bahagian kosong senarai sekarang memadam baris yang diserlahkan. Memilih entri daripada menu klik kanan mengekalkannya.
- **Ralat kemas kini dipaparkan lagi:** jika memuat turun kemas kini gagal, tetingkap sekarang memaparkan mesej ralat Steam Idle Automation, bukan ranap secara senyap.
- **Tests:** 12 ujian baru (`test_retry_protected_reload.py`), 462 secara keseluruhan.

## [0.9.3] – 2026-12-19

### Dibaiki – Free Packages: permainan dasar percuma, permainan berbayar, butang cuba lagi
- **Permainan dasar percuma dahulu:** apabila sebuah DLC perlu permainan dasar yang percuma juga (free to play atau giveaway -100 %), program menambah permainan asasnya dahulu, baru DLC-nya, bukan melepasi DLC itu selamanya. Beberapa permainan free-to-play (contohnya *Simutrans*) hanya boleh ditambah di klien Steam – maka DLC-nya mengatakan itu, dan klik kanan › *Tambah permainan dasar di Steam (klien)* membuka tetingkap pemasangan Steam (tutup sahaja, permainannya tetap ada di pustaka anda).
- **Yang dilangkau kembali sendiri:** DLC yang menunggu permainan dasar kembali ke *Berbaki* sebaik sahaja anda memiliki permainan asasnya.
- **Permainan berbayar tidak dicuba lagi:** carian "percuma" di Steam juga menyenaraikan permainan pada akhir minggu percuma atau versi percubaan (contohnya *Battlefield 6* seharga 17,49 €). Sekarang permainan itu dilangkau sebagai *Berbayar* malah sebelum program mencari lesennya.
- **Butang cuba lagi dibaiki:** *Cuba lagi yang dilangkau ▾* membuka menu: semua pakej yang dilangkau (kecuali yang sudah dimiliki dan yang dilangkau manual) atau satu jenis sahaja, masing-masing dengan jumlahnya. Sebelumnya butang ini hanya mengambil kembali pakej yang "ditolak", jadi seolah-olah tidak melakukan apa-apa. Yang dilangkau kerana "Berbayar" disemak lagi selepas seminggu.
- **Tests:** 13 ujian baru (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Dibaiki – DLC dan mod tanpa permainan asasnya
- **Permainan dasar dikenali dengan betul:** mod komuniti (contohnya *Turok 2: Rok Match*) sekarang juga disemak – data gedung Steam tidak menyebut permainan dasar untuknya, jadi program membacanya daripada halaman gedung. Jika perkhidmatan butiran aplikasi Steam sedang sibuk (kira-kira 200 permintaan per 5 minit), halaman gedung yang ditanya, jadi DLC tidak lagi terlepas.
- **HTTP 500 ringkas bukan lagi “kemungkinan jeda”:** Steam menolak DLC tanpa permainan asasnya dengan HTTP 500 kosong. Program sekarang terus menyemak gedung; jika permainan asasnya tiada, pakejnya dilangkau untuk selamanya (*perlu permainan dasar … – Steam menolak tuntutnya*) dan tidak dikira dalam anggaran jeda. Jika Steam menghantar ayatnya sendiri, ayat itu dipaparkan kata demi kata.
- **Yang dilangkau tetap dilangkau:** pakej yang disimpan sebagai dilangkau tidak lagi muncul di bahagian atas tab *Berbaki* dengan label *Ralat* yang lama selepas *Cuba lagi semua yang ditolak*. Menuntut satu pakej secara manual menggunakan semakan yang sama.
- **Tests:** 13 ujian baru (`test_dlc_base_game.py`), 437 secara keseluruhan.

## [0.9.1] – 2026-12-19

### Ditambah – Mula bersama PC dan disambung selepas mula semula
- **Autostart:** *Tetapan › Mula bersama PC* menambah entri semasa masuk untuk edisi ini (registry Windows *Run*, folder autostart Linux, LaunchAgent macOS; tanpa hak pentadbir). Pilihan: *kemudian teruskan idle* (aktif) menunggu hingga Steam berjalan ditambah masa tangguh (60 saat, boleh disesuaikan) dan memulakan lagi Masa bermain dan/atau Pencapaian jika kedua-duanya berjalan sebelum mula semula; *dikecilkan* (aktif). Butang Berhenti memadam catatannya (`resume.json`, digunakan bersama oleh kedua-dua edisi); menutup tetingkap tidak, jadi elektrik padam atau mula semula kerana kemas kini Windows tidak lagi mengakhiri pusingan idle yang panjang.
- **Tests:** 13 ujian baru (`test_autostart.py`), 424 secara keseluruhan.

## [0.9.0] – 2026-12-19

### Dokumen – Wiki lengkap
- **12 halaman wiki dalam 17 bahasa:** pemasangan, langkah pertama, masa bermain, pencapaian, Free Packages, alat tambahan, kawalan telefon, rujukan tetapan (setiap tetapan dengan nilai lalainya), data dan privasi, FAQ dan penyelesaian masalah, panduan pembangun.
- **Selalu terkini:** setiap perubahan pada ciri atau tetapan mengemas kini wiki dalam pull request yang sama; ujian baru (`tests/test_wiki.py`) menyemak bahawa setiap halaman ada di semua bahasa dan pautan wikinya berfungsi.
- **Tiada yang berubah dalam programnya sendiri.**

## [0.8.9] – 2026-12-19

### Dibaiki – Free Packages terus berjalan selepas internet putus
- **Tiada lagi ralat palsu:** jika internet putus, pakej tidak lagi ditandakan gagal (“ralat rangkaian halaman gedung”). Program menyedari bahawa Steam sama sekali tidak dapat dicapai, memaparkan “📡 Tiada internet 0:12:34”, dan menunggu.
- **Disambung dengan sendirinya:** ia menyemak setiap 10–60 saat dan meneruskan dengan pakej yang sama sebaik sahaja sambungan kembali; log mengatakan bila sambungannya hilang dan bila kembali. Putusnya internet tidak lagi dikira sebagai penolakan Steam, jadi tidak dapat memalsukan jeda atau membuat pakej yang bagus dilangkau automatik.
- **Pengimbasan gedung:** internet yang putus tidak lagi menghabiskan kuota percubaan pengimbasan – pengimbasan berhenti sebentar dan disambung daripada tempat ia berhenti.
- **Tests:** 10 ujian baru (`test_offline_resume.py`), 406 secara keseluruhan.

## [0.8.8] – 2026-12-19

### Dokumen – Wiki ditarik kembali untuk sementara
- **Datang terlalu cepat:** wiki daripada v0.8.7 dikeluarkan lagi untuk sementara, supaya v0.8.9 boleh datang lebih dahulu. Wiki kembali secara lengkap di v0.9.0.
- **Tiada yang berubah dalam programnya sendiri.**

## [0.8.7] – 2026-12-19

### Dokumen – Wiki lengkap
- **12 halaman wiki dalam 17 bahasa:** pemasangan, langkah pertama, masa bermain, pencapaian, Free Packages, alat tambahan, kawalan telefon, rujukan tetapan (setiap tetapan dengan nilai lalainya), data dan privasi, FAQ dan penyelesaian masalah, panduan pembangun.
- **Selalu terkini:** setiap perubahan pada ciri atau tetapan mengemas kini wiki dalam pull request yang sama; ujian baru (`tests/test_wiki.py`) menyemak bahawa setiap halaman ada di semua bahasa dan pautan wikinya berfungsi.
- **Tiada yang berubah dalam programnya sendiri.**

## [0.8.6] – 2026-12-19

### Dokumen – Standard komuniti dan wiki
- **Fail komuniti:** kod etik, panduan sumbangan, dasar keselamatan (cara melaporkan celah secara peribadi), pernyataan kebolehcapaian, dan halaman sokongan yang baru – semuanya dalam 17 bahasa.
- **Template GitHub:** borang untuk laporan pepijat dan permintaan ciri, pautan untuk laporan keselamatan peribadi, dan senarai semak pull request.
- **Wiki:** halaman laman utama, pemasangan, dan FAQ dalam 17 bahasa; halamannya tinggal di `docs/wiki/` dan disalin automatik ke wiki GitHub pada setiap push.
- **Tiada yang berubah dalam programnya sendiri.**

## [0.8.5] – 2026-12-19

### Ditambah – Papan pemuka statistik
- **Halaman Statistik baru:** tajuk, dimainkan vs. tidak pernah dimulakan, jumlah masa bermain, purata dan median per permainan yang dimainkan, carta sebaran masa bermain, dan permainan yang paling sering anda mainkan. Pencapaian: terbuka daripada jumlah, permainan sempurna, permainan yang dimulakan, dan purata penyelesaian.
- **Nilai akaun seperti SteamDB:** nilai pustaka anda dengan harga normal, harga sekarang, dan harga terendah sepanjang masa (kunci IsThereAnyDeal), nilai permainan yang tidak pernah anda mainkan, harga per jam anda secara keseluruhan, berapa permainan yang sudah dibulatkan ke 0.00 €/jam, dan dua senarai: jam termahal dan permainan yang hampir 0.00 €/jam. *Muatkan harga* mengambil harga gedung tanpa kunci API; harga sendiri selalu menang.
- **Tests:** 6 ujian baru (`test_stats_dashboard.py`), 396 secara keseluruhan.

## [0.8.4] – 2026-12-19

### Keselamatan – Kemas kini dan kawalan telefon yang lebih selamat
- **Kemas kini disahkan:** pengemas kini lalai hanya memuat turun daripada GitHub melalui HTTPS, menyemak checksum SHA-256 yang diterbitkan GitHub untuk setiap fail keluaran, dan menolak fail yang tidak sesuai – sebelum Setup mula dengan hak admin. Muat turun sekarang masuk ke folder sementara peribadi yang baru, dan nama fail tidak lagi boleh menunjuk ke luar folder itu.
- **Kawalan telefon:** jawapan ralat tidak lagi memuatkan teks ralat internal (boleh membocorkan nama folder di PC), dan senarai percubaan kod salah dihadkan supaya banyak alamat yang meneka-neka tidak dapat memenuhi memori.
- **Pengimbasan kod disemak:** semua 118 penemuan daripada pengimbasan kod GitHub (CodeQL) sudah disemak. Itu alarm palsu: laluan yang “tidak terkawal” berasal daripada tetapan anda sendiri, pemboleh ubah persekitaran, ujian, dan skrip build, dan program selalu dimulakan tanpa shell. Satu yang layak diperkuat sudah dibaiki: lokasi AppImage Linux hanya dipercayai jika benar-benar menunjuk ke fail `.AppImage`.
- **Tests:** 6 ujian baru untuk muat turun kemas kini (checksum salah, hos asing, lencongan, nama fail tidak selamat).

## [0.8.3] – 2026-12-19

### Ditambah – Sasaran idle “harga per jam”
- **Sasaran baru per permainan:** bukan satu sasaran masa bermain tetap, setiap permainan boleh berjalan hingga harga per jamnya mencapai sebuah sasaran (Tetapan › Sasaran). Sasaran lalai 0.00 €: permainannya berjalan hingga harga ÷ jam dibulatkan ke 0.00 € (di bawah 0.005 €), contohnya 0.49 € → 98 jam, 1.79 € → 358 jam. Had atas pilihan mencegah permainan mahal memerlukan ribuan jam. Permainan percuma dan permainan tanpa harga tidak disertakan.
- **Empat sumber harga:** harga Steam normal (lalai), harga sekarang dengan diskaun, harga Steam terendah sepanjang masa (IsThereAnyDeal, perlu kunci percuma milik anda sendiri; tanpa itu harga normal yang digunakan), atau hanya harga anda sendiri. Harga gedung datang tanpa kunci API dan disimpan dalam cache selama satu hari di `prices_cache.json`.
- **Harga sendiri:** klik kanan sebuah permainan › *Tetapkan harga saya sendiri* atau import CSV (`AppID;price` atau `name;price`). Harga sendiri selalu menang dan disimpan di `own_prices.json`, digunakan bersama oleh kedua-dua aplikasi. Ringkasan memaparkan sasaran setiap permainan sendiri (contohnya 12.3 / 98).
- **Tests:** 8 ujian baru (`test_price_target.py`), 384 secara keseluruhan.

## [0.8.2] – 2026-12-19

### Keselamatan – Sijil daripada pustaka yang sudah teruji
- **Tiada lagi kriptografi buatan sendiri:** kunci dan sijil kawalan telefon sekarang dibuat oleh pakej `cryptography` (OpenSSL), bukan oleh matematik lengkung kami sendiri.
- **Tiada yang berubah untuk anda:** fail yang sama, telefon yang digandingkan tetap berfungsi, cap jarinya hanya berubah jika sijil baru memang sudah masanya.
- **Menjalankan daripada kod sumber:** `start.bat` / `start.sh` memasang `cryptography` sendiri jika belum ada; tanpa itu kawalan jauh berjalan tanpa penyulitan dan mengatakannya dalam log.
- **Tests:** ujian sijil ditulis semula (disemak dengan OpenSSL), 376 secara keseluruhan.

## [0.8.1] – 2026-12-19

### Diubah – Anggaran masa (ETA) yang lebih pintar
- **Free Packages bertahap:** anggarannya sekarang membahagikan senarai berbaki menjadi tuntut yang dijangka dan langkauan cepat (dipelajari daripada pusingan anda) dan bermula daripada had Steam yang sebenarnya, kira-kira 30 lesen per 90 minit (≈ 20 per jam), bukan daripada tetapan pembilang milik aplikasi. Kemudian ia beralih ke kelajuan anda yang terukur; hari-hari terakhir lebih berwajaran daripada yang lama.
- **Rentak harian:** program mempelajari pada jam berapa ia benar-benar berjalan. Masa selesainya sekarang berupa tarikh kalendar betul-betul, bukan “jika PC tidak pernah tidur”.
- **Dijelaskan semasa ditunjuk:** arahkan ke kad ETA untuk melihat setiap tahap: pakej berbaki, tuntut dan langkauan yang dijangka, kelajuan terukur, masa berjalan murni, rentak anda, dan julat yang realistik (daripada – hingga).
- **Masa bermain & Pencapaian:** selagi Free Packages berjalan, kadnya juga memaparkan berapa lama jika permainan yang masih berdatangan ikut dikira. Pencapaian mempelajari masa mula dan saat per pencapaian daripada permainan yang selesai (model linear kecil – satu neuron buatan).
- **Fail belajar bersama:** kedua-dua program sekarang membaca dan menulis `eta_stats.json` yang sama (versi 2) dan menjaga data satu sama lain.
- **Tests:** 5 ujian baru, 376 secara keseluruhan.

## [0.8.0] – 2026-12-19

### Ditambah – Kemaskan pustaka secara pilihan, pembersihan lesen percuma yang lebih pintar
- **Kemaskan koleksi (pilihan):** butang baru di Tetapan membuat koleksi Steam tambahan daripada peraturan yang anda tandakan: genre gedung utama, masa bermain (tidak pernah / di bawah 1 jam / 1–10 jam / lebih daripada 10 jam), dipasang di PC ini, lesen percuma / aplikasi, dan pencapaian 100 %. Secara lalai tidak berlaku apa pun. Koleksi dan susunan anda sendiri tidak pernah disentuh: aplikasi hanya menulis dan memadam koleksi yang dibuatnya sendiri (ditandakan dengan awalan nama). Steam perlu ditutup, setiap penulisan membuat sandaran dahulu, dan *Pulihkan sandaran* mengembalikannya.
- **Pembersihan lesen percuma tahu apa isi sebuah pakej:** lajur *Jenis* baru (permainan, demo, DLC, perisian, lain) dan lajur *Pencapaian*, dibaca daripada gedung Steam dan disimpan dalam cache selama 30 hari, ditambah filter jenis, contohnya hanya *Demo*.
- **Permainan dengan pencapaian dilindungi:** *Lindungi permainan dengan pencapaian* aktif secara lalai. Lesen seperti itu berwarna kelabu, tidak dapat dipilih, dan tidak ikut dipadam, jadi permainan percuma dengan pencapaian tetap tinggal sementara demo boleh pergi.
- **Tests:** 12 ujian baru (`test_collections_tidy.py, test_license_cleanup.py`), 371 secara keseluruhan.

## [0.7.9] – 2026-12-19

### Dibaiki – Jam permainan yang berjalan dipaparkan terlalu tinggi
- **Jam permainan yang berjalan:** selagi sebuah permainan di-idle, ringkasan menambah seluruh masa berjalan di atas angka Steam. Walhal pustaka disegar semula setiap beberapa minit, dan angka Steam sudah memuatkan sebahagian pusingan itu – jadi pusingannya dikira dua kali. Sebuah permainan memaparkan contohnya 30.8 / 26 jam walhal sebenarnya mempunyai 25.9 jam, dan kelihatan seolah-olah berhenti di sasaran tidak berfungsi. Berhentinya sendiri selalu betul (setiap permainan hanya berjalan hingga sasaran + 6 minit). Sekarang senarainya memaparkan *jam semasa mula + masa berjalan* (angka Steam hanya menang jika lebih tinggi).
- **Tests:** 3 ujian baru (`test_live_hours.py`), 348 secara keseluruhan.

## [0.7.8] – 2026-12-19

### Ditambah – Pengurus simpanan permainan
- **Simpanan permainan:** butang baru di Tetapan menyenaraikan setiap permainan dengan simpanan permainan Steam Cloud di PC ini (fail, saiz, perubahan terakhir). Sandarkan permainan yang dipilih atau semuanya sebagai fail ZIP ke folder sandaran pilihan anda, simpan N yang terbaru per permainan, dan pulihkan sandaran mana pun. Untuk memindahkan simpanan permainan ke PC lain, salin folder sandarannya, pilih di sana, kemudian pulihkan. Kedua-dua aplikasi menggunakan format ZIP yang sama.
- **Pemulihan yang selamat:** sebelum setiap pemulihan, fail sekarang disandarkan dahulu (salinan keselamatan ini tidak pernah dibersihkan), fail yang tiada di sandaran dibiarkan, laluan yang tidak selamat di dalam ZIP ditolak, dan aplikasi memberi amaran jika Steam masih berjalan.
- **Dibaiki:** butang *Buka* di sebelah folder data memaparkan teks milik butang ruang cakera sejak v0.7.6.
- **Tests:** 12 ujian baru (`test_savegames.py`), 345 secara keseluruhan.

## [0.7.7] – 2026-12-19

### Keselamatan – Kawalan telefon disulitkan
- **HTTPS dengan sijil milik PC sendiri:** kawalan telefon sekarang berjalan disulitkan (TLS). Program membuat sijilnya sendiri semasa mula pertama kali; kedua-dua program menggunakannya bersama (`remote_tls_cert.pem` di sebelah `config.json`).
- **Pinning:** kod QR membawa cap jari sijilnya. Aplikasi telefon hanya menerima sijil itu, jadi tiada orang di Wi-Fi yang sama yang boleh menguping atau berpura-pura menjadi PC anda. *Tetapan → Kawalan telefon* memaparkan cap jarinya.
- **Sijil baru – anda yang memilih:** *tidak pernah*, *setiap kali program dimulakan* (lalai), atau *setiap X hari/minggu*. Telefon yang digandingkan mengambil alih yang baru dengan sendirinya, dilindungi oleh rahsia daripada kod QR – tidak perlu mengimbas lagi.
- **Pelayar:** kawalan jauh web memaparkan satu amaran per sijil (buatan sendiri, bukan daripada pihak berkuasa); itu memang perkara biasa. Penyulitannya boleh dimatikan.
- **Tests:** 11 ujian baru, 344 secara keseluruhan.

## [0.7.6] – 2026-12-19

### Ditambah – Ruang cakera dan pemasangan
- **Ruang cakera & pemasangan:** butang baru di Tetapan membuka tetingkap dengan setiap folder pustaka Steam (ruang kosong dan bar isi), setiap permainan dipasang menurut saiz beserta tarikh terakhir dimainkan, butang *Buka folder*, dan butang *Padam pemasangan di Steam* (Steam yang melakukan pemadamannya).
- **Baki:** shader cache dan fail Workshop daripada permainan yang sudah tidak dipasang, ditambah muat turun terbiar dan folder sementara, beserta saiznya. Baki yang dipilih hanya masuk ke recycle bin (Recycle Bin Windows, Trash macOS, Trash Linux) – tidak pernah dipadam permanen, dan tidak pernah folder permainan.
- **Tests:** 7 ujian baru (`test_storage.py`), 333 secara keseluruhan.

## [0.7.5] – 2026-12-19

### Ditambah – Senarai hajat dan alarm diskaun
- **Senarai hajat:** butang baru *Senarai hajat …* di tab Free Packages memaparkan senarai hajat Steam anda dengan harga hari ini, diskaun, dan bila setiap jualan murah berakhir – diskaun terbesar dahulu. Klik berganda membuka halaman gedungnya.
- **Alarm diskaun:** tetapkan diskaun minimum (lalai 50 %) dan/atau had harga serta sekerap mana disemak (jam, 0 = mati). Tawaran baru ditulis ke log satu kali per harga; semasa jualan murah berakhir permainannya dilupakan, jadi jualan murah berikutnya dilaporkan lagi (`wishlist_alerts.json`). Berfungsi tanpa daftar masuk Free Packages – senarai hajatnya perlu awam, atau kunci Web API diisi.
- **Tests:** 8 ujian baru (`test_wishlist.py`), 326 secara keseluruhan.

## [0.7.4] – 2026-12-19

### Ditambah – Tukarkan banyak kunci Steam sekali gus
- **Tukarkan kunci:** butang baru *Tukarkan kunci …* di tab Free Packages membuka sebuah tetingkap. Tampal teks apa pun (e-mel, halaman himpunan, senarai) – aplikasi menemui setiap kunci Steam di dalamnya dan menukarkannya dalam akaun anda satu demi satu, dengan jarak beberapa saat, menggunakan daftar masuk Free Packages.
- Setiap kunci memaparkan hasilnya (ditukarkan, sudah dimiliki, tidak valid, sudah digunakan, permainan dasar tiada, dikunci per wilayah …). Semasa had per jam Steam tercapai, aplikasi berhenti dan bakinya tetap *menunggu*. Fail sejarah `keys_redeemed.json` hanya menyimpan kunci dalam bentuk dipendekkan (`ABCDE-*****-*****`).
- **Tests:** 8 ujian baru (`test_key_redeem.py`), 318 secara keseluruhan.

## [0.7.3] – 2026-12-19

### Ditambah – steamclient64.dll milik Steam sendiri
- **Pustaka milik Steam sendiri:** selain `steam_api64.dll` milik sebuah permainan, aplikasi sekarang boleh bercakap dengan Steam melalui `steamclient64.dll` milik klien Steam sendiri (seperti yang dilakukan Steam Achievement Manager). Pustaka itu selalu sesuai dengan versi Steam anda dan sama sekali tidak perlu permainan dipasang.
- *Automatik* (lalai) tetap menggunakan `steam_api64.dll` milik sebuah permainan dan hanya beralih ke pustaka milik Steam sendiri jika tiada yang dijumpai. *Selalu milik Steam sendiri* (Tetapan) menggunakannya setiap kali.
- **Tests:** 8 ujian baru (`test_steamclient.py`), 310 secara keseluruhan.

## [0.7.2] – 2026-12-19

### Ditambah – Jeda selagi anda bermain sendiri
- **Jeda selagi anda bermain sendiri:** setiap 10 saat aplikasi melihat aplikasi Steam mana yang berjalan (registry Windows, registry.vdf Linux). Jika ada permainan berjalan yang tidak dimulakan aplikasi ini, Masa bermain, Pencapaian, dan pengumpulan kad dijeda – permainannya berhenti dan yang terpotong kembali ke depan baris gilir dengan masa yang sudah dijalaninya.
- Selepas permainan anda ditutup kira-kira 20 saat, semuanya disambung dengan sendirinya. Alat yang selalu berjalan (Kertas dinding Engine, SteamVR, redistributable, masa jalan Linux) tidak dikira; tambah AppID lain di *Tidak dikira sebagai bermain*. Aktif secara lalai, boleh dimatikan di Tetapan.
- **Tests:** 8 ujian baru (`test_play_detect.py`), 302 secara keseluruhan.

## [0.7.1] – 2026-12-19

### Ditambah – Kumpulkan kad dagangan
- **Kumpulkan kad dagangan:** butang baru *Kad dagangan* pada paparan Masa bermain membaca halaman lencana anda di steamcommunity.com (dengan daftar masuk daripada tab Free Packages) dan menyenaraikan setiap permainan yang masih mempunyai kad berbaki, yang paling sedikit dahulu.
- *Mula mengumpulkan* meng-idle hingga N permainan ini sekali gus (lalai 4), melihat halaman lencana lagi setiap beberapa minit (lalai 20), menghentikan permainan yang kadnya sudah habis, dan memulakan yang berikutnya hingga tiada kad berbaki. Permainan yang dikecualikan tidak ikut; pengumpulan kad berkongsi had 32 permainan milik Steam dengan mod lain.
- **Tests:** 10 ujian baru (`test_card_farming.py`), 294 secara keseluruhan.

## [0.7.0] – 2026-12-19

### Ditambah – Bersihkan lesen percuma
- **Bersihkan lesen percuma:** butang baru *Bersihkan lesen percuma …* di tab Free Packages menyenaraikan lesen percuma dalam akaun Steam anda yang boleh anda padam menurut Steam – senarai yang sama dengan Steam › Akaun › Lesen – dengan carian dan filter *hanya yang dituntut aplikasi ini*.
- Pilih baris, pengesahan, dan lesennya dipadam satu demi satu dengan jeda pendek. Tiada yang dipadam dengan sendirinya. Pakej yang dipadam tidak dituntut lagi oleh pusingan Free Packages atau pengawal; mendapatkannya kembali hanya boleh selama masih percuma.
- **Tests:** 6 ujian baru (`test_license_cleanup.py`), 289 secara keseluruhan.

## [0.6.9] – 2026-12-19

### Ditambah – Pengawal untuk perkongsian percuma berhad masa
- **Pengawal:** baris baru di tab Free Packages bertanya kepada gedung Steam setiap beberapa jam (anda yang memilih berapa, 0 = mati) permainan berbayar mana yang sedang diskaun 100 % – percuma untuk disimpan – dan menuntut yang baru dengan sendirinya, selama aplikasi terbuka. Tajuk free-to-play tidak ikut.
- Ia menghormati had pengaktifan anda, melepasi yang sudah anda miliki, tuntut, atau langkau, dan hanya melaporkan penemuannya jika tuntut automatik mati atau anda belum masuk. *Semak sekarang* terus menjalankannya; barisnya memaparkan semakan berikutnya dan terakhir. Mati secara lalai; kedua-dua aplikasi berkongsi fail free_watch.json.
- **Tests:** 7 ujian baru (`test_free_watch.py`), 283 secara keseluruhan.

## [0.6.8] – 2026-12-19

### Ditambah – Membuka pencapaian secara semula jadi
- **Buka secara semula jadi:** suis baru dalam tetapan membuka pencapaian yang paling umum dahulu – disusun menurut berapa banyak pemain di seluruh dunia yang memilikinya – jadi profil anda terisi seperti pada pemain sebenar, bukan dalam susunan internal permainannya.
- **Jeda rawak:** di sebelah *Jeda* sekarang ada kotak *hingga*. Jika nilainya lebih besar daripada jeda, setiap jeda di antara dua pencapaian mempunyai panjang rawak di antaranya (contohnya 5–30 minit). Pratonton dan pengesahannya mengatakannya. Kedua-duanya mati secara lalai; kelakuan lama tetap sama.
- **Tests:** 4 ujian baru (`test_natural_unlock.py`), 276 secara keseluruhan.

## [0.6.7] – 2026-12-19

### Ditambah – Paparan pencapaian untuk setiap permainan (buka atau kunci satu demi satu)
- **Klik kanan sebuah permainan → Paparkan pencapaian:** sebuah tetingkap menyenaraikan setiap pencapaian permainan itu dengan statusnya, penerangan, tarikh anda membukanya, dan berapa banyak pemain di seluruh dunia yang memilikinya. Carian dan filter *Semua / Terbuka / Terkunci* sudah termasuk. Teksnya datang dalam bahasa klien Steam anda.
- **Buka atau kunci lagi tepat yang anda pilih** – dengan pengesahan, terus disimpan di Steam. Mengunci lagi (seperti Steam Achievement Manager) juga memadam tarikh pembukaannya. Pencapaian 🔒 yang dilindungi (hanya pelayan permainannya yang boleh mengubahnya) tidak ikut. Pusingan automatik tetap tidak pernah menyentuh pencapaian dengan sendirinya.
- **Cara kerjanya:** worker mempunyai dua mod baru, `--list-achievements` dan `--unlock` / `--lock` dengan nama pencapaian; Steam memaparkan permainannya sebagai berjalan selama beberapa saat selagi ia membaca atau menyimpan.
- **Tests:** 8 ujian baru (`test_achievement_view.py`), 272 secara keseluruhan.

## [0.6.6] – 2026-12-19

### Ditambah – Free Packages: hanya perkongsian percuma, demo benar-benar mati
- **Hanya perkongsian percuma (−100 %):** filter baru mengeluarkan permainan yang selalu percuma (free-to-play) dan hanya meninggalkan perkongsian percuma berhad masa – yang anda simpan selamanya sebaik sahaja dituntut. Aplikasi bertanya kepada gedung Steam tepat sebelum menuntut (jawapannya disimpan dalam cache selama seminggu di `appdetails_cache.json`).
- **Demo benar-benar mati:** dengan *Demo* dimatikan, demo yang terlepas daripada carian Steam sekarang dikenali daripada butiran gedungnya dan ikut dikeluarkan. Kedua filter hanya menyembunyikan pakej dan tidak pernah disimpan sebagai langkauan, jadi mematikannya mengembalikan semuanya.
- **Tests:** 5 ujian baru (`test_cost_filter.py`), 264 secara keseluruhan.

## [0.6.4] – 2026-12-19

### Keselamatan – Cookie daftar masuk Steam di Windows Credential Manager
- **Tiada lagi cookie dalam teks biasa:** di Windows, dua cookie Steam untuk Free Packages (`sessionid`, `steamLoginSecure`) sekarang tinggal di Windows Credential Manager (*Control Panel › Credential Manager › Windows Credentials*, entri `SteamIdleAutomation/FreePackagesCookies`), disulitkan dengan daftar masuk Windows anda. `config.json` hanya menyimpan lajur kosong, jadi folder data yang disalin atau disegerakkan tidak lagi membawa daftar masuk Steam anda.
- **Dipindahkan automatik:** cookie yang ditinggalkan versi lama di `config.json` dipindahkan ke sana semasa mula berikutnya dan dipadam daripada failnya. Kedua-dua program berkongsi entri itu, jadi masuk satu kali sudah cukup. Mematikan *Simpan cookie* memadamnya. macOS dan Linux mengekalkan kelakuan lama untuk sekarang.
- **Tests:** 7 ujian baru (`test_credstore.py`), 259 secara keseluruhan.

## [0.6.3] – 2026-12-19

### Ditambah – Pencapaian yang dilindungi dan perlindungan bayaran balik
- **Pencapaian yang dilindungi dilangkau:** beberapa pencapaian hanya boleh diberikan oleh pelayan permainannya sendiri (Steam Achievement Manager menyebutnya *protected*). Aplikasi membacanya daripada cache setempat Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), tidak lagi mencuba membukanya, dan menganggap sebuah permainan selesai jika hanya yang dilindungi yang berbaki. Senarainya memaparkannya sebagai `🔒 n`.
- **Perlindungan bayaran balik:** Steam mengembalikan wang sebuah permainan dalam 14 hari selepas pembelian dengan masa bermain kurang daripada 2 jam. Permainan yang baru pertama kali dilihat aplikasi sekarang dibiarkan hingga 14 hari berlalu atau 2 jam tercapai, jadi idle tidak pernah mengambil tarikh akhir bayaran balik anda. Aplikasi mengingat bila pertama kali melihat setiap permainan (`first_seen.json`, digunakan bersama oleh kedua-dua program); semasa mula paling pertama, setiap permainan dianggap lama, jadi tiada yang ditahan. Lesen percuma tidak dikira, dan memulakan permainan secara manual tetap boleh. Tetapan: *Perlindungan bayaran balik* (aktif), hari dan jamnya boleh disesuaikan.
- **Tests:** 8 ujian baru (`test_refund_protected.py`), 252 secara keseluruhan.

## [0.6.2] – 2026-12-19

### Ditambah – Free Packages: semakan sebelum menuntut
- **Permainan yang dimiliki terus daripada akaun Steam anda:** satu permintaan ke Steam (`/dynamicstore/userdata`) menyenaraikan setiap aplikasi dan pakej yang anda miliki, ditambah senarai hajat dan senarai abaikan anda. Pakej yang sudah anda miliki malah tidak dicuba lagi. Tetapan: *Yang dimiliki daripada akaun Steam* (aktif).
- **Semakan awal:** sebelum menuntut, aplikasi bertanya kepada gedung Steam sama ada pakejnya berupa DLC atau soundtrack yang permainan asasnya tidak anda miliki, atau tidak mempunyai halaman gedung untuk akaun anda (kunci wilayah, dipadam). Pakej seperti itu terus dilangkau dan disimpan beserta alasannya, jadi tidak mengambil satu pun daripada ~30 pengaktifan per 90 minit. Jawapannya disimpan dalam cache selama seminggu (`appdetails_cache.json`). Tetapan: *Semakan awal* (aktif).
- **Filter baru:** *Langkau permainan yang diabaikan* (aktif) dan *Hanya senarai hajat* (mati). Kedua-duanya hanya menyembunyikan pakej dan tidak disimpan sebagai langkauan, jadi mematikannya mengembalikan semuanya.
- **Tests:** 9 ujian baru (`test_store_userdata.py`), 244 secara keseluruhan.

## [0.6.1] – 2026-12-19

### Ditambah – Versi portable untuk Linux dan macOS
- **AppImage Linux:** setiap keluaran sekarang mempunyai `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` dan `…-linux-arm64-Portable.AppImage` – satu fail, `chmod +x`, klik berganda. Tiada yang dipasang; `.tar.gz` dan `.deb` tetap seperti sebelumnya.
- **ZIP portable macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` mengandungi `SteamIdleAutomation.app` bertanda tangan ad-hoc yang sama dengan `.dmg`, ditambah catatan pendek *First Launch*. Ekstrak, simpan di mana sahaja, mula (pertama kali: klik kanan → *Buka*).
- **Folder data di sebelah AppImage:** AppImage berjalan daripada folder sementara yang berubah di setiap mula. Program sekarang menggunakan folder tempat fail `.AppImage` berada sebagai foldernya sendiri, jadi *Folder data → Di sebelah program* dan `libsteam_api.so` yang diletakkan di sebelahnya berfungsi.
- **Disemak di setiap pull request:** semakan baru membina dan mencuba pendek AppImage (x86_64 + ARM64) dan ZIP macOS. 4 ujian baru (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Dibaiki – Free Packages: had Steam yang sebenarnya dan mesej ralat yang jelas
- **Tiada lagi pusingan daftar masuk semula:** HTTP 403 daripada Steam sekarang bermaksud *pakej ini disekat untuk akaun anda* (kunci wilayah atau sudah dibersarakan), bukan *sudah keluar*. Sebelumnya, satu pakej seperti itu (contohnya SubID 105502) membuat aplikasi mengemas kini daftar masuk ribuan kali. Sebuah brek kecemasan juga menghentikan prosesnya selepas 3 kemas kini sesi dalam 10 minit.
- **Had Steam yang sebenarnya:** kira-kira 30 lesen percuma per 90 minit, bukan 50 per jam. Aplikasi mengira pengaktifannya sendiri (digunakan bersama oleh kedua-dua program) dan berhenti sebentar sendiri sebelum Steam menolak. Tetapan: *Had Steam: maks. pengaktifan* dan *per (minit)*, 0 = mati, bebas disesuaikan. Pemasangan baru mula dengan 30 / 90; pemasangan yang sudah ada mengekalkan 50 / 60 hingga anda mengubahnya.
- **Semua 84 kod hasil Steam:** setiap jawapan diasingkan menurut nombornya dahulu (dimiliki, had, permainan dasar tiada, tidak tersedia, sementara, akaun), dan lajur catatan memaparkan mesej Steam dalam bahasa aplikasi – kata demi kata jika Steam menghantar halaman ralat. Pakej yang perlu permainan dasar atau dikunci per wilayah terus dilangkau, bukan dicuba lagi.
- **Log lebih kecil:** di atas 10 MB, fail log ditukar namanya menjadi `.1` (paling banyak 3 fail lama disimpan).
- **Had log pilihan anda sendiri (tab Log):** bagi log pada saiz berapa pun atau tidak pernah, simpan bahagian lama sebanyak apa pun (0 = semua, yang paling lama pergi dahulu). Sebuah petunjuk menjelaskan bahawa tanpa perkongsian tiada yang dipadam automatik dan hanya “Kosongkan fail” yang membebaskan ruang. “Kosongkan fail” sekarang juga memadam bahagian lamanya; tahap log pindah dari Tetapan ke tab Log.
- **Tests:** 21 ujian baru (`test_claim_limits.py`), 231 secara keseluruhan.

## [0.5.9] – 2026-12-18

### Ditambah – kotak carian di setiap lajur
- **Carian per lajur:** setiap jadual sekarang mempunyai barisan kotak carian tepat di tajuk lajur – taip di *Nama*, *AppID*, *Masa bermain*, *Status* … dan hanya baris yang sesuai yang berbaki. Beberapa kotak berfungsi bersama.
- **Bahasa carian mini:** teks biasa (huruf besar-kecil dan susunan kata tidak penting), `!demo` menyembunyikan yang sesuai, `>20`, `<5`, `>=`, `<=`, `=`, dan `5..10` membandingkan angka pertama di selnya (jam, %, pencapaian), `a | b` menemui salah satunya. *Esc* mengosongkan sebuah kotak; kotak yang aktif diserlahkan.
- **Di mana:** jadual pustaka (⏱ Masa bermain / 🏆 Pencapaian) dan jadual 🎁 Free Packages. Permainan yang berjalan terus dikemas kini selagi sebuah filter dipasang; lajur *#* mengekalkan posisi dalam senarai lengkap.
- **Tests:** 10 ujian baru (`test_column_filter.py`), 209 secara keseluruhan.

## [0.5.8] – 2026-12-18

### Ditambah – Setup gabungan untuk Windows
- **Satu Setup untuk kedua-dua program:** `SteamIdleAutomation-v…-Combo-Setup.exe` yang baru memasang Python/Tkinter dan Flutter/Dart sekali jalan. Setiap program tetap mendapat nama, folder, entri menu Start, pemadam pemasangan, dan semakan kemas kininya sendiri – Setup gabungan hanya menjalankan dua Setup biasa satu demi satu, secara senyap.
- **Juga sebagai pengemas kini:** jika dimulakan lagi, ia mengemas kini program yang sudah dipasang, dalam foldernya yang ada dan untuk pengguna yang sama. Halaman *Siap* memaparkan apa yang berlaku, contohnya *kemas kini 0.5.7 → 0.5.8* atau *pemasangan baru*.
- **Pilih:** kedua-duanya bertanda; hilangkan tandakan yang tidak anda inginkan. Ikon desktop dan *Mula selepas pemasangan* pilihan.
- **Setiap Setup juga pengemas kini:** Setup Python/Tkinter dan Flutter/Dart sekarang menyedari pemasangan yang sudah ada dan hanya bertanya tentang yang perlu – tiada lagi halaman lesen, folder, menu Start, atau tugas. Kedua-duanya mengekalkan folder, pintasan, dan mod pemasangan, menutup program yang berjalan, dan memaparkan *Kemas kini 0.5.7 → 0.5.8* sebelum mengemas kini di tempat. Tetapan dan kemajuan tetap ada.
- **Disemak di setiap pull request:** sebuah ujian Windows membina Setup gabungan dengan Setup pengganti, menjalankannya dua kali (pasang, kemas kini), dan menyemak bahawa ada dua program berasingan di dua folder.

## [0.5.7] – 2026-12-18

### Ditambah – Kawalan telefon
- **Kawalan dari telefon:** *Tetapan → Kawalan telefon*. Hidupkan, imbas kod QR, dan pelayar telefon memaparkan ringkasannya: kemajuan, baki masa, permainan yang berjalan, dan mula/berhenti untuk ⏱ Masa bermain, 🏆 Pencapaian, dan 🎁 Free Packages.
- **Seperti aplikasi pada skrin utama:** iPhone *Kongsi → Tambah ke Skrin Utama*, Android *Pasang aplikasi*. Paparan Steam yang gelap, bahasa Inggeris dan Jerman.
- **Senarai dan permainan satuan:** Masa bermain, Pencapaian, dan Free Packages dengan carian dan filter; mula atau hentikan satu permainan dengan satu ketikan; ubah jumlah permainan serentak; baca log.
- **Pemberitahuan:** pusingan dimulakan, selesai, atau berhenti, permainan mencapai sasarannya, pakej ditambah.
- **Selamat:** mati secara lalai. Setiap permintaan perlu kod penggandingan 8 aksara; 10 kod salah mengunci alamat itu selama satu minit; *Kod baru* memutus setiap telefon. Pencapaian hanya mula selepas pengesahan di telefon. Di perjalanan: Tailscale.
- **Satu kawalan jauh untuk kedua-dua program:** Python/Tkinter dan Flutter/Dart menyajikan halaman yang sama dan API yang sama.
- **Siap untuk aplikasi native:** API berversi yang terdokumentasi (`docs/REMOTE_API.md`) dengan senarai kemampuan, umpan peristiwa untuk pemberitahuan push, dan format QR yang boleh dibaca aplikasi.
- **Tests:** 13 ujian baru (`test_remote_server.py`), 191 secara keseluruhan.

## [0.5.6] – 2026-12-18

### Dibaiki – Satu senarai dalam susunan mula, dan tab status untuk Pencapaian
- **Tiada permainan tersembunyi semasa mula:** dengan sasaran masa bermain, hanya jam Steam yang sebenarnya yang menentukan apa yang selesai. Permainan yang tercatat di `done.json` daripada pusingan sebelumnya dipaparkan sebagai berbaki tetapi dilangkau secara senyap semasa mula (contohnya 30 permainan di 25,x daripada 26 jam).
- **Satu senarai, dikerjakan dari atas ke bawah:** di ⏱ Masa bermain, permainan yang berjalan, menunggu, dan berbaki berkongsi satu senarai dalam susunan yang dipilih. Permainan yang berjalan tidak lagi melompat ke blok di atas; ia duduk di tempat yang sesuai jamnya dan naik secara terus.
- **Tab Pencapaian:** *Semua / Berbaki / Selesai / Disemak – dilindungi / Dilangkau* di atas jadual, seperti tab Free Packages. Tab ini menggantikan tetingkap *Paparkan senarai* yang berasingan.
- **Free Packages:** pautan *Dilangkau* membuka tab *Dilangkau*, bukan tetingkap berasingan; *Cuba lagi yang ditolak* ada di sebelah tabnya.
- **Tests:** 178 secara keseluruhan.

## [0.5.5] – 2026-12-18

### Ditambah & dibaiki – Susunan masa bermain dan berhenti yang boleh dipercayai di sasaran
- **Susunan untuk ⏱ Masa bermain:** kotak *Susunan* baru di atas jadual: *baki masa paling sedikit dahulu* (lalai – permainan yang paling dekat ke sasaran mulai dahulu), *baki masa terbanyak dahulu*, *nama A → Z / Z → A*, dan *rawak* (dengan *Rawak semula*). Kotak ini menyusun jadual dan baris gilir mula dengan cara yang sama dan disimpan sebagai `playtime_order`.
- **Permainan yang menunggu dipaparkan dalam susunan mula yang sebenarnya:** jadualnya menyenaraikannya menurut nama, jadi permainan berikutnya kelihatan rawak. Permainan yang mula berikutnya sekarang selalu di atas.
- **Permainan baru mengikuti susunan:** permainan yang dijumpai oleh penyegaran semula automatik masuk ke susunan yang dipilih, bukan ditambah pada akhir.
- **Tidak pernah melepasi sasaran:** permainan yang menunggu mendapat masa bermain terbarunya di setiap penyegaran semula, jadi permainan yang mendapat masa bermain di tempat lain tidak dimulakan lagi dengan baki masa lama yang terlalu panjang. Permainan yang sudah mencapai sasaran dikeluarkan dan tidak pernah dimulakan.
- **Tests:** 12 ujian baru (`test_playtime_order.py`), 175 secara keseluruhan.

## [0.5.4] – 2026-12-18

### Dibaiki – seluruh pustaka dijumpai lagi (1,500+ tajuk, bukan ~600)
- **Format cache Steam baru:** klien Steam terbaru tidak lagi menyimpan senarai aplikasi setempat dalam satu fail (`appcache/appinfo.vdf`), melainkan dalam 256 fail kecil (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Aplikasi tidak mengenali format ini, tidak menemui tajuk setempat, dan hanya memaparkan apa yang dikembalikan Steam Web API (kira-kira 600 permainan yang dimiliki dan pernah dimainkan). Lesen percuma, permainan free-to-play yang belum dimainkan, alat, dan perisian daripada klien Steam setempat sudah kembali.
- Klien Steam lama dengan satu fail itu tetap berfungsi.
- **Tests:** 2 ujian baru, 163 secara keseluruhan.

## [0.5.3] – 2026-12-18

### Ditambah – program sendiri dengan nama, log perubahan, dan semakan kemas kininya sendiri
- **Nama jelas di mana-mana:** tajuk tetingkap, *Aplikasi & Ciri* Windows, menu Start, dan pintasan desktop sekarang berbunyi *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Pintasan lama bernama *(Python)* ditukar semasa kemas kini.
- **Log perubahan sendiri:** fail ini. Program Flutter/Dart mempunyai miliknya sendiri (`CHANGELOG-Flutter.md`).
- **Semakan kemas kini:** semasa mula, aplikasi mencari keluaran yang lebih baru dan hanya memaparkan perubahan program ini. *Kemas kini sekarang* memuat turun dan memulakan Setup-nya sendiri; salinan portable membuka halaman muat turun. Tetapan: *Cari versi baru semasa mula* dan *Semak kemas kini sekarang*.
- **Nama fail baru:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tests:** 7 ujian baru (`test_updater.py`), 161 secara keseluruhan.

## [0.5.2] – 2026-12-16

### Dibaiki – pakej Windows yang bersih, jumlah pencapaian yang sebenarnya, dan nombor versi yang betul
- **Python dan Flutter tidak lagi saling menulis ganti:** kedua-dua pemasang Windows menggunakan AppId, folder, dan nama pintasan yang sama, jadi memasang yang satu menggantikan yang lain dan pintasannya boleh memulakan aplikasi yang salah. Edisi Python sekarang mempunyai AppId, folder, dan pintasannya sendiri *Steam Idle Automation (Python)*; edisi Flutter dipasang sebagai *Steam Idle Automation (Flutter)* dan memadam sisa-sisa Python lama daripada foldernya.
- **Nama fail yang jelas:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` dan `…-Python-Portable.exe`.
- **Jumlah pencapaian dimuatkan untuk seluruh pustaka:** aplikasi Flutter bertanya kepada Steam satu kali per permainan (kira-kira 1,800 permintaan sekali gus); Steam mengehadkan sebahagian besar, dan permainan itu tetap *berbaki (?)*. Sekarang ia bertanya tentang 100 permainan per permintaan seperti aplikasi Python, mengulangi permintaan yang dihadkan dengan jeda yang makin panjang, dan permainan tanpa pencapaian (pelayan khas, alat) dikenali sebagaimana adanya.
- **Versi yang betul di mana-mana:** tajuk tetingkap dan bar sebelah memaparkan *v2.2* / *v2.3* yang tetap; versinya sekarang berasal daripada satu pemalar.
- **Tests:** 2 ujian Flutter baru (`ach_counts_test.dart`), 43 secara keseluruhan.

## [0.5.0] – 2026-12-15

### Ditambah – Aplikasi Python: susunan senarai, tab status, dan kad yang boleh diklik untuk Free Packages
- **Susunan senarai** dengan 8 pilihan yang sama seperti aplikasi Flutter: pencapaian (terbanyak/paling sedikit dahulu), nama A–Z / Z–A, AppID (terbaru/paling lama dahulu), status, dan rawak. Ini hanya menyusun semula yang sudah dimuatkan – tanpa pengimbasan gedung baru.
- **Tab status** di atas jadual Free Packages: *Semua*, *Berbaki*, *Ditambah*, dan *Dilangkau*, masing-masing dengan jumlahnya.
- **Kad yang boleh diklik:** *Sesuai* memaparkan semuanya, *Ditambah* melompat ke yang ditambah, *Baki masa* ke yang berbaki.
- **Susunan pengimbasan gedung berasingan** (kaitan, terbaru, ulasan terbaik) disimpan sebagai `free_store_sort_by`. Tetapan lama pindah automatik, jadi kedua-dua aplikasi sekarang membaca `free_sort_by` dengan cara yang sama (susunan senarai).
- **Menyimpan mengekalkan tetapan aplikasi lain:** aplikasi Python tidak lagi membuang kunci yang hanya dikenal aplikasi Flutter semasa menyimpan `config.json`.
- **Tests:** 8 ujian baru (`test_free_view.py`), 154 ujian Python secara keseluruhan.

## [0.4.1] – 2026-12-14

### Dibaiki
- **Klik butang tutup yang menembus tetingkap dimaksimumkan di Windows 10/11 dengan HiDPI & beberapa monitor (`src/steam_idle/app.py`):**
  - Mengaktifkan **Per-Monitor V2 DPI Awareness** native Windows (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` dengan sandaran) sebelum `tk.Tk()` dibuat, dan menskala geometri tetingkap & tinggi baris jadual dengan bersih melalui `get_ui_scale()`. Ini menghilangkan ketidakserasian area klik pada DPI campuran di Windows 10/11, di mana klik pada butang **X** kanan atas daripada tetingkap yang dimaksimumkan boleh lut sinar dan menutup tetingkap dimaksimumkan di belakangnya (contohnya pelayar), sekali gus membuat paparannya tajam pada skrin 4K/HiDPI.
  - Menambah pengawal masuk semula (`_closing`) dan `root.destroy()` yang ditangguhkan 50 ms di `on_close()`, supaya Windows selalu menyelesaikan siri peristiwa `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` dalam tetingkap kita sebelum tetingkapnya dilepas.

## [0.4.0] – 2026-12-14

### Ditambah & ditingkatkan
- **Dorongan terus daripada Free Packages → Masa bermain & Pencapaian secara masa nyata (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Setiap pakej yang berjaya dituntut oleh thread **🎁 Free Packages** — baik daripada siri tuntut yang terus berjalan, ujian awal pembuka jeda, atau tuntut satu pakej melalui klik kanan — sekarang ditolak **terus secara masa nyata (0 ms)** ke `self.games` dan ke jadual ringkasan **⏱ Masa bermain** dan **🏆 Pencapaian**, pembilang KPI, dan baki masanya (malah jika Masa bermain/Pencapaian sedang diam, tanpa menunggu muat semula manual atau cache Web API Steam).
  - Penjadual **⏱ Masa bermain** dan **🏆 Pencapaian** yang berjalan menerima permainan yang baru dituntut terus ke baris gilir aktifnya (dengan mengikuti susunan Pencapaian yang aktif); penjadual **⏸ Siap sedia** bangun automatik selepas jeda pendek 2.5 saat, supaya klien Steam setempat sudah mencatat lesen barunya sebelum `SteamAPI_Init`.
  - `_merge_live_library()` mengekalkan permainan masa nyata yang baru ditolak semasa jawapan Steam Web API tertinggal, jadi permainan yang baru dituntut tidak pernah berkelip hilang, dan import yang hanya mengandungi SubID automatik menjadualkan pemadanan pustaka di latar belakang.

## [0.3.9] – 2026-12-14

### Ditambah & ditingkatkan
- **Bar tajuk gelap Windows 10/11 yang tetap gelap semasa tidak fokus (`src/steam_idle/app.py`):**
  - Menerapkan atribut DWM native Windows (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) pada tetingkap utama dan setiap dialog (`tk.Toplevel`), jadi bar atas putih menyilaukan apabila tetingkap kehilangan fokus sudah hilang.
- **Pilihan dropdown / combobox yang bersih tanpa serlahan biru yang melekat (`src/steam_idle/app.py`):**
  - Menyesuaikan `selectbackground` / `selectforeground` milik `TCombobox` dengan tema kotak gelap dan automatik memadam pilihan teks selepas `<<ComboboxSelected>>` di setiap dropdown (susunan Pencapaian, susunan Free Packages, Tetapan, tahap debug, dll.).
- **Mula & tuntut satuan melalui klik kanan di ketiga mod (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Masa bermain:** Klik kanan permainan mana pun → **▶ Idle permainan ini sekarang** (memulakan pusingan khas satu permainan, atau menaikkannya ke paling depan baris gilir masa bermain yang aktif melalui `enqueue_games(..., front=True)`).
  - **🏆 Pencapaian:** Klik kanan permainan mana pun → **🏆 Buka pencapaian permainan ini sekarang** (terus mula atau menaikkannya ke depan baris gilir pencapaian yang aktif).
  - **🎁 Free Packages:** Klik kanan pakej mana pun → **➕ Tuntut pakej ini sekarang** (mencari SubID-nya jika perlu, terus menuntut di latar belakang, mengemas kini jadual terus & `claimed_free.json`, dan membangunkan Masa bermain/Pencapaian yang berjalan).

## [0.3.8] – 2026-12-14

### Ditambah – Keluaran lintas platform stabil pertama (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Sokongan penuh untuk macOS Apple Silicon (ARM64) & Linux (x86_64 + ARM64):**
  - **Carian Steamworks lintas platform (`src/steam_idle/steamworks.py`):** Automatik menemui dan mengesahkan pustaka Steamworks native yang sesuai dengan OS & seni bina CPU — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (turun dengan kemas ke dalam pohon `.app` & `.bundle` Unity), dan **Linux** ELF64 (`x86_64` & `aarch64`) `libsteam_api.so`.
  - **Folder Steam, konfigurasi & pembersihan lintas platform (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Automatik mengesan Steam di **macOS** (`~/Library/Application Support/Steam`) dan **Linux** (native `~/.steam/steam`, `~/.local/share/Steam`, ditambah pemasangan **Flatpak** dan **Snap**).
    - Laluan konfigurasi OS native (`~/Library/Application Support/Steam Idle Automation` di macOS, `$XDG_CONFIG_HOME/steam-idle-automation` di Linux, macOS `.app` mengenali bundle `app_dir()`).
    - Pengesanan klien Steam lintas platform (`pgrep`) dan **Mula semula Steam** yang lembut di macOS (`Steam.app`) dan Linux (native & Flatpak).
    - Carian pelayar mini yang diperluaskan untuk Chromium/Chrome/Edge/Brave/Vivaldi di macOS & Linux dan pembersihan profil usang yang selamat menurut POSIX.
  - **Penghalusan paparan Tkinter di macOS & Linux (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Klik kanan native macOS (`<Button-2>` dan `Ctrl+Click`), tatalan trackpad macOS yang lancar & tatalan roda tetikus Linux X11 `<Button-4>`/`<Button-5>` di mana-mana, fon yang sesuai dengan OS, ikon tetingkap PNG (`root.iconphoto`), mesej `dll_missing` yang neutral platform, dan pelancar kod sumber `start.sh` yang boleh dijalankan.
- **Pengemasan multi-platform automatik & CI di 4 OS (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Pembuat ikon yang murni menggunakan pustaka standard, menghasilkan `assets/icon.ico`, `assets/icon.png` (256×256), dan `assets/icon.icns` Apple (16–512 px).
  - Setiap keluaran sekarang membina, mencuba pendek, dan menerbitkan **8 aset** di 4 runner GitHub Actions native (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Untuk Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` & `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (bundle `.app` bertanda tangan ad-hoc + symlink `Applications` + catatan untuk mula pertama kali)
    - **Untuk Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (portable + `install.sh` / `uninstall.sh` / `.desktop`) & `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Untuk Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (portable + `install.sh` / `uninstall.sh` / `.desktop`) & `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP kod sumber & pakej GHCR:** `steam-idle-automation-0.3.8.zip` & `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Dibaiki
- **Jadual Pencapaian & baris gilir mulai sekarang sesuai 1:1 (tidak melompat semasa Mula diklik) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Sebelumnya, permainan yang sudah tersimpan di `achievements_done.json` tetapi masih mempunyai baki pencapaian yang dilindungi pelayan / milik DLC (contohnya `244 / 1001`) tetap dipaparkan sebagai **`○ open`** di bahagian atas jadual **🏆 Pencapaian** sebelum Mula diklik — kemudian dilangkau semasa Mula diklik, jadi seluruh senarai melompat ke kumpulan permainan yang sama sekali berbeza dan melompat kembali semasa Berhenti.
  - Tajuk yang sudah diproses itu sekarang mendapat status jelasnya sendiri **`✔ checked (protected)`** (`ROW_CHECKED`) tepat di bawah tajuk yang benar-benar berbaki, jadi baris berbaki yang dipaparkan sebelum Mula sesuai 1:1 dengan `select_achievement_games()` (dalam susunan yang tepat dipilih) dan tidak pernah melompat semasa mula atau berhenti, dan kad KPI **Selesai** sesuai dengan jumlah baki yang tepat.
- **Menu klik kanan dalam jadual ringkasan (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Klik kanan pada permainan **`✔ checked (protected)`** / **`✔ done`** mana pun di **🏆 Pencapaian** menawarkan **↻ Semak semula pencapaian** (memadamnya daripada `achievements_done.json` dan terus memasukkannya ke baris gilir jika pusingan Pencapaian sedang aktif), di sebelah **🌐 Buka halaman gedung Steam** dan **📋 Salin AppID**.

## [0.3.6] – 2026-12-14

### Ditambah
- **Susunan pembukaan & ringkasan Pencapaian yang boleh ditetapkan (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Dropdown **Susunan** baru tepat di atas jadual **🏆 Pencapaian** (dan disegerakkan di **Tetapan → Tambahan**), disimpan sebagai `achievements_order` di `config.json`, menyokong **7 mod susunan**:
    - **📈 Kemajuan (paling dekat ke 100 %)** *(lalai)*
    - **🏆 Pencapaian terbanyak dahulu (banyak → sedikit)** — daripada jumlah trofi per permainan tertinggi turun ke yang paling sedikit
    - **🏆 Pencapaian paling sedikit dahulu (sedikit → banyak)**
    - **🎯 Paling banyak yang belum terbuka dahulu**
    - **🔤 Nama (A → Z)** dan **🔤 Nama (Z → A)**
    - **🎲 Rawak** — tetap stabil di setiap penyegaran semula, dengan butang khas **🔀 Rawak semula** yang membuat susunan rawak baru semasa diklik
  - **Penyusunan semula baris gilir terus & jadual yang tepat selaras:** Mengubah susunan (atau mengklik **🔀 Rawak semula**) terus mengemas kini jadual ringkasan, dialog pratonton baris gilir, dan baris gilir Pencapaian mana pun yang **sedang berjalan** (`Scheduler.reorder_pending`) tanpa mengganggu permainan aktif; permainan yang baru dituntut/dijumpai automatik masuk ke susunan yang dipilih, dan baris yang menunggu dipaparkan dalam susunan pengerjaan yang tepat.

## [0.3.5] – 2026-12-14

### Dibaiki
- **Ujian rawak & ujian jeda yang gagal terus kembali ke kedudukan asalnya (tiada baris hijau yang tersangkut) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Sebelumnya, ujian rawak di `run_deep_sanity_probe()` menghantar `CLAIM_CLAIMING` (menyemat pakejnya di bahagian atas senarai **🎁 Free Packages** dalam warna hijau) dan tidak pernah mengembalikannya semasa ujiannya gagal, jadi pakej ujian yang ditolak menimbun permanen di bahagian atas senarai dari satu jeda ke jeda berikutnya.
  - Ujian rawak yang gagal (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) dan ujian jeda latar belakang yang gagal daripada bahagian dalam katalog sekarang terus menghantar `"waiting"`, jadi setiap ujian yang ditolak kembali tepat ke kedudukan susunan asalnya (`○ Waiting`) tanpa disemat di atas.
  - Menghilangkan perebutan antara worker dan paparan di `_upsert_free_row(..., update_state=False)`, jadi gambar `CLAIM_CLAIMING` yang beratur tidak pernah boleh menulis ganti status yang sudah dikembalikan worker ke `"waiting"`, dan membersihkan status `CLAIM_CHECKING` / `CLAIM_CLAIMING` yang tertinggal semasa memulakan lagi selepas jeda atau menghentikan prosesnya.
- **Warna status yang lebih jelas dalam jadual Free Packages (`src/steam_idle/app.py`):**
  - **Kuning hangat (`#f0b429`)** sekarang digunakan untuk permintaan yang sedang berlangsung (`⏳ Checking…` / `▶ Adding…`), sedangkan **Hijau (`#a4d007`)** khas untuk pakej yang **benar-benar ditambah** (`✔ Added`) — jadi ujian yang sedang berlangsung tidak kelihatan seperti pakej yang ditambah.

## [0.3.4] – 2026-12-14

### Ditingkatkan
- **Ujian rawak seluruh katalog melawan kumpulan 3+ pakej percuma yang disekat (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Sebelum masuk ke jeda 50/jam selepas 3 penolakan Steam berturut-turut (`HTTP 500`), penuntut sekarang menguji hingga **2 pakej rawak baru** yang diambil daripada **seluruh** baki katalog (memilih pakej rawak yang benar-benar baru di setiap percubaan, tidak pernah mengulang yang sudah dicuba).
  - Jika sebuah pakej rawak berjaya (`CLAIM_OK`), Steam terbukti 100 % **tidak** sedang dalam jeda: ketiga kegagalan berturut-turut terus dikira menuju had langkauan automatik 3× masing-masing dan tuntut diteruskan tanpa jeda palsu — malah jika 3, 10, atau lebih pakej yang dikunci wilayah / dihadkan usia berderet di bahagian paling atas katalog (dan malah jika ujian rawak #1 sial mengenai pakej disekat lain!).
  - Ujian automatik selama jeda juga mengambil sampel rawak daripada seluruh katalog berbaki, jadi tiada kumpulan di depan yang boleh menghalang pengenalan awal akhir jeda.
- **Ringkasan tetapan `debug_log.py` yang lebih bersih:** Menghaluskan regex penyamaran `sessionid=` / `steamLoginSecure=`, jadi placeholder yang sudah disamarkan seperti `free_sessionid=<set len=24>` tidak ditulis semula dua kali, sementara setiap nilai kelayakan yang asal tetap disamarkan.

## [0.3.3] – 2026-12-14

### Ditambah
- **Menu klik kanan untuk melepasi Free Packages secara manual (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Klik kanan pada baris mana pun di **🎁 Free Packages** terus memilihnya dan membuka menu gelap bertema Steam dengan **⏭ Langkau pakej** (atau **↻ Batalkan langkauan** jika sudah dilangkau), **🌐 Buka halaman gedung Steam**, dan **📋 Salin AppID / SubID**.
  - **Berfungsi terus malah di tengah jeda yang aktif:** Lapisan terus yang selamat antara bebenang menyalurkan langkauan manual ke proses Free Packages / pusingan ujian jeda yang sedang berjalan, jadi pakej yang tersekat dilangkau tepat di ujian berikutnya tanpa berhenti atau memulakan semula.
  - **Kategori khas “👤 Dilangkau manual” (`SKIP_CAT_MANUAL`):** Disimpan di `claimed_free.json`, dipaparkan dengan tepat sebagai *Dilangkau – Dilangkau manual* dalam jadual utama (malah selepas mula semula), dan disenaraikan di bawah kategori & filter berwarnanya sendiri di dialog perincian **`X skipped ↗`** yang boleh diklik (dengan **↻ Cuba lagi yang dipilih** sekali klik).

## [0.3.2] – 2026-12-14

### Ditingkatkan
- **Bar tatal yang selalu kelihatan, lebih besar, dan berkontras tinggi untuk katalog gergasi (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Saiz pegangan minimum 10 % (`MIN_THUMB_FRACTION = 0.10`):** Malah dengan 25,000–100,000+ baris di **🎁 Free Packages**, pegangan bar tatal yang boleh diseret tetap bersaiz lega (tinggi ~35–45 px), bukan mengecil menjadi garis mikroskopis 1–2 px, sambil memetakan seluruh senarai secara linear dari baris #1 hingga baris paling akhir.
  - **Gaya permanen, lebih lebar (~19 px), dan berkontras tinggi:** Pegangan biru keluli (`#5a84ab` dengan 3 garis pegangan, menjadi lebih terang `#7cc7f4` / `#66c0f4` semasa ditunjuk/diseret) di atas laluan gelap `#12161d` — tidak pernah menyatu dengan panel atau bersembunyi sendiri.
  - **Susun letak yang tidak dapat terpotong di mana pun:** Bar tatal vertikal ditempatkan lebih dahulu (`side="right"`) di `VirtualTable`, Tetapan, dialog Dilangkau, dan dialog baris gilir, dan bar tatal `ScrolledText` native di tab Log yang suka bersembunyi sendiri ditukar dengan `ttk.Scrollbar` permanen yang sama.

## [0.3.1] – 2026-12-14

### Ditambah
- **Langkau automatik pakej percuma yang tidak dapat dituntut / dikunci wilayah selepas 3 penolakan yang disahkan (`src/steam_idle/freepackages.py`):**
  - Jika satu pakej percuma gagal sendirian dengan ralat Steam (contohnya `HTTP 500` kerana pengehadan wilayah, had usia, atau lesen rosak) **3 kali** (boleh ditetapkan melalui `Auto-skip after failures`, `0 = off` di **Tetapan → Free Packages**), pakej itu automatik dilangkau dan disimpan ke `claimed_free.json`, jadi tidak lagi menghalangi bahagian depan baris gilir.
  - **100 % selamat terhadap jeda:** Kiraan penolakan **hanya** bertambah jika tuntut berikutnya di pusingan yang sama berjaya (`CLAIM_OK`), yang membuktikan Steam tidak sedang dalam jeda 50/jam — pakej yang valid yang ditolak bersama-sama selama jeda betul-betul tidak pernah salah dilangkau. Percubaan semula selepas satu kegagalan diselipkan dengan selamat di antara pakej yang berfungsi, dan ujian jeda berputar melepasi yang sebelumnya gagal, jadi tiada pakej rosak yang boleh menghalang pengenalan awal akhir jeda.
- **Dialog perincian “Dilangkau ↗” yang boleh diklik di bawah “Ditambah” (`src/steam_idle/app.py`):**
  - Mengklik **`X skipped ↗`** tepat di bawah kad **Ditambah** di **🎁 Free Packages** membuka ringkasan yang boleh dicari dan ditapis menurut kategori, yang menyenaraikan **setiap** pakej yang dilangkau beserta AppID/SubID, kategori (**✖ Ditolak (3×)**, **🔒 Perlu permainan dasar**, **– Tiada SubID percuma**, **● Sudah dimiliki**), alasan tepatnya, dan masanya.
  - Termasuk **klik berganda / `Enter`** untuk membuka halaman gedung Steam pakejnya, ditambah butang sekali klik **↻ Cuba lagi yang dipilih** dan **↻ Cuba lagi semua yang ditolak**.

## [0.3.0] – 2026-12-14

### Ditambah
- **Pencatatan debug berterusan yang boleh ditetapkan (`src/steam_idle/debug_log.py`):**
  - **Tiga tahap log** yang boleh dipilih di **Tetapan → Tambahan** dan terus di bar alat tab **📜 Log** (terus berlaku dan disimpan di `config.json`):
    - **Mati (`off`):** Tidak menulis apa pun ke cakera (tiada fail log yang dibuat).
    - **Hanya yang penting (`important`, lalai):** Mencatat awal/akhir sesi, perubahan tetapan/penyimpanan, pemuatan pustaka, mula/berhenti/siap sedia/ringkasan, amaran, ralat, dan exception yang tidak tertangani.
    - **Semuanya (`all`):** Jejak diagnosis lengkap daripada setiap subsistem (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` HTTP gedung/percubaan semula/429/SubID/tuntut/ujian jeda, `cleanup`, kait exception `crash`/`tk`).
  - **Satu fail berterusan dengan pemisah sesi berupa baris kosong:** Semua log terus ditambah ke `steam_idle.log` (tidak pernah ditulis ganti semasa mula semula); setiap pelancaran baru menyisipkan **3 baris kosong** dan banner sesi yang jelas (versi, PID, OS, Python, tahap, folder data).
  - **Penyamaran rahsia automatik:** Kunci Steam Web API, `sessionid`, `steamLoginSecure`, dan token Steam mentah selalu disamarkan (`<REDACTED>`) sebelum ditulis ke cakera atau dipaparkan dalam tetingkap.
  - **Bar alat tab 📜 Log yang ditingkatkan:** Pengalih tahap terus, kotak semak pilihan **Paparkan perincian debug di sini** (untuk melihat jejak `[DEBUG/...]` dalam tetingkap), paparan terus laluan & saiz fail, ditambah butang sekali klik **📄 Buka fail log**, **📂 Buka folder**, **🧹 Kosongkan tetingkap**, dan **🗑 Kosongkan fail**.

## [0.2.9] – 2026-12-14

### Dibaiki
- **Pengambilan cookie daftar masuk pelayar mini di Microsoft Edge pada Windows 11 (`src/steam_idle/steam_login.py`):**
  - Di Windows 11, pelancar semula lapisan keserasian Edge memulakan proses anak (`--edge-skip-compat-layer-relaunch`) dan mengakhiri PID pelancar awal selepas ~0.3 saat, jadi `capture_steam_login()` melaporkan “dibatalkan” walhal tetingkap daftar masuknya masih terbuka, dan tidak pernah mengambil cookie selepas masuk.
  - Sekarang meneruskan `--edge-skip-compat-layer-relaunch`, `--disable-background-mode`, dan `--no-service-autorun`, memantau sama ada pelayar mini masih hidup melalui CDP (`/json/list` & WebSocket) dan bukannya mempercayai PID pelancar, menutup instance yang terisolasi dengan lembut melalui CDP `Browser.close` (tanpa meninggalkan proses yatim dan cookie tersimpan dengan bersih), membersihkan kunci `steam_login_profile` yang usang sebelum pelancaran, dan membuka halaman depan gedung Steam biasa, bukan `/account/licenses/`, sebelum menutup automatik.

## [0.2.8] – 2026-12-14

### Ditambah
- **Daftar masuk pelayar mini Steam lalai & kemas kini sesi automatik 24 jam (`src/steam_idle/steam_login.py`):**
  - **Butang `🌐 Steam Login` sekali klik** terus di **🎁 Free Packages** dan di **Tetapan → Free Packages** – tidak perlu lagi menggali `sessionid` dan `steamLoginSecure` secara manual di DevTools pelayar (F12)!
  - Membuka popup pelayar mini yang bersih tanpa bingkai (menggunakan Microsoft Edge yang sudah ada di Windows, atau Chrome/Brave) terus di halaman rasmi Valve `store.steampowered.com/login/` dengan profil terisolasi (`Documents\Steam Idle Automation\steam_login_profile`). Berfungsi dengan kata laluan, Steam Guard, dan kod QR Steam Mobile; mengambil & mengesahkan kedua-dua cookie automatik melalui CDP khas localhost dan menutup pelayar mininya sendiri.
  - **Kemas kini cookie 24 jam automatik pada malam hari:** Jika anda menandakan kotak *“Remember me”* milik Steam satu kali di pelayar mini, proses Free Packages automatik mengemas kini token `steamLoginSecure` 24 jam yang tamat tempoh secara senyap di latar belakang (`--headless=new`) dan berjalan terus 24/7 tanpa terputus. Termasuk butang **✖ Padam profil daftar masuk** di Tetapan untuk keluar dengan bersih bila-bila masa.

## [0.2.7] – 2026-12-14

### Ditambah
- **Serlahan pilihan sebaris penuh & klik berganda ke gedung Steam di semua jadual ringkasan (`VirtualTable`):**
  - Mengklik baris mana pun di **🎁 Free Packages**, **⏱ Masa bermain**, atau **🏆 Pencapaian** menyerlahkan seluruh baris dari kiri ke kanan (`#2e5c8a`) dan membuat pilihannya tetap melekat pada permainan itu malah selagi menatal atau disusun semula secara terus.
  - Klik berganda pada sebuah baris (atau menekan `Enter`) terus membuka halaman gedung Steam permainan atau pakejnya di pelayar anda (`store.steampowered.com/app/<appid>/` atau `/sub/<subid>/`).

### Dibaiki
- **Ranap worker `UnicodeEncodeError: 'charmap'` di `.exe` yang dikemas (`entry.py` & `worker.py`):** Memaksa UTF-8 dengan `errors="replace"` pada `stdout`/`stderr`, menambah sandaran buffer UTF-8 di `say()`, dan menjaga awal `--worker`, jadi nama pencapaian non-Latin / emoji tidak pernah lagi mencetuskan popup exception PyInstaller.
- **Liputan katalog Free Packages yang lengkap 100 % (`29,082 / 29,082`, bukan `20,704 / 29,082`):** Mengalihkan pembacaan halaman demi halaman untuk pengimbasan kaitan / pencapaian terbanyak ke susunan `Released_DESC` milik Valve yang pasti (menghilangkan ~15–35 % pendua antara halaman daripada indeks kaitan Steam yang beranjak-anjak) dan automatik melengkapi entri cache lama yang belum lengkap sambil menyimpan semua jumlah pencapaian yang sudah ada dalam cache.
- **Sesi Steam yang berakhir pada malam hari tidak lagi menyekat & penyegaran semula `sessionid` automatik:** Sebelum berhenti pada `CLAIM_AUTH_ERROR`, `claim_free_license` sekarang menyemak `verify_session()` sekali lagi untuk menyegar semula cookie `sessionid` yang ditukar atau menyingkirkan gangguan seketika; jika cookie benar-benar tamat tempoh pada malam hari (had Steam ~24 jam), Free Packages memaparkan amaran status/lencana di tempat, bukan membekukan paparan dengan popup, sementara Masa bermain & Pencapaian tetap berjalan.

## [0.2.6] – 2026-12-14

### Dibaiki
- **Pengimbas Free Packages tidak lagi berhenti selepas beberapa ribu entri (`src/steam_idle/freepackages.py`):**
  - **Disambung automatik yang sabar pada `HTTP 429` dengan kira detik terus:** Carian gedung Valve mengehadkan permintaan cepat selepas ~20–30 halaman selama 1–3 minit (yang sebelumnya melampaui had tunggu 30 saat dan membatalkan pengimbasan). Pengimbas sekarang terus menyimpan cache, memperlahankan kelajuan halaman secara adaptif (dasar `0.4 s`, mundur perlahan-lahan selepas 429), menunggu habisnya had Valve secara automatik (`15 s → 30 s → 60 s …`) dengan status kira detik terus, dan disambung lancar hingga 100 % lengkap (atau dijeda manual).
  - **Pemulihan daripada gangguan rangkaian seketika, `IncompleteRead` & halaman kosong di tengah katalog:** Sekarang menangkap `http.client.HTTPException` (contohnya `IncompleteRead`), automatik mencuba lagi jawapan `5xx` / kehabisan masa / JSON terpotong, mencuba lagi halaman kosong yang diterima di tengah katalog dan bukannya salah menandakan pengimbasan selesai terlalu awal, dan menangkap exception pengimbasan tak terduga apa pun di worker paparan, jadi pengimbasan tidak pernah berakhir secara senyap.

## [0.2.5] – 2026-12-14

### Ditambah
- **Penyegaran semula automatik semasa mula & selagi berjalan + mod Siap sedia / pantau untuk permainan baru:**
  - **Pustaka segar semasa Mula:** Mengklik **▶ Mula** di **⏱ Masa bermain** atau **🏆 Pencapaian** sekarang selalu mengambil pustaka Steam terbaru anda dahulu (termasuk kemajuan pencapaian terkini untuk Pencapaian), jadi permainan yang baru ditambah terus ikut.
  - **Penyegaran semula automatik berkala (`auto_refresh_minutes`, lalai `3 min`, `0 = off`):** Selagi Masa bermain atau Pencapaian aktif atau Siap sedia, pustaka disegar semula automatik di latar belakang (dengan penggabungan beza yang selamat, jadi kemajuan tidak pernah dikira berganda atau berkelip mundur) dan permainan yang baru dijumpai terus masuk ke baris gilir penjadual yang berjalan.
  - **Bangun seketika melalui Free Packages:** Semasa **🎁 Free Packages** menuntut permainan baru, penyegaran semula latar belakang yang ditahan sebentar automatik membangunkan **🏆 Pencapaian** dan **⏱ Masa bermain**, jadi permainan baru dibuka pencapaiannya dan di-idle dengan lancar.
  - **Mod Siap sedia / jeda (`watch_for_new_games`, aktif secara lalai):** Semasa Masa bermain atau Pencapaian menyelesaikan semua permainan berbaki (atau mula dengan 0 permainan berbaki), ia tetap bersedia di **⏸ Siap sedia** (label kuning di bahagian atas + kira detik terus ke semakan berikutnya) menunggu permainan baru hingga anda mengklik **■ Hentikan** secara manual. **Muat semula** sekarang juga berfungsi terus selama pusingan dan Siap sedia.

## [0.2.4] – 2026-12-14

### Ditambah
- **Jadual katalog lengkap yang maya (`src/steam_idle/virtual_table.py`) – SEMUA pakej boleh ditatal pada 60 FPS:**
  - **🎁 Free Packages:** Had paparan lama 450 baris dipadam sepenuhnya (had `active`/`pending`/`done`). Setiap pakej yang dimuatkan dan diimport (10,000–66,000+ entri) sekarang ada dalam senarai yang boleh ditatal – susunannya aktif → semua berbaki/menunggu → semua ditambah/dilangkau → semua yang sudah dimiliki – dengan lajur kedudukan **`#`** baru dan penunjuk julat terus (`Rows 1–18 of 66,122`).
  - **⏱ Masa bermain & 🏆 Pencapaian:** Jadual ringkasan pustaka sekarang juga menggunakan `VirtualTable`, jadi pustaka dengan 10,000+ tajuk tetap lancar tanpa tersekat-sekat.
  - **Carian pemilikan cepat daripada cache:** Carian pemilikan di `packageinfo.vdf` Steam setempat disimpan dalam cache (TTL 30 saat, dibatalkan semasa pustaka dimuat semula), jadi aliran terus 66,000+ pakej tidak pernah menahan thread paparan.

## [0.2.3] – 2026-12-14

### Ditambah
- **Anggaran masa adaptif di ketiga mod (`src/steam_idle/eta.py` + `eta_stats.json` yang tersimpan):**
  - **⏱ Masa bermain:** Memaparkan baki tempoh dan anggaran tarikh/masa selesai (`Today HH:MM`, `Tomorrow HH:MM`, hari atau tarikh), baik pada awal mahupun terus selagi berjalan, dengan memperhitungkan 32 tempat bersama dan beban worker yang sudah ditentukur (atau `∞` dalam mod tanpa akhir).
  - **🏆 Pencapaian:** Menggunakan jumlah pencapaian yang belum terbuka per permainan + jeda yang ditetapkan + beban klien Steam per permainan yang dipelajari, dan memaparkan anggaran tempoh, masa selesai, laju permainan/jam, serta tahap ketepatan (`rough` → `learning` → `precise`).
  - **🎁 Free Packages:** Kad KPI khas **Anggaran selesai (semua yang terbuka)** dengan anggaran kasar terus pada awal, perlindungan daripada lonjakan selama tetingkap 50/jam pada 90 saat pertama, dan penyesuaian rentak Empirical-Bayes selama berjam-jam & pusingan berhari-hari yang disimpan di `Documents\Steam Idle Automation\eta_stats.json` (jadi selepas berjalan 2+ hari, anggarannya mencerminkan rentak jangka panjang anda yang sebenarnya, juga selepas mula semula), ditambah **anggaran masa pengimbasan** terus selama `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Ditambah
- **32 tempat Steam bersama (`SteamSlotPool`) & Mula / Hentikan yang sepenuhnya berdikari:**
  - **⏱ Masa bermain**, **🏆 Pencapaian**, dan **🎁 Free Packages** sekarang boleh dimulakan dan dihentikan sepenuhnya secara berdikari – menghentikan yang satu tidak lagi menghentikan yang lain, dan Masa bermain + Pencapaian boleh berjalan serentak sambil berkongsi had keras 32 proses milik Valve tanpa bercanggah AppID.
  - **Amaran 32 tempat** terus, baik di Tetapan mahupun di label bahagian atas, setiap kali peruntukan gabungan mencapai `32 / 32` (contohnya `31 Playtime + 1 Achievements`), yang memberi amaran bahawa permainan sebenar tambahan yang dimulakan di Steam tidak akan mencatat masa bermain.
- **Jam per pusingan tanpa had (`hours_per_game = 0`) & mod tanpa akhir:**
  - Menetapkan **Maks. jam per pusingan** ke `0` mematikan had per pusingan, jadi hanya **Sasaran masa bermain** yang berlaku (setiap permainan terus berjalan hingga sasaran + 6 minit).
  - Menetapkan **Maks. jam per pusingan** dan **Sasaran masa bermain** kedua-duanya ke `0` mengaktifkan idle tanpa akhir (`∞`) hingga dihentikan, disertai amaran jelas di Tetapan bahawa permainan tidak akan bergilir automatik.
- **Muatkan SEMUA Free Packages secara masa nyata + cache permanen di cakera (`Documents\Steam Idle Automation\free_cache.json`):**
  - Mengalirkan **semua** pakej percuma yang sesuai (tanpa had 250 entri!) dalam halaman mengandungi 100 entri dengan pengambilan pencapaian terus, penyusunan semula menurun terus dalam jadual semasa tajuk dengan lebih banyak pencapaian tiba, pengisian seketika daripada cache semasa mula semula/tukar filter, dan sokongan jeda/disambung (`⚡ Load ALL` / `🔄 Rescan`).
  - Tuntut sekarang berjalan berterusan (`free_batch_size = 0` lalai) terus daripada katalog yang disusun secara terus selagi halaman baru mengalir masuk, menggantikan `Batch x/50` dengan bar kemajuan keseluruhan untuk semua pakej yang sesuai.

### Diubah
- **Kotak semak lama “Buka pencapaian” dipadam daripada Tetapan → Tambahan:** Idle masa bermain dan membuka pencapaian sekarang 100 % berasingan dengan kemas melalui paparan khas masing-masing di Ringkasan.

## [0.2.1] – 2026-12-13

### Ditambah
- **Ujian jeda automatik (`free_cooldown_probe_enabled`, setiap 60 saat secara lalai):**
  - Boleh ditetapkan di **Tetapan → 🎁 Free Packages – langkah automatik & jeda**: menguji pakej pertama yang ditolak setiap N saat (lalai 60 saat) selama jeda bergolek 50/jam milik Valve. Jika tempat kosong lebih awal (contohnya selepas menambah pakej sebelumnya di pelayar atau SteamDB), tuntut terus diteruskan, bukan menunggu penuh 61 minit.
- **Mula lagi dari depan tanpa kehilangan selepas jeda (`probe_cooldown_ready` & `rejected_items`):**
  - Setiap pakej yang ditolak selama atau tepat sebelum jeda (baik kerana had laju yang jelas mahupun penolakan HTTP 500 berturut-turut) disimpan dan dicuba lagi daripada indeks 0 dalam susunan pencapaian menurun sebaik sahaja jeda berakhir – tiada permainan yang tertinggal.

### Diubah
- **🎁 Free Packages pindah ke Ringkasan sebagai paparan ke-3 (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Navigasi tahap atas yang lebih kemas (`Overview`, `Settings`, `Log`) dan bahagian ringkasan + carian/filter Free Packages yang ramping, yang meninggalkan ruang sebanyak mungkin untuk jadual terus 6 lajur.
- **Tetapan sesi web & langkah automatik pindah ke Tetapan:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, penyimpanan cookie, had kumpulan/jeda, jarak ujian automatik, dan langkah-langkahnya sekarang tinggal kemas di **Tetapan**, boleh dicapai dengan satu klik melalui **⚙ Sesi & langkah**.

## [0.2.0] – 2026-12-13

### Ditambah
- **Ringkasan terus yang terperinci di tab 🎁 Free Packages:**
  - Jadual ringkasan lengkap 6 lajur dengan kod warna (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`) yang dikemas kini terus di tempat (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`) dengan bar kemajuan kumpulan dan banner kira detik jeda yang ketara.
- **Susunan 🏆 Pencapaian terbanyak dahulu (`achievements_desc`, lalai untuk preset pencapaian):**
  - Mengambil jumlah keseluruhan pencapaian yang tepat untuk pakej percuma yang belum dimiliki dalam ~2 saat (`IPlayerService/GetTopAchievementsForGames/v1` dalam kumpulan 100 dengan kunci API, atau `GetGlobalAchievementPercentagesForApp/v2` awam secara serentak tanpa kunci) dan menyusun calonnya secara ketat menurun, jadi permainan dengan pencapaian terbanyak dituntut lebih dahulu.
- **Butang ✔ Ujian sesi & pengesahan automatik semasa mula (`verify_session`):** Memastikan cookie `sessionid` + `steamLoginSecure`-mu dengan `store.steampowered.com/account/licenses/`, memaparkan nama akaun yang sedang masuk, dan menyegar semula `g_sessionID` automatik.

### Dibaiki
- **Penanganan sesi dengan CookieJar (membaiki pusingan pengalihan 302 yang membuat semua halaman gedung dilangkau):** `SteamWebSession` sekarang menggunakan `http.cookiejar.CookieJar` betul-betul, jadi pengalihan `Set-Cookie` milik Steam berjaya dengan bersih dan setiap halaman gedung Free-to-Play semasa masuk menemui `AddFreeLicense(subid)` yang tepat.
- **Pengenalan jeda 50/jam Steam yang tepat:** Mengenali HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, mesej had laju dalam bahasa Inggeris & Jerman, dan 3 penolakan berturut-turut (contohnya HTTP 500) sebagai jeda – dan tidak pernah mengubur permanen entri yang dihadkan atau gagal di `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Ditambah
- **Tab 🎁 Free Packages & langkah automatik (berjalan terus di latar belakang – tidak pernah berhenti seperti tab pelayar):**
  - **Carian & filter pakej percuma gedung Steam yang terperinci:**
    - Preset 1 klik: **📦 SEMUA pakej** (~66 ribu+), **🎮 Semua tanpa demo** (~29 ribu+), **🏆 Tanpa demo + pencapaian** (~10 ribu+), dan **🎯 Permainan + pencapaian** (~7.6 ribu+).
    - Kotak semak jenis yang terperinci (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), filter ciri (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), carian kata kunci pilihan, susunan (`Relevance`, `Newest first`, `Best rated`), dan jadual pratonton terus.
  - **Import SteamDB / SubID:** Tampal SubID atau skrip daripada `https://steamdb.info/freepackages/` – mengambil SubID dengan bersih dan terus melepasi pakej yang sudah dimiliki melalui `appcache/packageinfo.vdf` (<10 md).
  - **Penuntut `AddFreeLicense` yang sedar had laju:** Menghormati had Valve 50 pakej percuma/jam dengan saiz kumpulan (lalai 45), jeda (lalai 61 minit), dan jeda antara permintaan yang boleh ditetapkan, penanganan HTTP 429, serta penyimpanan di `claimed_free.json`.
  - **Langkah automatik dari awal hingga akhir:** Merangkai dengan lancar **1. Tambah Free Packages → 2. Muat semula pustaka → 3. Buka pencapaian → 4. Idle masa bermain** dengan **Pusingan berterusan** pilihan yang menunggu jeda per jam di latar belakang dan automatik mengambil kumpulan berikutnya.
  - **Penanganan sesi web Steam yang mengutamakan privasi:** `sessionid` dan `steamLoginSecure` secara lalai hanya tinggal di RAM (tidak pernah dicatat dalam log, tidak pernah ditulis ke `config.json` kecuali pengguna sengaja mengaktifkan *Simpan cookie*).

## [0.1.8] – 2026-12-13

### Ditambah
- **Pembersihan baki Steam automatik (`cleanup_steam_leftovers`, aktif secara lalai):**
  - Selepas worker menyelesaikan permainan yang **tidak dipasang** (tanpa `appmanifest_<appid>.acf` di pustaka Steam mana pun), aplikasi automatik membersihkan folder kerangka `steamapps/shadercache/<appid>` yang kosong (0 fail) dan kunci registry yatim `HKCU\Software\Valve\Steam\Apps\<appid>` yang dibuat Steam – permainan yang benar-benar dipasang dan cache yang tidak kosong tidak pernah disentuh.
- **Butang perawatan Steam sekali klik di Tetapan:**
  - **🧹 Bersihkan baki Steam sekarang** membersihkan folder shader cache kosong dan kunci registry yatim yang sudah menimbun di semua pustaka Steam.
  - **🔄 Mula semula Steam** memulakan semula klien Steam dengan lembut (`steam.exe -shutdown` → dibuka lagi tanpa keluar daripada akaun) untuk terus menghilangkan keganjilan paparan “dipasang” di memori Steam.
- Tip yang jelas pada paparan (di ringkasan, di Tetapan, dan dalam log selepas pusingan) yang menjelaskan bahawa permainan tidak dipasang yang sementara muncul sebagai “dipasang” di Steam menggunakan 0 byte di cakera dan terus kembali normal sebaik sahaja Steam dimulakan semula.

### Diubah
- Worker tidak lagi menetapkan `SteamOverlayGameId`, jadi penggambar overlay permainan Steam tidak melekat sia-sia pada worker latar belakang tanpa tetingkap.

## [0.1.7] – 2026-12-13

### Ditambah
- **Kunci API & SteamID64 pilihan (terus berfungsi tanpa penyiapan):**
  - Jika tiada kunci Steam Web API yang diisi, aplikasi automatik mengesan akaun Steam yang aktif daripada `config/loginusers.vdf` (dengan `userdata/` sebagai sandaran), memuatkan seluruh pustaka terus daripada cache klien Steam setempat, dan membaca jumlah pencapaian yang tersimpan secara setempat daripada `appcache/stats/*.bin` menggunakan pembaca lompat yang cepat (<1 saat untuk ratusan permainan).
  - Jika kunci API ditetapkan, kunci itu tetap aktif dalam **mod hibrid** (Steam Web API + cache setempat) untuk masa bermain awan lengkap di semua peranti dan jumlah pencapaian yang 100 % lengkap sejak awal.
- Penunjuk **Mod aktif** terus dan dialog perbandingan **ℹ️ Kelebihan & kekurangan** di **Tetapan → Akaun Steam (pilihan)**, ditambah jadual perbandingan terperinci di `README.md`.

### Diubah
- Semasa dibuka pertama kali, tab Tetapan tidak lagi dipaksakan jika tiada kunci API – pustaka terus dimuatkan daripada klien Steam setempat.

## [0.1.6] – 2026-12-13

### Ditambah
- Tetapan berasingan **Permainan sekali gus (1–32)** untuk mod Pencapaian (`achievements_max_parallel`, lalai: **1**), sepenuhnya berdikari daripada had permainan serentak milik idle masa bermain.
- Pratonton kelajuan terus, dialog pengesahan, dan kad **Sedang berjalan** (`0 / 1` pada paparan Pencapaian vs. `0 / 30` pada paparan Masa bermain) sekarang mencerminkan had serentak khas Pencapaian.

## [0.1.5] – 2026-12-13

### Dibaiki
- Mengklik **Mula** selagi berada di ringkasan **🏆 Pencapaian** sekarang terus memulakan mod Pencapaian (bukan berpindah kembali ke Masa bermain), dan label butangnya menyesuaikan automatik (**▶ Mula (Masa bermain)** / **▶ Mula (Pencapaian)**).
- Menambah pratonton terus dalam teks biasa di **Tetapan → Kelajuan pencapaian**, jadi `Max. per game (0 = all)` vs. `Delay (sec.)` terus jelas sekali lihat.
- Idle masa bermain dengan pencapaian aktif sekarang tidak lagi bertanya tentang statistik untuk permainan tanpa pencapaian berbaki, dan pencapaian yang dilindungi pelayan tidak lagi membuat permainan selamanya belum selesai.

## [0.1.4] – 2026-12-13

### Ditambah
- **Ringkasan Pencapaian** yang lengkap di sebelah ringkasan masa bermain, terus bertukar di tab Ringkasan (**⏱ Masa bermain** | **🏆 Pencapaian**):
  - Memaparkan setiap tajuk di pustaka anda – permainan yang berjalan dahulu, kemudian permainan dengan pencapaian yang belum terbuka (paling dekat ke 100 % dahulu), permainan selesai (100 %), permainan tanpa pencapaian, tajuk yang dikecualikan, dan yang ditapis – dengan `unlocked / total`, bar kemajuan per permainan, dan status.
  - Bar kemajuan pencapaian keseluruhan untuk semua permainan dikira yang mempunyai pencapaian, memaparkan permainan selesai mahupun jumlah pencapaian `unlocked / total`.
  - Pemuatan automatik jumlah pencapaian di latar belakang untuk seluruh pustaka anda melalui API kumpulan Steam (`IPlayerService/GetTopAchievementsForGames/v1/`), ditambah kemas kini jadual dan kemajuan terus setiap kali sebuah pencapaian terbuka.
- **Paparkan senarai** sekarang menyesuaikan dengan mod ringkasan yang aktif (memaparkan baris gilir masa bermain atau permainan dengan pencapaian yang belum terbuka beserta jumlah bakinya).

### Diubah
- **🏆 Hanya pencapaian** automatik melepasi permainan yang pencapaiannya sudah 100 % (dan permainan dengan 0 pencapaian) tanpa memulakan worker yang tidak perlu, mendahulukan permainan yang paling dekat ke 100 %, dan mengalihkan ringkasan ke **🏆 Pencapaian**.

## [0.1.3] – 2026-12-13

### Ditambah
- Tetapan kelajuan pencapaian (untuk **Hanya pencapaian** mahupun idle masa bermain):
  - **Maks. per permainan** (`--achievements-max`, `0 = all`): mengehadkan berapa pencapaian yang dibuka per permainan dalam satu pusingan. Permainan dengan baki pencapaian terkunci tidak ditandakan selesai di `achievements_done.json`, jadi pusingan berikutnya disambung dengan kemas.
  - **Jeda (saat)** (`--achievements-delay`, `0 = instant`): menunggu sejumlah saat yang boleh ditetapkan di antara setiap pencapaian yang dibuka, dan memanggil `StoreStats()` selepas setiap pembukaan, jadi Steam mencatat masa yang berbeza-beza sementara Hentikan tetap terus bertindak balas.
- **Folder data** bersama yang boleh dipilih di Tetapan (lalai: `Documents\Steam Idle Automation` – digunakan bersama oleh versi dipasang, `.exe` portable, dan versi daripada kod sumber), boleh ditukar antara **Dokumen (digunakan bersama)**, **Di sebelah program (mudah alih)**, **AppData**, dan **Folder sendiri…** dengan butang **Layari…** dan **Buka**. Fail `config.json` / `done.json` / `achievements_done.json` yang sudah ada diimport automatik semasa mula pertama kali tanpa memadam asalnya.

### Diubah
- Tab Tetapan sekarang boleh ditatal, jadi Simpan dan Tetap semula tetap boleh dicapai pada skrin yang lebih kecil atau dengan penskalaan DPI Windows yang tinggi.

## [0.1.2] – 2026-12-13

### Dibaiki
- Pencapaian sekarang berfungsi dengan salinan `steam_api64.dll` SDK 1.35–1.49 yang tidak mengeksport `SteamAPI_SteamUserStats_v011` atau `SteamUserStats()`: pembungkusnya sekarang mengambil `ISteamUserStats` melalui `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` menggunakan versi ABI yang tepat, yang dikesan daripada eksport DLL-nya (mencegah ketidakserasian vtable).
- `load_stats()` sekarang menunggu hingga status pencapaian pengguna benar-benar diterima daripada Steam (bukan hanya jumlah di skema), mengulangi `StoreStats()` satu kali selepas memproses callback jika perlu, dan melepasi DLL lama sebelum 1.24 tanpa eksport pencapaian datar selama carian DLL automatik.

## [0.1.1] – 2026-12-13

### Dibaiki
- Workflow keluaran Windows sekarang menjalankan ujian pendek fail program melalui `python packaging/build.py --smoke-test` (`subprocess.run`), bukan PowerShell, yang memastikan `.exe` portable dan `.exe` Setup dimuat naik dengan boleh dipercayai ke GitHub Releases.

## [0.1.0] – 2026-12-13

### Ditambah
- Pembaca pustaka klien Steam setempat (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf`, dan `userdata/<id>/config/localconfig.vdf`): menemui lesen percuma, permainan yang sedikit atau belum dimainkan, serta aplikasi/alat yang dimiliki yang tidak disebut Steam Web API, beserta masa bermain setempat yang sebenarnya dan tanda pencapaiannya.
- Fail program Windows siap guna – tidak perlu memasang Python:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): satu `.exe` berdikari yang menyimpan tetapan, kemajuan, dan log tepat di sebelahnya sendiri.
  - **Pemasang** (`SteamIdleAutomation-v0.1.0-setup.exe`): pemasang Inno Setup dengan entri menu Start, pintasan desktop pilihan, pemadam pemasangan, dan penyimpanan data pengguna yang kemas di `%APPDATA%\Steam Idle Automation`.
- Carian `steam_api64.dll` automatik daripada permainan Steam yang dipasang (mengutamakan DLL 64-bit modern dengan sokongan pencapaian; DLL yang diletakkan manual di sebelah program tetap didahulukan).
- Ikon aplikasi (`assets/icon.ico`), skrip build setempat (`packaging/build.py`), dan build keluaran Windows automatik di GitHub Actions.

### Diubah
- Fail program yang dikemas menjalankan worker latar belakang melalui `--worker`, bukan `python -m steam_idle.worker`.
- Ringkasan pustaka dalam log sekarang mengira semua aplikasi dan alat yang dijumpai secara setempat, bukan hanya yang dipasang.

## [0.0.9] – 2026-12-13

### Ditambah
- Lebih banyak sumber: lesen percuma (`include_free_sub`), tajuk yang belum disemak Valve, setiap aplikasi/alat/perisian yang dipasang dalam folder pustaka Steam mana pun, dan AppID anda sendiri.
- Filter di ringkasan: Permainan, Percuma, Aplikasi & alat, AppID sendiri, ditambah carian nama. Hanya tajuk yang terlepas filter yang di-idle.
- Butang 🔄 Muat semula; pustaka dimuatkan automatik apabila tetingkap terbuka.

### Diubah
- Ringkasan selalu memaparkan seluruh pustaka: jenis, jam (dimainkan / sasaran), kemajuan dalam peratus, dan status (berjalan, menunggu, berbaki, selesai, dikecualikan, ditapis) untuk setiap tajuk. Tajuk yang berjalan disenaraikan lebih dahulu.
- Bar kemajuan keseluruhan sekarang merangkumi seluruh pustaka (tajuk yang dikecualikan dan ditapis tidak dikira).

### Dibaiki
- Mesej ralat semasa memuatkan pustaka boleh membuat tetingkap ranap, bukan dipaparkan.

## [0.0.8] – 2026-12-13

### Ditambah
- Butang “🏆 Hanya pencapaian”: membuka semua pencapaian daripada setiap permainan yang mempunyai, tanpa meng-idle masa bermain. Setiap permainan hanya terbuka beberapa saat, hingga jumlah yang ditetapkan pada masa yang sama. Senarai pengecualian tetap berlaku; permainan tanpa pencapaian dilangkau.
- Fail kemajuan berasingan `achievements_done.json`; senarai selesai memaparkan pencapaian yang dibuka per permainan, dan log memaparkan jumlahnya untuk pusingan itu.
- Pilihan worker `--achievements-only`.

## [0.0.7] – 2026-12-13

### Diubah
- “Langkau permainan di atas” sekarang menjadi **sasaran masa bermain**: setiap permainan hanya berjalan hingga sedikit melepasi sasaran (+6 minit sandaran), contohnya sudah dimainkan 12.5 jam dan sasaran 13 jam → berjalan 0.6 jam. “Jam per permainan” sekarang menjadi had atas untuk satu pusingan.
- Baris gilir mula dengan permainan yang paling dekat ke sasaran. Paparan senarai menunjukkan berapa lama setiap permainan akan berjalan, dan anggaran baki masa menggunakan masa berjalan setiap permainan sendiri.
- Permainan yang terpotong oleh had atas tidak ditandakan selesai, jadi pusingan berikutnya meneruskannya.

## [0.0.6] – 2026-12-13

### Ditambah
- Ringkasan terus: jadual permainan yang berjalan dengan status, masa berjalan, baki masa, dan bar kemajuan; kad untuk berjalan, menunggu, selesai, dan jumlah baki masa; bar kemajuan keseluruhan; senarai “Berikutnya” dan “Selesai di pusingan ini”.
- Reka bentuk gelap modern dengan tab (Ringkasan, Tetapan, Log).

### Diubah
- Tetapan dikelompokkan dan dijelaskan; kotak AppID ujian ditandakan jelas hanya untuk butang Ujian, dan ringkasan mengatakan bahawa Mula memuatkan seluruh pustaka automatik.

## [0.0.5] – 2026-12-13

### Ditambah
- Antara muka grafik (`start.bat`): kotak untuk kunci API (disembunyikan), SteamID64, jam per permainan, permainan pada masa yang sama, had masa bermain, senarai pengecualian, pencapaian, dan bahasa; butang Ujian, Paparkan senarai, Mula, Hentikan, dan Tetap semula senarai selesai; log terus dan baris status.
- Pemuatan pustaka melalui `IPlayerService/GetOwnedGames` termasuk permainan free-to-play yang pernah dimainkan, dengan mesej jelas untuk kunci yang salah atau profil peribadi.
- Baris gilir dengan hingga 32 permainan serentak, yang melepasi permainan selesai, dikecualikan, dan sudah lama dimainkan; kemajuan disimpan di `done.json`, tetapan di `config.json`.
- Anggaran tempoh jumlah pada paparan senarai.
- Semua permainan ditutup dengan bersih semasa Hentikan diklik dan apabila tetingkap ditutup.
- Fail log `steam_idle.log` (antara muka) dan `test_worker.log` (skrip ujian).

## [0.0.4] – 2026-12-13

### Ditambah
- Worker latar belakang `steam_idle.worker`: mendaftar ke Steam dengan AppID sebuah permainan melalui `steam_api64.dll` (ctypes), berjalan selama masa yang ditentukan, dan menutup diri dengan bersih.
- Sokongan untuk pelbagai versi SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 dan pengakses lama; `RequestCurrentStats` pilihan).
- Pembukaan semua pencapaian secara pilihan (`--achievements`, mati secara lalai).
- Berhenti melalui fail penghenti, pengawas proses induk, atau Ctrl+C.
- `test_worker.bat`: ujian klik berganda dengan AppID 480 (Spacewar) selama 2 minit.
- Ujian automatik dengan pustaka Steam tiruan dan workflow ujian.

## [0.0.3] – 2026-12-13

### Dibaiki
- Workflow keluaran sekarang mengambil kodnya dengan git biasa, kerana `actions/checkout` tidak menyokong repositori SHA-256.

## [0.0.2] – 2026-12-13

### Ditambah
- Kerangka projek: README, lesen MIT, `.gitignore`, log perubahan.
- Workflow keluaran dan pakej automatik (GitHub Actions).
- Panduan pemasangan dan peta jalan.
- Terjemahan README dan log perubahan ke 16 bahasa (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Ditambah
- Commit awal: repositori dengan READMEnya.
