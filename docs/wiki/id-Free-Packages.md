# Free Packages 🎁

Steam rutin membagikan game, DLC, dan alat secara gratis ("lisensi gratis"). Program menemukannya dan menambahkannya ke akunmu – seperti kolektor yang berjalan keliling toko dan mengambil setiap sampel gratis.

## Login

Mengklaim butuh login toko Steam (cookie `sessionid` + `steamLoginSecure`).

1. Tab 🎁 → **🌐 Login Steam**. Sebuah jendela browser kecil (Edge/Chrome/Brave) terbuka.
2. Masuk seperti biasa (termasuk Steam Guard). Jendelanya menutup sendiri.
3. Cookie disimpan di `config.json`, terenkripsi dengan AES-256-GCM di setiap sistem (sejak 1.3.6; sebelumnya Windows menyimpannya di Credential Manager), tidak pernah sebagai teks biasa. *Ingat saya* memperbaruinya setiap 24 jam di latar belakang.
4. **Sejak 1.2.7** login juga bertahan melewati pembaruan dan mulai ulang: saat program mulai tanpa cookie, program membacanya dari browser mini di latar belakang (browser itu menyimpan login Steam-nya sendiri). Menutup jendela login dihitung sebagai *dibatalkan*.
5. **Diperbarui tepat waktu:** sampai tiga jam sebelum login Steam habis masa berlakunya, program mengambil yang baru di latar belakang, tanpa mengganggu Free Packages. Untuk ini, centang *Ingat saya* sekali saat kamu masuk. Jendela browser kecil sekarang ditutup dengan benar, jadi login-nya sungguh tersimpan. **Hanya Free Packages yang menunggu:** kalau kamu memang harus masuk lagi, waktu bermain dan pencapaian terus berjalan. Setelah masuk, Free Packages lanjut dengan paket yang sama. Tidak ada lagi pesan yang menahan seluruh program. (2.0.0)

## Pencarian dan filter

- Jenis: game, demo (mati secara bawaan), DLC, perangkat lunak, soundtrack, mod.
- Hanya dengan pencapaian (aktif), hanya dengan kartu trading, kata pencarian.
- **Hanya giveaway** (`free_only_promos`): hanya penawaran -100 % berbatas waktu, tanpa free-to-play.
- **Hanya wishlist**, lewati aplikasi yang diabaikan, lewati yang sudah kamu miliki.
- Tempelkan daftar SubID dari **SteamDB**.

### Filter halus untuk Free Packages (1.5.1)

- **Saring menurut nilai, tag, dan bahasa:** Free Packages bisa dipersempit menurut nilai minimum (bagian ulasan positif, jumlah ulasan minimum), tag yang diinginkan dan tidak diinginkan, serta bahasa, kalau kamu mau hanya dengan audio penuh. Untuk DLC dan demo tanpa ulasan sendiri, nilai game dasarnya yang dihitung. Tidak ada yang dibuang: longgarkan filternya dan judul-judulnya langsung kembali.
- **Playtest adalah jenis tersendiri:** dimatikan secara bawaan. Playtest terbuka langsung diikuti, yang tertutup hanya diminta kalau kamu mengizinkannya. Playtest tidak dihitung ke batas aktivasi Steam.
- **Klaim dijeda selama kamu bermain:** saat sebuah game yang tidak dimulai program sedang berjalan, klaim menunggu dan lanjut begitu kamu menutupnya, kalau kamu mau baru setelah beberapa menit tambahan. Aktif secara bawaan.
- **Setelah memperbarui:** katalog menanyakan bahasa semua judul ke Steam satu kali (sekitar 25 menit di latar belakang). Semua opsi ada di `config.json` (`free_*`).

### Paket gratis baru langsung dari Steam (1.8.4)

- **Hitungan menit, bukan pencarian berikutnya:** Steam punya daftar publik tentang semua yang berubah di tokonya. Program sekarang membacanya setiap lima menit, dan paket gratis baru masuk ke depan antrean di Free Packages, mendahului ribuan yang sudah menunggu. Sebelumnya paket seperti itu baru muncul saat seluruh daftar dicari ulang.
- **Tanpa login:** daftarnya dibaca secara anonim, tanpa akun, nama, atau kata sandimu. Hanya klaim yang butuh login Steam-mu, seperti sebelumnya.
- **Gratis, tetapi belum rilis:** paket seperti itu diingat dan ditambahkan begitu rilis. Yang terlewat selama program tertutup dikejar pada awal berikutnya.
- **Katalog Steam juga tetap segar:** daftar yang sama menyebut setiap game, DLC, dan demo yang baru saja berubah. Kalau katalog Steam aktif, program mencarinya di toko dan menulis jawabannya langsung ke cache: harga, diskon, tanggal rilis, ulasan, judul baru. Pembaruan katalog yang biasa tetap aktif untuk apa yang tidak lagi tercakup daftar Steam.
- **Kamu yang memutuskan:** sembilan opsi di kotak baru *Langsung dari Steam* di Free Packages: seberapa sering, apa yang masuk ke depan, apa yang dilaporkan, apakah temuan langsung diklaim bahkan saat Free Packages tidak berjalan (mati secara bawaan), dan berapa lama semuanya diingat.

### Setiap game membawa DLC gratisnya (2.4.6)

- **Game dulu, DLC tepat di belakangnya:** Setiap kali sebuah game ditambahkan, program menanyakan ke Steam mana DLC-nya yang gratis dan menaruhnya di antrean berikutnya. Jadi game dasarnya sudah ada, dan “butuh game dasar” tidak lagi menimpa mereka.
- **Game yang sudah kamu punya:** Semuanya ditelusuri di latar belakang, dan lagi setelah 14 hari. Yang ditemukan muncul di daftar dengan jumlah pencapaiannya. Apa pun yang berbayar disingkirkan.
- **Gratis, tetapi hanya lewat Steam:** Beberapa DLC gratis tidak punya paket di web, jadi hanya Steam sendiri yang bisa menambahkannya. Daftar menyimpannya di *Dilewati*, klik kanan membukanya di Steam, dan kalau diminta program melakukannya sendiri.
- **Pilihanmu:** Sembilan opsi di kotak baru *DLC gratis untuk game-gamemu*: game yang mana, apa yang masuk ke depan, apa yang ditambahkan tanpa *Mulai*, pemberitahuan, dan seberapa sering mencari lagi.

### “19 belum dimuat”, padahal semuanya ada (2.4.7)

- **Dihitung dengan benar:** Paket dari aliran langsung dan DLC gratis ada di daftar, tetapi tidak ada di angka *dimuat*. Jadi halaman meminta paket yang tidak bisa dimuat dengan klik apa pun. Sekarang semua yang ada di daftar dihitung, dan sesuatu baru kurang kalau pencariannya memang belum selesai.
- ***Muat SEMUA* menjawab:** Selama paket ditambahkan atau program menunggu Steam, mengekliknya tidak menampilkan apa pun. Sekarang sebuah pesan singkat memberi tahu hasilnya.

### Jendela diam padahal hanya latar belakang yang sibuk (2.5.3)

- **Free Packages:** Halamannya membaca daftar paket Steam yang panjang berulang kali di jendela itu sendiri. Sekarang itu terjadi di latar belakang, dan hanya saat Steam mengubah daftarnya.
- **Inventaris dan statistik:** Harga setelah biaya dihitung sekali per harga, bukan sekali per baris. Statistiknya dihitung di samping jendela.
- **Tidak ada game yang hilang saat pembaruan:** Kalau Windows atau alat pembersih mengosongkan folder sementara, beberapa game tidak bisa diserahkan ke versi baru. Sekarang foldernya dibuat lagi begitu saja.
- **Log menyebut pelakunya:** Kalau jendela tidak menjawab lebih dari 1,5 detik, log juga mencatat bagian program lain mana yang sedang sibuk.

## Pengecekan sebelum mengklaim (0.6.2)

Program menanyakan ke Steam apa yang sudah kamu miliki, apa yang ada di wishlist dan daftar abaikanmu, dan melewati paket yang toh akan ditolak Steam (DLC tanpa game dasar, tanpa halaman toko). Menghemat waktu dan aktivasi.

**DLC, soundtrack, dan mod (0.9.2):** game dasarnya berasal dari data toko Steam atau, untuk mod komunitas, dari halaman toko. Steam menolak paket seperti itu tanpa game dasarnya dengan HTTP 500 kosong; program lalu memeriksa toko, melewati paket itu selamanya (*butuh game dasar …*), dan tidak menghitungnya sebagai tanda masa jeda.

**Dari katalog** (1.2.0): dengan *Simpan seluruh katalog Steam di cache* aktif, game dasar dan pengecekan berbayar/gratis pertama-tama berasal dari katalog, dan aplikasi gratis dari katalog yang belum kamu miliki (0 € dengan paket, free to play) ditambahkan ke daftar.

**Free Packages: game dasar gratis, game berbayar, tombol coba lagi (0.9.3):**

- **Game dasar gratis dulu:** saat sebuah DLC butuh game dasar yang gratis juga (free to play atau giveaway -100 %), program menambahkan game dasarnya dulu, baru DLC-nya, bukan melewati DLC itu selamanya. Beberapa game free-to-play (misalnya *Simutrans*) hanya bisa ditambahkan di klien Steam – maka DLC-nya mengatakan itu, dan klik kanan › *Tambahkan game dasar di Steam (klien)* membuka jendela pemasangan Steam (tutup saja, game-nya tetap ada di pustakamu).
- **Yang dilewati kembali sendiri:** DLC yang menunggu game dasar kembali ke *Tersisa* begitu kamu memiliki game dasarnya.
- **Game berbayar tidak dicoba lagi:** pencarian "gratis" di Steam juga mencantumkan game di akhir pekan gratis atau versi uji coba (misalnya *Battlefield 6* seharga 17,49 €). Sekarang game itu dilewati sebagai *Berbayar* bahkan sebelum program mencari lisensinya.
- **Tombol coba lagi diperbaiki:** *Coba lagi yang dilewati ▾* membuka menu: semua paket yang dilewati (kecuali yang sudah dimiliki dan yang dilewati manual) atau satu jenis saja, masing-masing dengan jumlahnya. Sebelumnya tombol ini hanya mengambil kembali paket yang "ditolak", jadi seolah tidak melakukan apa-apa. Yang dilewati karena "Berbayar" diperiksa lagi setelah seminggu.

**Coba lagi pencapaian terlindungi, muat ulang Free Packages yang sungguhan, sorotan baris (0.9.4):**

- **🔄 Muat ulang benar-benar mulai dari nol:** dialog singkat menanyakan apa yang dihapus: cache pencarian (daftar, total, jumlah pencapaian), cache detail aplikasi (harga, game dasar), yang dilewati otomatis (berbayar, game dasar tidak ada, tidak ada paket gratis …), dan, kalau kamu mau, yang kamu lewati sendiri secara manual. Pilihannya diingat. Judul yang sudah ditambahkan selalu tetap ada. Penghitungnya mulai dari 0 dan bertambah lagi selama seluruh toko dicari. *⚡ Muat SEMUA* sebaliknya mempertahankan semuanya dan hanya melanjutkan dari tempat pencarian terakhir berhenti.
- **Sorotan baris hilang:** mengeklik di mana saja di luar daftar (di atasnya, pada tombol, di daftar lain) atau di bagian kosong daftar sekarang menghapus baris yang disorot. Memilih entri dari menu klik kanan mempertahankannya.

**Penghitung saat mencari, jendela di monitor yang benar (0.9.7):**

- **Penghitung selama pencarian berjalan:** *Dimuat / Total* menampilkan total dari Steam dengan *~* sampai setiap halaman dimuat (Steam hanya memperkirakannya), dan *tersisa* hanya menghitung judul yang sudah dimuat – angka yang sama dengan tab *Tersisa*, misalnya *10.530 tersisa · ~13.104 belum dimuat*. Sebelumnya, judul yang belum dimuat dihitung sebagai tersisa (23.634, bukan 10.530). Baris kemajuannya berbunyi *Dimuat: 11.600 / ~24.704*.
- **Jendela terbuka di monitor yang benar:** jendela tambahan (dialog muat ulang, riwayat, pembersihan lisensi …) dan kotak pesan terbuka di tengah jendela program, di monitor yang sama. Sebelumnya Windows menaruhnya di kiri atas monitor utama – dengan program layar penuh di monitor kedua, itu terlihat seperti crash.

**Alasan yang jelas, bukan "no free SubID" (0.9.8):**

- **Alasan yang jelas, bukan "no free SubID":** saat halaman toko tidak menawarkan apa pun untuk ditambahkan, daftarnya sekarang mengatakan alasannya: *berbayar (17,49€, -75%)* untuk game yang hanya diskon atau di akhir pekan gratis, *Early Access tanpa opsi pembelian – tidak lagi dijual ke pemain baru*, *ditarik dari penjualan*, *belum rilis (segera hadir)*, *free to play hanya lewat klien Steam*, atau *tidak ada opsi pembelian di halaman toko – dihapus dari toko atau tidak dijual di wilayahmu*. Judul berbayar masuk ke kelompok *berbayar* dan diperiksa lagi setelah seminggu.
- Entri yang dilewati sebelumnya mempertahankan teks lamanya sampai kamu memakai *Coba lagi yang dilewati*.

**Early Access, playtest tertutup, Steam yang memutuskan soal batas (1.0.0):**

- **Early Access sekarang dikenali:** 0.9.8 masih menulis "no free SubID" untuk Idle Medieval Tavern. Alasannya: setiap halaman toko Steam membawa aturan gaya yang menyebut kotak pembelian, bahkan saat halamannya tidak punya kotak pembelian sama sekali, dan pengecekannya menganggap itu kotak sungguhan. Sekarang hanya kotak pembelian sungguhan yang dihitung, jadi daftarnya mengatakan *Early Access tanpa opsi pembelian – tidak lagi dijual ke pemain baru*. Saat `/api/appdetails` tidak tahu apa-apa tentang sebuah aplikasi (game yang dihapus dari toko), halaman tokonya sendiri juga dibaca, bukan lagi "tidak ada halaman toko untuk akunmu".
- **Playtest tertutup:** Gridiron, NightSpawn, dan halaman serupa hanya menawarkan *Request access* – daftarnya sekarang mengatakan *playtest tertutup – hanya lewat "Request access" di halaman toko*.
- **Steam yang memutuskan soal batas, bukan penghitung kami:** penghitung sendiri (sekitar 30 per 90 menit) hanya menebak batas Steam; penambahan manual dan aplikasi lain bisa membuatnya mendahului kenyataan (tertulis 32/30 padahal menambahkan secara manual masih bisa). Saat penghitung bilang "penuh", paket berikutnya tetap dicoba: kalau Steam menerimanya, sejak saat itu Steam yang memutuskan sampai Steam sendiri melaporkan batasnya; baru setelah itu masa jeda dimulai.

**Urutan klaim = urutan daftar (1.0.3):**

- **Yang terlihat paling atas diambil lebih dulu:** dengan *Pemindaian toko: terbaru* dan daftar yang diurutkan menurut pencapaian, pengklaim mengambil judul terbaru (sering kali tanpa jumlah pencapaian yang diketahui, jadi jauh di bawah daftar) sementara bagian atas daftar tidak pernah bergerak. Sekarang paket diambil persis dalam urutan yang ditampilkan daftar: judul di paling atas diperiksa, ditambahkan, dan meninggalkan daftar *Tersisa*, lalu yang berikutnya naik.

**Halaman login padahal sudah masuk = batas aktivasi (1.0.5):**

- **Tidak ada lagi "sesi kedaluwarsa" palsu:** setelah sekitar 30 klaim dalam beberapa menit, Steam menjawab yang berikutnya dengan mengirimnya ke halaman login – padahal login-nya sendiri baik-baik saja (pengecekannya mengatakan *sudah masuk* setiap kali). Aplikasi menganggap itu sesi yang kedaluwarsa, memperbaruinya berulang kali, dan akhirnya meminta cookie baru. Sekarang aplikasi memeriksa login-nya: sudah masuk, tetapi dikirim ke halaman login = batas aktivasi Steam, jadi masa jeda biasa dimulai dan sesinya dibiarkan.

## Batas dari Steam

Steam mengizinkan sekitar **30 aktivasi per 90 menit** (jendela berjalan). Program menghitungnya sendiri (`free_window_limit` / `free_window_minutes`, bisa diatur) dan menunggu selama masa jeda (bawaan 91 menit), bukan menggedor pintu Steam terus.

## Penjelasan galat

Setiap jawaban Steam (semua 84 kode hasil pembelian) ditampilkan dengan kata-kata sederhana, dikelompokkan (batas, sudah dimiliki, kunci wilayah, …). **HTTP 403 dengan login yang valid** = paket ini diblokir dan dilewati. Jika sebuah paket ditolak, paket acak lain yang menentukan (`free_random_checks`, bawaan 2): jika satu lolos, paket yang ditolak dilewati; jika tidak, program berhenti sejenak. Klik kanan › *Lewati* / *Coba lagi* secara manual.

**Tidak ada internet (0.8.9):** kalau Steam sama sekali tidak bisa dijangkau, itu tidak dihitung sebagai penolakan. Program menampilkan *Tidak ada internet*, menunggu sampai koneksinya kembali, lalu mencoba lagi paket yang sama. Jadi gangguan tidak pernah memicu masa jeda atau pelewatan otomatis.

## Hanya mengklaim (sejak 1.0.5)

*Mulai* hanya mengklaim paket. Dengan putaran tanpa akhir (`pipeline_loop`) aktif, paket berikutnya diambil otomatis setelah masa jeda. Pencapaian dan Waktu bermain dimulai terpisah di tabnya masing-masing; rantai otomatis yang dulu (muat ulang pustaka → pencapaian → waktu bermain) dihapus di 1.0.5.

## Pemantau (0.6.9)

Memeriksa giveaway baru setiap N jam (`free_watch_hours`, 0 = mati) dan mengklaimnya (atau hanya melaporkannya).

## Bersihkan lisensi gratis (0.7.0)

Mencantumkan lisensi gratis di akunmu dengan jenis (game, demo, DLC, perangkat lunak) dan pencapaian. Hapus yang tidak kamu inginkan (misalnya semua demo). **Game dengan pencapaian dilindungi** secara bawaan.

**Kenapa Free Packages tiba-tiba menampilkan ~29.000 entri, bukan ~24.700?** Sampai 1.4.4, katalog seluruh Steam menambahkan sekitar 4.600 game yang sudah diumumkan tetapi belum rilis (*Segera hadir*) yang disebut gratis oleh Steam. Tidak ada demo yang ditambahkan. Sejak 1.4.5 game itu tetap di cache dan baru muncul setelah rilis.

## Game gratis di toko lain (2.6.4)

Melihat apa yang sedang dibagikan gratis oleh Epic, GOG, dan Prime Gaming lalu memberitahumu. Tidak perlu login di toko-toko itu, dan tidak ada yang diklaim untukmu: tombolnya membuka halaman toko, sisanya terserah kamu. Prime butuh keanggotaan Amazon Prime berbayar, dan Amazon tidak menyebutkan tanggal berakhirnya.

- **Satu daftar untuk tiga toko:** *Free Packages → Epic, GOG, Prime* menunjukkan apa yang sedang dibagikan Epic, GOG, dan Prime Gaming saat ini, sampai kapan, dan apa yang sudah diumumkan. Satu klik membuka halaman tokonya.
- **Memberitahumu tepat waktu:** Game gratis baru dilaporkan di PC, di HP, dan, kalau kamu mau, di Discord dan sejenisnya. Di bawah “Lanjutan” kamu bisa menambahkan pengingat sebelum berakhir dan game yang diumumkan. Yang kamu centang tidak pernah disebut lagi.
- **Tanpa login, tanpa klaim:** Aplikasi hanya membaca halaman publik toko-toko itu. Mengambil game-nya tetap tugasmu; anggap saja teman yang berteriak “pizza gratis” tetapi tidak membawakannya pulang untukmu.
- **Jujur soal Prime:** Amazon hanya menyebut hari sebuah game dimulai, tidak pernah akhirnya, jadi daftarnya menulis “akhir tidak disebutkan”. Game Prime butuh keanggotaan Amazon Prime berbayar.
