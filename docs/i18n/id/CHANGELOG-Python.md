# Catatan perubahan – Steam Idle Automation (Aplikasi desktop)

> 🌍 [English](../../CHANGELOG-Python.md) · Bahasa Indonesia

Versi yang tidak ada di sini tidak berisi perubahan pada program ini.

## [4.1.4] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Ditambahkan – Demo tetap di luar dan punya kotak centang sendiri
- **Aplikasi, alat, dan demo terpisah:** di semua tempat yang dulu dipilih bersama, kini masing-masing punya kotak sendiri. Demo mati secara bawaan, dan catatan kecil muncul saat ada yang menyalakannya.
- **Pemeriksaan sungguhan:** data Steam sendiri yang menentukan mana demo, bukan namanya. Selama demo mati, tidak ada yang mendapat waktu bermain, bagaimanapun cara menjalankannya. Judul yang tidak dijelaskan Steam juga menunggu, dan kamu melihat jumlahnya.
- **Paket gratis:** setiap paket diperiksa apakah demo sebelum ditambahkan.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Diperbaiki – Program tidak lagi macet
- **Tidak ada lagi kemacetan:** sejak v4.0.0, simpul hidup dan pemuatan gambar game bisa saling menunggu selamanya. Jendela membeku, prosesor bekerja hampir 100 %, dan aplikasi ponsel mengira PC sedang offline. Kini tidak ada yang saling menunggu.
- **Simpul dimatikan karena ini?** Sekarang bisa dinyalakan lagi.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Ditambahkan – Beli kartu yang kurang: selesaikan set yang sudah dimulai dan lihat hasilnya untuk level Steam Anda
- **Selesaikan dulu yang sudah dimulai:** daftar kini hanya menampilkan yang masih kurang untuk lencana berikutnya dari tiap set, jadi 22 kartu per set tinggal segenggam. Hitungan sampai level lencana yang dipilih hanya satu ketukan jauhnya.
- **Urutkan sesuka Anda:** kartu kurang paling sedikit, termurah, paling sering dimainkan, atau menurut nama, sekarang juga di ponsel.
- **Hasilnya:** halaman ini menyebutkan berapa lencana, dan kira-kira berapa uang, yang dibutuhkan level Steam berikutnya, serta berapa XP dari semua set terbuka bersama-sama. Set yang sudah lengkap dan kartu yang masih bisa jatuh gratis dihitung terpisah.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Ditambahkan – Simpul hidup di ikhtisar
- **Sekali lihat langsung tahu apa yang berjalan:** setiap game yang berjalan adalah titik cahaya yang menyusuri kawat baja, oranye untuk jam main dan biru untuk pencapaian. Titik hijau ikut bergerak selama paket gratis ditambahkan. Selama ada yang berjalan, simpulnya sendiri berayun di ruang; jika tidak ada, ia diam seperti baja dingin dan tidak memakai daya komputasi.
- **Kabar baru sebagai cahaya:** setiap pencapaian baru mengirim cincin cahaya biru melewati seluruh simpul, setiap paket gratis baru cincin hijau.
- **Terserah kamu:** di setelan bagian “Desain”, simpul bisa bergerak, diam, atau dimatikan. Di jendela kecil ia pindah ke kotak “Sedang berjalan”, jadi daftar tidak kehilangan satu baris pun.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Diperbaiki – Beli kartu yang kurang: PC membaca harga semua set
- **Semuanya, bukan hanya sepuluh yang pertama:** PC kini membaca harga semua set yang cocok sedikit demi sedikit, baik ponsel terbuka maupun tidak. PC bertanya cukup pelan untuk Steam, jadi daftar yang panjang memerlukan beberapa jam. Setelah dimulai ulang, PC melanjutkan dari tempat terakhir.
- **Harga lama tetap terlihat beserta tanggalnya:** dulu harga itu hilang setelah enam jam dan kembali menjadi “harga tidak diketahui”. Keranjang tetap tidak pernah diisi berdasarkan harga lama; PC bertanya lagi ke Steam terlebih dahulu.
- **Kemajuannya terlihat:** PC dan ponsel menampilkan misalnya “120 dari 507” dan mengatakan mengapa suatu harga belum ada.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Diperbaiki – Jendela tetap terjangkau saat monitor dimatikan dan dinyalakan
- **Kembali ke tempatnya:** saat monitor dimatikan atau dinyalakan, Windows melempar jendela ke sana kemari. Sekitar tiga detik setelah semuanya tenang, program mengembalikannya ke tempat semula, di monitor yang sama.
- **Bilah judul tetap di layar:** beberapa halaman membuat jendela lebih tinggi dari monitor, dan jendela itu tumbuh ke atas sampai bilah judul tidak terjangkau lagi. Kini tidak ada halaman yang bisa melakukannya.
- **F11 yang ditahan dihitung sekali:** dulu tombol itu berganti hingga 31 kali per detik antara layar penuh dan jendela, dan bilah tugas ikut berkedip.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Ditambahkan – Dua belas hal kecil dari jendela lama kembali
- **Bertanya sebelum menghapus:** “Hapus profil login” kini bertanya dulu. Dan kalau kamu menghapus katalog Steam, pertanyaannya memberi tahu bahwa memuatnya lagi butuh sekitar setengah jam.
- **Tidak diam lagi:** kalau pengaturan tidak bisa disimpan, sebuah pesan tetap tampil sampai berhasil, dan program mencoba lagi setiap menit. Log kini mencatat kapan sebuah proses masuk siaga dan mengapa start masih menunggu harga atau waktu tamat.
- **Free Packages:** matikan “Pakai pencarian toko Steam” di bawah “Jenis”, maka hanya daftar SteamDB yang kamu tempel yang dikerjakan. Di bawah daftar terlihat baris mana yang ada di layar.
- **Penjelasan dan satu tombol:** petunjuk kembali ada di tombol mulai, di cadangan, di pencarian toko, dan di atas ikon tray. Tombol Delete mengeluarkan game dari daftar main, dan log kembali mencatat lebih banyak perubahan.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Ditambahkan – Anda menentukan berapa paket acak yang diuji setelah penolakan
- **Paket acak yang diuji setelah penolakan:** setelah penolakan, 1, 2, 3, 5, atau 10 paket acak menentukan, atau sebanyak yang diperlukan sampai satu berhasil. Nilai awalnya 2. Ada di pengaturan paket gratis.
- **Satu pengaturan menggantikan tiga:** “Sampai satu berhasil” juga terus mencoba selama jeda, dengan jarak makin lama dari 1 sampai 10 menit dan selalu dengan paket lain. Ini menggantikan tes lama selama jeda, jaraknya, dan lewati otomatis setelah kegagalan.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Diperbaiki – Satu paket yang ditolak tidak lagi menahan semua paket gratis lainnya
- **Antrean bergerak lagi:** jika Steam menolak sebuah paket, program menanyakan alasannya sekali lagi, sampai di halaman login, dan mengiranya sebagai batas aktivasi Steam. Kini jawaban pertama Steam yang dipakai. Setelah penolakan, dua paket acak menentukan: jika satu lolos, hanya paket yang ditolak yang disisihkan; jika tidak, program berhenti sejenak. Setiap pemeriksaan mengambil paket yang berbeda.
- **Kata-kata asli Steam kembali:** paket menampilkan apa yang benar-benar dikatakan Steam. Jika produk dasarnya belum dimiliki, paket langsung pindah ke daftar yang dilewati, tanpa jeda.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Diperbaiki – Layar penuh punya jalan keluar yang terlihat, dan start kedua tidak membuka program kedua
- **Pintu dengan gagang:** setelah F11, tombol maksimalkan hanya berganti antara layar penuh dan jendela maksimal. Kini bilah judul menampilkan “Keluar dari layar penuh”. Esc, klik ganda, tombol maksimalkan, dan menarik bilah judul juga membawa keluar, kembali ke ukuran sebelumnya.
- **Satu sudah cukup:** kalau program sudah berjalan, start berikutnya memunculkan jendelanya ke depan, bukan membuka program kedua yang menjalankan game yang sama sekali lagi. Kalau program itu sedang ditutup, yang baru menunggu. Log kini mencatat siapa yang memulainya dan bagaimana jendela berubah.
- **Tidak menyusut lagi:** jendela yang ditutup saat dimaksimalkan kehilangan sekitar 16 piksel setiap kali program dimulai. Kini ukurannya tetap.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Diubah – Setiap daftar memenuhi jendela, berapa pun ukurannya
- **Tidak ada lagi lahan kosong:** setiap daftar besar kini mencapai tepi bawah, di Waktu bermain, Pencapaian, Free Packages, dan semua halaman lain, pada setiap ukuran jendela. Sebelumnya halaman terpenuh menentukan tinggi yang lain, dan ruang di bawahnya terbengkalai.
- **Zoom tetap di dalam bingkai:** lebih besar atau lebih kecil hanya mengubah baris, teks, dan gambar. Bingkai daftar tidak bergerak. Baris tetap tidak pernah terpotong.
- **Berkurang tiga opsi:** tinggi yang sama, daftar mana yang berbagi tinggi, dan jumlah baris tetap sudah dihapus. Nilai lama di pengaturanmu tidak berpengaruh lagi.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Diperbaiki – Pembaruan senyap mempertahankan pintasan desktop, Setup yang gagal mengatakannya
- **Desktop kamu tetap seperti adanya:** saat Setup Windows berjalan tanpa jendela, misalnya dari skrip atau pengelola paket, pembaruan tidak lagi menghapus pintasan desktop. Pintasan yang kamu hapus sendiri juga tidak muncul lagi. Pembaruan dari dalam program tidak pernah punya masalah ini.
- **Gagal disebut gagal:** jika pemasangan tidak berhasil, Setup Windows tanpa jendela kini berakhir dengan kode kesalahan, bukan melaporkan keberhasilan. Jendela Setup di Linux melakukan hal yang sama.

- **Tes:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Ditambahkan – Dadu font: font lain setiap beberapa menit, jam, hari, minggu, atau bulan
- **Kejutan terjadwal:** dengan “Ganti font secara acak” di “Font”, jendela mengundi font baru setiap 20 menit, setiap 3 hari, atau sebulan sekali, terserah kamu. Awalnya fitur ini mati.
- **Aturannya darimu:** pilih font mana yang ikut (bawaan, favorit, yang ada di PC ini, atau semua), jenisnya, dan apakah semuanya berganti, hanya judul, atau tiap bagian sendiri-sendiri. Tidak ada font yang muncul dua kali sebelum semua kebagian giliran.
- **Selalu ada jalan pulang:** “Kembalikan font saya” di pemberitahuan, di menu tray, atau Ctrl+Shift+F langsung mengembalikan font milikmu. Tombol-tombol itu selalu ditulis dengan font biasa, bahkan kalau dadunya mendapat hieroglif.
- **Tidak mengganggu:** hanya font yang bisa menulis bahasamu yang ikut, tidak ada yang diunduh dari internet, dan pergantian menunggu selama kamu mengetik, menggulir, atau menjawab pertanyaan. Idling sama sekali tidak terpengaruh.
- **Coba font dengan teksmu sendiri:** di “Font”, teks ujimu bisa tampil di setiap baris daftar (“Juga di daftar”), dengan contoh siap pakai untuk huruf dan karakter yang mirip seperti 0 dan O. Beri bintang pada yang terbaik.
- **Halaman tersendiri:** pengaturan sekarang diakhiri dengan “Font” dan di bawahnya “Bahasa”. Bahasa diambil dan dihapus langsung di sana, tanpa jendela lain, dan dialek akan punya daftar sendiri.

- **Tes:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Ditambahkan – Bahasa dan font hanya bergantung pada foldernya
- **Taruh, dan langsung ada:** taruh file bahasa di `languages` atau font di `fonts`, dan kamu bisa memilihnya setelah program dimulai lagi. Hapus, dan ia hilang. Tidak ada lagi yang perlu diubah.
- **Ada yang kurang bukan masalah:** yang rusak atau tidak ada dilewati tanpa sepatah kata, hanya log yang mencatatnya. Kalau bahasa yang dipilih tidak ada, program memakai bahasa Inggris, kalau tidak ada juga bahasa apa pun yang ditemukan; kalau font tidak ada, dipakai font standar. Program bahkan tetap mulai saat kedua folder kosong.
- **Setiap file menjelaskan dirinya sendiri:** file bahasa menyebut nama, arah tulisan, dan format angkanya. Daftar pusatnya sudah tidak ada, jadi satu file tidak bisa menjatuhkan yang lain.
- **File milikmu tetap ada:** Setup, pembaruan, dan pengunduhan tidak menyentuhnya. Kalau kamu mengubah file bahasa dari program, versimu disimpan di folder data sebelum pembaruan menggantinya.
- **Langsung ke folder:** “Kelola bahasa” punya tombol baru “Buka folder”. Bahasa sekarang urut abjad, dengan bahasa Inggris paling atas.

- **Tes:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Ditambahkan – Ekstensi browser: nilai pasar di halaman Steam
- **Berapa nilai barangmu:** di pencarian pasar dan di inventarismu, tanda kecil pada setiap item menunjukkan berapa yang kamu terima setelah biaya dan berapa banyak yang kamu punya. Nilainya diambil dari yang sudah diketahui program, jadi halaman penuh pun tidak menambah satu permintaan pun ke Steam. "≈" berarti nilai perkiraan dari daftar seluruh pasar.
- **Item yang halamannya terbuka:** harga, yang kamu terima setelah biaya, jumlah yang kamu punya, perubahan selama 30 hari dan setahun, kisaran setahun terakhir, dan penjualan 24 jam terakhir.
- **Inventarismu:** halaman inventaris menunjukkan berapa item yang kamu punya dan berapa hasilnya setelah biaya.
- **Lencana:** di halaman lencana, satu klik mengambil biaya kartu yang kurang untuk level berikutnya dan untuk level tertinggi. Tombol berikutnya membuka halaman pembelian milik Steam sendiri, berisi kartu-kartu itu.
- **Hanya melihat:** ekstensi tidak pernah membeli, menjual, atau mengonfirmasi apa pun, itu kamu lakukan sendiri di Steam. Setiap bagian bisa dimatikan, dan kamu memilih jumlah mana yang tampil pada tanda dan mulai dari jumlah berapa tanda itu muncul.

- **Tes:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Diperbaiki – Bahasa tetap ada, mod di drive yang dicabut tidak hilang, program mulai dengan andal
- **File bahasa yang rusak menepi:** program lalu mengambil bahasa baik berikutnya, tidak menampilkan celah. Satu unduhan yang gagal tidak lagi menahan yang lain, sebuah kesalahan dilaporkan sekali dan tidak berulang-ulang, dan menghapus bahasa yang sedang tampil di layar tidak lagi membuat jendela crash.
- **“Program untuk game-gamemu” tidak lagi macet:** satu program yang tidak mau mulai tidak lagi menghentikan yang lain, dan program yang baru menutup dimulai lagi untuk game berikutnya. Riwayat yang dikosongkan tetap kosong. Di Linux, pintasan dan skrip sederhana juga bisa mulai.
- **Drive yang dicabut bukan berarti lenyap:** “Mod Workshop” tidak lagi melaporkan mod-mu hilang hanya karena sebuah drive tidak ada. Satu mod yang tidak muat atau tidak bisa dibaca tidak lagi mengakhiri penyalinan sisanya.
- **“Font” tidak melupakan apa pun:** font dengan apostrof di namanya berfungsi, font di drive yang dicabut tetap terpilih, dan disk yang penuh tidak lagi menghilangkan daftar font yang sudah dimuat.
- **File yang sedang dipakai hanya sedang dipakai:** kalau “Tumpukan memalukan”, “Buku harian bermain”, “Unduhan Steam”, atau riwayat bermain sesaat tidak bisa membaca file-nya, cadangan yang lebih lama tidak lagi dipasang sebagai gantinya. Di Windows, jendela lebih jarang menunggu saat sesuatu sedang disimpan.

- **Tes:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Ditambahkan – Pilih font-mu: 60 disertakan, lebih dari 1.800 lagi sesuai permintaan
- **Setiap bagian dengan font-nya sendiri:** di “Tampilan” → “Font” kamu memilih dengan apa teks, judul, daftar, dan kode ditulis. Jendelanya langsung berubah, dan satu klik mengembalikan font yang biasa.
- **Daftar yang sanggup menghadapi ribuan:** setiap nama ditulis dengan font-nya sendiri, bahkan sebelum kamu memuatnya. Cari dan saring menurut jenis, asal, dan aksara, dan coba kalimatmu sendiri dalam ukuran apa pun.
- **Muat hanya yang kamu suka:** 60 keluarga font datang bersama program. Lebih dari 1.800 font gratis dari Google Fonts bisa dimuat satu per satu dengan “Muat”, selalu diperiksa dan dengan lisensinya.
- **Koleksimu sendiri:** dengan “Folder sendiri” kamu menunjukkan folder font-mu kepada program. Folder itu hanya dibaca, tidak ada yang diubah atau disalin di dalamnya.
- **Tidak ada kotak kosong:** apa yang tidak bisa ditulis sebuah font, seperti Arab, Hindi, atau Jepang, ditulis oleh font lain yang cocok. Untuk 19 aksara, font Noto kecil ikut serta kalau-kalau sistemmu tidak punya.

- **Tes:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Diperbaiki – Catatan tidak pernah ditimpa, dan tidak ada launcher yang kehilangan gamenya
- **Tidak ada yang menimpa catatanmu:** sebelum “Catatan game” menyimpan, ia melihat apa yang sekarang ada di file. Kalau PC lain atau HP-mu sudah mengubah catatan itu sementara waktu, program mengatakannya dan teksmu tetap ada di jendela.
- **Tertutup berarti tersimpan:** jendela sebuah catatan baru menutup setelah catatannya benar-benar tersimpan. File yang sesaat sedang dipakai atau akun Steam lain tidak lagi membuatmu kehilangan teks, dan teksnya tidak pernah berakhir di akun yang salah.
- **Pengingat menghitung dengan benar:** mode tidur dan jam yang diubah tidak lagi merusak waktu bermain, dan catatan yang kamu tulis ulang ditampilkan lagi.
- **Satu file rusak tidak menghentikan siapa pun:** kalau sebuah launcher punya file yang tidak bisa dibaca, “Game dari toko lain” tetap menampilkan semuanya dari file lainnya dan mempertahankan sisanya dari terakhir kali. Sampai sekarang semua game dari launcher itu bisa hilang.
- **Hanya kabar baru yang jadi kabar:** launcher yang dibaca untuk pertama kali, cara membandingkan yang lain, atau PC kedua dengan folder yang sama tidak lagi membawa pesan tentang game yang sudah kamu punya bertahun-tahun.
- **Tersembunyi tetap tersembunyi:** game tersembunyi tidak lagi muncul di “Game dari toko lain” kalau hanya berasal dari pustaka keluarga atau pustakamu masih dimuat. Jam ditampilkan dengan satu angka di belakang koma, jadi setengah jam bukan lagi “0 jam”.

- **Tes:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Diperbaiki – Steam Cloud benar-benar disalin, dan jumlah pemain tahu apa yang biasa
- **Salinan benar-benar datang sendiri:** siapa pun yang membuka “Save game di Steam Cloud” setiap beberapa hari terus-menerus menunda penyalinan otomatis. Dan setelah kesalahan, penghentian, atau program ditutup, penyalinan sekarang berlanjut setelah beberapa jam atau saat mulai berikutnya, bukan baru berhari-hari kemudian.
- **Satu halaman rusak tidak menghentikan siapa pun:** kalau Steam tidak bisa menampilkan file sebuah game, semua yang lain tetap disalin. Dan kalau Steam merombak halamannya, program tidak lagi mengaku punya salinan lengkap.
- **Dua akun, dua folder:** kalau dua akun di satu PC memiliki game yang sama, masing-masing mendapat folder sendiri. Sampai sekarang yang satu bisa mendorong save game yang lain keluar dari versi-versi lama.
- **Nama aneh, folder dalam:** file dengan umlaut atau spasi di alamatnya sampai dengan selamat, begitu juga jalur yang sangat panjang di Windows.
- **Tidak ada penantian tanpa akhir:** drive jaringan yang tidak pernah menjawab tidak lagi membuat PC tetap menyala. Dan game yang kamu buka selagi Steam masih ditanya sekarang menampilkan file-nya, bukan daftar kosong.
- **“Jumlah pemain” belajar bahkan kalau jarang memeriksa:** dengan pemeriksaan setiap lima hari atau lebih jarang, jumlah yang biasa tidak pernah diketahui. Game tanpa jawaban tidak lagi menahan semua yang lain, dan game yang bangun dari nol berdiri di paling atas.
- **Mati berarti mati:** kalau kamu mematikan “Jumlah pemain” di tengah pemeriksaan, pemeriksaannya langsung berakhir. Pustaka besar tidak lagi menghentikan jendela saat menyimpan, dan tidak ada yang hilang saat kamu keluar.

- **Tes:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Diperbaiki – Opsi peluncuran tetap utuh, kata sandi tetap tersembunyi, dan tidak ada DLC yang terlewat
- **Kata sandi tetap di PC:** “Opsi peluncuran” sekarang juga menyembunyikannya dari HP kalau kata sandi itu ada di dalam tanda kutip tunggal, setelah titik koma, atau di dalam alamat web.
- **Menambahkan hanya menambah yang kurang:** templat dengan `-novid -nojoy` tidak lagi menaruh `-novid` dua kali di sana. Variabel seperti `PROTON_LOG=1` tetap di paling depan, kalau tidak gamenya tidak akan mulai.
- **Tidak ada yang terhapus karena keliru:** kalau kamu mengedit beberapa game dengan opsi peluncuran yang berbeda dan menekan OK di baris kosong, semuanya tetap seperti semula. Membuang sesuatu tidak lagi menyentuh game yang tidak pernah memilikinya.
- **Langsung siap:** opsi peluncuran juga terbuka sebelum pustakamu dimuat. Apa yang kamu ubah di Steam sendiri disadari bahkan selagi perubahan lain masih menunggu.
- **“DLC game-gamemu” di server:** tanpa jendela, halaman itu selalu bilang tidak ada koneksi ke Steam. Sekarang DLC-mu juga ditampilkan di sana.
- **Setiap DLC dihitung:** game dengan lebih dari 500 DLC dulu terpotong, Train Simulator punya hampir 900. Dan dengan ribuan diskon, jendela tidak lagi diam berdetik-detik.
- **Tidak ada alarm palsu:** kalau kamu mengganti negara toko, tidak lagi setiap DLC dilaporkan sebagai diskon baru. Opsi yang kamu ubah di tengah pemeriksaan tidak lagi dilupakan.

- **Tes:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Diperbaiki – Idle selalu kembali setelah unduhan, dan “Hentikan semuanya” menjangkau setiap pertanyaan ke Steam
- **Memberi jalan selalu berakhir:** kalau sebuah folder Steam berhenti menjawab, misalnya drive jaringan yang dimatikan, idle bisa dijeda selamanya. Sekarang waktu terlama yang kamu atur selalu berlaku.
- **“Unduhan Steam” lebih sedikit melewatkan:** pembaruan kecil yang mulai dan selesai di antara dua pemeriksaan sekarang muncul di daftar. Game yang kamu abaikan tetap dihitung saat program memeriksa apakah Steam sibuk, dan jam yang dimundurkan tidak lagi mengacaukan kecepatannya.
- **Opsi langsung berlaku:** mematikan pengawasan juga mengakhiri pemberian jalan dan tidak lagi membuat PC tetap menyala. Lama penyimpanan daftar langsung berlaku, dan “Periksa sekarang” menampilkan hasilnya bahkan selagi pengawasan mati.
- **“Hentikan semuanya” menjangkau semuanya:** sekarang juga menghentikan pertanyaan untuk “Tidak dijual lagi”. Mengubah opsi lain tidak lagi memulai kembali pertanyaan untuk level Steam-mu. Selagi kamu berganti akun atau offline, toko dibiarkan tenang.
- **“Tidak dijual lagi” lebih jarang bertanya:** kalau toko melewatkan sebuah game dalam jawabannya, game itu ditanyakan lagi paling cepat setelah satu jam, bukan setiap 30 detik. Toko yang hanya mengenal beberapa game-mu tidak lagi dikira sudah berubah.
- **Catatan tetap ada:** kalau sebuah game sebentar hilang dari pustakamu, hari lenyapnya dari toko disimpan selama 90 hari.

- **Tes:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Diperbaiki – “Lemari piala” terisi tanpa mode pencapaian, dan “Tumpukan memalukan” tahu lajumu yang sebenarnya
- **“Lemari piala” tidak lagi kosong terus:** dulu ia hanya mengenal game yang pencapaiannya sudah dihitung mode pencapaian. Sekarang ia menanyakan setiap game, dan game yang baru-baru ini kamu mainkan ditanyakan lagi di setiap pemeriksaan.
- **Yang pertama juga dihitung:** pencapaian pertama sebuah game, dan semua yang ada di game yang baru kamu mulai, sekarang muncul di antara yang terbaru dan di pesan. Sebelumnya hanya game yang sudah punya satu pencapaian.
- **Lebih sedikit alarm palsu:** satu game yang tidak dijawab Steam tidak lagi membuat profilmu terlihat privat. Pustaka kosong tidak lagi mengosongkan lemari, dan game dengan lima puluh pencapaian di 0,0 % tidak lagi menyembunyikan yang lainnya.
- **“Hentikan semuanya” tetap berlaku:** mengubah sebuah opsi tidak lagi memulai kembali pertanyaan ke Steam. Apa yang sudah dibaca sebelum dihentikan tetap dilaporkan.
- **“Tumpukan memalukan” memisahkan akun:** kalau kamu mengganti SteamID selagi daftar dibaca, jam dari satu akun tidak lagi berakhir di catatan akun lainnya.
- **Laju yang lebih jujur:** apa yang kamu mainkan di Steam Deck atau PC lain sekarang dihitung untuk “Tumpukan memalukan”. Game yang baru disertakan langsung mendapat waktu tamatnya, dan waktu yang kamu ketik selagi daftar dibaca tidak lagi hilang.

- **Tes:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Diperbaiki – “Kosongkan ruang” dan “Buku harian bermain” mengatakan hal yang sama, dan tidak ada yang pergi tanpa pertanyaan
- **Jam sungguhan yang sama di mana-mana:** “Kosongkan ruang”, “Buku harian bermain”, dan “Main apa hari ini?” sekarang mengurangi idle dengan cara yang sama. Game yang di-idle sejak pustaka dimuat dulu punya terlalu sedikit jam sungguhan, atau terlihat seperti baru saja dimainkan.
- **Dimainkan dulu, di-idle kemudian:** Steam hanya menyimpan tanggal terakhir. “Kosongkan ruang” sekarang bertanya ke buku harian kapan kamu benar-benar bermain, jadi game seperti itu tidak lagi disarankan sebagai tidak tersentuh.
- **Selalu ada pertanyaan dulu:** kedua daftar game terpasang sekarang bertanya sebelum mengirim apa pun ke Steam, bahkan kalau ada cadangan. Cadangan save game yang tidak lengkap tidak lagi dianggap cadangan. Steam sendiri tetap bertanya sesudahnya.
- **“Hentikan semuanya” tetap berlaku:** halaman yang terbuka di HP tidak lagi langsung memulai pembacaan lagi. Daftar yang lebih lama dari sepuluh menit dibaca lagi saat kamu melihatnya, dan pustaka yang dikenal Steam dengan dua nama dihitung satu kali.
- **Buku harian** menemukan akunmu bahkan kalau baru diketahui kemudian, langsung membuang sesi yang terlalu lama, dan mengisi dirinya begitu pustaka dimuat.
- **HP:** HP yang tidak boleh melihat sebuah halaman juga tidak bisa lagi menekan tombolnya. Ini berlaku untuk “Kosongkan ruang”, “Buku harian bermain”, save game, tangkapan layar, level Steam, pemeriksaan Steam, harga, dan wishlist.

- **Tes:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Diperbaiki – Salinan tangkapan layar yang lebih aman dan pemeriksaan Steam yang lebih lembut
- **Tidak ada yang pernah diganti:** salinan ditulis di samping tempatnya, dibandingkan dengan yang asli, dan baru setelah itu mendapat namanya. Kalau program lain menaruh file dengan nama itu di sana pada saat yang sama, keduanya tetap ada.
- **Satu gambar rusak tidak menghentikan apa pun:** tangkapan layar yang tidak bisa dibaca, atau game yang foldernya menolak file, tidak lagi menahan gambar dari game lain. Drive yang penuh sekarang disebut sebagai alasannya.
- **Foldernya:** “Salin lagi yang hilang” memastikan dulu bahwa foldernya bisa dijangkau sebelum melupakan apa pun. Folder di dalam folder milik Steam sendiri juga dikenali kalau memakai nama lain, misalnya lewat tautan.
- **Pemeriksaan Steam bertanya dengan lembut:** ada jeda di antara setiap dua permintaan. Kalau Steam bilang itu terlalu banyak, alamat itu dibiarkan selama 15 menit, bahkan kalau kamu memulai pemeriksaan secara manual.
- **Pemeriksaan kedua** hanya menanyakan yang meragukan, bukan semuanya lagi. Pertanyaan yang dihentikan di tengah jalan tidak lagi dianggap “Steam mengubah sesuatu”.
- **“Hentikan semuanya”** membuat pemeriksaan Steam tetap berhenti bahkan kalau kamu mengubah salah satu opsinya tepat sesudahnya.

- **Tes:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Diperbaiki – Save game yang tetap aman
- **Diperiksa sebelum dihitung:** setiap cadangan yang selesai dibaca lagi sebelum disimpan. Cadangan yang kosong atau rusak tidak lagi lolos sebagai cadangan, dan file yang tidak bisa dibaca disebutkan namanya.
- **Pemulihan itu semua atau tidak sama sekali:** cadangannya diperiksa dulu, dan save game-mu baru diganti setelah setiap file siap. Disk yang penuh tidak lagi meninggalkanmu dengan setengah save game.
- **Bersih-bersih:** cadangan yang baru dibuat selalu tetap ada, cadangan yang tidak lengkap tidak lagi mendorong keluar yang lengkap, dan dua akun Steam di satu PC tidak lagi saling mendorong keluar cadangannya.
- **Mematikan dan memindahkan:** PC baru tidur atau mati setelah game yang baru kamu mainkan dicadangkan, dan selagi folder cadangan sedang dalam perjalanan ke tempat lain, cadangan baru menunggu.
- **“Hentikan semuanya”** sekarang juga mengakhiri pencadangan yang kamu mulai secara manual, setelah game yang sedang dikerjakan. Pemeriksaan level Steam-mu yang dihentikan tidak lagi mulai kembali setengah menit kemudian.
- **Harga keinginan:** game yang dibagikan gratis dilaporkan, keinginan yang dipasang sebelum harga pertama mempertahankan nilainya, dan setelah negara diganti kamu mendengar tentang penawaran lagi. Wishlist yang panjang mendapat harga terendah untuk setiap game.
- **Level Steam:** kalau akun lain sedang masuk di situs web Steam, kartunya tidak lagi tercampur dengan level-mu.

- **Tes:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Diperbaiki – Berhenti ya tetap berhenti
- **Penjaga kartu:** game yang kamu hentikan secara manual atau dengan “Hentikan semuanya” sekarang benar-benar beristirahat sampai ada kartu lagi. Sebelumnya, penjaga bisa langsung memulainya lagi.
- **“Hentikan semuanya” dan keluar** sekarang juga mengakhiri pemeriksaan 100 % yang hilang dan pembacaan harga yang dibayar. Pemeriksaan yang terpotong disusulkan nanti, tidak dianggap selesai, dan pesan tentang tenggat pengembalian dana tidak lagi hilang.
- **Mengganti akun Steam:** harga yang dibayar dan kartu tersisa dari satu akun tidak lagi muncul di akun lain, dan statusmu di mata teman dikembalikan sebelum Steam ditutup.
- **Perlindungan pengembalian dana:** kalau penjaga kartu berlanjut setelah pergantian akun, ia tetap membiarkan game yang masih bisa kamu kembalikan.
- **Pesan yang jujur:** kalau penjaga kartu melewatkan game, ia tidak lagi bilang bahwa semua kartu sudah terkumpul.

- **Tes:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Diperbaiki – Penjualan tidak lagi terputus
- **Menjual inventaris:** selagi barang-barangmu sedang dipasang di pasar, PC tetap menyala, pembaruan menunggu, dan keluar bertanya dulu. Sebelum kamu mengganti akun Steam, penjualannya diakhiri dengan benar.
- **Sisa waktu penjualan:** hitungannya diam selagi kamu menjeda penjualan atau harus mengonfirmasi penawaran dulu. Sebelumnya, waktunya terus berkurang.
- **Game tersembunyi tidak masuk pesan:** berita dan 100 % yang hilang tidak lagi menyebutnya, dan angka di tombol cocok dengan daftarnya.
- **Pencapaian teman:** teman yang menyembunyikan jamnya dibaca lagi secara lengkap, jadi pencapaian baru muncul. Jawaban kosong dari Steam tidak lagi dianggap “tanpa pencapaian”.
- **Berita:** kiriman lama bisa dikembalikan menjadi belum dibaca, juga dengan ribuan kiriman.

- **Tes:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Diperbaiki – Catatan perubahan kembali menampilkan teks yang benar
- **Setelah beralih dari 5.x yang lama:** jendela catatan perubahan menampilkan teks versi lama yang dulu punya nomor sama. Program sekarang mengenali sisa seperti itu sendiri dan memuat teks yang benar. Pembaruan otomatis juga tidak lagi tetap mati karena catatan lama yang tertinggal.
- **Petunjuk “ditampilkan dalam bahasa Inggris”** sekarang hanya muncul pada versi yang memang ada bagiannya dalam bahasa Inggris.
- **Tombol baru “Hapus dan buat ulang”** di bawah daftar versi: hanya menghapus teks catatan perubahan yang tersimpan lalu memuatnya lagi. Pengaturan dan waktu bermain tidak disentuh, dan tanpa internet teks lama tetap ada.
- **Tes:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Ditambahkan – Ekstensi browser: harga dan harga terendah di halaman toko
- **Harga dan harga terendah:** di halaman toko game yang belum kamu miliki, kotaknya menampilkan harga hari ini, harga terendah sepanjang masa beserta harinya, dan seberapa jauh selisihnya. Di harga terendah, kotaknya menjadi hijau. Ini butuh kunci IsThereAnyDeal gratis milikmu sendiri di pengaturan harga program.
- **Tanpa kunci:** kotaknya menunjukkan harga terendah yang dilihat program sendiri, dan sejak kapan program memantaunya. Program tidak mengaku bahwa itu yang terendah sepanjang masa.
- **Bisa diatur:** matikan di program atau di ekstensi, tampilkan juga untuk game yang kamu miliki, dan pilih seberapa dekat dengan harga terendah kotaknya menjadi hijau.
- **Mata uang:** harga dalam zloty, franc, dolar Kanada, dan banyak lagi sekarang dikenali apa adanya, tidak lagi dikira euro atau dolar AS.
- **Tes:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Diperbaiki – Rencana waktu bermain tidak lagi macet
- **Blok dengan “Seperti di playlist”:** kalau playlist mengejar harga per jam atau tamatnya sebuah game, bloknya menunggu selamanya dan tidak ada yang mulai. Sekarang bloknya berjalan, dan pengaturan menampilkan opsi yang cocok.
- **Target baru berlaku untuk setiap game:** setelah jamnya dinaikkan, rencananya diganti, atau dadunya dilempar lagi, game yang sudah lewat tetap “selesai”. Sekarang game itu berlanjut sampai target yang baru.
- **Aplikasi HP versi lama dan baris perintah:** mengubah jam hanya mengubah jam. Sebelumnya itu bisa mengubah sebuah blok menjadi jenis lain.
- **Tanpa jendela (server):** rencana dari HP dengan harga sebagai target sekarang langsung memuat harganya.
- **Kalkulator kejar-kejaran:** tautan Steam dengan “=” di dalamnya diterima.

- **Tes:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Keamanan – Temuan keamanan diperiksa dan celah ditutup
- **Folder (Linux):** jalur relatif di `XDG_CONFIG_HOME` atau `XDG_DATA_HOME` sekarang diabaikan, seperti kata standarnya. Sebelumnya, pengaturan dan kunci bisa berakhir di folder mana pun tempat program dimulai.
- **Jalur dari luar:** folder dari variabel sistem, folder Steam, dan pustaka Steam sekarang melewati satu pemeriksaan bersama yang hanya menerima jalur lengkap. Datamu tetap di tempatnya.
- **Browser login (Linux, macOS):** sebelum masuk, hanya browser login sisa milik program ini yang ditutup. Sebelumnya, program lain dengan jalur yang mirip di perintahnya juga bisa kena.
- **AppImage:** baris perintah memulai dirinya lagi hanya dari file `.AppImage` yang sebenarnya.
- **Plugin Steam Deck:** dua celah yang dilaporkan di sebuah alat build sudah ditutup. Pluginnya sendiri tidak berubah.

- **Tes:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Ditambahkan – Daftar dengan ukuran sama di setiap mode, dan hanya baris utuh
- **Satu ukuran:** daftar Waktu bermain, Pencapaian, dan Free Packages sekarang punya tinggi yang persis sama, jadi tidak ada yang melompat saat kamu berpindah. Kalau mau, ini berlaku untuk semua halaman dengan daftar besar.
- **Zoom yang mengunci:** setiap langkah menampilkan persis satu baris lebih banyak atau lebih sedikit, dan barisnya mengisi daftar. Tidak ada lagi baris yang terpotong separuh di bagian bawah, berapa pun ukuran jendelanya.
- **Baris demi baris:** guliran selalu berhenti di baris utuh, sekarang juga setelah bilah gulir diseret. Akhir daftar juga berupa baris utuh.
- **Diatur di satu tempat:** *Pengaturan → Tampilan → Ukuran daftar dan baris utuh*. Di sana kamu juga memilih jumlah baris tetap untuk semua mode, baris per langkah zoom, dan baris per takik roda.
- **Tes:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Diubah – Pemburu peringkat: peringkat dan jam dalam satu daftar, dan kartu angka di atas
- **Satu daftar, bukan dua:** peringkat berikutnya dan target dalam jam ada dalam satu daftar, diurutkan menurut jam. Setiap baris menampilkan peringkat dan jamnya berdampingan. Untuk target seperti 20.000 jam kamu juga melihat peringkat mana yang dicapai (≈ = perkiraan).
- **Lebih mudah dibaca menyamping:** setiap baris kedua diarsir, dan baris di bawah mouse menonjol. *Pengaturan → Pemburu peringkat → Beri arsiran pada daftar tempat dan target* menawarkan baris, kolom, keduanya, atau tidak ada.
- **Ringkasan dulu:** kartu dengan gelar, total waktu bermain, nilai akun, dan pencapaian sekarang berdiri di atas pemburu peringkat. Ini bisa dimatikan (*Tampilkan kartu angka di atas pemburu peringkat*).
- **Perkiraan lebih baik:** kenaikan yang cepat atau lambat tidak lagi mengacaukan peringkat di dekat 100 besar, dan setiap baris memakai laju yang ditampilkan di atas daftar.
- **Tes:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Ditambahkan – Asisten penyiapan: langkah demi langkah melewati pengaturan terpenting
- **Pada awal pertama** asisten mengajukan satu pertanyaan setiap kali, dalam sembilan langkah singkat: bahasa, akun Steam, waktu bermain, tampilan, HP, AI, gambar, dan apa yang terjadi saat jendela ditutup. Saran yang bagus sudah dipilih atau ditandai “disarankan”.
- **Tidak ada yang wajib:** “Lewati” menutupnya kapan saja, dan semuanya bisa diubah nanti di pengaturan. Yang sudah memakai program tidak diganggu. Kamu menemukannya lagi kapan saja di pengaturan di bawah “Umum”.
- **Bahasa Arab:** lingkaran pilihan sekarang ada di kanan, dan teksnya tidak lagi terpotong.
- **Tes:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Diubah – Remote HP: semuanya di satu halaman yang jelas, dengan satu kode QR
- **Tiga langkah dari atas ke bawah:** aktifkan, pilih di mana kamu mau memakai HP, sandingkan. HP yang sudah disandingkan ada tepat di bawahnya. Semua yang jarang dipakai dikelompokkan di “Lanjutan”.
- **“Hanya di rumah” atau “Di rumah dan di luar”:** Cloudflare bukan lagi dunia kedua di samping Wi-Fi-mu, melainkan tambahan di atasnya. Di rumah semuanya tetap berjalan lewat Wi-Fi.
- **Satu kode QR, bukan dua:** halaman selalu menampilkan yang cocok dengan pilihanmu. Dengan “Di rumah dan di luar” kamu memindainya sekali, lalu HP berpindah sendiri antara Wi-Fi dan kotak surat.

## [2.8.8] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Diubah – Pemburu peringkat: hitung mundur polos, target kedua, dan total dalam hari
- **Hitung mundur tanpa kotak:** waktu sampai target berikutnya sekarang ditulis seperti total waktu bermain, sebagai satu baris polos: 3 hari · 21 jam · 47 mnt · 49 dtk. Seluruh areanya lebih ringkas.
- **Dua target sekaligus:** di samping target berikutnya, hitung mundur kedua berjalan ke target yang jauh, 100.000 jam kecuali kamu mengubahnya (*Pengaturan → Pemburu peringkat → Target kedua di sebelahnya, dalam jam*, 0 = mati). Di jendela sempit keduanya tersusun atas-bawah.
- **Totalnya dalam hari:** di bawah total waktu bermain kamu membaca “= total 730,4 hari”. Itu waktu yang sama yang dikonversi, bukan untuk ditambahkan. Kalau mau, angkanya dipecah menjadi hari, jam, menit, dan detik, atau dimatikan (*Ubah total waktu bermain menjadi hari di bawahnya*).
- **Tes:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Ditambahkan – Ekstensi browser yang menunjukkan di halaman Steam sampai mana sebuah game di sini
- **Kotak di halaman game:** di toko, di komunitas, dan di halaman kartu trading kamu melihat jam, target, pencapaian, dan apakah game-nya sedang berjalan. Satu klik memulai atau menghentikannya. Kalau game itu ada di daftar gratismu, kotaknya mengatakan itu.
- **Tanda kecil di gambar:** di pencarian, di daftar, dan di halaman awal, setiap game dari pustakamu membawa jamnya. ▶ = berjalan, ✓ = target tercapai.
- **Ikon di browser:** menunjukkan berapa game yang sedang berjalan. Klik untuk melihatnya, menghentikannya satu per satu, dan memulai atau menghentikan waktu bermain.
- **Cara mendapatkannya:** Pengaturan → Ekstensi browser → “Siapkan ekstensi” menunjukkan ketiga langkahnya. Ini berfungsi di Chrome, Edge, Brave, Opera, Vivaldi, dan Firefox. Ekstensinya belum ada di toko browser, jadi kamu memuatnya dari sebuah folder; setelah program diperbarui, ekstensi memperbarui dirinya sendiri. Firefox melupakannya saat ditutup.
- **Pribadi:** ekstensi hanya berbicara dengan program di PC yang sama, dengan kuncinya sendiri. Ekstensi tidak melihat kata sandi maupun login Steam-mu dan tidak bisa membuka pencapaian. Kalau kamu mau, ekstensi hanya boleh melihat.
- **Tes:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Diperbaiki – Setup tidak lagi menyerah karena program yang sudah berakhir
- **Sisa-sisa tidak menghentikan Setup:** kadang Windows menyimpan program yang sudah berakhir di daftarnya sampai mulai ulang berikutnya. Setup mencoba menutupnya, tidak bisa, dan berhenti tanpa mengubah apa pun. Sekarang Setup menyadari bahwa programnya sudah berakhir dan melanjutkan.
- **Kegagalan terlihat seperti kegagalan:** halaman terakhir sekarang menampilkan tanda silang, mengatakan “Gagal”, bukan “Selesai”, dan menyebut alasannya serta apa yang harus dilakukan.
- **Nama file lebih pendek:** unduhan tidak lagi memuat “Python-Tkinter” di namanya. Hanya dua file pembaruan yang mempertahankannya, karena versi lama mencarinya. Halaman rilis menampilkannya tanpa nama itu.
- **Pemasangan baru** masuk ke folder “Steam Idle Automation”. Yang sudah ada tetap di tempatnya.
- **Tes:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Diperbaiki – Satu entri di bilah tugas dan menu Start Windows
- **Tidak ada lagi sisa di pengaturan bilah tugas:** entri seperti “SteamIdleAutomation.exe.sia-old7” dihapus. Entri itu berasal dari pembaruan jendela lama. Entri program lain tidak disentuh.
- **Ikonnya tetap aktif:** kalau kamu mengaktifkannya di pengaturan bilah tugas dan Windows melupakannya, program mengaktifkannya lagi. Kalau kamu mematikannya, ia tetap mati. Pengaturan baru: “Jaga ikon tetap aktif di pengaturan bilah tugas”.
- **Satu pintasan, bernama “Steam Idle Automation”:** tidak ada lagi “Python/Tkinter” di menu Start, di desktop, dan di “Aplikasi yang diinstal”. Salinan yang terpasang mengganti namanya sendiri. Kamu menghapus instalasinya lewat “Aplikasi yang diinstal”.
- **Tes:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Diperbaiki – Mode penghancuran diri di Mac
- **Memori Mac kembali:** peringatan merah dan log sekarang menampilkan memori kosong dan total serta beban prosesor di Mac juga. Sebelumnya hanya ada tanda pisah, dan batas “Rem darurat” tidak pernah bekerja.
- **Setelah crash:** aplikasi sekarang juga menyadari di Mac apakah seluruh komputer dimulai ulang atau hanya aplikasinya yang crash.
- **Tes:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Ditambahkan – Steam Replay di kilas balik tahunan
- **Halaman keenam, “Steam Replay”:** Kilas balik tahunan sekarang juga menampilkan apa yang dihitung Steam sendiri: jam, game, pencapaian, hari berturut-turut, jam per bulan, dan game yang paling banyak dimainkan, di sebelah apa yang dicatat aplikasi.
- **Tidak ada yang ditaksir:** Steam menghitung dari 1 Januari sampai 14 Desember di semua perangkatmu, aplikasi hanya yang dimulainya di PC ini. Halamannya mengatakan itu. Kalau Steam tidak memberi angka, halaman memberitahumu alasannya, dan sebuah tombol membuka Replay di halaman Steam sendiri.
- **Catatan jujur:** Pembacaannya diuji dengan Replay publik sungguhan. Replay privat butuh login Steam atau kunci Web API-mu; itu sejauh ini hanya diuji dengan Steam simulasi.
- **Tes:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Diperbaiki – Judul yang salah di pengaturan
- **Nama yang benar sudah kembali:** “HP yang disandingkan” sempat bernama “Riwayat harga”, dan “Masuk ke Steam dengan HP” bernama “Playlist”, masing-masing dengan penjelasan yang salah. Dua bagian aplikasi memakai nama internal yang sama untuk teks yang berbeda.
- **Tidak bisa terjadi lagi:** tes baru menemukan nama internal yang dipakai dua kali.
- **Mode penghancuran diri:** saat kamu menutup peringatan merah, kunci mulainya langsung dibuang. Sampai sekarang kunci itu bertahan sampai jendelanya selesai memudar.
- **Tes:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Ditambahkan – Tukar kartu trading yang berlebih dengan teman
- **“Tukar kartu” di inventaris:** Aplikasi membandingkan kartu berlebihmu dengan inventaris publik teman-temanmu dan menampilkan pertukaran satu lawan satu, selalu game yang sama dan jenis yang sama. Kamu bisa menambahkan orang lain dengan tautan pertukaran mereka.
- **Hanya melihat:** Aplikasi tidak pernah mengirim, menerima, atau mengonfirmasi tawaran. Aplikasi menampilkan daftar yang tepat dan membuka halaman pertukaran Steam di browser-mu; kamu sendiri yang menyusun, mengirim, dan mengonfirmasi tawarannya. Pesan untuk obrolan siap disalin.
- **“Tukar kartu” di pengaturan:** Apa yang boleh didapat masing-masing, berapa salinan yang disisakan, kartu foil, lencana yang selesai, batas harga, game yang dilewati, dan jeda antara dua inventaris. Di jendela yang sempit, inventaris sekarang menampilkan daftar, bukan tab yang terpotong.
- **Tes:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Diperbaiki – Crash langka saat jendela dibuka atau ditutup
- **Memori dibereskan di tempat yang benar, selalu:** Sejak 2.2.8 hanya thread yang menggambar jendela yang membereskan memori selama jendela terbuka. Saat mulai dan saat menutup, thread lain masih bisa melakukannya dan membongkar jendela yang bukan miliknya. Sekarang aturannya berlaku dari jendela pertama sampai benar-benar selesai.
- **Kenapa ini penting untuk pembaruan:** Selagi versi lama menutup, ia menyerahkan tugas ke versi baru. Crash pada saat itu bisa menghentikan serah terimanya.
- **Tes:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Ditambahkan – Daftar pantauan dengan alarm harga untuk pasar Steam
- **“Daftar pantauan” di inventaris:** Masukkan item dengan klik kanan, dari inventarismu atau dari seluruh pasar, atau lewat tautan halaman pasar. Untuk masing-masing kamu memilih harga keinginan terendah dan tertinggi, kenaikan atau penurunan dalam persen, rentang waktu, dan jarak pengecekannya sendiri.
- **Hanya memberitahumu:** Alarm tidak pernah membeli atau menjual apa pun dan bertanya ke Steam tanpa login-mu. Alarm berbunyi sekali, siap lagi kalau harganya sudah kembali, dan sampai di PC serta HP. Di jam tenang alarm menunggu sampai jamnya lewat.
- **“Alarm harga” di pengaturan:** Seberapa sering memeriksa, harga mana yang dihitung, berapa pengecekan berturut-turut yang dibutuhkan, pengingat, jam tenang, dan jeda antara dua pertanyaan. Saat beban berat, alarm melambat sendiri.
- **Tes:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Set pencapaian dengan target
- **Tab “Set”:** Klik kanan sebuah game → pencapaian → “Set”. Setiap pembaruan, DLC, atau kelas yang dicantumkan Steam sebagai set mendapat barisnya sendiri dengan batang kemajuan, apa yang masih tersisa, dan apa yang tak terjangkau.
- **Satu target per set:** 50%, angka biasa, atau 0 untuk membiarkan sebuah set. “Buka sampai target” membuka tepat sebanyak itu, secara bawaan yang paling umum dulu.
- **Putaran mematuhinya:** Begitu setiap set mencapai targetnya, game dicentang dan tempatnya diberikan ke game berikutnya. Target baru membukanya lagi.
- **Juga secara manual:** Pencapaian dari DLC yang kurang dan yang diarsipkan ditandai 🧩 dan dilewati saat kamu membukanya sendiri, seperti yang sudah dilakukan putaran otomatis.
- **Hasil yang jujur:** Program memeriksa lagi setelah menyimpan dan memberi tahu berapa yang dilewati, ditolak, atau ditarik kembali oleh Steam.
- **Tes:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Ditambahkan – Save game dari game yang bukan dari Steam, save registry yang lebih aman
- **Game yang bukan dari Steam:** Tab *Save game* sekarang juga menemukan save dari game yang kamu tambahkan sendiri ke Steam dan dari game di folder yang kamu sebutkan. Program mencarinya di basis data Ludusavi (sekitar 2.700 game yang tidak ada di Steam, ditambah yang juga ada di tempat lain).
- **Game sendiri:** Untuk semua yang tidak dikenal daftar mana pun, masukkan nama dan pilih folder atau filenya. Mencadangkan dan memulihkan berfungsi seperti untuk game lain. Seluruh drive dan folder seperti Documents ditolak.
- **Save registry dipulihkan dengan aman:** Sebelum pemulihan, kunci registry yang ada sekarang juga dicadangkan, dan pertanyaannya mencantumkan kunci-kuncinya. Hanya kunci yang ditetapkan basis data untuk game ini yang ditulis; semua yang lain di cadangan tetap di luar. Kalau satu bagian dari cadangan rusak, tidak ada yang diubah sama sekali.
- **Tidak ada lagi nilai setengah-setengah:** Game Unity menyimpan beberapa angka dalam bentuk yang tidak biasa, yang dulu terpotong separuh di cadangan. Sekarang disimpan byte demi byte. Opsi baru: juga kunci untuk semua pengguna, pertahankan nilai yang lebih baru atau pulihkan persis, batas ukuran. Save registry dari game yang berjalan lewat Proton di Linux belum tercakup.
- **Tes:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Diperbaiki – Jendela diam meskipun hanya latar belakang yang sibuk
- **Free Packages:** Halamannya membaca daftar paket Steam yang panjang berulang kali di jendela itu sendiri. Sekarang itu terjadi di latar belakang, dan hanya saat Steam mengubah daftarnya.
- **Inventaris dan statistik:** Harga setelah biaya dihitung sekali per harga, bukan sekali per baris. Statistiknya dihitung di samping jendela.
- **Tidak ada game yang hilang saat pembaruan:** Kalau Windows atau alat pembersih mengosongkan folder sementara, beberapa game tidak bisa diserahkan ke versi baru. Sekarang foldernya dibuat lagi begitu saja.
- **Log menyebut pelakunya:** Kalau jendela tidak menjawab lebih dari 1,5 detik, log juga mencatat bagian program lain mana yang sedang sibuk.
- **Tes:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Diperbaiki – “19 belum dimuat”, padahal semuanya sudah ada
- **Dihitung dengan benar:** Paket dari aliran langsung dan DLC gratis ada di daftar, tetapi tidak ada di angka *dimuat*. Jadi halaman meminta paket yang tidak bisa dimuat dengan klik apa pun. Sekarang semua yang ada di daftar dihitung, dan sesuatu baru kurang kalau pencariannya memang belum selesai.
- ***Muat SEMUA* menjawab:** Selama paket ditambahkan atau program menunggu Steam, mengekliknya tidak menampilkan apa pun. Sekarang sebuah pesan singkat memberi tahu hasilnya.
- **Tes:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Baru – Setiap game membawa serta DLC gratisnya
- **Game dulu, DLC tepat di belakangnya:** Setiap kali sebuah game ditambahkan, program menanyakan ke Steam mana DLC-nya yang gratis dan menaruhnya di antrean berikutnya. Jadi game dasarnya sudah ada, dan “butuh game dasar” tidak lagi menimpa mereka.
- **Game yang sudah kamu punya:** Semuanya ditelusuri di latar belakang, dan lagi setelah 14 hari. Yang ditemukan muncul di daftar dengan jumlah pencapaiannya. Apa pun yang berbayar disingkirkan.
- **Gratis, tetapi hanya lewat Steam:** Beberapa DLC gratis tidak punya paket di web, jadi hanya Steam sendiri yang bisa menambahkannya. Daftar menyimpannya di *Dilewati*, klik kanan membukanya di Steam, dan kalau diminta program melakukannya sendiri.
- **Pilihanmu:** Sembilan opsi di kotak baru *DLC gratis untuk game-gamemu*: game yang mana, apa yang masuk ke depan, apa yang ditambahkan tanpa *Mulai*, pemberitahuan, dan seberapa sering mencari lagi.
- **Tes:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Diperbaiki – Macet di 244 dari 1001: sisanya milik sebuah DLC
- **Prosesnya jalan terus:** Steam tidak membuka pencapaian dari DLC yang tidak ada di akunmu, dan program tetap mengetuk pintu masing-masing. Sekarang program bertanya dulu ke Steam, melewatinya, mencentang gamenya setelah semua yang lain selesai, dan memberikan tempatnya ke game berikutnya. Pencapaian yang diarsipkan pengembang juga dilewati.
- **“DLC yang kurang”:** Tombol di atas daftar pencapaian menampilkan setiap DLC seperti itu dengan gamenya, jumlah pencapaian, dan harganya. Yang gratis terbuka di Steam dengan satu klik; program tidak pernah membeli atau menambahkan apa pun sendiri.
- **Kembali dengan sendirinya:** Begitu DLC-nya ada di akun, 10 menit setelah kamu membukanya di Steam, atau setelah 7 hari, gamenya tersisa lagi. Semua ini bisa disesuaikan atau dimatikan.
- **Tidak ada jeda setelah penolakan:** Kalau Steam menolak sebuah pencapaian, program tidak lagi menunggu sebelum yang berikutnya.
- **Tes:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Ditambahkan – Riwayat harga seluruh pasar
- **“Riwayat harga seluruh pasar” (mati secara bawaan):** Memuat berapa harga sekitar 460.000 item sejak masing-masing ada: item-mu sendiri dulu, pelan-pelan dan tanpa login-mu. Itu butuh kira-kira enam sampai tujuh minggu waktu berjalan dan sekitar setengah gigabita; program menghitung keduanya sebelum mulai. Pemuatan berlanjut setelah setiap mulai ulang, bisa dijeda, dan menunggu selama inventarismu atau daftar pasar sedang dimuat. Cakupan, urutan, rentang waktu, tempo, dan ukuran adalah opsi.
- **“Seberapa sering diperbarui”:** Item-mu sendiri (setiap hari) dan seluruh pasar (setiap 7 hari, dulu 30) sekarang masing-masing punya jarak waktunya, dari harian sampai tahunan atau hanya manual. Sebelum seluruh pasar dimuat setiap hari, program memperingatkanmu dengan angka: sekitar 14 GB unduhan sebulan.
- **Dimuat sekali, berlanjut cuma-cuma:** Setelah itu, setiap pembaruan daftar pasar menambahkan harga yang baru. Tampilan pasar punya kolom 30 hari, dan diagram terbuka tanpa bertanya lagi ke Steam.
- **Tes:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Diubah – Semua pengaturan cache di satu tempat
- **Semuanya di bawah Pengaturan → “Cache & katalog Steam”:** Opsi untuk inventaris, riwayat, harga pasar, bundel game, ProtonDB, waktu tamat, persentase pencapaian, keluarga, papan peringkat, ping, dan gambar dulu tersebar di halaman dan jendela lain. Semuanya sudah pindah ke sini, diurutkan menurut topik; semua nilaimu tetap seperti semula.
- **Cepat ditemukan:** Tombol di bagian atas melompat ke setiap topik. “Cari pengaturan” juga menemukan riwayat item-mu, dan sebuah hasil langsung membawamu ke tempatnya.
- **Riwayat lebih mudah dimuat:** Di samping opsinya ada tombol untuk membukanya, untuk membaca inventaris sekarang, dan untuk memuat riwayat harga. Tempat-tempat lama tetap punya tombol yang menuju pengaturan cache.
- **Tes:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Diperbaiki – Macet selagi inventaris dimuat
- **Tidak ada lagi diam di tempat:** Dengan inventaris besar, jendela bisa berhenti berdetik-detik, berulang kali, selagi harga atau riwayat harga dimuat. Pengisian daftar sekarang sekitar 14 kali lebih cepat dalam pengukuran kami dengan 1.137 baris, dan tidak ada yang dihitung selagi halaman lain terbuka.
- **Pasar Steam mengatakan kenapa ia menunggu:** Ia berhenti sejenak selagi inventarismu bertanya ke Steam, tetapi hanya menampilkan “Bertanya ke Steam game mana yang punya pasar”. Sekarang ia mengatakan bahwa ia sedang menunggu dan tidak ada yang hilang.
- **Langsung lanjut setelah mulai ulang:** Ia langsung berlanjut dari tempat yang tersimpan, tanpa meminta daftar game lagi.
- **Tes:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Pengaturan lebih jelas:** “Muat semuanya lagi sendiri” sekarang bernama “Perbarui otomatis”, untuk pasar Steam dan untuk bundel. Memperbarui tidak menghapus apa pun di sana. “Item dari 1 game-game” juga tinggal sejarah. Kartu pasar juga mengatakan game mana yang sedang dibaca: ia mulai dari Steam sendiri.
- **Tes:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Ditambahkan – Buku catatan untuk inventaris
- **Setiap item punya riwayat (mati secara bawaan):** Begitu diaktifkan, setiap pembacaan inventaris mencatat dengan tanggal dan waktu apa yang baru, hilang, bertambah, berkurang, lebih mahal, atau lebih murah. Game yang inventarisnya tidak diberikan Steam tidak dianggap hilang. Waktu sebelum fitur ini diaktifkan tidak bisa disusulkan.
- **“Riwayat”:** Tampilan baru mencantumkan semua perubahan; “Apa yang ada pada suatu hari” menunjukkan apa yang kamu miliki pada hari mana pun dan berapa nilainya saat itu. Klik kanan sebuah item dan pilih “Jumlah dan harga dari waktu ke waktu” untuk diagram, daftar, dan ekspor CSV-nya.
- **Kamu yang memilih berapa lama:** 3, 7, 14, atau 30 hari, 3 atau 6 bulan, 1 tahun, semuanya, atau jumlah harimu sendiri; untuk semua item atau untuk satu saja. Waktu yang lebih pendek bertanya dulu sebelum entri lama dihapus. Inventaris bisa dibaca sendiri setiap 24 jam, jadi tidak ada hari yang terlewat.
- **Diagram** harga dan nilai sekarang juga menawarkan 3, 7, dan 14 hari serta 6 bulan.

### Diperbaiki – Crash yang langka
- **Mencari macet bisa menyebabkan crash:** Sejak v2.3.9 log mencatat di mana jendela tersangkut. Melihat ke sana bisa menahan bagian jendela yang baru setengah tergambar terlalu lama, dan program bisa crash. Sekarang ia hanya ikut membaca.
- **Tes:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Diperbaiki – Jendela menunggu cache
- **Catatan perubahan tanpa jeda:** Catatannya sudah ada di cache sejak awal, tetapi untuk membukanya harus menunggu sampai bagian lain dari program selesai menyimpan daftar besar, yang bisa makan waktu berdetik-detik tidak lama setelah mulai. Sekarang dibaca di samping jendela.
- **Membaca tidak lagi mengantre di belakang menyimpan:** Ini berlaku untuk setiap daftar di cache, seperti harga, paket, dan pustaka.
- **Log mengatakan di mana ia tersangkut:** Kalau jendela tidak menjawab lebih dari 1,5 detik, log mencatat apa yang sedang ia kerjakan.
- **Tes:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Ditambahkan – Inventaris mengingat semuanya
- **Isi dan harga tetap ada:** Halaman Inventaris langsung terbuka dengan apa yang terakhir diketahuinya, bahkan offline atau tanpa login. Harga lama menjadi abu-abu, bukan menghilang. Tidak ada yang pernah dijual dengan harga lama; Steam selalu ditanya lagi dulu.
- **“Riwayat harga”:** Klik kanan sebuah item untuk diagramnya dengan jumlah yang terjual, kolom tren 30 hari, dan ekspor sebagai CSV. “Nilai dari waktu ke waktu” menunjukkan berapa nilai inventarismu hari demi hari.
- **“Seluruh pasar” (mati secara bawaan):** Memasukkan sekitar 460.000 item dengan harga dan penawaran ke cache dan membuatnya bisa dicari. Program bertanya pelan-pelan dan tanpa login-mu, mengingat sampai di mana, dan bisa dijeda. Semua batasnya adalah opsi.
- **Tes:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Diperbaiki – Ditemukan di log pemakaian sehari-hari
- **File yang sedang dipakai tidak lagi dianggap rusak:** Kalau pemindai virus atau program sinkronisasi menahan file pengaturan sebentar, program beralih ke salinan cadangan yang lebih lama. Sekarang ia menunggu sebentar dan membaca filenya lagi.
- **Game yang ditolak Steam:** Tanpa lisensi di akunmu, game itu gagal sebagai kesalahan di setiap putaran. Kalau Steam menolak satu game dua kali padahal sedang online, game itu sekarang dilewati untuk sementara dan ditanyakan lagi nanti.
- **Inventaris dan pasar:** Kalau Komunitas Steam tidak mengenal login-mu, halaman inventaris sekarang menampilkan tombol yang membawamu ke sana. Program juga tidak lagi menunggu sampai 20 detik berulang-ulang.
- **Pembantu acara:** Setelah game terakhir di antrean, ia memberi Steam waktu sebentar untuk menambahkan item obralnya sebelum berhenti untuk hari itu.
- **Tes:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Diubah – Hanya satu jendela
- **Jendela klasik sudah pergi:** Jendela itu digambar dengan Tkinter, yang tersendat. Siapa pun yang memakainya mendapat jendela baru (Qt) setelah pembaruan tanpa melakukan apa pun; pengaturan dan game yang berjalan tetap ada. Kamu bisa kembali dengan versi lama di jendela pembaruan, atau dengan rilis perpisahan.
- **Sekarang ada di jendela baru juga:** Tombol untuk kunci IsThereAnyDeal gratis, “32/32 penuh” di bagian atas, petunjuk kalau panjang kunci API salah, pesan kalau penyimpanan gagal, dan lebih banyak baris di log.
- **Crash langka tepat setelah mulai:** Memori sekarang hanya dibereskan di thread yang menggambar jendela, tidak pernah di tengah-tengah menggambar. Itu penyebab yang paling mungkin.
- **Tes:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Diperbaiki – Pencarian paket
- **Paket lama menghilang:** Saat katalog paket lengkap untuk pertama kalinya, pencarian paket bisa terus menampilkan paket yang sudah usang. Sekarang paket itu langsung hilang.
- **Tes:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Diperbaiki
- **Pengaturan di jendela baru:** opsi di bawah blok *Lanjutan* yang dilipat ikut hilang bersamanya, misalnya tabel cache. Sekarang terlihat lagi.

- **Tes:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Ditambahkan – Saring daftar waktu bermain
- **Tab di atas daftar waktu bermain:** *Semua*, *Tersisa*, *Selesai*, dan *Dilewati*, masing-masing dengan jumlah gamenya, persis seperti Pencapaian dan Free Packages. Di jendela klasik dan jendela baru.
- **Selalu langsung:** game yang mencapai targetnya pindah sendiri dari *Tersisa* ke *Selesai*. Urutan yang dipilih tetap, dan Waktu bermain serta Pencapaian masing-masing mengingat tabnya sendiri.
- **Tes:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Ditambahkan – Pencahayaan PC dengan warna jendela
- **Keyboard, mouse, kipas, dan memori ikut serta:** semuanya menampilkan warna bergerak yang sama dengan cahaya berjalan di jendela, seirama dengannya. Komet yang lambat meluncur dari lampu ke lampu, bukan melompat.
- **Dua jalan, tanpa memasang apa pun:** lewat OpenRGB kalau kamu sudah memakainya (nyalakan “SDK Server” di sana), kalau tidak lewat Windows Dynamic Lighting, yang hanya bekerja selagi jendela ada di depan.
- **Pencahayaan lama kembali:** saat kamu mematikannya, saat program ditutup, dan, setelah crash, saat mulai berikutnya. Warnanya tidak pernah ditulis ke memori perangkat.
- **Bawaannya mati, dengan banyak opsi:** efek, warna, arah, kecepatan, kecerahan, satu cahaya melewati semua perangkat atau satu putaran penuh di masing-masing, hanya selagi game berjalan, dan centang untuk setiap perangkat. Di kedua jendela.
- Eksperimental: belum diuji dengan perangkat RGB sungguhan. Berfungsi atau tidak di tempatmu, tolong beri tahu kami di GitHub issue.
- **Tes:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Ditingkatkan – Jendela baru berjalan mulus
- **Desain dan halaman:** desain baru tidak lagi membekukan jendela. Yang kamu lihat langsung berubah, sisanya menyusul. Halaman dan menu terbuka tanpa animasi lambat, dan kelompok pengaturan yang besar tersusun sedikit demi sedikit.
- **Cahaya berjalan:** komet yang lambat sekarang meluncur merata, tidak lagi tersendat-sendat.
- **Daftar:** semua game yang berjalan berwarna hijau. Klik di ruang kosong menghapus tandanya, dan tanda tetap pada game-nya saat daftar memanjang atau memendek. Enter membuka game yang ditandai, menu game mengatakan kalau sebuah lisensi tidak ada, dan penyalinan AppID dikonfirmasi.
- **Tes:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Ditingkatkan – Jendela dulu, yang lain menyusul
- **Jendela tidak lagi macet setelah mulai:** halaman pengaturan yang tersembunyi dulu disusun di setiap mulai dan memblokir jendela selama pustaka dibaca. Sekarang itu terjadi saat kamu membuka halamannya. Dalam tes dengan pustaka 8 detik, macet terlama turun dari 8 detik menjadi setengah detik (Linux).
- **Satu demi satu:** game yang berjalan dan ringkasan datang lebih dulu. Login Steam, katalog Steam, dan pengecekan profil menyusul satu per satu. Pustaka juga tidak lagi menunggu sampai 20 detik untuk browser tak terlihat yang memperbarui login. Kamu bisa memilih *Semuanya sekaligus* dan mengatur jedanya di “Umum” (jendela baru) atau “Ekstra” (jendela klasik).
- **Diperbaiki – mulai tepat sebelum pembaruan hilang:** kalau kamu menekan Mulai dan program dimulai ulang untuk pembaruan selagi pustaka masih dibaca, versi baru tidak tahu soal itu. Sekarang ia memulai putarannya. Setelah pembaruan, pustaka dibaca sekali, bukan dua kali.
- **Diperbaiki – jendela yang ditutup sekarang benar-benar berakhir:** di satu PC, program jendela klasik tertinggal tak terlihat setelah ditutup dan menahan 2 GB selama berjam-jam. Sekarang ia berakhir tepat setelah menyimpan, seperti jendela baru.
- **Tes:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Ditingkatkan – Seperempat memori
- **RAM jauh lebih sedikit:** dengan seluruh katalog Steam (317.000 aplikasi) jendela butuh 1.393 MB, sekarang 331 MB (diukur di Linux).
- **Kamu yang memilih:** di “Cache & katalog Steam” ada *Otomatis*, *Semuanya di RAM*, dan *Hanya bagian aktif* (210 MB dalam tes yang sama). *Otomatis* menyimpan semuanya mulai dari RAM terpasang 24 GB; batasnya dan jumlah aplikasi yang tetap tinggal bisa diatur. Dengan *Hanya bagian aktif*, pencarian toko dengan filter butuh beberapa detik.
- **Proses game yang lebih ringan:** proses kecil untuk setiap game tidak lagi memuat pengaturan. Dengan 32 game sekaligus, itu lumayan terasa.
- **Tes:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Diperbaiki
- **Jendela baru dan mode server:** menjawab “Ya” untuk mengakhiri mode server yang berjalan tidak melakukan apa pun selain mengaku sudah berakhir. Sekarang mode itu benar-benar berakhir.

## [2.0.1] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Diperbaiki – Qt
- **Jendela baru (Qt) jauh lebih jarang macet:** pekerjaan latar belakang sekarang menyingkir selagi jendela menggambar.
- **Tes:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Ditambahkan – Kilas balik tahunan
- **Berkas karyawan PC-mu:** tombol *Kilas balik tahunan* di halaman statistik membuka berkas dengan lima halaman: Kartu absen, Giliran, Tugas, Penghargaan, Referensi. Setiap halaman bisa disimpan sebagai gambar.
- **Hanya yang terbukti:** yang dihitung adalah putaran yang tercatat dan waktu pembukaan dari Steam, tidak ada yang ditaksir, dan tertulis sejak hari apa datanya ada. Pada awal pertama, putaran lama dibaca dari log program sendiri. Kalau ada beberapa akun Steam, itu dilewati, karena log tidak mengatakan putaran siapa itu.
- **Enam opsi:** misalnya jumlah game di daftar, menyembunyikan nama game, atau kalimat biasa alih-alih kedipan mata.
- **Tes:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Diperbaiki – Daftar cache
- Klik pada *Nama tag* atau *Nama dan versi Workshop* di daftar cache kembali menampilkan untuk apa cache itu, bukan tidak menampilkan apa pun.
- **Tes:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Diperbaiki – Jendela tetap di monitornya
- **Setelah pembaruan selagi diperkecil:** jendela kecil bisa terbuka di monitor utama sesudahnya. Sekarang jendela itu ditaruh di tempatnya sebelum diperkecil.
- **Dipindah atau disembunyikan:** jendela dimaksimalkan yang dipindah ke monitor lain dengan Win + Shift + tombol panah terbuka di sana lain kali, dan jendela yang disembunyikan di samping jam mempertahankan tempat terakhirnya.
- **Tes:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Diperbaiki – Waktu bermain dihitung satu kali
- **Setelah berhenti atau jeda:** sebuah putaran tidak lagi ditambahkan ke jam yang sudah diperbarui Steam. Sebelumnya, game seperti itu dikira selesai dan dilewati saat mulai berikutnya, sampai program dimulai ulang.
- **Tes:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Diubah – Jendela baru yang rapi dengan zoom
- **Setiap tugas punya entri menu sendiri:** *Waktu bermain*, *Pencapaian*, dan *Free Packages* sekarang berdiri berdampingan, dikelompokkan di bawah *Idle*, *Game*, dan *Hasil*. Menunya menampilkan namanya dan berapa game yang berjalan.
- **Pindah ya benar-benar pindah:** klik pada *Pencapaian* tidak lagi membiarkan daftar waktu bermain yang lama tetap berdiri selagi program sibuk. Kotak pencarian berdiri di atas kolomnya lagi.
- **Zoom:** perbesar atau perkecil daftar dengan tombol di samping pencarian, Ctrl + roda mouse, atau Ctrl + dan Ctrl − (70–250 %). Seluruh jendela juga bisa diperbesar (80–200 %, setelah mulai ulang).
- **Pengaturan seperti di Windows:** ringkas, di tengah, dan dibagi ke lima area, bukan direntangkan ke seluruh layar. Pembaruan punya halamannya sendiri.
- **Tes:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Baru – Nomor baris di setiap daftar game
- **Angka di paling kiri:** daftar *Waktu bermain* dan *Pencapaian* sekarang menghitung barisnya, seperti yang sudah dilakukan Free Packages: angka polos yang menunjukkan tempat mana di daftar yang sedang kamu lihat selagi menggulir. Hitungannya mulai lagi dari 1 setelah setiap urutan, tab, atau pencarian baru.
- **Hanya penunjuk:** angkanya tidak mengurutkan apa pun; urutannya tetap berasal dari menu. Klik pada “#” tidak mengubah apa pun, dan kotak pencarian di atasnya di Free Packages, yang tidak ada gunanya, sudah hilang.
- **Bisa dimatikan:** opsi baru di pengaturan kedua jendela, disimpan sebagai `row_numbers` di `config.json`.
- **Tes:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

- **Tes:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Diperbaiki – Jendela baru mulus dan menampilkan daftarnya
- **Filter menampilkan gamenya lagi:** *Tersisa*, *Selesai*, dan filter lain di Pencapaian tetap kosong saat diklik. *Free Packages*, pengelola penyimpanan, dan pasar punya kesalahan yang sama. Sekarang satu perubahan hanya butuh beberapa perseratus detik.
- **Guliran dibangun ulang:** satu luncuran yang langsung mengikuti roda dan tidak pernah lebih lama saat program sibuk. Touchpad dan roda yang berputar bebas juga meluncur. Baris digambar sekali, lalu hanya digeser.
- **Gambar sudah ada sebelum kamu datang:** gambar tersimpan dari seluruh pustaka dibaca ke memori setelah mulai. Yang kurang diambil diam-diam dari Steam.
- **Waktu bermain dan Pencapaian langsung berganti,** dan jawaban lambat dari Steam setelah game yang gagal tidak lagi menahan jendela.
- **Bisa disesuaikan:** rasa luncurannya, baris yang digambar, membaca lebih dulu, mengambil lebih dulu, dan memori untuk gambar (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` di `config.json`).
- **Tes:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Diperbaiki – Jendela kecil
- **Jendela baru:** di jendela yang sempit, barisan tombol berlanjut di baris kedua, panel filter terlipat, dan nama game tetap terbaca, bukan menyusut menjadi tiga huruf.
- **Jendela klasik:** baris status di bawah dan tombol impor SteamDB terdorong keluar dari gambar dan sekarang terlihat lagi. Barisan tombol berlanjut di baris kedua, dan filter *Free Packages* terlipat menjadi satu baris di jendela yang rendah (klik pada judulnya membukanya).
- **Baris perintah dan server:** perubahan pada pengaturan keluarga dan target juga diperhatikan selagi pustaka dimuat.
- **Tes:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Diubah – Jendela baru (Qt)
- **Mulus dan modern:** program terbuka dengan jendela baru. Daftar bergulir mulus dan berhenti di baris utuh, dan tampilannya sama di Windows, macOS, dan Linux. Setiap halaman dan setiap opsi sudah ikut pindah.
- **Desain dan cahaya berjalan:** desain siap pakai atau warnamu sendiri, dan cahaya berwarna yang berjalan mengelilingi jendela, kartu, atau tabel. Semuanya bisa disesuaikan dan dimatikan.
- **Tanpa overlay grafis:** jendela menggambar tanpa Direct3D dan OpenGL, jadi MSI Afterburner dan RivaTuner tidak ikut campur.
- **Jendela klasik masih ada untuk sekarang:** *Jendela klasik* di kiri bawah memulai ulang program dengannya, *Jendela baru (Qt)* di pengaturannya membawamu kembali. Game yang berjalan tetap berjalan.
- **Perlu diketahui:** unduhannya lebih besar karena Qt ikut di dalamnya. Di mana jendela baru tidak bisa terbuka (misalnya di macOS sebelum 14), jendela klasik terbuka dengan sendirinya.
- **Diperbaiki – setelah jeda:** kalau program berhenti sejenak karena kamu sedang bermain, perangkat lain sedang dipakai, atau jadwal menyuruhnya, game yang dijeda langsung berakhir lagi setelah mulai ulang dan keluar dari putaran. Sekarang game itu berlanjut.
- **Tes:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Diperbaiki – Mulai ulang setelah pembaruan
- **Jendela bisa langsung dipakai:** katalog toko dan daftar harga dibaca di latar belakang. Sebelumnya, program bisa menampilkan “tidak merespons” selama sekitar sepuluh detik setelah mulai.
- **Game yang berjalan tidak lagi ditampilkan sebagai berhenti:** sampai versi baru mengambil alihnya, tertulis “sedang diambil alih”. *Mulai* tetap terkunci selama itu, jadi tidak ada game yang berjalan dua kali.
- **Monitor yang benar:** jendela yang dimaksimalkan terbuka di monitor tempatnya semula, bukan di monitor utama.
- **Tes:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Ditambahkan – Baris perintah & mode server
- **Ketik, bukan klik:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config`, dan lainnya mengendalikan program yang berjalan, dengan `--json` dan kode keluar untuk skrip.
- **Mode server:** `steam-idle serve` berjalan tanpa jendela sama sekali, dengan pengaturan, jadwal, jeda, remote HP, dan akses AI yang sama. Ia menunggu Steam, menjeda saat Steam hilang, dan berhenti dengan bersih.
- **Image Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` dengan Steam dan jendela browser untuk masuk. Kamu masuk sendiri. Masuk dan idle di dalam container belum diuji dengan akun sungguhan.
- **Bisa disesuaikan:** kelompok pengaturan baru *Baris perintah & mode server* (`cli_*`, `server_*` di `config.json`). Pencapaian butuh `--yes` setiap kali.
- **Tes:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Diperbaiki – Roda mouse menggulir dua jendela sekaligus
- **Hanya jendela di bawah mouse yang bergulir:** dengan tab *Pengaturan* terbuka, memutar roda mouse di jendela kedua (save game, pencapaian, daftar, dialog apa pun) juga menggulir halaman pengaturan di belakangnya. Halaman pengaturan mendengarkan setiap gerakan roda di seluruh program. Sekarang ia hanya bergulir saat mouse ada di atas halaman itu sendiri; kotak teks atau daftar di dalam halaman yang masih bisa bergulir mempertahankan rodanya, dan daftar pilihan atau kotak angka tidak lagi menggerakkan halaman selagi nilainya berubah.
- **Tes:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Diperbaiki – Jendela membeku saat “Cari pembaruan”
- **Tidak ada lagi beku:** kalau Windows tidak mengizinkan program menulis ke foldernya sendiri (biasanya instalasi untuk semua pengguna di Program Files), *Cari pembaruan* – dan pemeriksaan otomatis setiap 6 jam – membekukan seluruh jendela begitu versi baru ditemukan. Game yang di-idle berjalan terus di latar belakang sampai program ditutup. Penyebabnya adalah tes menulis dari pembaru bawaan: Windows menjawab “akses ditolak”, dan fungsi file sementara Python membacanya sebagai “nama ini sudah dipakai” lalu mencoba nama berikutnya – sampai sekitar dua miliar kali. Tes itu sekarang menulis satu file percobaan biasa dan langsung menjawab.
- **Penting untuk 1.3.8–1.4.3:** pasang 1.4.4 sekali dengan `…-Windows-Setup.exe` dari halaman rilis; jendela pembaruan versi lama akan membeku lagi.
- **Tes:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Ditambahkan – Program berbicara 17 bahasa
- **15 bahasa baru:** Prancis, Spanyol, Italia, Portugis (Brasil), Belanda, Polandia, Rusia, Ukraina, Turki, Jepang, Tionghoa (Sederhana), Tionghoa (Tradisional), Korea, Arab, dan Hindi bergabung dengan Inggris dan Jerman – seluruh teks program yang berjumlah sekitar 1.530, dengan placeholder yang sama (sebuah tes memeriksa semuanya).
- **Mengikuti bahasa sistem:** *Pengaturan → Bahasa* mulai dengan *Otomatis / Sistem* (disarankan). Program lalu memakai bahasa tampilan Windows (di macOS/Linux bahasa sistem) dan beralih ke bahasa Inggris kalau bahasa itu bukan salah satu dari 17. Bahasa apa pun juga bisa dipilih secara manual; `config.json` menyimpannya sebagai `language` (kosong = otomatis). Perubahan berlaku setelah mulai ulang, dan program mengatakannya.
- **Angka dan teks Steam cocok:** bahasa yang menulis 1,5 mendapat koma desimal, dan halaman Steam serta nama pencapaian diminta dalam bahasa yang dipilih (bahasa Hindi memakai bahasa Inggris, karena Steam tidak punya bahasa Hindi).
- Bahasa Arab ditampilkan dari kiri ke kanan, karena Tkinter tidak punya tata letak kanan-ke-kiri. Program Flutter masih berbicara bahasa Inggris dan Jerman.
- **Tes:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Tidak ada perubahan tersendiri – lihat [catatan perubahan bersama](CHANGELOG.md).
- **Tes:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Ditambahkan – Simpan seluruh katalog Steam ke cache, cache di foldernya sendiri
- **Seluruh katalog Steam (opsional, bawaannya mati):** *Pengaturan → Simpan seluruh katalog Steam ke cache* memuat daftar aplikasi dan jumlah pencapaian **setiap aplikasi di Steam** (kunci Web API + SteamID64) dan menjalankan pengecekan profil Steam (“Steam is learning about this game”) untuk setiap game dengan pencapaian – game-mu sendiri lebih dulu. Game baru jadi sudah dikenal saat tiba. Disimpan, diurutkan 0 sampai ∞, di `steam_catalog.json`.
- **Perbarui atau buat ulang:** *Perbarui katalog* hanya menanyakan aplikasi yang baru dan berubah (juga otomatis sekali sehari); *Buat ulang katalog …* menghapus `steam_catalog.json` dan `profile_features_cache.json` setelah bertanya dan mulai dari nol. Pengecekan profil lengkap yang pertama butuh sekitar dua hari di latar belakang (satu halaman toko setiap 2,5 detik), setelah itu hanya game baru yang ditambahkan.
- **Free Packages** memakai kembali jumlah pencapaian dari katalog dan tidak lagi menanyakannya ke Steam.
- **Folder cache:** setiap cache sekarang tinggal di foldernya sendiri, terpisah dari pengaturan dan kemajuan – bawaannya `<data folder>\cache`, folder lain apa pun bisa dipilih di pengaturan. Cache yang sudah ada pindah ke sana satu kali, tidak ada yang ditimpa atau dimuat lagi; pembaruan aplikasi tidak pernah menyentuhnya. Kedua program memakai folder yang sama (kunci `cache_dir` di `config.json`).
- **Tes:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Ditambahkan – Unduhan Windows ARM64 native
- **Windows ARM64:** unduhan baru untuk laptop ARM (misalnya Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Jendelanya berjalan sebagai kode ARM64 native, bukan di emulasi x64 milik Windows.
- **Bagian Steam tetap x64:** Valve hanya menyediakan pustaka Steam (`steam_api64.dll`) untuk x64, dan program ARM64 tidak bisa memuatnya. Jadi worker kecil untuk setiap game tetap x64 dan berjalan di emulasi Windows, persis seperti Steam sendiri di laptop ARM. Ia ikut di dalam unduhan ARM64 sebagai `steam_worker_x64.exe`.
- **Pembaruan tetap ARM64:** versi ARM64 hanya memperbarui ke file ARM64, versi x64 tidak pernah mengambilnya.
- **Tes:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI membangun kedua program di mesin Windows ARM64 sungguhan

## [1.1.7] – 2026-12-20

### Diubah – Setiap file JSON bisa dibaca dan terurut
- **Diurutkan A sampai Z, 0 sampai tak terhingga:** setiap file data yang ditulis program (pengaturan, daftar game selesai, pengecekan profil Steam, cache toko, harga …) sekarang mencantumkan entrinya dalam urutan baca: nama menurut abjad, AppID menurut nilai (9 sebelum 10 sebelum 100). Game yang baru diperiksa ditaruh di tempatnya, bukan ditambahkan di akhir.
- **Bisa dibaca di mana-mana:** semua file JSON sekarang memakai tata letak yang mudah dibaca dengan satu entri per baris, tidak ada lagi yang berupa satu baris tanpa akhir. File log tetap seperti semula.
- **Urutan yang punya arti tetap:** daftar yang urutannya penting (aturan koleksi, urutan pencarian, garis waktu) mempertahankannya. Daftar AppID (daftar pengecualian, AppID tambahan, pengecualian jeda) disimpan terurut.
- **Sama di kedua aplikasi:** Python dan Flutter menulis file yang persis sama. File yang sudah ada diurutkan saat disimpan berikutnya.
- **Tes:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` diperluas

## [1.1.6] – 2026-12-20

### Ditambahkan – Setiap rilis punya paket
- **Paket untuk setiap rilis:** workflow *Record a deployment* sekarang juga memeriksa apakah versinya punya paket di ghcr.io. Kalau belum ada, ia membangunnya satu kali dari tag versi itu dan menerbitkannya. Hanya 0.0.3 yang belum ada; semua rilis lain sudah punya.
- **Deployment untuk setiap rilis:** semua 111 rilis, dari 0.0.3 sampai 1.1.4, sekarang dicatat sebagai deployment GitHub yang menaut ke halaman rilisnya.
- **Tes:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Diubah – File .exe Windows tidak lagi terlihat seperti malware bagi Microsoft Defender
- **Bootloader sendiri:** pembelajaran mesin Microsoft Defender menyebut Portable v1.1.4 sebagai “Trojan” – alarm palsu. Penyebabnya adalah bootloader PyInstaller siap pakai (pembongkar kecil di awal .exe), yang dipakai ribuan sampel malware secara identik, byte demi byte. Setiap rilis sekarang mengompilasi bootloader-nya sendiri dari kode sumber, dan sebuah pemeriksaan menghentikan rilis kalau yang standar menyelinap masuk lagi.
- **Detail file:** setiap .exe Windows sekarang menyebut penerbitnya (Rheinwolf), produk, versi, dan hak cipta (klik kanan → *Properti* → *Detail*).
- **FAQ:** apa yang harus dilakukan kalau Defender atau pemindai virus lain melaporkan programnya.
- **Tes:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Ditambahkan – Peta jalan lengkap, setiap rilis menjadi deployment
- **Peta jalan lengkap lagi:** peta jalan di README (Inggris dan semua 16 terjemahan) mencantumkan setiap versi yang dirilis lagi, dari 0.0.2 sampai 1.1.4. Tes baru memastikan tidak ada versi yang bisa dirilis tanpa baris peta jalannya.
- **Deployment:** setiap rilis yang selesai sekarang dicatat sebagai deployment GitHub (environment *release*) yang menaut ke halaman rilisnya – baru setelah semua file terunggah. Versi yang lebih lama bisa dicatat dengan workflow baru *Record a deployment*.
- **Tes:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Ditambahkan – Pengecekan profil Steam: dijelaskan di pengaturan + mulai ulang
- **Pengaturan menampilkan pengecekannya:** di bawah *Seperti profil Steam* ada baris langsung yang mengatakan sudah sampai mana (misalnya *1.514 dari 2.600 game diperiksa – sedang berjalan, sisa paling lama sekitar 45 menit*; kalau selesai: berapa yang dihitung, berapa yang dilewati Steam, berapa yang tidak punya halaman toko), ditambah penjelasan sederhana kenapa angkanya mulai sebagai perkiraan dan menjadi tepat game demi game.
- **Mulai ulang pengecekan …** (bertanya dulu) menghapus `profile_features_cache.json` sepenuhnya, termasuk cadangannya, dan memeriksa setiap game lagi – untuk saat angkanya terlihat salah atau pengecekannya berhenti dengan kesalahan. Pengecekan yang masih berjalan akan berhenti dan tidak bisa menulis kembali file lamanya.
- **Diperbaiki – Angka profil Steam terlalu tinggi:** jalan pintas “lebih dari 100 pencapaian” dan “Kartu Trading Steam” dianggap “dihitung di profil” – salah untuk game lama (“18+”: 5.000 pencapaian, “Deuterium Wars”: kartu, keduanya dilewati Steam). Halaman toko setiap game sekarang dibaca; cache lama melupakan jawaban “dihitung”-nya satu kali dan memeriksanya lagi.
- **Tes:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Ditambahkan – Tetap berjalan di samping jam + ingatan jendela
- **Apa yang dilakukan X:** *Pengaturan → Ekstra → Tombol X jendela*: tanya setiap kali, tetap berjalan di samping jam, atau keluar. Pertanyaannya punya *Ingat pilihanku*.
- **Ikon di samping jam (area notifikasi):** klik kiri = ringkasan kecil dengan warna aplikasi (Waktu bermain, Pencapaian, Free Packages dengan status, bilah kemajuan, angka, dan sisa waktu), klik ganda = buka jendela, klik kanan = menu dengan status, *Buka jendela*, mulai/hentikan Waktu bermain dan Pencapaian, dan *Keluar*. Tooltip menampilkan ringkasan satu baris. Opsional: tombol perkecil juga menyembunyikan ke sana. Berbicara langsung dengan Windows, tanpa paket tambahan.
- **Ingatan jendela:** monitor, posisi, ukuran, dan dimaksimalkan/layar penuh (**F11**) kembali saat mulai berikutnya. Kalau monitor itu sudah tidak ada, jendela terbuka di monitor utama, bukan di luar layar.
- **Autostart *diperkecil*** masuk ke samping jam kalau ikonnya dipakai.
- **Tes:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Diperbaiki – *Hubungkan Claude Desktop* dengan versi Claude Desktop yang lebih baru
- **Kembali ke file yang benar:** versi Claude Desktop yang lebih baru memindahkan datanya ke `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Tombolnya masih menulis ke folder lama, yang hanya menyisakan catatan “sudah pindah”, jadi Claude tidak pernah melihat programnya. Sekarang ia menemukan folder baru (langsung atau lewat catatan itu) dan menulis di sana; begitu Claude sudah pindah, folder lama dibiarkan.
- **“Terhubung” mengatakan yang sebenarnya:** entri lama di folder yang tidak lagi dibaca Claude tidak lagi dianggap terhubung.
- 🔒 Tetap hanya file bernama `claude_desktop_config.json`, di folder `Claude` atau di folder `claude_<id>` yang berada langsung di dalam `Claude-Data`. Dari catatan itu hanya nama foldernya yang diambil, tidak pernah jalurnya.
- **Tes:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Ditambahkan – Asisten AI (MCP)
- **Asisten AI (MCP):** Program berbicara **MCP** (Model Context Protocol), standar terbuka yang dimengerti Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio, dan banyak lagi. Satu antarmuka untuk setiap AI – tidak ada yang butuh antarmuka sendiri.
- *Pengaturan → Asisten AI (MCP) → Izinkan asisten AI.* Klik **Hubungkan Claude Desktop** – atau **Aplikasi AI lain…**, pilih aplikasimu, dan salin teks yang ditampilkannya.
- **Selalu (hanya baca):** status ketiga mode dengan sisa waktu · pencarian di daftar besar (ribuan game) menurut nama, status, kemajuan, jam, atau pencapaian yang tersisa · statistik sebuah daftar · mencari satu game di mana saja · log (rahasia disaring) · peristiwa (putaran selesai, target tercapai, paket ditambahkan) · buku panduan ini dalam 17 bahasa.
- **Hanya dengan *Izinkan kendali*:** mulai/hentikan Waktu bermain, Pencapaian, dan Free Packages · muat ulang pustaka · game sekaligus · mulai/hentikan satu game. Untuk pencapaian, AI juga butuh *ya* darimu di obrolan: AI harus bertanya dulu.
- 🔒 Hanya mendengarkan di **127.0.0.1** – tidak ada apa pun di jaringanmu atau di internet yang bisa menjangkaunya. Butuh **kuncinya sendiri** (bukan kode HP). 10 kunci salah menguncinya selama satu menit. Tidak pernah memberikan kunci Steam Web API, cookie login, kode HP, atau rahasianya. Baris log disaring.
- **Tes:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Ditambahkan – Jumlah pencapaian seperti profil Steam
- **Dua hitungan, masing-masing bisa dinyalakan atau dimatikan:** *Seluruh pustaka* menjumlahkan setiap pencapaian dari setiap game yang kamu miliki (seperti sebelumnya). *Seperti profil Steam* mengeluarkan game yang halaman tokonya bertuliskan “Steam is learning about this game” – Steam tidak menghitungnya di angka pencapaian dan game selesai di profil, itulah sebabnya profil menampilkan lebih sedikit. Kedua sakelar ada di pengaturan di samping *Buka secara alami*; *Kenapa dua angka?* menjelaskannya secara rinci.
- **Bagaimana aplikasi mengetahuinya:** lebih dari 100 pencapaian atau Kartu Trading Steam selalu dihitung; kalau tidak, halaman tokonya dibaca satu kali (satu halaman setiap 2 detik, jadi Steam tidak pernah memblokir) dan diingat di `profile_features_cache.json` (dipakai bersama oleh kedua program).
- **Tes:** 9 tes baru (`test_profile_features.py`), total 579.

## [1.0.8] – 2026-12-20

### Ditambahkan – Target gabungan: game berbayar menurut harga, sisanya menurut waktu bermain
- **Mode target baru *Gabungan*:** game dengan harga di-idle sampai target harga per jamnya (misalnya 0,00 €/jam), sedangkan game gratis, lisensi gratis, aplikasi, alat, dan game tanpa harga di-idle sampai target waktu bermain tetap – keduanya dalam satu putaran.
- **Mulai dengan aman:** selagi harga masih dimuat tidak ada yang mulai; dengan target waktu bermain 0 hanya game dengan harga yang di-idle.
- **Ganti target di tengah putaran:** berpindah antara waktu bermain tetap, tanpa akhir, harga per jam, dan gabungan (atau mengubah jam atau target €/jam) selagi Waktu bermain berjalan sekarang bertanya dulu. Setelah jawaban ya, antreannya disusun ulang dan game berjalan yang sisa waktunya berubah langsung mulai ulang dengan sisa waktu baru – waktu yang sudah dijalani tetap dihitung.
- **Tes:** 6 tes baru (`test_price_target.py`, `test_live_retarget.py`), total 570.

## [1.0.7] – 2026-12-20

### Ditambahkan – Total sisa waktu untuk ketiga mode
- **Satu waktu selesai untuk semuanya:** Baris baru *Total sisa waktu (semua mode)* di bagian atas ringkasan memberitahumu berapa lama sampai Free Packages sudah mengklaim semuanya, setiap pencapaian terbuka, dan setiap game mencapai target jamnya. Mode-modenya berjalan berdampingan, jadi ini bukan jumlah dari ketiga sisa waktu, melainkan saat mode paling lambat selesai – *penghambat*-nya, disebut tepat di samping tanggalnya.
- **Sengaja paralel:** game yang diklaim tiba dengan kecepatan Free Packages yang terukur, game dengan pencapaian dibuka dulu dan di-idle sesudahnya, Pencapaian dan Waktu bermain mempertahankan batasnya masing-masing dan berbagi 32 tempat milik Steam. Ritme harianmu mengubah waktu berjalan menjadi tanggal sungguhan. Kalau tidak ada yang berjalan, ia mempratinjau langkah Free Packages yang kamu centang. Arahkan mouse ke sana untuk perhitungan langkah demi langkah.
- **Tes:** 13 tes baru (`test_total_eta.py`, kasusnya dipakai bersama dengan program Flutter), total 564.

## [1.0.6] – 2026-12-20

### Diubah – halaman Pengaturan memakai lebar layar besar
- **Sampai tiga kolom:** di jendela lebar (mulai sekitar 2100 px, misalnya layar 32" dalam layar penuh) tab Pengaturan menampilkan kelompoknya dalam tiga kolom, mulai sekitar 1300 px dalam dua, di bawah itu dalam satu seperti sebelumnya. Kelompok mana yang ada di kolom mana sudah tetap, jadi tidak ada yang melompat-lompat.
- **Barisan berlanjut, bukan terpotong:** barisan tombol dan kotak isian yang tidak lagi muat di kolom yang lebih sempit berlanjut di baris berikutnya, dan teks petunjuk yang panjang mengikuti lebar kolom.
- **Tes:** 3 tes baru (`test_settings_layout.py`), total 551.

## [1.0.5] – 2026-12-19

### Diperbaiki – “sesi berakhir” padahal kamu sudah masuk
- **Tidak ada lagi "sesi kedaluwarsa" palsu:** setelah sekitar 30 klaim dalam beberapa menit, Steam menjawab yang berikutnya dengan mengirimnya ke halaman login – padahal login-nya sendiri baik-baik saja (pengecekannya mengatakan *sudah masuk* setiap kali). Aplikasi menganggap itu sesi yang kedaluwarsa, memperbaruinya berulang kali, dan akhirnya meminta cookie baru. Sekarang aplikasi memeriksa login-nya: sudah masuk, tetapi dikirim ke halaman login = batas aktivasi Steam, jadi masa jeda biasa dimulai dan sesinya dibiarkan.

### Diubah – Free Packages hanya mengklaim paket
- **Tidak ada lagi rangkaian otomatis:** *Mulai* di Free Packages sekarang hanya mengklaim paket – dengan jeda dan, kalau dinyalakan, putaran tanpa akhir yang mengambil paket berikutnya setelah jeda. Sakelar *Muat ulang pustaka*, *Buka pencapaian*, dan *Idle waktu bermain* sudah hilang: Pencapaian dan Waktu bermain dimulai di tabnya masing-masing, dan Free Packages tidak lagi mengambil alihnya. Pengaturan lama dimatikan otomatis.
- **Tes:** 7 tes baru (`test_login_redirect_limit.py`, `test_claim_only.py`), total 548.

## [1.0.4] – 2026-12-19

### Diperbaiki – Setiap rilis berisi persis versinya sendiri
- **Rilis membangun commit yang benar:** setiap tugas build sebuah rilis sekarang mengambil persis commit yang memulainya. Sebelumnya, sebuah tugas mengambil apa pun yang ditunjuk `main` saat ia mulai, jadi pull request yang digabungkan di tengah build bisa berakhir di bawah nomor versi sebelumnya, atau sebuah versi terlewat (v1.0.0 tidak mendapat unduhan karena ini).
- **Tes:** 3 tes baru (`test_release_workflow.py`), total 541.

## [1.0.3] – 2026-12-19

### Diperbaiki – paket ditambahkan dalam urutan yang ditampilkan daftar
- **Yang terlihat paling atas diambil lebih dulu:** dengan *Pemindaian toko: terbaru* dan daftar yang diurutkan menurut pencapaian, pengklaim mengambil judul terbaru (sering kali tanpa jumlah pencapaian yang diketahui, jadi jauh di bawah daftar) sementara bagian atas daftar tidak pernah bergerak. Sekarang paket diambil persis dalam urutan yang ditampilkan daftar: judul di paling atas diperiksa, ditambahkan, dan meninggalkan daftar *Tersisa*, lalu yang berikutnya naik.
- **Tes:** 3 tes baru (`test_claim_follows_view.py`), total 538.

## [1.0.2] – 2026-12-19

### Diperbaiki – Penyimpanan tahan crash, kedua program sekaligus
- **Tidak ada lagi file yang hilang atau setengah tertulis:** setiap file data (pengaturan, game selesai, riwayat paket gratis, cache, sertifikat remote HP …) ditulis ke file sementara dengan nama unik, diperiksa, dan baru setelah itu dipasang menggantikan yang lama. Crash, listrik padam, atau disk penuh tetap menyisakan versi sebelumnya.
- **Perbaikan otomatis:** versi baik terakhir tetap ada sebagai `<file>.bak`. File yang rusak dipulihkan darinya saat mulai, yang rusak disimpan sebagai `<file>.corrupt`, dan program memberitahumu.
- **Python dan Flutter pada saat yang sama:** menyimpan hanya menulis pengaturan yang kamu ubah dan mempertahankan apa yang sementara itu diubah program lain (pengaturan yang sama: yang disimpan belakangan menang); daftar game selesai digabungkan.
- **Penyimpanan yang gagal ditampilkan:** disk penuh atau tidak adanya akses tulis sekarang memberi pesan yang jelas, bukan gagal diam-diam.
- **Lebih banyak rahasia disembunyikan di log:** token dan kode penyandingan remote HP serta kunci IsThereAnyDeal juga disamarkan.
- **Rilis hanya dengan tes hijau:** sebuah rilis baru dibangun setelah semua tes Python dan Flutter lulus.
- **Dokumen:** pengantar, banner, dan judul README diperbaiki di semua 17 bahasa; halaman wiki *Data dan privasi* menjelaskan penyimpanan yang aman.
- **Tes:** 35 tes baru (penyimpanan aman, kecocokan pengaturan dengan program Flutter memakai data tes bersama, teks antarmuka, AppId Setup), total 535.

## [1.0.1] – 2026-12-19

### Diubah – Design Alpha: daftar file yang disalin, bukan lingkaran berputar
- **Setup Design Alpha – daftar file langsung:** di halaman pemasangan, Setup Design Alpha sekarang menampilkan setiap file yang baru saja disalin, dalam daftar yang ikut bergulir, dengan penghitung (*123 file disalin*). Komet yang berputar-putar sudah pergi. Setup biasa tidak berubah.
- **Tes:** tes Setup diperbarui, total 500.

## [1.0.0] – 2026-12-19

### Diperbaiki – Early Access tidak dikenali, jeda yang salah
- **Early Access sekarang dikenali:** 0.9.8 masih menulis "no free SubID" untuk Idle Medieval Tavern. Alasannya: setiap halaman toko Steam membawa aturan gaya yang menyebut kotak pembelian, bahkan saat halamannya tidak punya kotak pembelian sama sekali, dan pengecekannya menganggap itu kotak sungguhan. Sekarang hanya kotak pembelian sungguhan yang dihitung, jadi daftarnya mengatakan *Early Access tanpa opsi pembelian – tidak lagi dijual ke pemain baru*. Saat `/api/appdetails` tidak tahu apa-apa tentang sebuah aplikasi (game yang dihapus dari toko), halaman tokonya sendiri juga dibaca, bukan lagi "tidak ada halaman toko untuk akunmu".
- **Playtest tertutup:** Gridiron, NightSpawn, dan halaman serupa hanya menawarkan *Request access* – daftarnya sekarang mengatakan *playtest tertutup – hanya lewat "Request access" di halaman toko*.
- **Steam yang memutuskan soal batas, bukan penghitung kami:** penghitung sendiri (sekitar 30 per 90 menit) hanya menebak batas Steam; penambahan manual dan aplikasi lain bisa membuatnya mendahului kenyataan (tertulis 32/30 padahal menambahkan secara manual masih bisa). Saat penghitung bilang "penuh", paket berikutnya tetap dicoba: kalau Steam menerimanya, sejak saat itu Steam yang memutuskan sampai Steam sendiri melaporkan batasnya; baru setelah itu masa jeda dimulai.
- **Tes:** 8 tes baru (`test_store_page_reason_real.py`), total 500.

## [0.9.9] – 2026-12-19

### Diubah – Setup yang lebih pintar, tampilan baru opsional
- **Program yang berjalan ditutup dulu:** sebelum memasang, Setup Windows memeriksa apakah program berjalan dari folder pemasangannya dan bertanya apakah harus ditutup. Ia menutupnya dengan lembut dulu (seperti mengklik X, jadi idle berhenti dengan bersih), dan dengan tegas kalau masih berjalan setelah 6 detik. Salinan portable di tempat lain tetap berjalan.
- **Pintasan desktop saat pembaruan:** pembaruan sekarang menampilkan kotak centang *Pertahankan pintasan desktop*, tercentang kalau pintasannya ada di desktopmu. Hilangkan centangnya dan pintasannya dihapus. Setup gabungan melakukan hal yang sama untuk kedua program.
- **Design Alpha:** Setup tambahan `…-Setup-Design-Alpha.exe` dengan tampilan gelap baru (gambar latar, halaman selamat datang, muncul perlahan, animasi selama pemasangan). Ia memasang program yang persis sama.
- **Tes:** 5 tes Setup baru (`test_combo_installer.py`), total 492; uji coba di Windows sekarang juga memeriksa penutupan dan pintasannya.

## [0.9.8] – 2026-12-19

### Diubah – Alasan jelas untuk setiap judul tanpa lisensi gratis
- **Alasan jelas, bukan “tidak ada SubID gratis”:** kalau sebuah halaman toko tidak menawarkan apa pun untuk ditambahkan, daftarnya sekarang mengatakan kenapa: *berbayar (17,49€, -75%)* untuk game yang hanya didiskon atau sedang akhir pekan gratis, *Early Access tanpa opsi beli – tidak dijual lagi ke pemain baru*, *ditarik dari penjualan*, *belum rilis (segera hadir)*, *gratis dimainkan hanya lewat klien Steam*, atau *tidak ada opsi beli di halaman toko – dihapus dari toko atau tidak dijual di wilayahmu*. Judul berbayar masuk ke kelompok *berbayar* dan diperiksa lagi setelah seminggu. Entri yang dilewati sebelumnya mempertahankan teks lamanya sampai kamu memakai *Coba lagi yang dilewati*.
- **Tes:** 10 tes baru (`test_no_free_sub_reason.py`), total 487.

## [0.9.7] – 2026-12-19

### Diperbaiki – Penghitung saat mencari, jendela di monitor yang benar
- **Penghitung selama pencarian berjalan:** *Dimuat / Total* menampilkan total dari Steam dengan *~* sampai setiap halaman dimuat (Steam hanya memperkirakannya), dan *tersisa* hanya menghitung judul yang sudah dimuat – angka yang sama dengan tab *Tersisa*, misalnya *10.530 tersisa · ~13.104 belum dimuat*. Sebelumnya, judul yang belum dimuat dihitung sebagai tersisa (23.634, bukan 10.530). Baris kemajuannya berbunyi *Dimuat: 11.600 / ~24.704*.
- **Jendela terbuka di monitor yang benar:** jendela tambahan (dialog muat ulang, riwayat, pembersihan lisensi …) dan kotak pesan terbuka di tengah jendela program, di monitor yang sama. Sebelumnya Windows menaruhnya di kiri atas monitor utama – dengan program layar penuh di monitor kedua, itu terlihat seperti crash.
- **Tes:** 8 tes baru (`test_dialog_place_and_counts.py`), total 477.

## [0.9.6] – 2026-12-19

### Diubah – Coba lagi pencapaian yang dilindungi
- **Tombol coba lagi dipindah:** *Coba lagi yang dilindungi* tidak lagi duduk di antara tab Pencapaian seperti tab tambahan. Ia hanya muncul di tab *Diperiksa – dilindungi*, terpisah dan tanpa angka: *🔁 Coba lagi ▾* membuka menu dengan *Semua judul terlindungi (n)*. Satu judul kembali ke *Tersisa* dengan klik kanan › *🔁 Coba lagi judul terlindungi ini*.
- **Tes:** 4 tes baru (`test_retry_protected_menu.py`), total 469.

## [0.9.5] – 2026-12-19

### Diubah – Cache Free Packages bisa dibaca
- **File cache yang mudah dibaca:** `free_cache.json` (pencarian Free Packages) dan `appdetails_cache.json` (harga, game dasar) sekarang disimpan sebagai daftar yang rapi: menjorok, satu entri per baris, bukan satu baris tanpa akhir. Kamu bisa membukanya di editor teks mana pun dan menggulir ke bawah. File yang sudah ada menjadi mudah dibaca saat disimpan berikutnya (pencarian apa pun atau *🔄 Muat ulang*). Program membaca kedua tata letak.
- **Tes:** 3 tes baru (`test_readable_json.py`), total 465.

## [0.9.4] – 2026-12-19

### Ditambahkan – Coba lagi pencapaian yang dilindungi, muat ulang Free Packages yang sesungguhnya, sorotan baris
- **Coba lagi yang dilindungi:** tab Pencapaian punya tombol baru *🔁 Coba lagi yang dilindungi (n)*, seperti *Coba lagi yang dilewati* di Free Packages. Tombol ini mengirim setiap judul dari *Diperiksa – dilindungi* kembali ke *Tersisa*, dan putaran Pencapaian berikutnya memeriksanya lagi dengan daftar Steam saat ini. Pencapaian yang ditandai Steam sebagai dilindungi (hanya server) tetap tidak bisa dibuka oleh alat apa pun – mencoba lagi membantu kalau sebuah game diperbarui atau sesuatu gagal sebelumnya.
- **🔄 Muat ulang benar-benar mulai dari nol:** dialog singkat menanyakan apa yang dihapus: cache pencarian (daftar, total, jumlah pencapaian), cache detail aplikasi (harga, game dasar), yang dilewati otomatis (berbayar, game dasar tidak ada, tidak ada paket gratis …), dan, kalau kamu mau, yang kamu lewati sendiri secara manual. Pilihannya diingat. Judul yang sudah ditambahkan selalu tetap ada. Penghitungnya mulai dari 0 dan bertambah lagi selama seluruh toko dicari. *⚡ Muat SEMUA* sebaliknya mempertahankan semuanya dan hanya melanjutkan dari tempat pencarian terakhir berhenti.
- **Sorotan baris hilang:** mengeklik di mana saja di luar daftar (di atasnya, pada tombol, di daftar lain) atau di bagian kosong daftar sekarang menghapus baris yang disorot. Memilih entri dari menu klik kanan mempertahankannya.
- **Kesalahan pembaruan ditampilkan lagi:** kalau mengunduh pembaruan gagal, jendela sekarang menampilkan pesan kesalahan Steam Idle Automation, bukan crash diam-diam.
- **Tes:** 12 tes baru (`test_retry_protected_reload.py`), total 462.

## [0.9.3] – 2026-12-19

### Diperbaiki – Free Packages: game dasar gratis, game berbayar, tombol coba lagi
- **Game dasar gratis dulu:** saat sebuah DLC butuh game dasar yang gratis juga (free to play atau giveaway -100 %), program menambahkan game dasarnya dulu, baru DLC-nya, bukan melewati DLC itu selamanya. Beberapa game free-to-play (misalnya *Simutrans*) hanya bisa ditambahkan di klien Steam – maka DLC-nya mengatakan itu, dan klik kanan › *Tambahkan game dasar di Steam (klien)* membuka jendela pemasangan Steam (tutup saja, game-nya tetap ada di pustakamu).
- **Yang dilewati kembali sendiri:** DLC yang menunggu game dasar kembali ke *Tersisa* begitu kamu memiliki game dasarnya.
- **Game berbayar tidak dicoba lagi:** pencarian "gratis" di Steam juga mencantumkan game di akhir pekan gratis atau versi uji coba (misalnya *Battlefield 6* seharga 17,49 €). Sekarang game itu dilewati sebagai *Berbayar* bahkan sebelum program mencari lisensinya.
- **Tombol coba lagi diperbaiki:** *Coba lagi yang dilewati ▾* membuka menu: semua paket yang dilewati (kecuali yang sudah dimiliki dan yang dilewati manual) atau satu jenis saja, masing-masing dengan jumlahnya. Sebelumnya tombol ini hanya mengambil kembali paket yang "ditolak", jadi seolah tidak melakukan apa-apa. Yang dilewati karena "Berbayar" diperiksa lagi setelah seminggu.
- **Tes:** 13 tes baru (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Diperbaiki – DLC dan mod tanpa game dasarnya
- **Game dasar dikenali dengan benar:** mod komunitas (misalnya *Turok 2: Rok Match*) sekarang juga diperiksa – data toko Steam tidak menyebut game dasar untuknya, jadi program membacanya dari halaman toko. Kalau layanan detail aplikasi Steam sedang sibuk (sekitar 200 permintaan per 5 menit), halaman toko yang ditanya, jadi DLC tidak lagi lolos.
- **HTTP 500 polos bukan lagi “kemungkinan jeda”:** Steam menolak DLC tanpa game dasarnya dengan HTTP 500 kosong. Program sekarang langsung memeriksa toko; kalau game dasarnya tidak ada, paketnya dilewati untuk selamanya (*butuh game dasar … – Steam menolak klaimnya*) dan tidak dihitung dalam perkiraan jeda. Kalau Steam mengirim kalimatnya sendiri, kalimat itu ditampilkan kata demi kata.
- **Yang dilewati tetap dilewati:** paket yang disimpan sebagai dilewati tidak lagi muncul di bagian atas tab *Tersisa* dengan label *Kesalahan* yang lama setelah *Coba lagi semua yang ditolak*. Mengklaim satu paket secara manual memakai pemeriksaan yang sama.
- **Tes:** 13 tes baru (`test_dlc_base_game.py`), total 437.

## [0.9.1] – 2026-12-19

### Ditambahkan – Mulai bersama PC dan lanjut setelah mulai ulang
- **Autostart:** *Pengaturan › Mulai bersama PC* menambahkan entri saat masuk untuk edisi ini (registry Windows *Run*, folder autostart Linux, LaunchAgent macOS; tanpa hak administrator). Opsi: *lalu lanjutkan idle* (aktif) menunggu sampai Steam berjalan ditambah waktu tenggang (60 dtk, bisa disesuaikan) dan memulai lagi Waktu bermain dan/atau Pencapaian kalau keduanya berjalan sebelum mulai ulang; *diperkecil* (aktif). Tombol Berhenti menghapus catatannya (`resume.json`, dipakai bersama oleh kedua edisi); menutup jendela tidak, jadi listrik padam atau mulai ulang karena pembaruan Windows tidak lagi mengakhiri putaran idle yang panjang.
- **Tes:** 13 tes baru (`test_autostart.py`), total 424.

## [0.9.0] – 2026-12-19

### Dokumen – Wiki lengkap
- **12 halaman wiki dalam 17 bahasa:** pemasangan, langkah pertama, waktu bermain, pencapaian, Free Packages, alat tambahan, remote HP, referensi pengaturan (setiap pengaturan dengan nilai bawaannya), data dan privasi, FAQ dan pemecahan masalah, panduan pengembang.
- **Selalu terkini:** setiap perubahan pada fitur atau pengaturan memperbarui wiki dalam pull request yang sama; tes baru (`tests/test_wiki.py`) memeriksa bahwa setiap halaman ada di semua bahasa dan tautan wikinya berfungsi.
- **Tidak ada yang berubah di programnya sendiri.**

## [0.8.9] – 2026-12-19

### Diperbaiki – Free Packages terus berjalan setelah internet putus
- **Tidak ada lagi kesalahan palsu:** kalau internet putus, paket tidak lagi ditandai gagal (“kesalahan jaringan halaman toko”). Program menyadari bahwa Steam sama sekali tidak bisa dijangkau, menampilkan “📡 Tidak ada internet 0:12:34”, dan menunggu.
- **Lanjut dengan sendirinya:** ia memeriksa setiap 10–60 detik dan melanjutkan dengan paket yang sama begitu koneksi kembali; log mengatakan kapan koneksinya hilang dan kapan kembali. Putusnya internet tidak lagi dihitung sebagai penolakan Steam, jadi tidak bisa memalsukan jeda atau membuat paket yang bagus dilewati otomatis.
- **Pemindaian toko:** internet yang putus tidak lagi menghabiskan jatah percobaan pemindaian – pemindaian berhenti sejenak dan lanjut dari tempat ia berhenti.
- **Tes:** 10 tes baru (`test_offline_resume.py`), total 406.

## [0.8.8] – 2026-12-19

### Dokumen – Wiki ditarik kembali untuk sementara
- **Datang terlalu cepat:** wiki dari v0.8.7 dikeluarkan lagi untuk sementara, supaya v0.8.9 bisa datang lebih dulu. Wiki kembali secara lengkap di v0.9.0.
- **Tidak ada yang berubah di programnya sendiri.**

## [0.8.7] – 2026-12-19

### Dokumen – Wiki lengkap
- **12 halaman wiki dalam 17 bahasa:** pemasangan, langkah pertama, waktu bermain, pencapaian, Free Packages, alat tambahan, remote HP, referensi pengaturan (setiap pengaturan dengan nilai bawaannya), data dan privasi, FAQ dan pemecahan masalah, panduan pengembang.
- **Selalu terkini:** setiap perubahan pada fitur atau pengaturan memperbarui wiki dalam pull request yang sama; tes baru (`tests/test_wiki.py`) memeriksa bahwa setiap halaman ada di semua bahasa dan tautan wikinya berfungsi.
- **Tidak ada yang berubah di programnya sendiri.**

## [0.8.6] – 2026-12-19

### Dokumen – Standar komunitas dan wiki
- **File komunitas:** kode etik, panduan kontribusi, kebijakan keamanan (cara melaporkan celah secara pribadi), pernyataan aksesibilitas, dan halaman dukungan yang baru – semuanya dalam 17 bahasa.
- **Template GitHub:** formulir untuk laporan bug dan permintaan fitur, tautan untuk laporan keamanan pribadi, dan daftar periksa pull request.
- **Wiki:** halaman beranda, pemasangan, dan FAQ dalam 17 bahasa; halamannya tinggal di `docs/wiki/` dan disalin otomatis ke wiki GitHub pada setiap push.
- **Tidak ada yang berubah di programnya sendiri.**

## [0.8.5] – 2026-12-19

### Ditambahkan – Dasbor statistik
- **Halaman Statistik baru:** judul, dimainkan vs. tidak pernah dimulai, total waktu bermain, rata-rata dan median per game yang dimainkan, grafik sebaran waktu bermain, dan game yang paling sering kamu mainkan. Pencapaian: terbuka dari total, game sempurna, game yang dimulai, dan rata-rata penyelesaian.
- **Nilai akun seperti SteamDB:** nilai pustakamu dengan harga normal, harga saat ini, dan harga terendah sepanjang masa (kunci IsThereAnyDeal), nilai game yang tidak pernah kamu mainkan, harga per jammu secara keseluruhan, berapa game yang sudah dibulatkan ke 0,00 €/jam, dan dua daftar: jam termahal dan game yang hampir 0,00 €/jam. *Muat harga* mengambil harga toko tanpa kunci API; harga sendiri selalu menang.
- **Tes:** 6 tes baru (`test_stats_dashboard.py`), total 396.

## [0.8.4] – 2026-12-19

### Keamanan – Pembaruan dan remote HP yang lebih aman
- **Pembaruan terverifikasi:** pembaru bawaan hanya mengunduh dari GitHub lewat HTTPS, memeriksa checksum SHA-256 yang diterbitkan GitHub untuk setiap file rilis, dan menolak file yang tidak cocok – sebelum Setup mulai dengan hak admin. Unduhan sekarang masuk ke folder sementara pribadi yang baru, dan nama file tidak lagi bisa menunjuk ke luar folder itu.
- **Remote HP:** jawaban kesalahan tidak lagi memuat teks kesalahan internal (bisa membocorkan nama folder di PC), dan daftar percobaan kode salah dibatasi supaya banyak alamat yang menebak-nebak tidak bisa memenuhi memori.
- **Pemindaian kode diperiksa:** semua 118 temuan dari pemindaian kode GitHub (CodeQL) sudah ditinjau. Itu alarm palsu: jalur yang “tidak terkendali” berasal dari pengaturanmu sendiri, variabel lingkungan, tes, dan skrip build, dan program selalu dimulai tanpa shell. Satu yang layak diperkuat sudah diperbaiki: lokasi AppImage Linux hanya dipercaya kalau benar-benar menunjuk ke file `.AppImage`.
- **Tes:** 6 tes baru untuk unduhan pembaruan (checksum salah, host asing, pengalihan, nama file tidak aman).

## [0.8.3] – 2026-12-19

### Ditambahkan – Target idle “harga per jam”
- **Target baru per game:** bukan satu target waktu bermain tetap, setiap game bisa berjalan sampai harga per jamnya mencapai sebuah target (Pengaturan › Target). Target bawaan 0,00 €: gamenya berjalan sampai harga ÷ jam dibulatkan ke 0,00 € (di bawah 0,005 €), misalnya 0,49 € → 98 jam, 1,79 € → 358 jam. Batas atas opsional mencegah game mahal membutuhkan ribuan jam. Game gratis dan game tanpa harga tidak disertakan.
- **Empat sumber harga:** harga Steam normal (bawaan), harga saat ini dengan diskon, harga Steam terendah sepanjang masa (IsThereAnyDeal, butuh kunci gratis milikmu sendiri; tanpa itu harga normal yang dipakai), atau hanya hargamu sendiri. Harga toko datang tanpa kunci API dan disimpan di cache selama satu hari di `prices_cache.json`.
- **Harga sendiri:** klik kanan sebuah game › *Tetapkan hargaku sendiri* atau impor CSV (`AppID;price` atau `name;price`). Harga sendiri selalu menang dan disimpan di `own_prices.json`, dipakai bersama oleh kedua aplikasi. Ringkasan menampilkan target setiap game sendiri (misalnya 12,3 / 98).
- **Tes:** 8 tes baru (`test_price_target.py`), total 384.

## [0.8.2] – 2026-12-19

### Keamanan – Sertifikat dari pustaka yang sudah teruji
- **Tidak ada lagi kriptografi buatan sendiri:** kunci dan sertifikat remote HP sekarang dibuat oleh paket `cryptography` (OpenSSL), bukan oleh matematika kurva kami sendiri.
- **Tidak ada yang berubah untukmu:** file yang sama, HP yang disandingkan tetap berfungsi, sidik jarinya hanya berubah kalau sertifikat baru memang sudah waktunya.
- **Menjalankan dari kode sumber:** `start.bat` / `start.sh` memasang `cryptography` sendiri kalau belum ada; tanpa itu remote berjalan tanpa enkripsi dan mengatakannya di log.
- **Tes:** tes sertifikat ditulis ulang (diperiksa dengan OpenSSL), total 376.

## [0.8.1] – 2026-12-19

### Diubah – Perkiraan waktu (ETA) yang lebih pintar
- **Free Packages bertahap:** perkiraannya sekarang membagi daftar tersisa menjadi klaim yang diharapkan dan lewatan cepat (dipelajari dari putaranmu) dan mulai dari batas Steam yang sebenarnya, sekitar 30 lisensi per 90 menit (≈ 20 per jam), bukan dari pengaturan penghitung milik aplikasi. Lalu ia beralih ke kecepatanmu yang terukur; hari-hari terakhir lebih berbobot daripada yang lama.
- **Ritme harian:** program mempelajari pada jam berapa ia benar-benar berjalan. Waktu selesainya sekarang berupa tanggal kalender sungguhan, bukan “kalau PC tidak pernah tidur”.
- **Dijelaskan saat ditunjuk:** arahkan ke kartu ETA untuk melihat setiap tahap: paket tersisa, klaim dan lewatan yang diharapkan, kecepatan terukur, waktu berjalan murni, ritmemu, dan rentang yang realistis (dari – sampai).
- **Waktu bermain & Pencapaian:** selagi Free Packages berjalan, kartunya juga menampilkan berapa lama kalau game yang masih berdatangan ikut dihitung. Pencapaian mempelajari waktu mulai dan detik per pencapaian dari game yang selesai (model linear mungil – satu neuron buatan).
- **File belajar bersama:** kedua program sekarang membaca dan menulis `eta_stats.json` yang sama (versi 2) dan menjaga data satu sama lain.
- **Tes:** 5 tes baru, total 376.

## [0.8.0] – 2026-12-19

### Ditambahkan – Rapikan pustaka secara opsional, bersih-bersih lisensi gratis yang lebih pintar
- **Rapikan koleksi (opsional):** tombol baru di Pengaturan membuat koleksi Steam tambahan dari aturan yang kamu centang: genre toko utama, waktu bermain (tidak pernah / di bawah 1 jam / 1–10 jam / lebih dari 10 jam), terpasang di PC ini, lisensi gratis / aplikasi, dan pencapaian 100 %. Secara bawaan tidak terjadi apa pun. Koleksi dan urutanmu sendiri tidak pernah disentuh: aplikasi hanya menulis dan menghapus koleksi yang dibuatnya sendiri (ditandai dengan awalan nama). Steam harus ditutup, setiap penulisan membuat cadangan dulu, dan *Pulihkan cadangan* mengembalikannya.
- **Bersih-bersih lisensi gratis tahu apa isi sebuah paket:** kolom *Jenis* baru (game, demo, DLC, perangkat lunak, lainnya) dan kolom *Pencapaian*, dibaca dari toko Steam dan disimpan di cache selama 30 hari, ditambah filter jenis, misalnya hanya *Demo*.
- **Game dengan pencapaian dilindungi:** *Lindungi game dengan pencapaian* aktif secara bawaan. Lisensi seperti itu berwarna abu-abu, tidak bisa dipilih, dan tidak ikut dihapus, jadi game gratis dengan pencapaian tetap tinggal sementara demo boleh pergi.
- **Tes:** 12 tes baru (`test_collections_tidy.py, test_license_cleanup.py`), total 371.

## [0.7.9] – 2026-12-19

### Diperbaiki – Jam game yang berjalan ditampilkan terlalu tinggi
- **Jam game yang berjalan:** selagi sebuah game di-idle, ringkasan menambahkan seluruh waktu berjalan di atas angka Steam. Padahal pustaka disegarkan setiap beberapa menit, dan angka Steam sudah memuat sebagian putaran itu – jadi putarannya dihitung dua kali. Sebuah game menampilkan misalnya 30,8 / 26 jam padahal sebenarnya punya 25,9 jam, dan terlihat seolah berhenti di target tidak berfungsi. Berhentinya sendiri selalu benar (setiap game hanya berjalan sampai target + 6 menit). Sekarang daftarnya menampilkan *jam saat mulai + waktu berjalan* (angka Steam hanya menang kalau lebih tinggi).
- **Tes:** 3 tes baru (`test_live_hours.py`), total 348.

## [0.7.8] – 2026-12-19

### Ditambahkan – Pengelola save game
- **Save game:** tombol baru di Pengaturan mencantumkan setiap game dengan save game Steam Cloud di PC ini (file, ukuran, perubahan terakhir). Cadangkan game yang dipilih atau semuanya sebagai file ZIP ke folder cadangan pilihanmu, simpan N yang terbaru per game, dan pulihkan cadangan mana pun. Untuk memindahkan save game ke PC lain, salin folder cadangannya, pilih di sana, lalu pulihkan. Kedua aplikasi memakai format ZIP yang sama.
- **Pemulihan yang aman:** sebelum setiap pemulihan, file saat ini dicadangkan dulu (salinan pengaman ini tidak pernah dibersihkan), file yang tidak ada di cadangan dibiarkan, jalur yang tidak aman di dalam ZIP ditolak, dan aplikasi memperingatkan kalau Steam masih berjalan.
- **Diperbaiki:** tombol *Buka* di samping folder data menampilkan teks milik tombol ruang disk sejak v0.7.6.
- **Tes:** 12 tes baru (`test_savegames.py`), total 345.

## [0.7.7] – 2026-12-19

### Keamanan – Remote HP terenkripsi
- **HTTPS dengan sertifikat milik PC sendiri:** remote HP sekarang berjalan terenkripsi (TLS). Program membuat sertifikatnya sendiri saat mulai pertama kali; kedua program memakainya bersama (`remote_tls_cert.pem` di samping `config.json`).
- **Pinning:** kode QR membawa sidik jari sertifikatnya. Aplikasi HP hanya menerima sertifikat itu, jadi tidak ada orang di Wi-Fi yang sama yang bisa menguping atau berpura-pura menjadi PC-mu. *Pengaturan → Remote HP* menampilkan sidik jarinya.
- **Sertifikat baru – kamu yang memilih:** *tidak pernah*, *setiap kali program dimulai* (bawaan), atau *setiap X hari/minggu*. HP yang disandingkan mengambil alih yang baru dengan sendirinya, diamankan oleh rahasia dari kode QR – tidak perlu memindai lagi.
- **Browser:** remote web menampilkan satu peringatan per sertifikat (buatan sendiri, bukan dari otoritas); itu memang wajar. Enkripsinya bisa dimatikan.
- **Tes:** 11 tes baru, total 344.

## [0.7.6] – 2026-12-19

### Ditambahkan – Ruang disk dan pemasangan
- **Ruang disk & pemasangan:** tombol baru di Pengaturan membuka jendela dengan setiap folder pustaka Steam (ruang kosong dan bilah isi), setiap game terpasang menurut ukuran beserta tanggal terakhir dimainkan, tombol *Buka folder*, dan tombol *Hapus pemasangan di Steam* (Steam yang melakukan penghapusannya).
- **Sisa:** shader cache dan file Workshop dari game yang sudah tidak terpasang, ditambah unduhan terbengkalai dan folder sementara, beserta ukurannya. Sisa yang dipilih hanya masuk ke recycle bin (Recycle Bin Windows, Trash macOS, Trash Linux) – tidak pernah dihapus permanen, dan tidak pernah folder game.
- **Tes:** 7 tes baru (`test_storage.py`), total 333.

## [0.7.5] – 2026-12-19

### Ditambahkan – Wishlist dan alarm diskon
- **Wishlist:** tombol baru *Wishlist …* di tab Free Packages menampilkan wishlist Steam-mu dengan harga hari ini, diskon, dan kapan setiap obral berakhir – diskon terbesar dulu. Klik ganda membuka halaman tokonya.
- **Alarm diskon:** atur diskon minimum (bawaan 50 %) dan/atau batas harga serta seberapa sering diperiksa (jam, 0 = mati). Penawaran baru ditulis ke log satu kali per harga; saat obral berakhir gamenya dilupakan, jadi obral berikutnya dilaporkan lagi (`wishlist_alerts.json`). Berfungsi tanpa login Free Packages – wishlist-nya harus publik, atau kunci Web API diisi.
- **Tes:** 8 tes baru (`test_wishlist.py`), total 326.

## [0.7.4] – 2026-12-19

### Ditambahkan – Tukarkan banyak kunci Steam sekaligus
- **Tukarkan kunci:** tombol baru *Tukarkan kunci …* di tab Free Packages membuka sebuah jendela. Tempel teks apa pun (email, halaman bundel, daftar) – aplikasi menemukan setiap kunci Steam di dalamnya dan menukarkannya di akunmu satu demi satu, dengan jarak beberapa detik, memakai login Free Packages.
- Setiap kunci menampilkan hasilnya (ditukarkan, sudah dimiliki, tidak valid, sudah dipakai, game dasar tidak ada, dikunci per wilayah …). Saat batas per jam Steam tercapai, aplikasi berhenti dan sisanya tetap *menunggu*. File riwayat `keys_redeemed.json` hanya menyimpan kunci dalam bentuk dipersingkat (`ABCDE-*****-*****`).
- **Tes:** 8 tes baru (`test_key_redeem.py`), total 318.

## [0.7.3] – 2026-12-19

### Ditambahkan – steamclient64.dll milik Steam sendiri
- **Pustaka milik Steam sendiri:** selain `steam_api64.dll` milik sebuah game, aplikasi sekarang bisa berbicara dengan Steam lewat `steamclient64.dll` milik klien Steam sendiri (seperti yang dilakukan Steam Achievement Manager). Pustaka itu selalu cocok dengan versi Steam-mu dan sama sekali tidak butuh game terpasang.
- *Otomatis* (bawaan) tetap memakai `steam_api64.dll` milik sebuah game dan hanya beralih ke pustaka milik Steam sendiri kalau tidak ada yang ditemukan. *Selalu milik Steam sendiri* (Pengaturan) memakainya setiap kali.
- **Tes:** 8 tes baru (`test_steamclient.py`), total 310.

## [0.7.2] – 2026-12-19

### Ditambahkan – Jeda selagi kamu bermain sendiri
- **Jeda selagi kamu bermain sendiri:** setiap 10 detik aplikasi melihat aplikasi Steam mana yang berjalan (registry Windows, registry.vdf Linux). Kalau ada game berjalan yang tidak dimulai aplikasi ini, Waktu bermain, Pencapaian, dan pengumpulan kartu dijeda – gamenya berhenti dan yang terpotong kembali ke depan antrean dengan waktu yang sudah dijalaninya.
- Setelah game-mu ditutup sekitar 20 detik, semuanya lanjut dengan sendirinya. Alat yang selalu berjalan (Wallpaper Engine, SteamVR, redistributable, runtime Linux) tidak dihitung; tambahkan AppID lain di *Tidak dihitung sebagai bermain*. Aktif secara bawaan, bisa dimatikan di Pengaturan.
- **Tes:** 8 tes baru (`test_play_detect.py`), total 302.

## [0.7.1] – 2026-12-19

### Ditambahkan – Kumpulkan kartu trading
- **Kumpulkan kartu trading:** tombol baru *Kartu trading* di tampilan Waktu bermain membaca halaman lencanamu di steamcommunity.com (dengan login dari tab Free Packages) dan mencantumkan setiap game yang masih punya kartu tersisa, yang paling sedikit dulu.
- *Mulai mengumpulkan* meng-idle sampai N game ini sekaligus (bawaan 4), melihat halaman lencana lagi setiap beberapa menit (bawaan 20), menghentikan game yang kartunya sudah habis, dan memulai yang berikutnya sampai tidak ada kartu tersisa. Game yang dikecualikan tidak ikut; pengumpulan kartu berbagi batas 32 game milik Steam dengan mode lainnya.
- **Tes:** 10 tes baru (`test_card_farming.py`), total 294.

## [0.7.0] – 2026-12-19

### Ditambahkan – Bersihkan lisensi gratis
- **Bersihkan lisensi gratis:** tombol baru *Bersihkan lisensi gratis …* di tab Free Packages mencantumkan lisensi gratis di akun Steam-mu yang boleh kamu hapus menurut Steam – daftar yang sama dengan Steam › Akun › Lisensi – dengan pencarian dan filter *hanya yang diklaim aplikasi ini*.
- Pilih baris, konfirmasi, dan lisensinya dihapus satu per satu dengan jeda singkat. Tidak ada yang dihapus dengan sendirinya. Paket yang dihapus tidak diklaim lagi oleh putaran Free Packages atau penjaga; mendapatkannya kembali hanya bisa selama masih gratis.
- **Tes:** 6 tes baru (`test_license_cleanup.py`), total 289.

## [0.6.9] – 2026-12-19

### Ditambahkan – Penjaga untuk pembagian gratis berbatas waktu
- **Penjaga:** baris baru di tab Free Packages bertanya ke toko Steam setiap beberapa jam (kamu yang memilih berapa, 0 = mati) game berbayar mana yang sedang diskon 100 % – gratis untuk disimpan – dan mengklaim yang baru dengan sendirinya, selama aplikasi terbuka. Judul free-to-play tidak ikut.
- Ia menghormati batas aktivasimu, melewati yang sudah kamu miliki, klaim, atau lewati, dan hanya melaporkan temuannya kalau klaim otomatis mati atau kamu belum masuk. *Periksa sekarang* langsung menjalankannya; barisnya menampilkan pemeriksaan berikutnya dan terakhir. Mati secara bawaan; kedua aplikasi berbagi file free_watch.json.
- **Tes:** 7 tes baru (`test_free_watch.py`), total 283.

## [0.6.8] – 2026-12-19

### Ditambahkan – Membuka pencapaian secara alami
- **Buka secara alami:** sakelar baru di pengaturan membuka pencapaian yang paling umum dulu – diurutkan menurut berapa banyak pemain di seluruh dunia yang memilikinya – jadi profilmu terisi seperti pada pemain sungguhan, bukan dalam urutan internal gamenya.
- **Jeda acak:** di samping *Jeda* sekarang ada kotak *sampai*. Kalau nilainya lebih besar dari jeda, setiap jeda di antara dua pencapaian punya panjang acak di antaranya (misalnya 5–30 menit). Pratinjau dan konfirmasinya mengatakannya. Keduanya mati secara bawaan; perilaku lama tetap sama.
- **Tes:** 4 tes baru (`test_natural_unlock.py`), total 276.

## [0.6.7] – 2026-12-19

### Ditambahkan – Tampilan pencapaian untuk setiap game (buka atau kunci satu per satu)
- **Klik kanan sebuah game → Tampilkan pencapaian:** sebuah jendela mencantumkan setiap pencapaian game itu dengan statusnya, deskripsi, tanggal kamu membukanya, dan berapa banyak pemain di seluruh dunia yang memilikinya. Pencarian dan filter *Semua / Terbuka / Terkunci* sudah termasuk. Teksnya datang dalam bahasa klien Steam-mu.
- **Buka atau kunci lagi persis yang kamu pilih** – dengan konfirmasi, langsung disimpan di Steam. Mengunci lagi (seperti Steam Achievement Manager) juga menghapus tanggal pembukaannya. Pencapaian 🔒 yang dilindungi (hanya server gamenya yang boleh mengubahnya) tidak ikut. Putaran otomatis tetap tidak pernah menyentuh pencapaian dengan sendirinya.
- **Cara kerjanya:** worker punya dua mode baru, `--list-achievements` dan `--unlock` / `--lock` dengan nama pencapaian; Steam menampilkan gamenya sebagai berjalan selama beberapa detik selagi ia membaca atau menyimpan.
- **Tes:** 8 tes baru (`test_achievement_view.py`), total 272.

## [0.6.6] – 2026-12-19

### Ditambahkan – Free Packages: hanya pembagian gratis, demo benar-benar mati
- **Hanya pembagian gratis (−100 %):** filter baru mengeluarkan game yang selalu gratis (free-to-play) dan hanya menyisakan pembagian gratis berbatas waktu – yang kamu simpan selamanya begitu diklaim. Aplikasi bertanya ke toko Steam tepat sebelum mengklaim (jawabannya disimpan di cache selama seminggu di `appdetails_cache.json`).
- **Demo benar-benar mati:** dengan *Demo* dimatikan, demo yang lolos dari pencarian Steam sekarang dikenali dari detail tokonya dan ikut dikeluarkan. Kedua filter hanya menyembunyikan paket dan tidak pernah disimpan sebagai lewatan, jadi mematikannya mengembalikan semuanya.
- **Tes:** 5 tes baru (`test_cost_filter.py`), total 264.

## [0.6.4] – 2026-12-19

### Keamanan – Cookie login Steam di Windows Credential Manager
- **Tidak ada lagi cookie dalam teks biasa:** di Windows, dua cookie Steam untuk Free Packages (`sessionid`, `steamLoginSecure`) sekarang tinggal di Windows Credential Manager (*Control Panel › Credential Manager › Windows Credentials*, entri `SteamIdleAutomation/FreePackagesCookies`), dienkripsi dengan login Windows-mu. `config.json` hanya menyimpan kolom kosong, jadi folder data yang disalin atau disinkronkan tidak lagi membawa login Steam-mu.
- **Dipindahkan otomatis:** cookie yang ditinggalkan versi lama di `config.json` dipindahkan ke sana saat mulai berikutnya dan dihapus dari filenya. Kedua program berbagi entri itu, jadi masuk satu kali sudah cukup. Mematikan *Simpan cookie* menghapusnya. macOS dan Linux mempertahankan perilaku lama untuk sekarang.
- **Tes:** 7 tes baru (`test_credstore.py`), total 259.

## [0.6.3] – 2026-12-19

### Ditambahkan – Pencapaian yang dilindungi dan perlindungan pengembalian dana
- **Pencapaian yang dilindungi dilewati:** beberapa pencapaian hanya bisa diberikan oleh server gamenya sendiri (Steam Achievement Manager menyebutnya *protected*). Aplikasi membacanya dari cache lokal Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), tidak lagi mencoba membukanya, dan menganggap sebuah game selesai kalau hanya yang dilindungi yang tersisa. Daftarnya menampilkannya sebagai `🔒 n`.
- **Perlindungan pengembalian dana:** Steam mengembalikan uang sebuah game dalam 14 hari setelah pembelian dengan waktu bermain kurang dari 2 jam. Game yang baru pertama kali dilihat aplikasi sekarang dibiarkan sampai 14 hari berlalu atau 2 jam tercapai, jadi idle tidak pernah memakan tenggat pengembalian danamu. Aplikasi mengingat kapan pertama kali melihat setiap game (`first_seen.json`, dipakai bersama oleh kedua program); saat mulai paling pertama, setiap game dianggap lama, jadi tidak ada yang ditahan. Lisensi gratis tidak dihitung, dan memulai game secara manual tetap bisa. Pengaturan: *Perlindungan pengembalian dana* (aktif), hari dan jamnya bisa disesuaikan.
- **Tes:** 8 tes baru (`test_refund_protected.py`), total 252.

## [0.6.2] – 2026-12-19

### Ditambahkan – Free Packages: pemeriksaan sebelum mengklaim
- **Game yang dimiliki langsung dari akun Steam-mu:** satu permintaan ke Steam (`/dynamicstore/userdata`) mencantumkan setiap aplikasi dan paket yang kamu miliki, ditambah wishlist dan daftar abaikanmu. Paket yang sudah kamu punya bahkan tidak dicoba lagi. Pengaturan: *Yang dimiliki dari akun Steam* (aktif).
- **Pemeriksaan awal:** sebelum mengklaim, aplikasi bertanya ke toko Steam apakah paketnya berupa DLC atau soundtrack yang game dasarnya tidak kamu miliki, atau tidak punya halaman toko untuk akunmu (kunci wilayah, dihapus). Paket seperti itu langsung dilewati dan disimpan beserta alasannya, jadi tidak memakan satu pun dari ~30 aktivasi per 90 menit. Jawabannya disimpan di cache selama seminggu (`appdetails_cache.json`). Pengaturan: *Pemeriksaan awal* (aktif).
- **Filter baru:** *Lewati game yang diabaikan* (aktif) dan *Hanya wishlist* (mati). Keduanya hanya menyembunyikan paket dan tidak disimpan sebagai lewatan, jadi mematikannya mengembalikan semuanya.
- **Tes:** 9 tes baru (`test_store_userdata.py`), total 244.

## [0.6.1] – 2026-12-19

### Ditambahkan – Versi portable untuk Linux dan macOS
- **AppImage Linux:** setiap rilis sekarang punya `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` dan `…-linux-arm64-Portable.AppImage` – satu file, `chmod +x`, klik ganda. Tidak ada yang dipasang; `.tar.gz` dan `.deb` tetap seperti sebelumnya.
- **ZIP portable macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` berisi `SteamIdleAutomation.app` bertanda tangan ad-hoc yang sama dengan `.dmg`, ditambah catatan singkat *First Launch*. Ekstrak, simpan di mana saja, mulai (pertama kali: klik kanan → *Buka*).
- **Folder data di samping AppImage:** AppImage berjalan dari folder sementara yang berubah di setiap mulai. Program sekarang memakai folder tempat file `.AppImage` berada sebagai foldernya sendiri, jadi *Folder data → Di samping program* dan `libsteam_api.so` yang ditaruh di sampingnya berfungsi.
- **Diperiksa di setiap pull request:** pemeriksaan baru membangun dan mencoba singkat AppImage (x86_64 + ARM64) dan ZIP macOS. 4 tes baru (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Diperbaiki – Free Packages: batas Steam yang sebenarnya dan pesan kesalahan yang jelas
- **Tidak ada lagi putaran login ulang:** HTTP 403 dari Steam sekarang berarti *paket ini diblokir untuk akunmu* (kunci wilayah atau sudah dipensiunkan), bukan *sudah keluar*. Sebelumnya, satu paket seperti itu (misalnya SubID 105502) membuat aplikasi memperbarui login ribuan kali. Sebuah rem darurat juga menghentikan prosesnya setelah 3 pembaruan sesi dalam 10 menit.
- **Batas Steam yang sebenarnya:** sekitar 30 lisensi gratis per 90 menit, bukan 50 per jam. Aplikasi menghitung aktivasinya sendiri (dipakai bersama oleh kedua program) dan berhenti sejenak sendiri sebelum Steam menolak. Pengaturan: *Batas Steam: maks. aktivasi* dan *per (menit)*, 0 = mati, bebas disesuaikan. Pemasangan baru mulai dengan 30 / 90; pemasangan yang sudah ada mempertahankan 50 / 60 sampai kamu mengubahnya.
- **Semua 84 kode hasil Steam:** setiap jawaban dipilah menurut nomornya dulu (dimiliki, batas, game dasar tidak ada, tidak tersedia, sementara, akun), dan kolom catatan menampilkan pesan Steam dalam bahasa aplikasi – kata demi kata kalau Steam mengirim halaman kesalahan. Paket yang butuh game dasar atau dikunci per wilayah langsung dilewati, bukan dicoba lagi.
- **Log lebih kecil:** di atas 10 MB, file log diganti namanya menjadi `.1` (paling banyak 3 file lama disimpan).
- **Batas log pilihanmu sendiri (tab Log):** bagi log pada ukuran berapa pun atau tidak pernah, simpan bagian lama sebanyak apa pun (0 = semua, yang tertua pergi dulu). Sebuah petunjuk menjelaskan bahwa tanpa pembagian tidak ada yang dihapus otomatis dan hanya “Kosongkan file” yang membebaskan ruang. “Kosongkan file” sekarang juga menghapus bagian lamanya; tingkat log pindah dari Pengaturan ke tab Log.
- **Tes:** 21 tes baru (`test_claim_limits.py`), total 231.

## [0.5.9] – 2026-12-18

### Ditambahkan – kotak pencarian di setiap kolom
- **Pencarian per kolom:** setiap tabel sekarang punya barisan kotak pencarian tepat di judul kolom – ketik di *Nama*, *AppID*, *Waktu bermain*, *Status* … dan hanya baris yang cocok yang tersisa. Beberapa kotak bekerja bersama.
- **Bahasa pencarian mini:** teks biasa (huruf besar-kecil dan urutan kata tidak penting), `!demo` menyembunyikan yang cocok, `>20`, `<5`, `>=`, `<=`, `=`, dan `5..10` membandingkan angka pertama di selnya (jam, %, pencapaian), `a | b` menemukan salah satunya. *Esc* mengosongkan sebuah kotak; kotak yang aktif disorot.
- **Di mana:** tabel pustaka (⏱ Waktu bermain / 🏆 Pencapaian) dan tabel 🎁 Free Packages. Game yang berjalan terus diperbarui selagi sebuah filter dipasang; kolom *#* mempertahankan posisi di daftar lengkap.
- **Tes:** 10 tes baru (`test_column_filter.py`), total 209.

## [0.5.8] – 2026-12-18

### Ditambahkan – Setup gabungan untuk Windows
- **Satu Setup untuk kedua program:** `SteamIdleAutomation-v…-Combo-Setup.exe` yang baru memasang Python/Tkinter dan Flutter/Dart sekali jalan. Setiap program tetap mendapat nama, folder, entri menu Start, penghapus instalasi, dan pemeriksaan pembaruannya sendiri – Setup gabungan hanya menjalankan dua Setup biasa satu demi satu, diam-diam.
- **Juga sebagai pembaru:** kalau dimulai lagi, ia memperbarui program yang sudah terpasang, di foldernya yang ada dan untuk pengguna yang sama. Halaman *Siap* menampilkan apa yang terjadi, misalnya *pembaruan 0.5.7 → 0.5.8* atau *pemasangan baru*.
- **Pilih:** keduanya tercentang; hilangkan centang yang tidak kamu inginkan. Ikon desktop dan *Mulai setelah pemasangan* opsional.
- **Setiap Setup juga pembaru:** Setup Python/Tkinter dan Flutter/Dart sekarang menyadari pemasangan yang sudah ada dan hanya menanyakan yang perlu – tidak ada lagi halaman lisensi, folder, menu Start, atau tugas. Keduanya mempertahankan folder, pintasan, dan mode pemasangan, menutup program yang berjalan, dan menampilkan *Pembaruan 0.5.7 → 0.5.8* sebelum memperbarui di tempat. Pengaturan dan kemajuan tetap ada.
- **Diperiksa di setiap pull request:** sebuah tes Windows membangun Setup gabungan dengan Setup pengganti, menjalankannya dua kali (pasang, perbarui), dan memeriksa bahwa ada dua program terpisah di dua folder.

## [0.5.7] – 2026-12-18

### Ditambahkan – Remote HP
- **Kendali dari HP:** *Pengaturan → Remote HP*. Nyalakan, pindai kode QR, dan browser HP menampilkan ringkasannya: kemajuan, sisa waktu, game yang berjalan, dan mulai/berhenti untuk ⏱ Waktu bermain, 🏆 Pencapaian, dan 🎁 Free Packages.
- **Seperti aplikasi di layar utama:** iPhone *Bagikan → Tambahkan ke Layar Utama*, Android *Instal aplikasi*. Tampilan Steam yang gelap, bahasa Inggris dan Jerman.
- **Daftar dan game satuan:** Waktu bermain, Pencapaian, dan Free Packages dengan pencarian dan filter; mulai atau hentikan satu game dengan satu ketukan; ubah jumlah game paralel; baca log.
- **Notifikasi:** putaran dimulai, selesai, atau berhenti, game mencapai targetnya, paket ditambahkan.
- **Aman:** mati secara bawaan. Setiap permintaan butuh kode penyandingan 8 karakter; 10 kode salah mengunci alamat itu selama satu menit; *Kode baru* memutus setiap HP. Pencapaian hanya mulai setelah konfirmasi di HP. Di perjalanan: Tailscale.
- **Satu remote untuk kedua program:** Python/Tkinter dan Flutter/Dart menyajikan halaman yang sama dan API yang sama.
- **Siap untuk aplikasi native:** API berversi yang terdokumentasi (`docs/REMOTE_API.md`) dengan daftar kemampuan, umpan peristiwa untuk notifikasi push, dan format QR yang bisa dibaca aplikasi.
- **Tes:** 13 tes baru (`test_remote_server.py`), total 191.

## [0.5.6] – 2026-12-18

### Diperbaiki – Satu daftar dalam urutan mulai, dan tab status untuk Pencapaian
- **Tidak ada game tersembunyi saat mulai:** dengan target waktu bermain, hanya jam Steam yang sebenarnya yang menentukan apa yang selesai. Game yang tercatat di `done.json` dari putaran sebelumnya tampil sebagai tersisa tetapi dilewati diam-diam saat mulai (misalnya 30 game di 25,x dari 26 jam).
- **Satu daftar, dikerjakan dari atas ke bawah:** di ⏱ Waktu bermain, game yang berjalan, menunggu, dan tersisa berbagi satu daftar dalam urutan yang dipilih. Game yang berjalan tidak lagi melompat ke blok di atas; ia duduk di tempat yang sesuai jamnya dan naik secara langsung.
- **Tab Pencapaian:** *Semua / Tersisa / Selesai / Diperiksa – dilindungi / Dilewati* di atas tabel, seperti tab Free Packages. Tab ini menggantikan jendela *Tampilkan daftar* yang terpisah.
- **Free Packages:** tautan *Dilewati* membuka tab *Dilewati*, bukan jendela terpisah; *Coba lagi yang ditolak* ada di samping tabnya.
- **Tes:** total 178.

## [0.5.5] – 2026-12-18

### Ditambahkan & diperbaiki – Urutan waktu bermain dan berhenti yang andal di target
- **Urutan untuk ⏱ Waktu bermain:** kotak *Urutan* baru di atas tabel: *sisa waktu paling sedikit dulu* (bawaan – game yang paling dekat ke target mulai dulu), *sisa waktu terbanyak dulu*, *nama A → Z / Z → A*, dan *acak* (dengan *Acak ulang*). Kotak ini mengurutkan tabel dan antrean mulai dengan cara yang sama dan disimpan sebagai `playtime_order`.
- **Game yang menunggu tampil dalam urutan mulai yang sebenarnya:** tabelnya mencantumkannya menurut nama, jadi game berikutnya terlihat acak. Game yang mulai berikutnya sekarang selalu di atas.
- **Game baru mengikuti urutan:** game yang ditemukan oleh penyegaran otomatis masuk ke urutan yang dipilih, bukan ditambahkan di akhir.
- **Tidak pernah melewati target:** game yang menunggu mendapat waktu bermain terbarunya di setiap penyegaran, jadi game yang mendapat waktu bermain di tempat lain tidak dimulai lagi dengan sisa waktu lama yang terlalu panjang. Game yang sudah mencapai target dikeluarkan dan tidak pernah dimulai.
- **Tes:** 12 tes baru (`test_playtime_order.py`), total 175.

## [0.5.4] – 2026-12-18

### Diperbaiki – seluruh pustaka ditemukan lagi (1.500+ judul, bukan ~600)
- **Format cache Steam baru:** klien Steam terbaru tidak lagi menyimpan daftar aplikasi lokal dalam satu file (`appcache/appinfo.vdf`), melainkan dalam 256 file kecil (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Aplikasi tidak mengenal format ini, tidak menemukan judul lokal, dan hanya menampilkan apa yang dikembalikan Steam Web API (sekitar 600 game yang dimiliki dan pernah dimainkan). Lisensi gratis, game free-to-play yang belum dimainkan, alat, dan perangkat lunak dari klien Steam lokal sudah kembali.
- Klien Steam lama dengan satu file itu tetap berfungsi.
- **Tes:** 2 tes baru, total 163.

## [0.5.3] – 2026-12-18

### Ditambahkan – program sendiri dengan nama, catatan perubahan, dan pemeriksaan pembaruannya sendiri
- **Nama jelas di mana-mana:** judul jendela, *Aplikasi & Fitur* Windows, menu Start, dan pintasan desktop sekarang berbunyi *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Pintasan lama bernama *(Python)* diganti saat pembaruan.
- **Catatan perubahan sendiri:** file ini. Program Flutter/Dart punya miliknya sendiri (`CHANGELOG-Flutter.md`).
- **Pemeriksaan pembaruan:** saat mulai, aplikasi mencari rilis yang lebih baru dan hanya menampilkan perubahan program ini. *Perbarui sekarang* mengunduh dan memulai Setup-nya sendiri; salinan portable membuka halaman unduhan. Pengaturan: *Cari versi baru saat mulai* dan *Cek pembaruan sekarang*.
- **Nama file baru:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tes:** 7 tes baru (`test_updater.py`), total 161.

## [0.5.2] – 2026-12-16

### Diperbaiki – paket Windows yang bersih, jumlah pencapaian yang sebenarnya, dan nomor versi yang benar
- **Python dan Flutter tidak lagi saling menimpa:** kedua pemasang Windows memakai AppId, folder, dan nama pintasan yang sama, jadi memasang yang satu menggantikan yang lain dan pintasannya bisa memulai aplikasi yang salah. Edisi Python sekarang punya AppId, folder, dan pintasannya sendiri *Steam Idle Automation (Python)*; edisi Flutter dipasang sebagai *Steam Idle Automation (Flutter)* dan menghapus sisa-sisa Python lama dari foldernya.
- **Nama file yang jelas:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` dan `…-Python-Portable.exe`.
- **Jumlah pencapaian dimuat untuk seluruh pustaka:** aplikasi Flutter bertanya ke Steam satu kali per game (sekitar 1.800 permintaan sekaligus); Steam membatasi sebagian besar, dan game itu tetap *tersisa (?)*. Sekarang ia menanyakan 100 game per permintaan seperti aplikasi Python, mengulangi permintaan yang dibatasi dengan jeda yang makin panjang, dan game tanpa pencapaian (server khusus, alat) dikenali sebagaimana adanya.
- **Versi yang benar di mana-mana:** judul jendela dan bilah samping menampilkan *v2.2* / *v2.3* yang tetap; versinya sekarang berasal dari satu konstanta.
- **Tes:** 2 tes Flutter baru (`ach_counts_test.dart`), total 43.

## [0.5.0] – 2026-12-15

### Ditambahkan – Aplikasi Python: urutan daftar, tab status, dan kartu yang bisa diklik untuk Free Packages
- **Urutan daftar** dengan 8 pilihan yang sama seperti aplikasi Flutter: pencapaian (terbanyak/paling sedikit dulu), nama A–Z / Z–A, AppID (terbaru/tertua dulu), status, dan acak. Ini hanya mengurutkan ulang yang sudah dimuat – tanpa pemindaian toko baru.
- **Tab status** di atas tabel Free Packages: *Semua*, *Tersisa*, *Ditambahkan*, dan *Dilewati*, masing-masing dengan jumlahnya.
- **Kartu yang bisa diklik:** *Cocok* menampilkan semuanya, *Ditambahkan* melompat ke yang ditambahkan, *Sisa waktu* ke yang tersisa.
- **Urutan pemindaian toko terpisah** (relevansi, terbaru, ulasan terbaik) disimpan sebagai `free_store_sort_by`. Pengaturan lama pindah otomatis, jadi kedua aplikasi sekarang membaca `free_sort_by` dengan cara yang sama (urutan daftar).
- **Menyimpan mempertahankan pengaturan aplikasi lain:** aplikasi Python tidak lagi membuang kunci yang hanya dikenal aplikasi Flutter saat menyimpan `config.json`.
- **Tes:** 8 tes baru (`test_free_view.py`), total 154 tes Python.

## [0.4.1] – 2026-12-14

### Diperbaiki
- **Klik tombol tutup yang menembus jendela dimaksimalkan di Windows 10/11 dengan HiDPI & beberapa monitor (`src/steam_idle/app.py`):**
  - Mengaktifkan **Per-Monitor V2 DPI Awareness** native Windows (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` dengan cadangan) sebelum `tk.Tk()` dibuat, dan menskalakan geometri jendela & tinggi baris tabel dengan bersih lewat `get_ui_scale()`. Ini menghilangkan ketidakcocokan area klik pada DPI campuran di Windows 10/11, di mana klik pada tombol **X** kanan atas dari jendela yang dimaksimalkan bisa tembus dan menutup jendela dimaksimalkan di belakangnya (misalnya browser), sekaligus membuat tampilannya tajam di layar 4K/HiDPI.
  - Menambahkan penjaga masuk-ulang (`_closing`) dan `root.destroy()` yang ditunda 50 ms di `on_close()`, supaya Windows selalu menyelesaikan rangkaian peristiwa `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` di jendela kita sebelum jendelanya dilepas.

## [0.4.0] – 2026-12-14

### Ditambahkan & ditingkatkan
- **Dorongan langsung dari Free Packages → Waktu bermain & Pencapaian secara real-time (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Setiap paket yang berhasil diklaim oleh thread **🎁 Free Packages** — baik dari rangkaian klaim yang terus berjalan, tes awal pembuka jeda, atau klaim satu paket lewat klik kanan — sekarang didorong **langsung secara real-time (0 ms)** ke `self.games` dan ke tabel ringkasan **⏱ Waktu bermain** dan **🏆 Pencapaian**, penghitung KPI, dan sisa waktunya (bahkan kalau Waktu bermain/Pencapaian sedang diam, tanpa menunggu muat ulang manual atau cache Web API Steam).
  - Penjadwal **⏱ Waktu bermain** dan **🏆 Pencapaian** yang berjalan menerima game yang baru diklaim langsung ke antrean aktifnya (dengan mengikuti urutan Pencapaian yang aktif); penjadwal **⏸ Siaga** bangun otomatis setelah jeda singkat 2,5 dtk, supaya klien Steam lokal sudah mencatat lisensi barunya sebelum `SteamAPI_Init`.
  - `_merge_live_library()` mempertahankan game real-time yang baru didorong saat jawaban Steam Web API tertinggal, jadi game yang baru diklaim tidak pernah berkedip hilang, dan impor yang hanya berisi SubID otomatis menjadwalkan pencocokan pustaka di latar belakang.

## [0.3.9] – 2026-12-14

### Ditambahkan & ditingkatkan
- **Bilah judul gelap Windows 10/11 yang tetap gelap saat tidak fokus (`src/steam_idle/app.py`):**
  - Menerapkan atribut DWM native Windows (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) pada jendela utama dan setiap dialog (`tk.Toplevel`), jadi bilah atas putih menyilaukan saat jendela kehilangan fokus sudah hilang.
- **Pilihan dropdown / combobox yang bersih tanpa sorotan biru yang menempel (`src/steam_idle/app.py`):**
  - Menyesuaikan `selectbackground` / `selectforeground` milik `TCombobox` dengan tema kotak gelap dan otomatis menghapus pilihan teks setelah `<<ComboboxSelected>>` di setiap dropdown (urutan Pencapaian, urutan Free Packages, Pengaturan, tingkat debug, dll.).
- **Mulai & klaim satuan lewat klik kanan di ketiga mode (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Waktu bermain:** Klik kanan game mana pun → **▶ Idle game ini sekarang** (memulai putaran khusus satu game, atau menaikkannya ke paling depan antrean waktu bermain yang aktif lewat `enqueue_games(..., front=True)`).
  - **🏆 Pencapaian:** Klik kanan game mana pun → **🏆 Buka pencapaian game ini sekarang** (langsung mulai atau menaikkannya ke depan antrean pencapaian yang aktif).
  - **🎁 Free Packages:** Klik kanan paket mana pun → **➕ Klaim paket ini sekarang** (mencari SubID-nya kalau perlu, langsung mengklaim di latar belakang, memperbarui tabel langsung & `claimed_free.json`, dan membangunkan Waktu bermain/Pencapaian yang berjalan).

## [0.3.8] – 2026-12-14

### Ditambahkan – Rilis lintas platform stabil pertama (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Dukungan penuh untuk macOS Apple Silicon (ARM64) & Linux (x86_64 + ARM64):**
  - **Pencarian Steamworks lintas platform (`src/steam_idle/steamworks.py`):** Otomatis menemukan dan memvalidasi pustaka Steamworks native yang cocok dengan OS & arsitektur CPU — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (turun dengan rapi ke dalam pohon `.app` & `.bundle` Unity), dan **Linux** ELF64 (`x86_64` & `aarch64`) `libsteam_api.so`.
  - **Folder Steam, konfigurasi & pembersihan lintas platform (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Otomatis mendeteksi Steam di **macOS** (`~/Library/Application Support/Steam`) dan **Linux** (native `~/.steam/steam`, `~/.local/share/Steam`, ditambah pemasangan **Flatpak** dan **Snap**).
    - Jalur konfigurasi OS native (`~/Library/Application Support/Steam Idle Automation` di macOS, `$XDG_CONFIG_HOME/steam-idle-automation` di Linux, macOS `.app` mengenali bundle `app_dir()`).
    - Deteksi klien Steam lintas platform (`pgrep`) dan **Mulai ulang Steam** yang lembut di macOS (`Steam.app`) dan Linux (native & Flatpak).
    - Pencarian browser mini yang diperluas untuk Chromium/Chrome/Edge/Brave/Vivaldi di macOS & Linux dan pembersihan profil usang yang aman menurut POSIX.
  - **Penghalusan tampilan Tkinter di macOS & Linux (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Klik kanan native macOS (`<Button-2>` dan `Ctrl+Click`), guliran trackpad macOS yang mulus & guliran roda mouse Linux X11 `<Button-4>`/`<Button-5>` di mana-mana, font yang cocok dengan OS, ikon jendela PNG (`root.iconphoto`), pesan `dll_missing` yang netral platform, dan peluncur kode sumber `start.sh` yang bisa dijalankan.
- **Pengemasan multi-platform otomatis & CI di 4 OS (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Pembuat ikon yang murni memakai pustaka standar, menghasilkan `assets/icon.ico`, `assets/icon.png` (256×256), dan `assets/icon.icns` Apple (16–512 px).
  - Setiap rilis sekarang membangun, mencoba singkat, dan menerbitkan **8 aset** di 4 runner GitHub Actions native (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Untuk Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` & `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (bundle `.app` bertanda tangan ad-hoc + symlink `Applications` + catatan untuk mulai pertama kali)
    - **Untuk Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (portable + `install.sh` / `uninstall.sh` / `.desktop`) & `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Untuk Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (portable + `install.sh` / `uninstall.sh` / `.desktop`) & `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP kode sumber & paket GHCR:** `steam-idle-automation-0.3.8.zip` & `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Diperbaiki
- **Tabel Pencapaian & antrean mulai sekarang cocok 1:1 (tidak melompat saat Mulai diklik) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Sebelumnya, game yang sudah tersimpan di `achievements_done.json` tetapi masih punya sisa pencapaian yang dilindungi server / milik DLC (misalnya `244 / 1001`) tetap ditampilkan sebagai **`○ open`** di bagian atas tabel **🏆 Pencapaian** sebelum Mulai diklik — lalu dilewati saat Mulai diklik, jadi seluruh daftar melompat ke kumpulan game yang sama sekali berbeda dan melompat kembali saat Berhenti.
  - Judul yang sudah diproses itu sekarang mendapat status jelasnya sendiri **`✔ checked (protected)`** (`ROW_CHECKED`) tepat di bawah judul yang benar-benar tersisa, jadi baris tersisa yang tampil sebelum Mulai cocok 1:1 dengan `select_achievement_games()` (dalam urutan yang persis dipilih) dan tidak pernah melompat saat mulai atau berhenti, dan kartu KPI **Selesai** cocok dengan jumlah sisa yang tepat.
- **Menu klik kanan di tabel ringkasan (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Klik kanan pada game **`✔ checked (protected)`** / **`✔ done`** mana pun di **🏆 Pencapaian** menawarkan **↻ Periksa ulang pencapaian** (menghapusnya dari `achievements_done.json` dan langsung memasukkannya ke antrean kalau putaran Pencapaian sedang aktif), di samping **🌐 Buka halaman toko Steam** dan **📋 Salin AppID**.

## [0.3.6] – 2026-12-14

### Ditambahkan
- **Urutan pembukaan & ringkasan Pencapaian yang bisa diatur (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Dropdown **Urutan** baru tepat di atas tabel **🏆 Pencapaian** (dan disinkronkan di **Pengaturan → Ekstra**), disimpan sebagai `achievements_order` di `config.json`, mendukung **7 mode urutan**:
    - **📈 Kemajuan (paling dekat ke 100 %)** *(bawaan)*
    - **🏆 Pencapaian terbanyak dulu (banyak → sedikit)** — dari jumlah piala per game tertinggi turun ke yang paling sedikit
    - **🏆 Pencapaian paling sedikit dulu (sedikit → banyak)**
    - **🎯 Paling banyak yang belum terbuka dulu**
    - **🔤 Nama (A → Z)** dan **🔤 Nama (Z → A)**
    - **🎲 Acak** — tetap stabil di setiap penyegaran, dengan tombol khusus **🔀 Acak ulang** yang membuat urutan acak baru saat diklik
  - **Pengurutan ulang antrean langsung & tabel yang persis selaras:** Mengubah urutan (atau mengklik **🔀 Acak ulang**) langsung memperbarui tabel ringkasan, dialog pratinjau antrean, dan antrean Pencapaian mana pun yang **sedang berjalan** (`Scheduler.reorder_pending`) tanpa mengganggu game aktif; game yang baru diklaim/ditemukan otomatis masuk ke urutan yang dipilih, dan baris yang menunggu tampil dalam urutan pengerjaan yang tepat.

## [0.3.5] – 2026-12-14

### Diperbaiki
- **Tes acak & tes jeda yang gagal langsung kembali ke peringkat asalnya (tidak ada baris hijau yang tersangkut) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Sebelumnya, tes acak di `run_deep_sanity_probe()` mengirim `CLAIM_CLAIMING` (menyematkan paketnya di bagian atas daftar **🎁 Free Packages** dalam warna hijau) dan tidak pernah mengembalikannya saat tesnya gagal, jadi paket tes yang ditolak menumpuk permanen di bagian atas daftar dari satu jeda ke jeda berikutnya.
  - Tes acak yang gagal (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) dan tes jeda latar belakang yang gagal dari bagian dalam katalog sekarang langsung mengirim `"waiting"`, jadi setiap tes yang ditolak kembali tepat ke peringkat urutan asalnya (`○ Waiting`) tanpa disematkan di atas.
  - Menghilangkan perebutan antara worker dan tampilan di `_upsert_free_row(..., update_state=False)`, jadi gambar `CLAIM_CLAIMING` yang mengantre tidak pernah bisa menimpa status yang sudah dikembalikan worker ke `"waiting"`, dan membersihkan status `CLAIM_CHECKING` / `CLAIM_CLAIMING` yang tertinggal saat memulai lagi setelah jeda atau menghentikan prosesnya.
- **Warna status yang lebih jelas di tabel Free Packages (`src/steam_idle/app.py`):**
  - **Kuning hangat (`#f0b429`)** sekarang dipakai untuk permintaan yang sedang berlangsung (`⏳ Checking…` / `▶ Adding…`), sedangkan **Hijau (`#a4d007`)** khusus untuk paket yang **benar-benar ditambahkan** (`✔ Added`) — jadi tes yang sedang berlangsung tidak terlihat seperti paket yang ditambahkan.

## [0.3.4] – 2026-12-14

### Ditingkatkan
- **Tes acak seluruh katalog melawan gerombolan 3+ paket gratis yang diblokir (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Sebelum masuk ke jeda 50/jam setelah 3 penolakan Steam berturut-turut (`HTTP 500`), pengklaim sekarang menguji sampai **2 paket acak baru** yang diambil dari **seluruh** sisa katalog (memilih paket acak yang benar-benar baru di setiap percobaan, tidak pernah mengulang yang sudah dicoba).
  - Kalau sebuah paket acak berhasil (`CLAIM_OK`), Steam terbukti 100 % **tidak** sedang dalam jeda: ketiga kegagalan berturut-turut langsung dihitung menuju batas lewatan otomatis 3× masing-masing dan klaim berlanjut tanpa jeda palsu — bahkan kalau 3, 10, atau lebih paket yang dikunci wilayah / dibatasi usia berderet di bagian paling atas katalog (dan bahkan kalau tes acak #1 sial mengenai paket terblokir lainnya!).
  - Tes otomatis selama jeda juga mengambil sampel acak dari seluruh katalog tersisa, jadi tidak ada gerombolan di depan yang bisa menghambat pengenalan dini akhir jeda.
- **Ringkasan pengaturan `debug_log.py` yang lebih bersih:** Menghaluskan regex penyamaran `sessionid=` / `steamLoginSecure=`, jadi placeholder yang sudah disamarkan seperti `free_sessionid=<set len=24>` tidak ditulis ulang dua kali, sementara setiap nilai kredensial yang asli tetap disamarkan.

## [0.3.3] – 2026-12-14

### Ditambahkan
- **Menu klik kanan untuk melewati Free Packages secara manual (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Klik kanan pada baris mana pun di **🎁 Free Packages** langsung memilihnya dan membuka menu gelap bertema Steam dengan **⏭ Lewati paket** (atau **↻ Batalkan lewatan** kalau sudah dilewati), **🌐 Buka halaman toko Steam**, dan **📋 Salin AppID / SubID**.
  - **Berfungsi langsung bahkan di tengah jeda yang aktif:** Lapisan langsung yang aman antar-thread menyalurkan lewatan manual ke proses Free Packages / putaran tes jeda yang sedang berjalan, jadi paket yang macet dilewati tepat di tes berikutnya tanpa berhenti atau memulai ulang.
  - **Kategori khusus “👤 Dilewati manual” (`SKIP_CAT_MANUAL`):** Disimpan di `claimed_free.json`, ditampilkan dengan tepat sebagai *Dilewati – Dilewati manual* di tabel utama (bahkan setelah mulai ulang), dan dicantumkan di bawah kategori & filter berwarnanya sendiri di dialog rincian **`X skipped ↗`** yang bisa diklik (dengan **↻ Coba lagi yang dipilih** sekali klik).

## [0.3.2] – 2026-12-14

### Ditingkatkan
- **Bilah gulir yang selalu terlihat, lebih besar, dan berkontras tinggi untuk katalog raksasa (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Ukuran pegangan minimum 10 % (`MIN_THUMB_FRACTION = 0.10`):** Bahkan dengan 25.000–100.000+ baris di **🎁 Free Packages**, pegangan bilah gulir yang bisa diseret tetap berukuran lega (tinggi ~35–45 px), bukan menyusut menjadi garis mikroskopis 1–2 px, sambil memetakan seluruh daftar secara linear dari baris #1 sampai baris paling akhir.
  - **Gaya permanen, lebih lebar (~19 px), dan berkontras tinggi:** Pegangan biru baja (`#5a84ab` dengan 3 garis pegangan, menjadi lebih terang `#7cc7f4` / `#66c0f4` saat ditunjuk/diseret) di atas jalur gelap `#12161d` — tidak pernah menyatu dengan panel atau bersembunyi sendiri.
  - **Tata letak yang tidak bisa terpotong di mana pun:** Bilah gulir vertikal ditempatkan lebih dulu (`side="right"`) di `VirtualTable`, Pengaturan, dialog Dilewati, dan dialog antrean, dan bilah gulir `ScrolledText` native di tab Log yang suka bersembunyi sendiri diganti dengan `ttk.Scrollbar` permanen yang sama.

## [0.3.1] – 2026-12-14

### Ditambahkan
- **Lewati otomatis paket gratis yang tidak bisa diklaim / dikunci wilayah setelah 3 penolakan yang terkonfirmasi (`src/steam_idle/freepackages.py`):**
  - Kalau satu paket gratis gagal sendirian dengan kesalahan Steam (misalnya `HTTP 500` karena pembatasan wilayah, batas usia, atau lisensi rusak) **3 kali** (bisa diatur lewat `Auto-skip after failures`, `0 = off` di **Pengaturan → Free Packages**), paket itu otomatis dilewati dan disimpan ke `claimed_free.json`, jadi tidak lagi menghalangi bagian depan antrean.
  - **100 % aman terhadap jeda:** Hitungan penolakan **hanya** bertambah kalau klaim berikutnya di putaran yang sama berhasil (`CLAIM_OK`), yang membuktikan Steam tidak sedang dalam jeda 50/jam — paket yang valid yang ditolak bersama-sama selama jeda sungguhan tidak pernah salah dilewati. Percobaan ulang setelah satu kegagalan diselipkan dengan aman di antara paket yang berfungsi, dan tes jeda berputar melewati yang sebelumnya gagal, jadi tidak ada paket rusak yang bisa menghambat pengenalan dini akhir jeda.
- **Dialog rincian “Dilewati ↗” yang bisa diklik di bawah “Ditambahkan” (`src/steam_idle/app.py`):**
  - Mengklik **`X skipped ↗`** tepat di bawah kartu **Ditambahkan** di **🎁 Free Packages** membuka ringkasan yang bisa dicari dan disaring menurut kategori, yang mencantumkan **setiap** paket yang dilewati beserta AppID/SubID, kategori (**✖ Ditolak (3×)**, **🔒 Butuh game dasar**, **– Tidak ada SubID gratis**, **● Sudah dimiliki**), alasan tepatnya, dan waktunya.
  - Termasuk **klik ganda / `Enter`** untuk membuka halaman toko Steam paketnya, ditambah tombol sekali klik **↻ Coba lagi yang dipilih** dan **↻ Coba lagi semua yang ditolak**.

## [0.3.0] – 2026-12-14

### Ditambahkan
- **Pencatatan debug berkelanjutan yang bisa diatur (`src/steam_idle/debug_log.py`):**
  - **Tiga tingkat log** yang bisa dipilih di **Pengaturan → Ekstra** dan langsung di bilah alat tab **📜 Log** (langsung berlaku dan disimpan di `config.json`):
    - **Mati (`off`):** Tidak menulis apa pun ke disk (tidak ada file log yang dibuat).
    - **Hanya yang penting (`important`, bawaan):** Mencatat awal/akhir sesi, perubahan pengaturan/penyimpanan, pemuatan pustaka, mulai/berhenti/siaga/ringkasan, peringatan, kesalahan, dan exception yang tidak tertangani.
    - **Semuanya (`all`):** Jejak diagnosis lengkap dari setiap subsistem (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` HTTP toko/percobaan ulang/429/SubID/klaim/tes jeda, `cleanup`, kait exception `crash`/`tk`).
  - **Satu file berkelanjutan dengan pemisah sesi berupa baris kosong:** Semua log terus ditambahkan ke `steam_idle.log` (tidak pernah ditimpa saat mulai ulang); setiap peluncuran baru menyisipkan **3 baris kosong** dan banner sesi yang jelas (versi, PID, OS, Python, tingkat, folder data).
  - **Penyamaran rahasia otomatis:** Kunci Steam Web API, `sessionid`, `steamLoginSecure`, dan token Steam mentah selalu disamarkan (`<REDACTED>`) sebelum ditulis ke disk atau ditampilkan di jendela.
  - **Bilah alat tab 📜 Log yang ditingkatkan:** Pengalih tingkat langsung, kotak centang opsional **Tampilkan rincian debug di sini** (untuk melihat jejak `[DEBUG/...]` di jendela), tampilan langsung jalur & ukuran file, ditambah tombol sekali klik **📄 Buka file log**, **📂 Buka folder**, **🧹 Kosongkan jendela**, dan **🗑 Kosongkan file**.

## [0.2.9] – 2026-12-14

### Diperbaiki
- **Pengambilan cookie login browser mini di Microsoft Edge pada Windows 11 (`src/steam_idle/steam_login.py`):**
  - Di Windows 11, peluncur ulang lapisan kompatibilitas Edge memulai proses anak (`--edge-skip-compat-layer-relaunch`) dan mengakhiri PID peluncur awal setelah ~0,3 dtk, jadi `capture_steam_login()` melaporkan “dibatalkan” padahal jendela loginnya masih terbuka, dan tidak pernah mengambil cookie setelah masuk.
  - Sekarang meneruskan `--edge-skip-compat-layer-relaunch`, `--disable-background-mode`, dan `--no-service-autorun`, memantau apakah browser mini masih hidup lewat CDP (`/json/list` & WebSocket) alih-alih memercayai PID peluncur, menutup instance yang terisolasi dengan lembut lewat CDP `Browser.close` (tanpa meninggalkan proses yatim dan cookie tersimpan dengan bersih), membersihkan kunci `steam_login_profile` yang usang sebelum peluncuran, dan membuka halaman depan toko Steam biasa, bukan `/account/licenses/`, sebelum menutup otomatis.

## [0.2.8] – 2026-12-14

### Ditambahkan
- **Login browser mini Steam bawaan & pembaruan sesi otomatis 24 jam (`src/steam_idle/steam_login.py`):**
  - **Tombol `🌐 Steam Login` sekali klik** langsung di **🎁 Free Packages** dan di **Pengaturan → Free Packages** – tidak perlu lagi menggali `sessionid` dan `steamLoginSecure` secara manual di DevTools browser (F12)!
  - Membuka popup browser mini yang bersih tanpa bingkai (memakai Microsoft Edge yang sudah ada di Windows, atau Chrome/Brave) langsung di halaman resmi Valve `store.steampowered.com/login/` dengan profil terisolasi (`Documents\Steam Idle Automation\steam_login_profile`). Berfungsi dengan kata sandi, Steam Guard, dan kode QR Steam Mobile; mengambil & memverifikasi kedua cookie otomatis lewat CDP khusus localhost dan menutup browser mininya sendiri.
  - **Pembaruan cookie 24 jam otomatis di malam hari:** Kalau kamu mencentang kotak *“Remember me”* milik Steam satu kali di browser mini, proses Free Packages otomatis memperbarui token `steamLoginSecure` 24 jam yang kedaluwarsa diam-diam di latar belakang (`--headless=new`) dan berjalan terus 24/7 tanpa terputus. Termasuk tombol **✖ Hapus profil login** di Pengaturan untuk keluar dengan bersih kapan saja.

## [0.2.7] – 2026-12-14

### Ditambahkan
- **Sorotan pilihan sebaris penuh & klik ganda ke toko Steam di semua tabel ringkasan (`VirtualTable`):**
  - Mengklik baris mana pun di **🎁 Free Packages**, **⏱ Waktu bermain**, atau **🏆 Pencapaian** menyorot seluruh baris dari kiri ke kanan (`#2e5c8a`) dan membuat pilihannya tetap menempel pada game itu bahkan selagi menggulir atau diurutkan ulang secara langsung.
  - Klik ganda pada sebuah baris (atau menekan `Enter`) langsung membuka halaman toko Steam game atau paketnya di browsermu (`store.steampowered.com/app/<appid>/` atau `/sub/<subid>/`).

### Diperbaiki
- **Crash worker `UnicodeEncodeError: 'charmap'` di `.exe` yang dikemas (`entry.py` & `worker.py`):** Memaksa UTF-8 dengan `errors="replace"` pada `stdout`/`stderr`, menambahkan cadangan buffer UTF-8 di `say()`, dan menjaga awal `--worker`, jadi nama pencapaian non-Latin / emoji tidak pernah lagi memicu popup exception PyInstaller.
- **Cakupan katalog Free Packages yang lengkap 100 % (`29,082 / 29,082`, bukan `20,704 / 29,082`):** Mengalihkan pembacaan halaman demi halaman untuk pemindaian relevansi / pencapaian terbanyak ke urutan `Released_DESC` milik Valve yang pasti (menghilangkan ~15–35 % duplikat antarhalaman dari indeks relevansi Steam yang bergeser-geser) dan otomatis melengkapi entri cache lama yang belum lengkap sambil menyimpan semua jumlah pencapaian yang sudah ada di cache.
- **Sesi Steam yang berakhir di malam hari tidak lagi memblokir & penyegaran `sessionid` otomatis:** Sebelum berhenti pada `CLAIM_AUTH_ERROR`, `claim_free_license` sekarang memeriksa `verify_session()` sekali lagi untuk menyegarkan cookie `sessionid` yang diganti atau menyingkirkan gangguan sesaat; kalau cookie benar-benar kedaluwarsa di malam hari (batas Steam ~24 jam), Free Packages menampilkan peringatan status/lencana di tempat, bukan membekukan tampilan dengan popup, sementara Waktu bermain & Pencapaian tetap berjalan.

## [0.2.6] – 2026-12-14

### Diperbaiki
- **Pemindai Free Packages tidak lagi berhenti setelah beberapa ribu entri (`src/steam_idle/freepackages.py`):**
  - **Lanjut otomatis yang sabar pada `HTTP 429` dengan hitung mundur langsung:** Pencarian toko Valve membatasi permintaan cepat setelah ~20–30 halaman selama 1–3 menit (yang sebelumnya melampaui batas tunggu 30 dtk dan membatalkan pemindaian). Pemindai sekarang langsung menyimpan cache, memperlambat tempo halaman secara adaptif (dasar `0.4 s`, mundur pelan-pelan setelah 429), menunggu habisnya batas Valve secara otomatis (`15 s → 30 s → 60 s …`) dengan status hitung mundur langsung, dan lanjut mulus sampai 100 % lengkap (atau dijeda manual).
  - **Pemulihan dari gangguan jaringan sesaat, `IncompleteRead` & halaman kosong di tengah katalog:** Sekarang menangkap `http.client.HTTPException` (misalnya `IncompleteRead`), otomatis mencoba lagi jawaban `5xx` / kehabisan waktu / JSON terpotong, mencoba lagi halaman kosong yang diterima di tengah katalog alih-alih salah menandai pemindaian selesai terlalu dini, dan menangkap exception pemindaian tak terduga apa pun di worker tampilan, jadi pemindaian tidak pernah berakhir diam-diam.

## [0.2.5] – 2026-12-14

### Ditambahkan
- **Penyegaran otomatis saat mulai & selagi berjalan + mode Siaga / pantau untuk game baru:**
  - **Pustaka segar saat Mulai:** Mengklik **▶ Mulai** di **⏱ Waktu bermain** atau **🏆 Pencapaian** sekarang selalu mengambil pustaka Steam terbarumu dulu (termasuk kemajuan pencapaian terkini untuk Pencapaian), jadi game yang baru ditambahkan langsung ikut.
  - **Penyegaran otomatis berkala (`auto_refresh_minutes`, bawaan `3 min`, `0 = off`):** Selagi Waktu bermain atau Pencapaian aktif atau Siaga, pustaka disegarkan otomatis di latar belakang (dengan penggabungan selisih yang aman, jadi kemajuan tidak pernah dihitung ganda atau berkedip mundur) dan game yang baru ditemukan langsung masuk ke antrean penjadwal yang berjalan.
  - **Bangun seketika lewat Free Packages:** Saat **🎁 Free Packages** mengklaim game baru, penyegaran latar belakang yang ditahan sejenak otomatis membangunkan **🏆 Pencapaian** dan **⏱ Waktu bermain**, jadi game baru dibuka pencapaiannya dan di-idle dengan mulus.
  - **Mode Siaga / jeda (`watch_for_new_games`, aktif secara bawaan):** Saat Waktu bermain atau Pencapaian menyelesaikan semua game tersisa (atau mulai dengan 0 game tersisa), ia tetap bersiaga di **⏸ Siaga** (label kuning di bagian atas + hitung mundur langsung ke pemeriksaan berikutnya) menunggu game baru sampai kamu mengklik **■ Hentikan** secara manual. **Muat ulang** sekarang juga berfungsi langsung selama putaran dan Siaga.

## [0.2.4] – 2026-12-14

### Ditambahkan
- **Tabel katalog lengkap yang tervirtualisasi (`src/steam_idle/virtual_table.py`) – SEMUA paket bisa digulir pada 60 FPS:**
  - **🎁 Free Packages:** Batas tampilan lama 450 baris dihapus sepenuhnya (batas `active`/`pending`/`done`). Setiap paket yang dimuat dan diimpor (10.000–66.000+ entri) sekarang ada di daftar yang bisa digulir – urutannya aktif → semua tersisa/menunggu → semua ditambahkan/dilewati → semua yang sudah dimiliki – dengan kolom peringkat **`#`** baru dan penunjuk rentang langsung (`Rows 1–18 of 66,122`).
  - **⏱ Waktu bermain & 🏆 Pencapaian:** Tabel ringkasan pustaka sekarang juga memakai `VirtualTable`, jadi pustaka dengan 10.000+ judul tetap mulus tanpa tersendat.
  - **Pencarian kepemilikan cepat dari cache:** Pencarian kepemilikan di `packageinfo.vdf` Steam lokal disimpan di cache (TTL 30 dtk, dibatalkan saat pustaka dimuat ulang), jadi aliran langsung 66.000+ paket tidak pernah menahan thread tampilan.

## [0.2.3] – 2026-12-14

### Ditambahkan
- **Perkiraan waktu adaptif di ketiga mode (`src/steam_idle/eta.py` + `eta_stats.json` yang tersimpan):**
  - **⏱ Waktu bermain:** Menampilkan sisa durasi dan perkiraan tanggal/waktu selesai (`Today HH:MM`, `Tomorrow HH:MM`, hari atau tanggal), baik di awal maupun langsung selagi berjalan, dengan memperhitungkan 32 tempat bersama dan beban worker yang sudah dikalibrasi (atau `∞` di mode tanpa akhir).
  - **🏆 Pencapaian:** Memakai jumlah pencapaian yang belum terbuka per game + jeda yang diatur + beban klien Steam per game yang dipelajari, dan menampilkan perkiraan durasi, waktu selesai, laju game/jam, serta tingkat ketepatan (`rough` → `learning` → `precise`).
  - **🎁 Free Packages:** Kartu KPI khusus **Perkiraan selesai (semua yang terbuka)** dengan perkiraan kasar langsung di awal, perlindungan dari lonjakan selama jendela 50/jam pada 90 detik pertama, dan penyesuaian ritme Empirical-Bayes selama berjam-jam & putaran berhari-hari yang disimpan di `Documents\Steam Idle Automation\eta_stats.json` (jadi setelah berjalan 2+ hari, perkiraannya mencerminkan ritme jangka panjangmu yang sebenarnya, juga setelah mulai ulang), ditambah **perkiraan waktu pemindaian** langsung selama `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Ditambahkan
- **32 tempat Steam bersama (`SteamSlotPool`) & Mulai / Hentikan yang sepenuhnya mandiri:**
  - **⏱ Waktu bermain**, **🏆 Pencapaian**, dan **🎁 Free Packages** sekarang bisa dimulai dan dihentikan sepenuhnya secara mandiri – menghentikan yang satu tidak lagi menghentikan yang lain, dan Waktu bermain + Pencapaian bisa berjalan bersamaan sambil berbagi batas keras 32 proses milik Valve tanpa bentrok AppID.
  - **Peringatan 32 tempat** langsung, baik di Pengaturan maupun di label bagian atas, setiap kali alokasi gabungan mencapai `32 / 32` (misalnya `31 Playtime + 1 Achievements`), yang memperingatkan bahwa game sungguhan tambahan yang dimulai di Steam tidak akan mencatat waktu bermain.
- **Jam per putaran tanpa batas (`hours_per_game = 0`) & mode tanpa akhir:**
  - Mengatur **Maks. jam per putaran** ke `0` mematikan batas per putaran, jadi hanya **Target waktu bermain** yang berlaku (setiap game langsung berjalan sampai target + 6 menit).
  - Mengatur **Maks. jam per putaran** dan **Target waktu bermain** keduanya ke `0` mengaktifkan idle tanpa akhir (`∞`) sampai dihentikan, disertai peringatan jelas di Pengaturan bahwa game tidak akan bergilir otomatis.
- **Muat SEMUA Free Packages secara real-time + cache permanen di disk (`Documents\Steam Idle Automation\free_cache.json`):**
  - Mengalirkan **semua** paket gratis yang cocok (tanpa batas 250 entri!) dalam halaman berisi 100 entri dengan pengambilan pencapaian langsung, pengurutan ulang menurun langsung di tabel saat judul dengan lebih banyak pencapaian tiba, pengisian seketika dari cache saat mulai ulang/ganti filter, dan dukungan jeda/lanjut (`⚡ Load ALL` / `🔄 Rescan`).
  - Klaim sekarang berjalan terus-menerus (`free_batch_size = 0` bawaan) langsung dari katalog yang diurutkan secara langsung selagi halaman baru mengalir masuk, menggantikan `Batch x/50` dengan bilah kemajuan keseluruhan untuk semua paket yang cocok.

### Diubah
- **Kotak centang lama “Buka pencapaian” dihapus dari Pengaturan → Ekstra:** Idle waktu bermain dan membuka pencapaian sekarang 100 % terpisah dengan rapi lewat tampilan khusus masing-masing di Ringkasan.

## [0.2.1] – 2026-12-13

### Ditambahkan
- **Tes jeda otomatis (`free_cooldown_probe_enabled`, setiap 60 dtk secara bawaan):**
  - Bisa diatur di **Pengaturan → 🎁 Free Packages – langkah otomatis & jeda**: menguji paket pertama yang ditolak setiap N detik (bawaan 60 dtk) selama jeda bergulir 50/jam milik Valve. Kalau tempat kosong lebih awal (misalnya setelah menambahkan paket sebelumnya di browser atau SteamDB), klaim langsung berlanjut, bukan menunggu penuh 61 menit.
- **Mulai lagi dari depan tanpa kehilangan setelah jeda (`probe_cooldown_ready` & `rejected_items`):**
  - Setiap paket yang ditolak selama atau tepat sebelum jeda (baik karena batas laju yang jelas maupun penolakan HTTP 500 berturut-turut) disimpan dan dicoba lagi dari indeks 0 dalam urutan pencapaian menurun begitu jeda berakhir – tidak ada game yang tertinggal.

### Diubah
- **🎁 Free Packages pindah ke Ringkasan sebagai tampilan ke-3 (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Navigasi tingkat atas yang lebih rapi (`Overview`, `Settings`, `Log`) dan bagian ringkasan + pencarian/filter Free Packages yang ramping, yang menyisakan ruang sebanyak mungkin untuk tabel langsung 6 kolom.
- **Pengaturan sesi web & langkah otomatis pindah ke Pengaturan:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, penyimpanan cookie, batas kelompok/jeda, jarak tes otomatis, dan langkah-langkahnya sekarang tinggal rapi di **Pengaturan**, terjangkau dengan satu klik lewat **⚙ Sesi & langkah**.

## [0.2.0] – 2026-12-13

### Ditambahkan
- **Ringkasan langsung yang rinci di tab 🎁 Free Packages:**
  - Tabel ringkasan lengkap 6 kolom dengan kode warna (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`) yang diperbarui langsung di tempat (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`) dengan bilah kemajuan kelompok dan banner hitung mundur jeda yang mencolok.
- **Urutan 🏆 Pencapaian terbanyak dulu (`achievements_desc`, bawaan untuk preset pencapaian):**
  - Mengambil jumlah total pencapaian yang tepat untuk paket gratis yang belum dimiliki dalam ~2 dtk (`IPlayerService/GetTopAchievementsForGames/v1` dalam kelompok 100 dengan kunci API, atau `GetGlobalAchievementPercentagesForApp/v2` publik secara paralel tanpa kunci) dan mengurutkan calonnya secara ketat menurun, jadi game dengan pencapaian terbanyak diklaim lebih dulu.
- **Tombol ✔ Tes sesi & verifikasi otomatis saat mulai (`verify_session`):** Memastikan cookie `sessionid` + `steamLoginSecure`-mu dengan `store.steampowered.com/account/licenses/`, menampilkan nama akun yang sedang masuk, dan menyegarkan `g_sessionID` otomatis.

### Diperbaiki
- **Penanganan sesi dengan CookieJar (memperbaiki putaran pengalihan 302 yang membuat semua halaman toko dilewati):** `SteamWebSession` sekarang memakai `http.cookiejar.CookieJar` sungguhan, jadi pengalihan `Set-Cookie` milik Steam berhasil dengan bersih dan setiap halaman toko Free-to-Play saat masuk menemukan `AddFreeLicense(subid)` yang tepat.
- **Pengenalan jeda 50/jam Steam yang akurat:** Mengenali HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, pesan batas laju dalam bahasa Inggris & Jerman, dan 3 penolakan berturut-turut (misalnya HTTP 500) sebagai jeda – dan tidak pernah mengubur permanen entri yang dibatasi atau gagal di `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Ditambahkan
- **Tab 🎁 Free Packages & langkah otomatis (berjalan terus di latar belakang – tidak pernah berhenti seperti tab browser):**
  - **Pencarian & filter paket gratis toko Steam yang rinci:**
    - Preset 1 klik: **📦 SEMUA paket** (~66 ribu+), **🎮 Semua tanpa demo** (~29 ribu+), **🏆 Tanpa demo + pencapaian** (~10 ribu+), dan **🎯 Game + pencapaian** (~7,6 ribu+).
    - Kotak centang jenis yang terperinci (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), filter fitur (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), pencarian kata kunci opsional, urutan (`Relevance`, `Newest first`, `Best rated`), dan tabel pratinjau langsung.
  - **Impor SteamDB / SubID:** Tempel SubID atau skrip dari `https://steamdb.info/freepackages/` – mengambil SubID dengan bersih dan langsung melewati paket yang sudah dimiliki lewat `appcache/packageinfo.vdf` (<10 md).
  - **Pengklaim `AddFreeLicense` yang sadar batas laju:** Menghormati batas Valve 50 paket gratis/jam dengan ukuran kelompok (bawaan 45), jeda (bawaan 61 menit), dan jeda antarpermintaan yang bisa diatur, penanganan HTTP 429, serta penyimpanan di `claimed_free.json`.
  - **Langkah otomatis dari awal sampai akhir:** Merangkai dengan mulus **1. Tambahkan Free Packages → 2. Muat ulang pustaka → 3. Buka pencapaian → 4. Idle waktu bermain** dengan **Putaran terus-menerus** opsional yang menunggu jeda per jam di latar belakang dan otomatis mengambil kelompok berikutnya.
  - **Penanganan sesi web Steam yang mengutamakan privasi:** `sessionid` dan `steamLoginSecure` secara bawaan hanya tinggal di RAM (tidak pernah dicatat di log, tidak pernah ditulis ke `config.json` kecuali pengguna sengaja mengaktifkan *Simpan cookie*).

## [0.1.8] – 2026-12-13

### Ditambahkan
- **Pembersihan sisa Steam otomatis (`cleanup_steam_leftovers`, aktif secara bawaan):**
  - Setelah worker menyelesaikan game yang **tidak terpasang** (tanpa `appmanifest_<appid>.acf` di pustaka Steam mana pun), aplikasi otomatis membersihkan folder kerangka `steamapps/shadercache/<appid>` yang kosong (0 file) dan kunci registry yatim `HKCU\Software\Valve\Steam\Apps\<appid>` yang dibuat Steam – game yang benar-benar terpasang dan cache yang tidak kosong tidak pernah disentuh.
- **Tombol perawatan Steam sekali klik di Pengaturan:**
  - **🧹 Bersihkan sisa Steam sekarang** membersihkan folder shader cache kosong dan kunci registry yatim yang sudah menumpuk di semua pustaka Steam.
  - **🔄 Mulai ulang Steam** memulai ulang klien Steam dengan lembut (`steam.exe -shutdown` → dibuka lagi tanpa keluar dari akun) untuk langsung menghilangkan keanehan tampilan “terpasang” di memori Steam.
- Tip yang jelas di tampilan (di ringkasan, di Pengaturan, dan di log setelah putaran) yang menjelaskan bahwa game tidak terpasang yang sementara muncul sebagai “terpasang” di Steam memakai 0 byte di disk dan langsung kembali normal begitu Steam dimulai ulang.

### Diubah
- Worker tidak lagi mengatur `SteamOverlayGameId`, jadi penggambar overlay game Steam tidak menempel percuma pada worker latar belakang tanpa jendela.

## [0.1.7] – 2026-12-13

### Ditambahkan
- **Kunci API & SteamID64 opsional (langsung berfungsi tanpa penyiapan):**
  - Kalau tidak ada kunci Steam Web API yang diisi, aplikasi otomatis mendeteksi akun Steam yang aktif dari `config/loginusers.vdf` (dengan `userdata/` sebagai cadangan), memuat seluruh pustaka langsung dari cache klien Steam lokal, dan membaca jumlah pencapaian yang tersimpan secara lokal dari `appcache/stats/*.bin` memakai pembaca lompat yang cepat (<1 dtk untuk ratusan game).
  - Kalau kunci API diatur, kunci itu tetap aktif dalam **mode hibrida** (Steam Web API + cache lokal) untuk waktu bermain cloud lengkap di semua perangkat dan jumlah pencapaian yang 100 % lengkap sejak awal.
- Penunjuk **Mode aktif** langsung dan dialog perbandingan **ℹ️ Kelebihan & kekurangan** di **Pengaturan → Akun Steam (opsional)**, ditambah tabel perbandingan rinci di `README.md`.

### Diubah
- Saat dibuka pertama kali, tab Pengaturan tidak lagi dipaksakan kalau tidak ada kunci API – pustaka langsung dimuat dari klien Steam lokal.

## [0.1.6] – 2026-12-13

### Ditambahkan
- Pengaturan terpisah **Game sekaligus (1–32)** untuk mode Pencapaian (`achievements_max_parallel`, bawaan: **1**), sepenuhnya mandiri dari batas game paralel milik idle waktu bermain.
- Pratinjau tempo langsung, dialog konfirmasi, dan kartu **Sedang berjalan** (`0 / 1` di tampilan Pencapaian vs. `0 / 30` di tampilan Waktu bermain) sekarang mencerminkan batas paralel khusus Pencapaian.

## [0.1.5] – 2026-12-13

### Diperbaiki
- Mengklik **Mulai** selagi berada di ringkasan **🏆 Pencapaian** sekarang langsung memulai mode Pencapaian (bukan berpindah kembali ke Waktu bermain), dan label tombolnya menyesuaikan otomatis (**▶ Mulai (Waktu bermain)** / **▶ Mulai (Pencapaian)**).
- Menambahkan pratinjau langsung dalam teks biasa di **Pengaturan → Tempo pencapaian**, jadi `Max. per game (0 = all)` vs. `Delay (sec.)` langsung jelas sekali lihat.
- Idle waktu bermain dengan pencapaian aktif sekarang tidak lagi menanyakan statistik untuk game tanpa pencapaian tersisa, dan pencapaian yang dilindungi server tidak lagi membuat game selamanya belum selesai.

## [0.1.4] – 2026-12-13

### Ditambahkan
- **Ringkasan Pencapaian** yang lengkap di samping ringkasan waktu bermain, langsung berganti di tab Ringkasan (**⏱ Waktu bermain** | **🏆 Pencapaian**):
  - Menampilkan setiap judul di pustakamu – game yang berjalan dulu, lalu game dengan pencapaian yang belum terbuka (paling dekat ke 100 % dulu), game selesai (100 %), game tanpa pencapaian, judul yang dikecualikan, dan yang tersaring – dengan `unlocked / total`, bilah kemajuan per game, dan status.
  - Bilah kemajuan pencapaian keseluruhan untuk semua game terhitung yang punya pencapaian, menampilkan game selesai maupun total pencapaian `unlocked / total`.
  - Pemuatan otomatis jumlah pencapaian di latar belakang untuk seluruh pustakamu lewat API kelompok Steam (`IPlayerService/GetTopAchievementsForGames/v1/`), ditambah pembaruan tabel dan kemajuan langsung setiap kali sebuah pencapaian terbuka.
- **Tampilkan daftar** sekarang menyesuaikan dengan mode ringkasan yang aktif (menampilkan antrean waktu bermain atau game dengan pencapaian yang belum terbuka beserta jumlah sisanya).

### Diubah
- **🏆 Hanya pencapaian** otomatis melewati game yang pencapaiannya sudah 100 % (dan game dengan 0 pencapaian) tanpa memulai worker yang tidak perlu, mendahulukan game yang paling dekat ke 100 %, dan mengalihkan ringkasan ke **🏆 Pencapaian**.

## [0.1.3] – 2026-12-13

### Ditambahkan
- Pengaturan tempo pencapaian (untuk **Hanya pencapaian** maupun idle waktu bermain):
  - **Maks. per game** (`--achievements-max`, `0 = all`): membatasi berapa pencapaian yang dibuka per game dalam satu putaran. Game dengan sisa pencapaian terkunci tidak ditandai selesai di `achievements_done.json`, jadi putaran berikutnya lanjut dengan rapi.
  - **Jeda (detik)** (`--achievements-delay`, `0 = instant`): menunggu sejumlah detik yang bisa diatur di antara setiap pencapaian yang dibuka, dan memanggil `StoreStats()` setelah setiap pembukaan, jadi Steam mencatat waktu yang berbeda-beda sementara Hentikan tetap langsung bereaksi.
- **Folder data** bersama yang bisa dipilih di Pengaturan (bawaan: `Documents\Steam Idle Automation` – dipakai bersama oleh versi terpasang, `.exe` portable, dan versi dari kode sumber), bisa diganti antara **Dokumen (dipakai bersama)**, **Di samping program (portabel)**, **AppData**, dan **Folder sendiri…** dengan tombol **Telusuri…** dan **Buka**. File `config.json` / `done.json` / `achievements_done.json` yang sudah ada diimpor otomatis saat mulai pertama kali tanpa menghapus aslinya.

### Diubah
- Tab Pengaturan sekarang bisa digulir, jadi Simpan dan Reset tetap terjangkau di layar yang lebih kecil atau dengan penskalaan DPI Windows yang tinggi.

## [0.1.2] – 2026-12-13

### Diperbaiki
- Pencapaian sekarang berfungsi dengan salinan `steam_api64.dll` SDK 1.35–1.49 yang tidak mengekspor `SteamAPI_SteamUserStats_v011` atau `SteamUserStats()`: pembungkusnya sekarang mengambil `ISteamUserStats` lewat `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` memakai versi ABI yang tepat, yang dideteksi dari ekspor DLL-nya (mencegah ketidakcocokan vtable).
- `load_stats()` sekarang menunggu sampai status pencapaian pengguna benar-benar diterima dari Steam (bukan hanya jumlah di skema), mengulangi `StoreStats()` satu kali setelah memproses callback kalau perlu, dan melewati DLL kuno sebelum 1.24 tanpa ekspor pencapaian datar selama pencarian DLL otomatis.

## [0.1.1] – 2026-12-13

### Diperbaiki
- Workflow rilis Windows sekarang menjalankan tes singkat file program lewat `python packaging/build.py --smoke-test` (`subprocess.run`), bukan PowerShell, yang memastikan `.exe` portable dan `.exe` Setup terunggah dengan andal ke GitHub Releases.

## [0.1.0] – 2026-12-13

### Ditambahkan
- Pembaca pustaka klien Steam lokal (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf`, dan `userdata/<id>/config/localconfig.vdf`): menemukan lisensi gratis, game yang sedikit atau belum dimainkan, serta aplikasi/alat yang dimiliki yang tidak disebut Steam Web API, beserta waktu bermain lokal yang sebenarnya dan tanda pencapaiannya.
- File program Windows siap pakai – tidak perlu memasang Python:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): satu `.exe` mandiri yang menyimpan pengaturan, kemajuan, dan log tepat di sampingnya sendiri.
  - **Pemasang** (`SteamIdleAutomation-v0.1.0-setup.exe`): pemasang Inno Setup dengan entri menu Start, pintasan desktop opsional, penghapus instalasi, dan penyimpanan data pengguna yang rapi di `%APPDATA%\Steam Idle Automation`.
- Pencarian `steam_api64.dll` otomatis dari game Steam yang terpasang (mengutamakan DLL 64-bit modern dengan dukungan pencapaian; DLL yang ditaruh manual di samping program tetap didahulukan).
- Ikon aplikasi (`assets/icon.ico`), skrip build lokal (`packaging/build.py`), dan build rilis Windows otomatis di GitHub Actions.

### Diubah
- File program yang dikemas menjalankan worker latar belakang lewat `--worker`, bukan `python -m steam_idle.worker`.
- Ringkasan pustaka di log sekarang menghitung semua aplikasi dan alat yang ditemukan secara lokal, bukan hanya yang terpasang.

## [0.0.9] – 2026-12-13

### Ditambahkan
- Lebih banyak sumber: lisensi gratis (`include_free_sub`), judul yang belum ditinjau Valve, setiap aplikasi/alat/perangkat lunak yang terpasang di folder pustaka Steam mana pun, dan AppID-mu sendiri.
- Filter di ringkasan: Game, Gratis, Aplikasi & alat, AppID sendiri, ditambah pencarian nama. Hanya judul yang lolos filter yang di-idle.
- Tombol 🔄 Muat ulang; pustaka dimuat otomatis saat jendela terbuka.

### Diubah
- Ringkasan selalu menampilkan seluruh pustaka: jenis, jam (dimainkan / target), kemajuan dalam persen, dan status (berjalan, menunggu, tersisa, selesai, dikecualikan, tersaring) untuk setiap judul. Judul yang berjalan dicantumkan lebih dulu.
- Bilah kemajuan keseluruhan sekarang mencakup seluruh pustaka (judul yang dikecualikan dan tersaring tidak dihitung).

### Diperbaiki
- Pesan kesalahan saat memuat pustaka bisa membuat jendela crash, bukan ditampilkan.

## [0.0.8] – 2026-12-13

### Ditambahkan
- Tombol “🏆 Hanya pencapaian”: membuka semua pencapaian dari setiap game yang punya, tanpa meng-idle waktu bermain. Setiap game hanya terbuka beberapa detik, sampai jumlah yang diatur pada saat yang sama. Daftar pengecualian tetap berlaku; game tanpa pencapaian dilewati.
- File kemajuan terpisah `achievements_done.json`; daftar selesai menampilkan pencapaian yang dibuka per game, dan log menampilkan totalnya untuk putaran itu.
- Opsi worker `--achievements-only`.

## [0.0.7] – 2026-12-13

### Diubah
- “Lewati game di atas” sekarang menjadi **target waktu bermain**: setiap game hanya berjalan sampai sedikit melewati target (+6 menit cadangan), misalnya sudah dimainkan 12,5 jam dan target 13 jam → berjalan 0,6 jam. “Jam per game” sekarang menjadi batas atas untuk satu putaran.
- Antrean mulai dengan game yang paling dekat ke target. Tampilan daftar menunjukkan berapa lama setiap game akan berjalan, dan perkiraan sisa waktu memakai waktu berjalan setiap game sendiri.
- Game yang terpotong oleh batas atas tidak ditandai selesai, jadi putaran berikutnya melanjutkannya.

## [0.0.6] – 2026-12-13

### Ditambahkan
- Ringkasan langsung: tabel game yang berjalan dengan status, waktu berjalan, sisa waktu, dan bilah kemajuan; kartu untuk berjalan, menunggu, selesai, dan total sisa waktu; bilah kemajuan keseluruhan; daftar “Berikutnya” dan “Selesai di putaran ini”.
- Desain gelap modern dengan tab (Ringkasan, Pengaturan, Log).

### Diubah
- Pengaturan dikelompokkan dan dijelaskan; kotak AppID tes ditandai jelas hanya untuk tombol Tes, dan ringkasan mengatakan bahwa Mulai memuat seluruh pustaka otomatis.

## [0.0.5] – 2026-12-13

### Ditambahkan
- Antarmuka grafis (`start.bat`): kotak untuk kunci API (disembunyikan), SteamID64, jam per game, game pada saat yang sama, batas waktu bermain, daftar pengecualian, pencapaian, dan bahasa; tombol Tes, Tampilkan daftar, Mulai, Hentikan, dan Reset daftar selesai; log langsung dan baris status.
- Pemuatan pustaka lewat `IPlayerService/GetOwnedGames` termasuk game free-to-play yang pernah dimainkan, dengan pesan jelas untuk kunci yang salah atau profil privat.
- Antrean dengan sampai 32 game paralel, yang melewati game selesai, dikecualikan, dan sudah lama dimainkan; kemajuan disimpan di `done.json`, pengaturan di `config.json`.
- Perkiraan durasi total di tampilan daftar.
- Semua game ditutup dengan bersih saat Hentikan diklik dan saat jendela ditutup.
- File log `steam_idle.log` (antarmuka) dan `test_worker.log` (skrip tes).

## [0.0.4] – 2026-12-13

### Ditambahkan
- Worker latar belakang `steam_idle.worker`: mendaftar ke Steam dengan AppID sebuah game lewat `steam_api64.dll` (ctypes), berjalan selama waktu yang ditentukan, dan menutup diri dengan bersih.
- Dukungan untuk berbagai versi SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 dan pengakses lama; `RequestCurrentStats` opsional).
- Pembukaan semua pencapaian secara opsional (`--achievements`, mati secara bawaan).
- Berhenti lewat file penghenti, pengawas proses induk, atau Ctrl+C.
- `test_worker.bat`: tes klik ganda dengan AppID 480 (Spacewar) selama 2 menit.
- Tes otomatis dengan pustaka Steam tiruan dan workflow tes.

## [0.0.3] – 2026-12-13

### Diperbaiki
- Workflow rilis sekarang mengambil kodenya dengan git biasa, karena `actions/checkout` tidak mendukung repositori SHA-256.

## [0.0.2] – 2026-12-13

### Ditambahkan
- Kerangka proyek: README, lisensi MIT, `.gitignore`, catatan perubahan.
- Workflow rilis dan paket otomatis (GitHub Actions).
- Panduan pemasangan dan peta jalan.
- Terjemahan README dan catatan perubahan ke 16 bahasa (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Ditambahkan
- Commit awal: repositori dengan README-nya.
