# Remote HP 📱

Kendalikan program PC dari HP-mu – tanpa cloud, tanpa akun. HP berbicara langsung dengan PC-mu.

## Dua cara

| | Halaman browser | Aplikasi HP |
|---|---|---|
| Pemasangan | tidak ada – buka halamannya, *Tambahkan ke Layar Utama* | `.apk` Android / `.ipa` iPhone dari rilis |
| Beberapa PC | tidak | ya |
| Pemberitahuan di latar belakang | terbatas | ya |

## Aktifkan (PC)

*Pengaturan → Remote HP* (2.8.9)

**1. Aktifkan**

Lihat dan kendalikan program ini dari HP-mu. Tiga langkah, lalu selesai.

**2. Di mana kamu mau memakai HP-mu?**

- **Hanya di rumah:** HP dan PC ada di Wi-Fi yang sama. Tidak ada lagi yang perlu disiapkan.
- **Di rumah dan di luar:** Di rumah semuanya tetap berjalan lewat Wi-Fi-mu. Di luar rumah, kotak surat Cloudflare gratis milikmu sendiri ikut membantu. Kamu menyandingkan HP hanya sekali, dan HP berganti di antara keduanya dengan sendirinya.

## Sandingkan (HP)

### Hanya di rumah

1. HP harus ada di Wi-Fi yang sama dengan PC ini.
2. Buka aplikasi HP, ketuk “Tambah PC”, dan pindai kode QR ini. Tanpa aplikasinya: pindai dengan kamera dan buka tautannya di browser.
3. Kalau Windows bertanya soal firewall, klik “Izinkan akses”.
Ini hanya kamu lakukan sekali per HP.

### Di rumah dan di luar

1. Buka aplikasi HP. Di mana pun kamu berada tidak masalah, data seluler dan VPN juga boleh.
2. Ketuk “Tambah PC” dan pindai kode QR ini.
Sekali per HP sudah cukup. Setelah itu HP berganti sendiri: Wi-Fi-mu di rumah, kotak suratmu di luar rumah.
Jangan tunjukkan kodenya kepada orang lain, karena kode itu memasukkan sebuah HP.

## Pasang aplikasinya

- **Android:** unduh `SteamIdleAutomation-vX.Y.Z-Android.apk`, buka, izinkan *Instal aplikasi yang tidak dikenal* sekali. Pembaruan dipasang menimpa versi lama.
- **iPhone:** unduh `…-iOS-unsigned.ipa`, pasang dengan [Sideloadly](https://sideloadly.io/) dan Apple ID gratismu. Apple membiarkan aplikasi seperti itu berjalan 7 hari; Sideloadly memperbaruinya selama berjalan di PC.

## Apa yang bisa kamu lakukan

Ringkasan dengan kemajuan dan sisa waktu; mulai/hentikan Waktu bermain, Pencapaian, dan Free Packages; daftar dengan pencarian; mulai satu game; ubah jumlah game sekaligus; baca log; dapatkan pemberitahuan (target tercapai, paket ditambahkan, putaran selesai). Pencapaian baru dimulai setelah konfirmasi di HP.

**Alarm offline:** kalau sebuah PC tidak bisa dijangkau selama 30 menit (15–240, diatur per PC), HP memberitahumu sekali, dan sekali lagi saat PC-nya kembali.

## Keamanan

- **Mati secara bawaan.**
- Setiap permintaan butuh kode penyandingan; 10 kode salah mengunci alamat itu selama satu menit. *Kode baru* memutus setiap HP.
- **Terenkripsi (0.7.7):** HTTPS dengan sertifikat yang dibuat PC sendiri. Kode QR membawa sidik jarinya, jadi aplikasi hanya menerima PC *milikmu* (pinning) – tidak ada orang di Wi-Fi yang sama yang bisa menguping. Sejak 0.8.2 sertifikatnya dibuat dengan pustaka `cryptography`/OpenSSL yang sudah teruji.
- **Sertifikat baru:** tidak pernah / pada setiap awal (bawaan) / setiap X hari atau minggu. HP yang disandingkan mengambilnya sendiri.
- Browser memperingatkan sekali per sertifikat (buatan sendiri) – itu wajar.

## Tetap tersanding (1.2.2)

- Kode penyandingan, kata sandi penyandingan, kunci Steam API, kunci IsThereAnyDeal, dan kunci AI disimpan **terenkripsi** di `config.json` (Windows DPAPI – hanya akun Windows-mu di PC ini yang bisa membukanya). Nilai biasa dari versi lama dienkripsi pada awal pertama. Setelah aplikasi atau PC dimulai ulang, HP terhubung lagi begitu saja.
- Aplikasi HP menyimpan penyandingannya di penyimpanan aman HP (Keystore / Keychain).
- **Alamat IP baru?** Aplikasi menanyakan PC-nya ke jaringan rumah (dengan ID yang dibuat dari kata sandi penyandingan) dan mengambil alamat barunya sendiri. iPhone: aplikasi yang di-sideload mungkin tidak boleh mengirim pencarian ini – ketik alamat barunya sekali.

## Kode sekali pakai (1.2.2)

- Aplikasi tidak lagi mengirim kode tetap, melainkan **kode sekali pakai 8 digit** (TOTP, RFC 6238, HMAC-SHA256) yang berubah setiap 30 detik dan dibuat dari kata sandi penyandingan. Kode yang ditangkap orang sudah tidak berharga setengah menit kemudian.
- Penyandingan baru mendapat **kata sandi 128 karakter** acak. *🔑 Kata sandi untuk kode sekali pakai …* membuat yang baru atau memakai milikmu sendiri (16–128 karakter yang terlihat). Mengubahnya memutus setiap HP – pindai lagi kode QR-nya.
- Jam HP dan PC boleh sedikit berbeda; aplikasi mengoreksinya sendiri. Halaman browser tetap memakai kode penyandingan.

## Pengaturan aplikasi (1.2.2)

Ikon roda gigi di aplikasi: **Layar awal** – otomatis (langsung ke PC kalau hanya satu yang ditampilkan), selalu ringkasan, PC yang terakhir dibuka, atau satu PC tetap. **PC yang ditampilkan** – sembunyikan PC yang tidak kamu pakai; PC itu tetap tersanding.

## Aplikasi HP: langsung ke PC utama (2.2.4)

- **Ringkasannya bisa dimatikan:** Kalau dimatikan, aplikasi selalu terbuka dengan PC utamamu dan panah di kiri atas hilang. PC lainmu dan “Tambah PC” lalu ada di tab Pengaturan. Kamu menemukannya di bagian atas pengaturan aplikasi, di bawah *Layar awal*, dan PC utamanya juga dipilih di sana.
- **Jalurnya ditampilkan:** Di bawah nama PC kamu sekarang melihat bagaimana HP terhubung: jaringan rumah, Tailscale, atau Cloudflare.

## Aplikasi HP: ping dan catatan perubahan (2.2.6)

- **Tombol ping:** Di ringkasan, di bawah kartu-kartunya. Tekan, tunggu, dan milidetik untuk seluruh perjalanan dari HP ke PC dan kembali muncul, bersama jalur yang ditempuh. Ketukan pada kartunya menampilkan pengukuran terakhir, apa yang diukur, dan opsinya.
- **Catatan perubahan di aplikasi:** Ketuk versi aplikasi di pengaturan: setiap versi, yang terbaru dulu, dalam bahasamu, dengan pencarian dan tanda untuk versi di HP dan di PC. Salinannya tetap di HP, jadi bisa juga dibaca tanpa internet.

## Aplikasi HP: riwayat ping (2.3.3)

- **Setiap ping disimpan:** PC menulis setiap pengukuran ke basis data cache-nya, dan HP memuat riwayatnya dari sana, untuk sehari, seminggu, atau semuanya. HP baru atau aplikasi yang dipasang ulang langsung menampilkan pengukuran lama. Di PC kamu bisa mematikannya atau mengatur berapa lama ping disimpan.
- **Dua arah:** HP ke PC diukur oleh HP, PC ke HP oleh PC. Keduanya perjalanan pulang pergi, karena waktu satu arah butuh dua jam yang cocok sampai milidetik.

## Aplikasi HP: log sebagai terminal mini (2.4.8)

- **Memuat seperti di film peretas:** Buka *Log* dan log asli PC meluncur baris demi baris. Setiap baris statusnya diukur: jalur ke PC, enkripsinya, seberapa cepat PC menjawab, dan berapa baris yang sudah ada, sebagai angka dan dalam persen.
- **Tetap langsung:** Baris baru muncul di bawah dengan sendirinya. Gulir ke atas untuk membaca dengan tenang, dan satu ketukan membawamu kembali ke baris terbaru. Seluruh log bisa disalin. Setelah program dimulai ulang, PC juga menampilkan baris terakhir dari sebelumnya.
- **Tidak ada lagi “kosong” karena keliru:** Halamannya mengatakan “Lognya kosong” bahkan saat masih memuat atau PC tidak menjawab. Sekarang halaman mengatakan apa yang terjadi dan kenapa. Di iPhone latarnya juga kembali mengisi seluruh lebar.
- **Semuanya bisa diatur:** Kecepatan (atau tanpa pertunjukan sama sekali), sekali per kunjungan atau setiap kali, hijau, kuning sawo, putih, atau warna aplikasi, jumlah baris, ukuran font, dan pelipatan baris.

### Log di HP berjalan langsung dan sepanjang yang kamu suka (2.7.4)

- **Secara real time:** baris baru muncul di HP pada saat PC menulisnya, juga di luar rumah lewat kotak surat Cloudflare-mu. Sebelumnya baris-baris tiba dalam rombongan setiap beberapa detik.
- **Sebanyak baris yang kamu suka:** pilih 100, 200, 500, 1000, 2000, 5000, atau semua yang ada di file log, tepat di bagian atas halaman log. Semuanya meluncur, dan bahkan file raksasa cepat ada di layar.
- **Seluruh file log:** HP sekarang menampilkan apa yang ditulis PC ke file log-nya, bukan hanya baris di jendela program. Kamu bisa beralih kembali, dan kamu bisa memilih langsung, setiap 3, 5, atau 15 detik, atau hanya secara manual.
- **Apa yang dibutuhkan:** PC dan aplikasi HP mulai versi ini. Dengan PC yang lebih lama, halamannya mencari baris baru setiap 3 detik.

### Log tidak lagi terputus saat memuat (2.8.3)

- **Semuanya benar-benar tiba:** dengan “Semua”, log bisa berhenti setelah beberapa ribu baris, karena satu jawaban yang hilang mengakhiri seluruh pemuatan. Dengan data seluler, lewat VPN, atau kotak surat Cloudflare-mu, itu mudah terjadi. Sekarang aplikasi bertanya lagi sendiri dan lanjut tepat di baris yang sama, tanpa ada yang hilang dan tanpa ada yang dobel.
- **Menyesuaikan diri dengan jalurnya:** potongannya membesar di koneksi yang cepat dan mengecil di koneksi yang buruk. Kalau koneksinya hilang lebih lama, semua yang sudah dimuat tetap ada, dan log lanjut sendiri begitu koneksinya kembali, atau dengan “Lanjut memuat”. Hanya aplikasi HP yang harus baru untuk ini.

## Katakan ke PC-mu apa yang harus dilakukan: perintah suara di aplikasi HP (3.1.1)

- **Ucapkan atau ketik:** tombol mikrofon di ringkasan membuka halamannya. “Mulai Portal 2”, “Hentikan semuanya”, dan “12 game sekaligus” berfungsi, dan PC menemukan game-nya meskipun namanya hanya setengah dipahami.
- **Ditampilkan dulu, baru dijalankan:** kamu melihat apa yang didengar dan apa yang akan dilakukan PC, dan hanya ketukanmu yang menjalankannya. Kalau kamu mau, perintahnya berjalan setelah 3 detik atau hanya bertanya saat ragu. Membuka pencapaian selalu butuh ketukannya sendiri.
- **Tanpa layanan baru, tanpa biaya:** pengenalan suara HP yang mendengarkan, PC-mu yang memahami kalimatnya, dalam 37 bahasa. Aplikasi Android tidak mendapat akses ke mikrofon; iPhone bertanya sekali.
- **iPhone: juga dengan Siri dan Pintasan:** “Perintah untuk GAMING-PC” menanyakan kalimatnya, mengulang apa yang dipahami, lalu melakukannya.

## Aplikasi Android: dibangun ulang dari dasar dengan tampilan Pixel (2.5.0)

- **Balok bangunan dari Google sendiri:** Aplikasi Android sekarang memakai desain terbaru Google, Material 3 Expressive: warna wallpaper-mu, angka besar, gelombang kemajuan yang bergerak, dan sampul game sungguhan. Tampilan dan gerakannya seperti aplikasi di HP Pixel.
- **Semuanya ada lagi:** Setiap halaman, pemberitahuan, dan pengaturan ikut pindah, ditambah total jam yang berjalan langsung dengan dua desimal dan sebuah kartu untuk pengaturan cepat. Unduhannya menyusut dari 58 MB menjadi di bawah 4 MB.
- **Sandingkan sekali lagi:** Pasang menimpa aplikasi lama dan pindai lagi kode QR PC-mu. Aplikasi mengingatkanmu. Di PC tidak ada yang berubah. Android 17 juga bertanya apakah aplikasi boleh berbicara dengan perangkat di jaringan rumahmu.
- **Dua aplikasi sungguhan:** Kedua aplikasi HP sekarang ditulis dalam bahasa HP-nya masing-masing, kode Flutter bersama sudah tidak ada. Karena itu file iPhone tambahan untuk iOS yang lebih lama dari 17 berakhir dengan v2.4.9.

## Kilas balik tahunan sekarang juga ada di HP (2.7.7)

- **Berkas karyawan PC-mu, untuk digeser halaman demi halaman:** sampul, kartu absen, giliran, tugas, penghargaan, dan surat referensi, dengan angka yang sama seperti di aplikasi desktop. Capnya juga mendarat di sini, dan kamu bisa merasakannya.
- **Dengan Steam Replay:** angka Steam sendiri berdiri di sebelah angka PC-mu. PC yang bertanya ke Steam, jadi login-mu tetap di PC.
- **Di mana menemukannya:** di halaman “Pustaka” sepanjang tahun, dan sekitar Tahun Baru langsung di halaman pertama aplikasi HP. Kamu juga bisa melihat kembali tahun-tahun sebelumnya.
- **Pilihanmu di PC juga berlaku di sini:** nama yang disembunyikan, surat yang serius, dan halaman dengan Steam Replay diambil alih. PC dan aplikasi HP butuh versi ini atau yang lebih baru.

## Papan info setelah internet terputus (2.5.1)

- **Papan info di HP:** Saat kamu membuka aplikasi HP berikutnya, sebuah papan muncul di atasnya satu kali: berapa lama PC menghilang, apa yang terus berjalan, dan apa yang tiba. Sebuah pemberitahuan mengabarimu saat PC kembali dan bagaimana perbandingannya berakhir.

### Centang gangguan internet, cari lagi nanti, dan lihat semua alamat IP (2.8.5)

- **Dicentang berarti hilang:** catatan tentang sebuah gangguan punya tombol “Tandai sudah dibaca”. Setelah itu catatannya hilang dari ringkasan, di PC dan di setiap HP. Sebelumnya catatan itu bertahan seharian penuh.
- **Riwayat gangguan:** PC mencatat kapan internet hilang, berapa lama, dan apakah semuanya sampai di Steam sesudahnya. PC dan HP menampilkannya di bawah “Internet dan alamat IP”, dengan jumlah, total waktu, dan yang terlama. Berapa lama riwayatnya disimpan, apakah gangguan singkat dihitung, dan apakah dicatat sama sekali terserah kamu (*Pengaturan → Cache*).
- **Perangkat mana punya IP mana:** halaman yang sama mencantumkan alamat PC dan HP-mu: jaringan rumah, jaringan seluler, VPN, dan alamat yang dilihat internet beserta negaranya. Satu ketukan menyalinnya. Alamat di internet berasal dari Cloudflare; itu bisa kamu matikan.
- **Cloudflare tetap Cloudflare:** aplikasi HP kadang mengatakan “jaringan rumah” padahal terhubung lewat Cloudflare. Aplikasi menganggap “belum diketahui” sebagai “di rumah”. Sekarang aplikasi menunjukkan jalur yang sungguh ditempuh jawaban terakhir, dan tidak menampilkan apa pun selama belum ada jawaban.

### Kawat jebakan: berapa yang kurang, kenapa, dan cara memperbaikinya (2.8.6)

- **Tidak ada lagi “ada yang salah”:** kawat jebakan menyebut setiap game yang terdampak, dengan jam di aplikasi, jam di Steam, selisih di antaranya, dan sejak kapan Steam tidak lagi menghitung. Di bawahnya tertulis kemungkinan penyebabnya, misalnya gangguan internet beserta jamnya, di PC dan di HP.
- **Perbaiki dengan satu ketukan:** “Mulai ulang game” mengakhiri game, memulainya lagi, dan mengejar waktu yang kurang. Dengan “Perbaiki secara otomatis”, aplikasi melakukannya sendiri, paling banyak dua kali per game; setelah itu aplikasi mengatakan apa lagi yang membantu. Keduanya bisa dimatikan, dan halamannya menunjukkan apa yang diperbaiki dan apakah Steam menghitung lagi.
- **Alarm lebih awal:** pembaruan aplikasi tidak lagi memulai penantiannya dari awal. Untuk game yang sudah berakhir, 30 menit yang kurang sudah cukup untuk alarm, bukan tiga jam. Kedua batas ada di pengaturan.

## Aplikasi Android memperbarui dirinya sendiri (2.5.2)

- **Pembaruan sendiri (Android):** Aplikasi mencari versi baru di GitHub, mengunduhnya, dan memasangnya. Izinkan sekali untuk memasang aplikasi; mulai Android 12 setelah itu tidak bertanya lagi. HP yang lebih lama menampilkan pertanyaan Android setiap kali. Tombol untuk langsung melakukannya ada di atas “Apa yang baru”.
- **Sesukamu:** Pasang sendiri, unduh lalu tanya, beri tahu saja, atau mati. Di bawah “Lanjutan”: seberapa sering aplikasi melihat, hanya lewat Wi-Fi, kapan boleh memasang, hanya saat mengisi daya.
- **Diperiksa sebelum dipasang:** Aplikasi membandingkan checksum file dengan milik GitHub dan tanda tangannya dengan miliknya sendiri. File yang tidak cocok dihapus.
- **iPhone:** Apple tidak membiarkan aplikasi yang dipasang dari komputer mengganti dirinya sendiri. Aplikasi mengatakan kapan ada versi baru dan mengantarmu ke filenya.

## Aplikasi Android: kembali ke versi lama, dan nama baru (2.7.5)

- **Kembali ke versi lama:** buka versi yang lebih lama di catatan perubahan aplikasi Android dan ketuk “Downgrade ke …”. Sebuah peringatan mengatakan apa yang bisa salah dan apa yang hilang darimu. “Lanjutkan” tetap terkunci selama 10 detik. Aplikasi memeriksa file dari GitHub sebelum memakainya.
- **Mulai v2.7.5, semuanya tetap ada:** versi-versi ini saling menggantikan ke dua arah, dengan PC yang disandingkan, pengaturan, dan pesanmu. Aplikasi mencatat pengaturanmu dulu dan mengisi apa yang dibuang versi lama saat kamu kembali.
- **Lebih lama dari v2.7.5:** Android hanya mengizinkan ini setelah aplikasinya dicopot, dan itu menghapus PC yang disandingkan, pengaturan, dan pesan di HP. Aplikasi menaruh file yang sudah diperiksa ke “Download” dan menunjukkan tiga langkah yang tersisa. Di PC tidak ada yang berubah.
- **Pembaruan otomatis sesudahnya:** secara bawaan aplikasi hanya memberitahumu tentang versi baru, jadi aplikasi tidak memanjat naik lagi dengan sendirinya. Kamu memilihnya di *Pengaturan aplikasi → Pembaruan aplikasi → Lanjutan*.
- **Nama baru:** aplikasi HP sekarang bernama *SIA: Remote Control* di Android dan iPhone, singkatnya *SIA Remote* di bawah ikonnya. SIA adalah singkatan dari Steam Idle Automation. PC-mu yang disandingkan tetap ada. Jalan kembali ini tidak ada di iPhone, karena Apple tidak mengizinkannya.

## Android: widget untuk layar utama (3.1.0)

- **PC-mu di layar utama:** widget menampilkan kemajuan, sisa waktu, dan game yang berjalan dengan sampulnya, yang terisi warna makin dekat ke target. Widget menyesuaikan diri dengan ukurannya, dari pita sempit sampai daftar lengkap. Ketukan membuka halaman yang sesuai atau game-nya, satu tombol bertanya lagi, tombol lain memulai atau menghentikan. Widget hanya bisa menghentikan pencapaian, karena aplikasi bertanya sebelum membuka satu pun.
- **Setiap widget dengan pengaturannya sendiri:** PC mana, waktu bermain, pencapaian, Free Packages, atau semuanya sekaligus, terang atau gelap, transparansi, ukuran teks, jumlah dan urutan game, dan banyak lagi. Tambahkan di pengaturan aplikasi atau dengan menahan tempat kosong di layar utama; mulai Android 12, tahan widget untuk mengubahnya.
- **Hemat baterai, juga jauh dari rumah:** widget bertanya setiap 30 menit (bisa diatur, atau hanya saat diketuk), berhenti sejenak saat baterai lemah, dan juga bekerja lewat kotak surat Cloudflare-mu. Selama aplikasi atau “Laporkan langsung” aktif, widget cukup ikut mendengarkan. Kalau PC tidak bisa dijangkau, angka terakhir tetap ada beserta waktunya. Di demo widget hanya menampilkan PC karangan.
- **Android: “Tampilkan sampul game” bisa dimatikan:** setelah itu baik aplikasi maupun widget tidak memuat gambar dari Steam. Kebijakan privasi sudah menjanjikan sakelar ini, tetapi sampai sekarang hanya aplikasi iPhone yang memilikinya.

## iPhone: widget mengejar Android (3.1.3)

- **Versi besar, sisa waktu, dan tombol:** widget sekarang juga ada dalam ukuran besar, dan ekstra besar di iPad, dengan daftar game yang berjalan yang sampulnya terisi warna. Widget menampilkan sisa waktu. Satu tombol bertanya lagi, tombol lain memulai atau menghentikan, keduanya tanpa membuka aplikasi. Pencapaian hanya bisa dihentikan di sana, karena aplikasi bertanya sebelum membuka satu pun.
- **Setiap widget dengan pengaturannya sendiri:** tahan widget dan pilih “Edit Widget”. PC mana, area mana atau semuanya sekaligus, terang atau gelap, warna, ukuran teks, jumlah dan urutan game, seberapa sering bertanya, dan banyak lagi.
- **Bertanya ke PC sendiri:** setiap 30 menit kecuali kamu memilih lain, juga lewat kotak surat Cloudflare-mu. Dalam Mode Daya Rendah widget berhenti sejenak. Kalau PC tidak bisa dijangkau, angka terakhir tetap ada beserta waktunya.
- **Widget kosong mengatakan alasannya:** ketukan mengantarmu ke halaman baru di aplikasi dengan alasan, petunjuk, dan pratinjau. File iPhone sekarang menyebut nama laci yang dipakai bersama oleh aplikasi dan widget, supaya AltStore dan SideStore bisa menyiapkannya. Dengan Sideloadly dan Apple ID gratis, widget mungkin tetap kosong.

## Pengaturan HP dalam urutan baru, sama di mana-mana sejak awal (3.1.5)

- **Semua pengaturan PC di satu tempat:** paling bawah di halaman PC di aplikasi HP sekarang ada entri “Semua pengaturan PC”. Di dalamnya juga ada halaman desain PC, dan banyak tombol juga berfungsi dari sana, misalnya pengecekan baru atau pesan uji. Apa yang hanya berfungsi di PC, seperti memasukkan kunci, masuk, dan menghapus, disebutkan namanya di sana, bukan sekadar tidak ada.
- **Pengaturan yang sama di mana-mana, aktif sejak awal:** tepat di atasnya kamu memilih apakah dan apa yang dibagikan. PC dan HP-mu sekarang bersepakat dengan sendirinya. HP mengatakannya sekali, dan satu ketukan membatalkannya dan mengembalikan pengaturannya sendiri. Yang sebelumnya menolak dibiarkan.
- **Sakelar baru di PC:** “Ikutkan HP dalam sinkronisasi” di pengaturan remote HP, aktif sejak awal. HP yang tidak boleh mengubah pengaturan tidak diikutkan.
- **Tetap tidak pernah dibagikan:** desain, warna, dan semua yang rahasia. Apa yang bisa membuat HP mengunci dirinya sendiri di luar tetap hanya diubah di PC.

## Aplikasi Android dan iPhone setara (3.1.4)

- **Android, tanpa membuka aplikasi:** kemajuan langsung bisa dibatasi pada waktu bermain, pencapaian, atau paket gratis, menghentikan semuanya dengan satu tombol, dan menampilkan hitung mundur ke game berikutnya yang selesai. Menahan ikon aplikasi menawarkan status, waktu bermain, paket gratis, dan berhenti.
- **Android, di dalam aplikasi:** mulai dan hentikan game langsung dari daftar, bagikan halaman tokonya, saring pencapaiannya, dan lihat kapan kamu membukanya. Pengaturan baru: seberapa sering angkanya disegarkan, pertanyaan sebelum berhenti, getaran, dan pratinjau yang disembunyikan di pengalih aplikasi (Android 13 dan lebih baru).
- **iPhone:** daftar terus memuat sendiri saat kamu sampai di ujungnya. Kalau iOS memblokir kamera atau pemberitahuan, aplikasi sekarang mengatakannya dan mengantarmu ke pengaturan yang tepat, bukan menampilkan gambar hitam atau tidak apa-apa.
- **Seirama:** pengaturan ini sekarang berpindah antara Android dan iPhone, termasuk jam mana yang dihitung peringkat. Warna dan desain tetap terpisah di setiap perangkat. Apa yang hanya diizinkan satu sistem tetap di sana, misalnya memperbarui diri sendiri di Android.

## Tombol Simpan, bukan langsung mengubah semuanya (3.1.6)

- **Tombol simpan:** pengaturan yang menyusun ulang daftar yang berjalan (menit per game, target, urutan, pengecualian, dan lainnya) sekarang menunggu sampai kamu menekan “Simpan”. Menyimpan menghentikan semua game yang berjalan dan mulai lagi dengan pengaturan baru. Waktu yang sudah berjalan tetap dihitung.
- **Android dan iPhone:** pengaturan yang sama punya tombol yang sama di sana. Beberapa perubahan pergi ke PC bersama-sama.

## Bandingkan pencapaian (3.2.6)

- **Juga di Android dan iPhone:** “Bandingkan pencapaian” di halaman statistik aplikasi dan di halaman setiap game: peringkat, satu teman, dan setiap pencapaian sebuah game dengan tanggalnya. Kamu memutuskan di PC HP mana yang boleh melihatnya (`remote_friend_achievements`): seperti untuk jam, semua, yang punya “Kendali”, hanya HP admin, atau tidak ada. Selama perjalanan datanya terenkripsi, dan HP tidak menyimpan apa pun dari situ.

## Seluruh aplikasi HP dalam waktu nyata (3.7.1)

- **Yang terjadi di PC langsung ada di HP:** setiap halaman yang menampilkan sesuatu dari PC-mu ikut berjalan sendiri, sampai sekali per detik. Ini berlaku untuk ringkasan, daftar, statistik, unduhan, dan semua halaman lain. Sebelumnya setiap halaman bertanya lagi setiap beberapa detik.
- **Hanya perubahan yang dikirim:** PC menunggu sampai ada yang berbeda, lalu hanya mengirim bagian itu. Selama tidak terjadi apa-apa, hampir tidak ada yang dikirim.
- **Di luar rumah juga gratis:** lewat kotak surat Cloudflare-mu, aplikasi kini membiarkan satu jalur terbuka selama kamu melihatnya. Cloudflare menghitung dua puluh pesan di jalur itu sebagai satu permintaan. PC juga ikut menghitung: setelah berjam-jam dalam satu hari ia mengirim lebih jarang, setiap 5 lalu setiap 30 detik, supaya batas gratisnya cukup.
- **Siapkan kotak suratmu sekali lagi:** jalur terbuka memerlukan versi barunya. PC akan memberi tahu, cukup beberapa klik, dan tidak ada HP yang perlu dipasangkan ulang. Sampai saat itu, di luar rumah aplikasi bertanya setiap beberapa detik seperti sebelumnya.
- **Android dan iPhone:** kedua aplikasi bisa melakukannya. Di pengaturan aplikasi, “Pembaruan waktu nyata” menawarkan “Selalu”, “Hanya lewat jalur langsung”, dan “Mati”. Belum dicoba di iPhone sungguhan.

## Malam game bersama teman-teman Steam-mu (3.6.7)

- **Di Android dan iPhone:** grup, filter, dan undian yang sama, juga di demo. Di PC kamu menentukan HP mana yang boleh melihatnya (`remote_night`): sama seperti untuk jam, semua, yang punya “Kontrol”, hanya HP admin, atau tidak ada. Nama dikirim terenkripsi, dan HP tidak menyimpan apa pun.
- Nama teman-temanmu dan game yang mereka punya lalu dikirim dari PC ini ke HP, selalu lewat jalur terenkripsi. Steam memang menampilkan keduanya kepada semua orang, dan HP tidak menyimpan apa pun.

## Bandingkan waktu bermainmu dengan teman juga di HP (3.2.1)

- **Android dan iPhone:** perbandingan dengan teman Steam-mu sekarang terbuka dari halaman statistik aplikasi: tempatmu, siapa yang tepat di atas dan di bawahmu, semua orang secara berurutan, dan setiap game di sebelah teman yang paling banyak memainkannya. Semua jam atau dua minggu terakhir, dengan pencarian.
- **Satu teman:** ketuk sebuah nama untuk melihat setiap game yang sama-sama kalian miliki berdampingan, semuanya atau hanya yang salah satu dari kalian unggul. “Baca ulang” bertanya lagi ke Steam, lewat PC.
- **Nama tetap di tanganmu:** nama hanya pergi ke HP yang disandingkan dan hanya lewat jalur terenkripsi, dan HP tidak menyimpan apa pun dari situ. HP mana yang boleh melihatnya diatur di PC: semua, yang punya “Kendali”, hanya HP admin, atau tidak ada (`remote_friends`).

## Kedua waktu di ponsel: untuk game saat ini, dan dengan semua paket gratis (3.7.2)

- **Separuh jalan, tapi jujur:** selama Free Packages berjalan, halaman waktu main di ponsel menampilkan dua waktu, masing-masing dengan persentasenya, sama di Android dan iPhone: sampai game saat ini selesai, dan sampai semua yang masih akan dibawa Free Packages juga selesai. Di bawahnya tertulis berapa paket yang masih akan datang dan kapan semuanya diperkirakan selesai. Halaman browser juga menampilkannya.
- **Satu perkiraan untuk semua:** aplikasi desktop, ponsel, dan halaman browser kini menghitung dengan angka yang sama. Sebelumnya ponsel tidak tahu bahwa Free Packages terus menambah game, atau bahwa pencapaian mengambil slot dari waktu main.

## Login Steam lewat HP berfungsi lagi, dengan peringatan sebelum berakhir (3.7.3)

- **Steam ingin melihat dengan mata sendiri:** aplikasi Steam tidak lagi menerima tautan login yang dibuka aplikasi lain, ia bersikeras untuk memindai. Karena itu PC kini menampilkan kode QR besar di depan semuanya, dan aplikasi HP mengantar ke pemindai Steam, sama di Android dan iPhone. Kalau aplikasi Steam ada di perangkat kedua, HP juga bisa menampilkan kodenya sendiri.
- **Diperingatkan sebelum lampu padam:** kalau login tidak bisa lagi diperbarui otomatis, misalnya setelah Windows baru, PC dan HP memberi tahu selagi masih berlaku, lengkap dengan sisa jamnya. Selama ini login berhenti begitu saja sehari kemudian. Keduanya bisa dimatikan.

## Waktu bermain disusun dari balok, di halamannya sendiri (3.1.7)

- **Balok, bukan daftar pengaturan yang panjang:** apa yang berjalan, berapa lama, dan dalam urutan apa sekarang diatur di halaman Waktu bermain itu sendiri. Sebuah rencana terdiri dari balok-balok yang berjalan satu demi satu, misalnya: game berbayar sampai 36 hingga 384 jam dulu, lalu setiap game gratis sampai 10 jam. Kamu bisa menyimpan beberapa rencana dan berganti di antaranya.
- **Android dan iPhone:** balok yang sama terbuka dari halaman Waktu bermain di aplikasi.

## Penjaga kartu (3.3.1)

- **Juga di Android dan iPhone:** halaman kartu trading menunjukkan kapan PC terakhir memeriksa, kapan memeriksa lagi, dan kenapa menunggu. Semua pengaturannya juga ada di sana.

## Pantau dan simpan mod Workshop-mu (3.5.9)

- **Di Android dan iPhone:** daftar yang sama dengan pencarian dan filter, juga di demo. Dari sana kamu bisa memulai pengecekan baru atau penyalinan; filenya selalu tetap di PC, dan folder tidak pernah dikirim.
- HP melihat mod dengan status dan ukurannya, tidak pernah melihat folder di PC ini. Salinan selalu berakhir di PC. Game tersembunyi tetap tersembunyi.

## Program yang mulai dan berakhir bersama game-gamemu (3.5.8)

- **Di Android dan iPhone:** kamu melihat program mana yang terbuka dan apa yang terakhir terjadi, juga di demo, dan bisa mengaktifkan atau mematikan masing-masing. HP tidak bisa menambahkan atau memulai program, dan tidak pernah melihat file atau folder.
- HP melihat nama program, apakah terbuka, dan apa yang terakhir terjadi, tidak pernah file atau folder. HP yang boleh mengendalikan bisa mengaktifkan atau mematikan sebuah program. HP tidak bisa menambah atau memulainya.

## Game-mu dari toko lain, dibandingkan dengan Steam (3.5.6)

- **Di Android dan iPhone:** daftar yang sama dengan pencarian dan filter, juga di demo. Folder tidak pernah dikirim, game tersembunyi tidak ikut, dan kamu yang memutuskan HP mana yang boleh melihatnya.
- HP mendapat nama, toko, apakah sebuah game terpasang, jam bermainmu, dan kecocokan dengan Steam. HP tidak pernah mendapat folder. Game tersembunyi tidak ikut.

## Catatan, nilai, dan status milikmu sendiri untuk setiap game (3.5.5)

- **Di Android dan iPhone:** baca, tulis, nilai, dan sematkan dari sofa, juga di demo. Kalau catatannya sudah diubah di PC sementara itu, tidak ada yang ditimpa; kamu diberi tahu. HP tidak menyimpan salinan, dan kamu yang memutuskan HP mana yang boleh melihat catatannya.
- HP mendapat semua yang kamu tulis, nilaimu, statusnya, dan jammu, selalu terenkripsi. HP tidak menyimpan apa pun. HP yang boleh mengendalikan juga bisa menulis. Game tersembunyi tidak ikut.

## Lihat save game di Steam Cloud-mu dan salin ke PC-mu (3.5.3)

- **Di Android dan iPhone:** daftar yang sama dengan pencarian dan filter, juga di demo, dan tombol yang menyuruh PC menyalin satu game atau semuanya. Salinannya selalu mendarat di PC, dan HP tidak melihat nama file.
- HP melihat game beserta jumlah dan ukuran filenya, tidak pernah nama file atau isinya. Salinan selalu masuk ke PC. Game tersembunyi tidak ikut.

## Berapa orang yang memainkan game-gamemu saat ini (3.5.2)

- **Di Android dan iPhone:** daftar yang sama dengan pencarian dan filter, juga di demo. Game tersembunyi tidak ikut.
- HP mendapat nama game-mu, berapa orang yang memainkannya, dan jam bermainmu sendiri. Game tersembunyi tidak ikut.

## Lihat, ubah, dan kembalikan opsi peluncuran semua game-mu (3.5.0)

- **Di Android dan iPhone, hanya untuk dibaca:** opsi peluncuran bisa memulai program apa pun, jadi tidak ada HP yang bisa mengubahnya. Kata sandi dan kunci di dalamnya dihitamkan sebelum PC mengirimnya.
- Hanya untuk dibaca: opsi peluncuran bisa memulai program apa pun, jadi hanya diubah di PC. Kata sandi dan kunci di dalamnya dihitamkan, game tersembunyi tidak ikut.

## Lihat DLC mana yang kurang di game-gamemu dan berapa harganya (3.4.9)

- **Juga di Android dan iPhone:** halaman “DLC game-gamemu” di pustaka menampilkan daftar yang sama. HP tidak menyimpan apa pun dari situ.
- HP mendapat nama dan harga DLC yang kurang, serta jumlah DLC yang kamu punya di tiap game. Game tersembunyi tidak ikut.

## Lihat game-mu yang mana yang tidak bisa dibeli lagi (3.4.7)

- **Juga di Android dan iPhone:** halaman “Tidak dijual lagi” di pustaka menampilkan daftar yang sama. HP tidak menyimpan apa pun dari situ.
- HP mendapat nama game-game ini, sejak kapan hilang, dan jam bermainmu di dalamnya, kalau diminta juga dari wishlist-mu. Game tersembunyi tidak ikut.

## Unduhan Steam dalam sekali pandang (3.4.6)

- **Juga di Android dan iPhone:** halaman “Unduhan Steam” di pustaka menampilkan hal yang sama. HP yang boleh mengendalikan bisa menyuruh idle memberi jalan atau lanjut. HP tidak menyimpan apa pun dari situ.
- HP mendapat nama dan ukuran dari apa yang sedang dan sudah diunduh Steam, kecepatannya, dan apakah idle memberi jalan. Tidak ada folder. HP yang boleh mengendalikan bisa menyuruh idle memberi jalan atau berlanjut.

## Kurangi tumpukan memalukanmu (3.4.4)

- **Juga di Android dan iPhone:** halaman “Tumpukan memalukan” di pustaka menampilkan daftar yang sama. HP yang boleh mengendalikan juga bisa mengatur status sebuah game. HP tidak menyimpan apa pun dari situ.
- HP mendapat nama game-mu dengan statusnya, jam bermainmu sendiri, waktu tamat, dan kapan kamu terakhir benar-benar bermain. HP juga bisa mengatur status sebuah game.

## Lemari piala dengan pencapaian terlangkamu (3.4.3)

- **Juga di Android dan iPhone:** halaman “Lemari piala” di pustaka menampilkan daftar yang sama dan sakelarnya. HP tidak menyimpan apa pun dari situ.
- HP mendapat nama pencapaianmu yang paling langka beserta gamenya, poin, dan jumlahnya. Game tersembunyi tidak ikut.

## Buku harian tentang apa yang benar-benar kamu mainkan (3.4.1)

- **Juga di Android dan iPhone:** halaman “Buku harian bermain” di pustaka menampilkan daftar yang sama. HP tidak menyimpan apa pun dari situ dan tidak bisa menghapus apa pun.
- HP mendapat kapan kamu memainkan game apa dan berapa lama, serta jam sungguhan pustakamu. Dari HP tidak ada yang bisa diubah atau dihapus.

## Game mana yang bisa pergi saat sebuah drive penuh (3.4.0)

- **Juga di Android dan iPhone:** halaman “Kosongkan ruang” di pustaka menampilkan setiap drive dan daftar yang sama. HP yang boleh mengendalikan PC bisa melindungi sebuah game. Tidak ada yang bisa dihapus pemasangannya dari HP.
- HP mendapat nama pendek setiap drive, ruang kosongnya, serta nama, ukuran, jam bermain sendiri, terakhir dimainkan, dan umur cadangan save game dari setiap game. Tanpa folder. Tidak ada yang bisa dihapus instalasinya dari HP.

## Tangkapan layar tersalin sendiri ke foldermu (3.3.8)

- **Juga di Android dan iPhone:** halaman “Tangkapan layar” di pustaka menunjukkan berapa gambar yang dimiliki setiap game dan berapa yang punya salinan. HP yang boleh mengendalikan PC bisa menyuruh yang baru disalin. Pratinjau kecil di HP mati sampai kamu mengizinkannya di PC, karena tangkapan layar bisa menampilkan obrolan atau nama.
- Yang dikirim ke HP-HP itu hanya nama game, jumlah, tanggal, dan ukuran. HP yang boleh mengendalikan juga bisa menyuruh gambar baru disalin.
- Mati sampai kamu mengaktifkannya, karena tangkapan layar bisa memperlihatkan chat atau nama. Yang dikirim hanya pratinjau kecil dari Steam, lebarnya sekitar 200 piksel, lewat jalur terenkripsi, dan hanya saat kamu membuka sebuah game di aplikasi. HP tidak menyimpannya.

## Pemeriksaan Steam menyadari saat Steam mengubah sesuatu (3.3.7)

- **Juga di Android dan iPhone:** halaman “Pemeriksaan Steam” di pustaka menampilkan setiap baris, yang perlu diperhatikan di paling atas. HP yang boleh mengendalikan PC bisa memulai pengecekan. Di PC kamu memilih HP mana yang boleh melihatnya.
- Halaman ini hanya menampilkan jawaban mana yang sesuai harapan, tidak pernah isinya.

## Level Steam-mu dan jalan termurah ke atas (3.3.5)

- **Juga di Android dan iPhone:** halaman “Level Steam” di pustaka menampilkan level, target, dan daftarnya. HP yang boleh mengendalikan PC bisa menyuruhnya bertanya lagi ke Steam dan mencari set yang lebih murah. Di PC kamu memilih HP mana yang boleh melihatnya.
- Level-mu, XP-mu, dan lencana dari cara termurah dikirim ke HP-HP itu. HP yang boleh mengendalikan juga bisa menyuruh PC bertanya lagi ke Steam.

## Save game yang tercadang sendiri (3.3.4)

- **Juga di Android dan iPhone:** halaman “Save game” di pustaka menunjukkan game mana yang punya cadangan, dari kapan, dan seberapa besar. HP yang boleh mengendalikan PC bisa memulai pencadangan di sana. Tidak ada file yang pernah berpindah ke HP, dan cadangan hanya dikembalikan di PC.
- Yang dikirim ke HP-HP itu hanya nama game serta tanggal dan ukuran cadangannya, tidak pernah file. HP yang boleh mengendalikan juga bisa memulai pencadangan.

## Harga keinginan untuk wishlist-mu (3.3.3)

- **Juga di Android dan iPhone:** halaman “Wishlist dan alarm diskon” di pustaka menampilkan harga, harga terendah, dan kapan sebuah penawaran berakhir, dengan pencarian dan filter. HP yang boleh mengendalikan PC bisa mengatur harga keinginan di sana. Di PC kamu memilih HP mana yang melihat daftarnya, dan HP tidak menyimpan apa pun.
- Daftarnya, harganya, dan keinginanmu lalu dikirim dari PC ini ke HP-HP itu, hanya lewat jalur terenkripsi. Mengubah keinginan butuh HP yang boleh mengendalikan.

## Beli kartu yang kurang (3.2.7)

- **Juga di Android dan iPhone:** “Beli kartu yang kurang” di statistik dan di halaman kartu trading. PC yang menghitung, HP membuka halaman Steam di browser-nya, dan di sana kamu harus sudah masuk.
- Di Steam, periksa harganya lalu tekan tombol di sana. Steam memasang pesanan beli dan butuh saldo yang cukup di Dompet Steam-mu. Kartu yang kamu beli tidak bisa dijual atau ditukar selama seminggu. Pesanan beli yang masih terbuka tidak dihitung di sini.
- **Semuanya, bukan hanya sepuluh yang pertama:** PC kini membaca harga semua set yang cocok sedikit demi sedikit, baik ponsel terbuka maupun tidak. PC bertanya cukup pelan untuk Steam, jadi daftar yang panjang memerlukan beberapa jam. Setelah dimulai ulang, PC melanjutkan dari tempat terakhir. (3.9.8)
- **Harga lama tetap terlihat beserta tanggalnya:** dulu harga itu hilang setelah enam jam dan kembali menjadi “harga tidak diketahui”. Keranjang tetap tidak pernah diisi berdasarkan harga lama; PC bertanya lagi ke Steam terlebih dahulu. (3.9.8)
- **Kemajuannya terlihat:** PC dan ponsel menampilkan misalnya “120 dari 507” dan mengatakan mengapa suatu harga belum ada. (3.9.8)
- **Selesaikan dulu yang sudah dimulai:** daftar kini hanya menampilkan yang masih kurang untuk lencana berikutnya dari tiap set, jadi 22 kartu per set tinggal segenggam. Hitungan sampai level lencana yang dipilih hanya satu ketukan jauhnya. (4.0.1)
- **Urutkan sesuka Anda:** kartu kurang paling sedikit, termurah, paling sering dimainkan, atau menurut nama, sekarang juga di ponsel. (4.0.1)
- **Hasilnya:** halaman ini menyebutkan berapa lencana, dan kira-kira berapa uang, yang dibutuhkan level Steam berikutnya, serta berapa XP dari semua set terbuka bersama-sama. Set yang sudah lengkap dan kartu yang masih bisa jatuh gratis dihitung terpisah. (4.0.1)

## Tidak terlihat oleh teman (3.2.9)

- **Juga di Android dan iPhone:** halaman waktu bermain dan pencapaian menunjukkan apakah kamu tersembunyi, dan “Tampilkan aku sekarang” atau “Sembunyikan aku lagi” mengubahnya untuk putaran ini. Semua pengaturannya juga ada di HP.
- Saat game di-idle, Steam menampilkanmu offline kepada teman-temanmu. Sesudahnya status lamamu kembali. Ini tidak mengubah apa pun di profilmu: jam dan game yang baru dimainkan tetap terlihat di sana, sesuai pengaturan privasimu.

## Harga yang dibayar (3.3.0)

- **Juga di Android dan iPhone:** halaman “Harga yang dibayar” di pustaka menampilkan jumlah, pembelian, dan tenggat, dengan pencarian dan filter. Hanya HP admin yang melihatnya kecuali kamu memilih lain di PC, dan HP tidak menyimpan apa pun.
- Apa yang kamu beli dan berapa harganya lalu dikirim dari PC ini ke HP-HP itu, hanya lewat jalur terenkripsi. Tidak ada data pembayaran yang dibaca atau dikirim.

## Jual seluruh inventaris dengan kecepatanmu sendiri (3.2.5)

- **Android dan iPhone:** selama PC menjual, halaman utama menampilkan hal yang sama dengan jeda, berhenti, dan kecepatan. HP tidak pernah memulai penjualan dan tidak pernah mengonfirmasinya.
- **Supaya Steam Guard bisa mengimbangi:** kalau kamu mau, ambil jeda lebih panjang setelah sejumlah item, tunggu selama terlalu banyak penawaran belum dikonfirmasi, dan pilih urutannya (seperti di daftar, termahal atau termurah dulu, game demi game). Mengonfirmasi tetap urusanmu, di aplikasi Steam.

## Sembunyikan game tertentu di setiap daftar (3.2.2)

- **Android dan iPhone:** ketuk sebuah game, lalu “Sembunyikan game”. Halaman *Daftar* menunjukkan berapa yang tersembunyi dan mengembalikan satu atau semuanya.
- **Terus berjalan:** game yang tersembunyi tetap idle dan tetap dihitung di total. Itulah bedanya dengan daftar pengecualian, yang menghentikan sebuah game tetapi tetap menampilkannya.

## Aplikasi Android: coba tanpa PC (2.9.0)

- **Demo:** *Coba demo* di halaman awal yang kosong (atau di bagian bawah pengaturan aplikasi) membuka PC karangan dengan game karangan. Setiap halaman bisa dibuka dan dipakai, tidak ada yang dikirim. Aplikasi iPhone sudah punya ini sejak lama.
- **Apa yang dilakukan aplikasi, di satu tempat:** Di bagian bawah pengaturan aplikasi kamu sekarang menemukan untuk apa aplikasinya, apa kata aturan Steam tentangnya, kebijakan privasi, dan kode sumbernya.
- **Siap untuk Google Play:** Setiap rilis sekarang juga berisi file untuk toko itu (`Google-Play.aab`). Aplikasi di dalamnya tidak punya pembaru sendiri, karena di sana Google Play yang melakukannya. Aplikasi dari GitHub tetap memperbarui dirinya seperti sebelumnya.
- **Di demo kamu hanya melihat demo:** selama demo terbuka, pemberitahuan, pesan permanen, kartu, dan widget hanya tentang PC karangan. PC aslimu terus idle, tetapi HP tidak melaporkannya. Saat kamu meninggalkan demo, semuanya kembali sendiri, dan waktu di demo tidak dihitung sebagai gangguan. Kalau kamu membiarkan demo terbuka dan menaruh HP, PC-mu melapor lagi setelah sekitar satu jam. (2.9.9)
- **Android: “Kemajuan langsung” langsung hilang:** kemajuan di bilah status dulu bertahan sampai empat menit setelah kamu mematikannya, karena HP masih menunggu jawaban PC. Sekarang langsung lenyap dan tetap lenyap, juga setelah pemberitahuan dimatikan dan dinyalakan. Pesan kecil yang senyap milik “Laporkan langsung”; Android mewajibkannya selama jalurnya terbuka. (2.9.9)

## Kelola HP: setiap HP dengan kunci dan haknya sendiri (2.5.7)

- **Setiap HP tersendiri:** *Pengaturan → Remote HP* mencantumkan semua HP yang disandingkan dengan nama, perangkat, kapan terakhir terlihat, dan lewat jalur mana. Masing-masing bisa diganti namanya dan dikeluarkan sendiri, yang lain tetap tersanding.
- **Hak:** Hanya lihat, Kendali, atau Admin untuk setiap HP. Hanya HP admin yang boleh mengelola yang lain. PC memeriksa haknya pada setiap permintaan; aplikasi hanya menyembunyikan apa yang tidak diizinkan.
- **Dikeluarkan berarti keluar, di luar rumah juga:** Setiap HP sekarang punya kuncinya sendiri untuk PC dan untuk kotak surat Cloudflare. Sampai sekarang kode baru tidak menutup kotak surat bagi HP lama. PC memintamu menyiapkan kotak surat yang lebih lama sekali lagi; HP-HP-nya tidak merasakan apa pun.
- **Tidak perlu menyandingkan lagi:** HP yang sudah disandingkan lanjut seperti sebelumnya dan mengambil kuncinya sendiri dengan aplikasi baru. HP yang dikeluarkan mengatakannya dengan ramah dan menawarkan untuk menyandingkan lagi.
- **Juga tanpa jendela:** `steam-idle phones` melakukan hal yang sama di baris perintah, dan HP admin melakukannya di aplikasi HP.

## Pengaturan program di HP (2.9.8)

- **Hampir setiap sakelar, angka, dan pilihan program PC sekarang ada di HP:** di *Pengaturan → Pengaturan program*, dengan halaman yang sama seperti di jendelanya. Yang kamu ubah langsung berlaku di PC, di rumah dan di luar rumah.
- **Cari, bukan menggulir:** satu pencarian menelusuri semua halaman. Setiap pengaturan menunjukkan apa fungsinya dan apa yang disarankan, dan satu ketukan mengembalikan sarannya.
- **Kamu yang memutuskan siapa yang boleh:** HP dengan “Hanya lihat” cuma melihat. *HP dengan “Kendali” boleh mengubah pengaturan program* bisa dimatikan. Halaman tentang akses, login, dan layanan lain selalu butuh HP admin.
- **Masih hanya di PC:** tabel, login, tombol, desain, dan beberapa hal yang bisa menguncimu di luar. Kata sandi dan kunci tidak pernah dikirim, HP hanya melihat apakah ada yang tersimpan. Lainnya menyusul selangkah demi selangkah.

## Nama perangkat ini (2.7.3)

- **Tidak ada lagi “iPhone” tanpa nama:** PC sekarang menampilkan model persisnya sendiri, misalnya “iPhone 17 Pro”. HP yang sudah disandingkan melaporkannya saat berikutnya menjangkau PC, tidak ada yang harus menyandingkan lagi.
- **Nama dari pengaturan iPhone:** Apple menyembunyikannya dari aplikasi. Aplikasi Pintasan boleh membacanya dan menyerahkannya: *Pengaturan → Nama perangkat ini* di aplikasi HP menunjukkan keempat langkahnya. Dengan sebuah otomatisasi, namanya selalu mutakhir dengan sendirinya.
- **Atau nama buatanmu:** di tempat yang sama kamu bisa mengetiknya, atau selalu menampilkan modelnya. Nama yang diberikan di PC didahulukan.

### HP Android menampilkan modelnya (2.8.7)

- **“Galaxy S24 Ultra”, bukan “SM-S928B”:** di daftar HP, sebuah HP Android sekarang muncul sendiri dengan nama model penjualannya. Aplikasi membawa lebih dari 12.000 HP dan tablet dari daftar perangkat publik Google, tidak ada yang dicari secara online.
- **Kamu yang memutuskan:** *Pengaturan aplikasi → Nama perangkat ini* menawarkan modelnya (disarankan), nama dari pengaturan Android, atau nama buatanmu sendiri. Nama yang diberikan di PC didahulukan.
- **Pembuat di depan, kalau kamu mau:** sakelar baru mengubah “Pixel 8” menjadi “Google Pixel 8” dan “iPhone 17 Pro” menjadi “Apple iPhone 17 Pro”. Sakelarnya ada di Android dan di iPhone, dan awalnya mati.
- **Tidak perlu menyandingkan lagi:** HP yang sudah disandingkan melaporkannya saat berikutnya menjangkau PC. Mulai sekarang HP juga melaporkan nama baru atau versi Android baru.
- **iPhone: sakelar pembuat terlihat jelas:** “Tampilkan pembuatnya sebelum model” sekarang ada langsung di *Pengaturan aplikasi*, tidak hanya di balik “Nama perangkat ini”. Kalau HP-mu memakai namanya sendiri, sakelarnya mengatakan bahwa saat ini tidak mengubah apa pun. Android juga mengatakannya. (2.9.3)

## Messenger antara PC dan HP, terenkripsi ujung ke ujung (2.5.8)

- **Saling menulis:** Halaman baru *Messenger* mengirim pesan dari PC ke HP dan kembali. Dengan beberapa HP ada obrolan pribadi dan grup, juga dari HP ke HP. Di rumah lewat Wi-Fi, di luar rumah lewat kotak surat Cloudflare-mu sendiri.
- **Terenkripsi ujung ke ujung:** Perangkat pengirim menyegel setiap pesan, dan hanya perangkat penerima yang bisa membukanya. Baik Cloudflare maupun, di antara dua HP, PC di tengah tidak bisa membacanya. Kunci lama dibuang secara teratur, dan HP yang sudah dikeluarkan tidak mendapat pesan baru.
- **Sangat rahasia:** Tutupi pesan sampai ada yang mengetuknya, biarkan pesan hancur sendiri setelah dibaca, bandingkan nomor keamanan 60 digit, atau hancurkan semuanya dengan satu tombol.
- **Kamu yang memutuskan:** Apa yang dibocorkan sebuah pemberitahuan, apakah orang lain melihat bahwa kamu sudah membaca sesuatu, berapa lama pesan bertahan, dan seberapa sering kuncinya berganti. Di aplikasi, “Apa yang dilindungi” mengatakan apa yang aman dan apa yang tidak.

**Apa yang dilindungi**

- Setiap pesan disegel di perangkat pengirim dan hanya terbuka di perangkat penerima (HPKE dengan X25519 dan AES-256, ditandatangani Ed25519). Cloudflare tidak bisa membacanya, dan di antara dua HP, PC di tengahnya pun tidak.
- PC melihat siapa menulis ke siapa dan kapan, serta kira-kira seberapa banyak. Cloudflare hanya melihat ada sesuatu yang lewat.
- Kunci surat diganti secara berkala lalu dibuang. Apa yang direkam seseorang hari ini tidak bisa lagi dibuka beberapa minggu kemudian, bahkan dengan perangkat curian.
- Tidak dilindungi: perangkat yang terbuka atau terinfeksi, tangkapan layar, orang yang mengintip dari balik bahumu. Sampai kamu membandingkan nomor keamanan, kunci pertama dipercaya begitu saja. Komputer kuantum masa depan mungkin bisa membuka surat yang direkam.
- Dengan pengaturan yang sama di semua perangkat, yang ikut serta saling memberitahukan pengaturannya, disegel seperti setiap pesan. Tidak ada yang ikut tanpa persetujuan di perangkat itu sendiri. Yang ikut juga bisa mengubah pengaturan untuk yang lain, misalnya kapan pesan lama dihapus.
- Belum ada pakar dari luar yang memeriksa messenger ini. Untuk kode peluncuran sungguhan, silakan tetap pakai telepon merah.

**Messenger: pengaturan yang sama di semua perangkat (2.9.5)**

- **Satu sakelar, dan semua perangkat sepakat:** aktifkan “Pengaturan sama di semua perangkat” di pengaturan messenger. Ubah sesuatu di satu perangkat, misalnya berapa lama pesan bertahan, dan itu berubah di PC dan di setiap HP yang ikut serta, baik obrolan pribadi maupun grup.
- **Ditanya sekali, lalu tidak pernah lagi:** setiap perangkat lain menampilkan pertanyaannya sekali, dan di sana tidak ada yang berubah sebelum kamu bilang ya. Setelah itu semuanya berjalan sendiri, juga di luar rumah. Perangkat yang tadinya mati menyusul saat berikutnya online.
- **Grup juga:** kamu bisa mengganti nama grup dan mengubah siapa anggotanya dari setiap perangkat yang ikut serta, tidak hanya dari perangkat yang membuatnya.
- **Kamu yang memutuskan apa yang dibagikan:** di “Apa yang dibagikan perangkat ini ke yang lain” setiap perangkat bisa menyimpan pengaturan tertentu untuk dirinya sendiri, atau keluar lagi kapan saja. Pengaturannya dikirim tersegel seperti setiap pesan. Semua perangkat butuh versi ini.

**Pengaturan yang sama di semua perangkat, tidak hanya di messenger (2.9.7)**

- **Satu perubahan, dan berlaku di mana-mana:** “Pengaturan sama di semua perangkat” sekarang punya halamannya sendiri di pengaturan PC dan HP. Selain messenger, halaman ini mencakup apa yang diberitahukan kepadamu, log, ping, catatan perubahan, pembaruan, jalur ke PC, dan lainnya. PC ikut serta dengan pengaturan yang sama-sama dimilikinya dengan HP.
- **Apa yang tetap di setiap perangkat:** desain, warna, ukuran teks, login, kunci, dan folder tidak pernah dibagikan. Di “Dibagikan dari pengaturan lain” setiap perangkat juga bisa meninggalkan satu topik penuh.
- **Sudah diaktifkan?** Maka setiap perangkat bertanya sekali lagi apakah pengaturan lainnya boleh ikut. Sampai kamu bilang ya, hanya messenger yang dibagikan. Semua perangkat butuh versi ini.

## Aplikasi iPhone dengan Liquid Glass (1.4.2)

- Sejak 1.4.2 aplikasi iPhone bersifat native (SwiftUI). Di **iOS 26** aplikasi digambar dengan *Liquid Glass* dari Apple; di iOS 17–18 dengan kaca buram. Pasang `…-iOS-unsigned.ipa` dengan Sideloadly seperti sebelumnya – PC-mu yang disandingkan tetap ada.
- **Pengaturan → Desain** memilih tampilannya (otomatis, Liquid Glass, kaca buram, kartu solid), kaca bening atau biasa, warna aksen, latar belakang (aurora, gradien, sampul game, polos), gelap/terang, dan getaran. **Lanjutan** membuka radius sudut, jarak, morphing, bilah tab dan bilah status (iOS 26), sampul, cincin atau bilah, selang penyegaran, ukuran log, *tanya sebelum menghentikan*. Nilai yang disarankan diberi tanda.
- Ikon aplikasi mengikuti Layar Utama: terang, gelap, berwarna, dan di iOS 26 kaca bening atau berwarna. iPhone yang lebih lama dari iOS 17 bisa memakai versi Flutter klasik (`…-iOS-Flutter-classic.ipa` di ZIP All-Files dari v2.4.9, yang terakhir).

## Aplikasi iPhone dengan setiap detail dan desain baru (2.0.5)

- **Setiap kartu bisa dibuka:** waktu bermain, pencapaian, Free Packages, pustaka, total jam, kawat jebakan, dan event Steam sekarang masing-masing punya halaman sendiri. Begitu juga setiap game, dengan harga, waktu tamat, ProtonDB, dan pencapaiannya. Yang rahasia tetap tertutup sampai kamu mengetuknya. Aplikasi Android punya halaman yang sama.
- **Tampilan baru untuk iOS 27:** sampul terisi warna dari bawah sampai targetnya tercapai, angka besar menunjukkan sekilas apa yang sedang terjadi, dan kartu serta tombolnya memakai Liquid Glass. iPhone yang lebih lama mulai iOS 17 mendapat kaca buram.
- **Di luar aplikasi juga:** Live Activity di Layar Terkunci dan di Dynamic Island, widget, sakelar di Pusat Kontrol, Siri dan Pintasan, serta getaran. Semuanya bisa dimatikan atau diatur di pengaturan.
- **Catatan jujur:** kalau dipasang dengan Sideloadly, widget mungkin hanya menampilkan petunjuk, bukan angka, karena file tanpa tanda tangan tidak punya izin Apple untuk folder bersama. Sejauh ini tambahan-tambahan itu hanya berjalan di simulator Apple, belum di iPhone sungguhan.

## Aplikasi iPhone: nama, demo, dan AltStore (2.0.6)

- **Nama baru di iPhone:** aplikasinya sekarang bernama *Idle Remote*. Ini bukan produk resmi Valve. Program PC dan aplikasi Android mempertahankan namanya, dan PC-mu yang tersanding tetap ada.
- **Coba tanpa PC:** *Coba demo* di layar awal atau di bawah *Tentang* membuka setiap halaman dengan PC karangan dan game karangan. Sebuah spanduk mengatakannya, tidak ada yang dikirim ke Steam, dan satu detik dihitung sebagai satu menit.
- **TestFlight dan AltStore PAL sudah disiapkan, tetapi belum dibuka.** Keduanya butuh akun Apple berbayar dan pemeriksaan Apple untuk setiap versi. Sampai saat itu pasang dengan Sideloadly seperti sebelumnya. AltStore PAL hanya tersedia di Uni Eropa, Jepang, dan Brasil.

## Pemberitahuan – langsung dari aplikasi HP (2.3.7)

- **Android: langsung, tanpa aplikasi kedua:** Aplikasi HP menjaga jalurnya sendiri ke PC, di rumah secara langsung dan di luar rumah lewat kotak suratmu sendiri. Android menampilkan pesan kecil senyap untuk itu, yang bisa kamu sembunyikan. Kamu memilih apa yang dilaporkan.
- **iPhone: sudah disiapkan, belum selesai:** Push sungguhan butuh akun pengembang Apple berbayar dan sebuah kunci di kotak surat Cloudflare-mu sendiri. Sampai saat itu iOS yang memutuskan kapan aplikasi boleh melihat, jadi sebuah pemberitahuan bisa terlambat.
- **Tombol uji:** Di PC dan di aplikasi HP. Aplikasi ntfy tetap ada sebagai jalan lain, tetapi tidak diperlukan lagi.
- **Kalau kamu memakai kotak surat:** Siapkan sekali lagi di PC, lalu pemberitahuan juga langsung tiba di luar rumah. HP-nya tetap tersanding.

**Aplikasi ponsel memberi tahu versi baru (4.0.2)**

- **Ponselmu memberi tahu saat ada versi baru:** notifikasi menyebut versinya dan dalam satu baris mengatakan apa yang baru, dalam bahasa aplikasi. Ketuk untuk membuka catatan perubahan.
- **Tidak ada banjir baru:** versi pertama langsung diberitahukan, semua yang menyusul dalam enam jam datang bersama dalam satu notifikasi. Sekali sehari, satu per satu, atau tidak sama sekali juga bisa.
- **Android dan iPhone:** kedua aplikasi bisa melakukannya. Tanpa push dari Apple, iOS yang menentukan kapan iPhone boleh memeriksa, jadi di sana notifikasi bisa terlambat berjam-jam. Aplikasi mengatakannya di samping sakelar.
- **PC-mu yang menemukan versinya:** aplikasi desktop meneruskannya begitu berkasnya siap, walaupun baru saja memperbarui dirinya sendiri. Untuk itu pencarian pembaruan di sana harus aktif.

**Pemberitahuan: satu pesan, bukan 29, dan pengaturan yang lebih rapi (2.9.6)**

- **Satu pesan, bukan 29:** paket gratis baru dan game yang selesai dikumpulkan dan tiba bersama, misalnya “29 paket gratis baru sudah ada 💸”, dengan nama-nama pertama di bawahnya. Paket yang ditambahkan program sendiri begitu muncul sekarang juga dihitung.
- **Apa dulu, baru kapan:** halaman pemberitahuan di aplikasi HP sekarang bertanya dalam urutan ini tentang apa yang mau kamu dengar dan kapan: begitu keadaan tenang, dengan jarak tetap, sekali sehari, atau langsung. “Kapan”-nya berlaku untuk semua HP dari PC ini dan bisa diubah di HP dan di PC.
- **Untuk para pencinta spam:** setiap paket sebagai pesan tersendiri masih ada, sebagai “Langsung, satu per satu (banyak pesan)”. Hanya saja itu bukan lagi bawaannya.
- **ntfy pindah ke belakang:** aplikasi tambahan ini dilipat dan dijelaskan dengan lebih baik. Di Android tidak ada yang membutuhkannya, aplikasi HP melapor sendiri. Ini hanya membantu di iPhone kalau pesan harus tiba saat itu juga.

## Push ke HP (1.8.8)

Sampai ke HP bahkan saat aplikasi HP tertutup atau kamu tidak di rumah. Aplikasi gratis ntfy menampilkan pesannya. Pesan lewat servernya, yang bisa membacanya dan melihat alamat internet PC ini.

1. Pasang aplikasi gratis ntfy di HP (App Store atau Google Play).
2. Ketuk + di sana dan masukkan nama kanal di bawah.
3. Kirim uji coba.

- **Cara kerjanya:** Apple tidak mengizinkan push untuk aplikasi yang dipasang dengan Sideloadly, jadi aplikasi gratis *ntfy* (iPhone dan Android) yang menerima pesannya. Aktifkan, masukkan kanal pribadinya di ntfy sekali, kirim uji coba.
- **Alarm saat PC bungkam:** kalau PC membeku atau kehilangan listrik atau internet, HP berdering setelah 30 menit (bisa diatur). Alarmnya sudah siap di server, dan PC terus menundanya selama masih hidup.
- **Dari HP juga:** aplikasi HP punya bagian baru yang mengaktifkan push, menampilkan dan menyalin kanalnya, dan mengirim uji coba.
- **Kamu yang memutuskan:** mati secara bawaan, karena pesannya melewati server ntfy. Apa yang dilaporkan, jam tenang, pengumpulan, tingkat penting, batas harian, server sendiri, dan lainnya bisa diatur, juga di mode server tanpa jendela.
- ntfy.sh mengizinkan jumlah pesan terbatas per alamat internet dan hari. Di balik VPN kamu berbagi jatah itu dengan orang asing. Dengan akun ntfy gratis dan tokennya, kamu punya jatah sendiri.

## Laporan selamat pagi (1.9.6)

Pesan singkat setiap pagi: berapa jam yang masuk sejak laporan terakhir, game gratis baru, pencapaian, dan galat. Yang dikirim ke HP-mu lewat server push pihak luar hanya berisi angka, kecuali kalau kamu mengizinkan nama game di sana.

- **Setiap pagi di HP-mu:** berapa jam yang masuk sejak laporan terakhir dan untuk game apa, game gratis baru, pencapaian, galat, dan apa yang sedang berjalan. Laporannya tiba di aplikasi HP, dan juga lewat ntfy kalau pesan push diaktifkan.
- **Tidak ada yang dihitung dua kali:** program mengingat gambaran pustakamu dan membandingkannya keesokan paginya. Penghentian, jeda, dan pembaruan di antaranya tidak mengubah apa pun.
- **Sedikit yang meninggalkan rumahmu:** yang melewati server ntfy hanya berisi angka. Nama game hanya pergi ke sana kalau kamu sendiri mengaktifkannya.
- **Kamu yang memutuskan:** jam dan hari, apa isinya, berapa banyak nama, seterlambat apa laporan masih boleh datang kalau PC tadinya mati, tanpa pemberitahuan kalau tidak terjadi apa-apa. Sebuah tombol menampilkan laporannya kapan saja.

## Masuk ke Steam dengan HP (2.0.3)

Kalau Free Packages perlu login baru, satu ketukan di aplikasi HP memulainya. PC menampilkan kode QR, kamu memindainya dengan aplikasi Steam resmi dan menyetujuinya di sana. Tidak ada kata sandi yang lewat program ini. Butuh remote HP terenkripsi.

- **Mulai di HP, pindai di PC:** saat login Steam sudah berakhir, aplikasi HP menunjukkan PC mana yang meminta. Satu ketukan dan PC itu menampilkan kode QR, kamu memindai dan menyetujuinya di aplikasi Steam resmi, lalu Free Packages melanjutkan dari tempat terakhir.
- **Kata sandimu tetap di Steam:** kata sandi tidak pernah melewati program ini. Tautannya hanya berjalan lewat koneksi terenkripsi ke HP-mu, tidak pernah lewat ntfy dan tidak pernah masuk ke log. Setujui hanya kalau kamu sendiri yang baru saja mengetuk.
- **Memperbarui dirinya sendiri:** PC menyimpan login yang disetujui dengan enkripsi AES-256 dan memperbaruinya tanpa browser. Kamu bisa mematikannya, dan juga mengatur pemberitahuan ke HP, waktu tunggu, dan nama yang ditampilkan Steam.
- **Catatan jujur:** meminta tautannya ke Steam sudah diuji sungguhan. Semua yang terjadi setelah persetujuan sejauh ini hanya diuji dengan Steam simulasi.

## Steam Deck (1.9.2)

Sebuah plugin untuk [Decky Loader](https://decky.xyz/) menampilkan status idle di Game Mode. Deck hanya melihat dan memberi perintah; idle-nya sendiri tetap terjadi di PC.

1. **Ambil Decky:** pasang Decky Loader di Desktop Mode, kalau kamu belum punya.
2. **Unduh plugin-nya:** masih di Desktop Mode, unduh `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` dari rilis. Jangan diekstrak.
3. **Pasang:** kembali di Game Mode, tekan tombol **…** → Decky (ikon colokan) → roda gigi. Aktifkan *Developer mode* di *General*, lalu pilih *Developer → Install Plugin from ZIP File → Browse*.
4. **Sandingkan:** nyalakan remote HP di PC. Di plugin, pilih *Cari di jaringan rumah* atau ketik alamatnya, bandingkan sidik jarinya dengan yang ada di PC, dan ketik kode 8 karakter.

- **Menampilkan:** waktu bermain, pencapaian, dan Free Packages dengan kemajuan dan sisa waktu, game yang sedang berjalan, dan kenapa ada yang dijeda. Titik di ikonnya menunjukkannya sekilas: hijau = berjalan, kuning = menunggu, abu-abu = mati, merah = PC tidak bisa dijangkau.
- **Pemberitahuan:** target tercapai, semuanya selesai, paket ditambahkan, berhenti; lainnya di *Pengaturan*, opsi selebihnya di *Lanjutan*.
- **Keamanan:** enkripsi, pengecekan sertifikat, dan kode sekali pakai yang sama seperti aplikasi HP. Penyandingannya disimpan di Deck dalam file yang hanya bisa dibaca pengguna Deck; filenya sendiri tidak dienkripsi. *Kode baru* atau kata sandi baru di PC mengunci Deck yang hilang di luar.
- **Pembaruan:** Decky tidak memperbarui plugin dari file ZIP dengan sendirinya. Pasang ZIP baru dengan cara yang sama; penyandinganmu tetap ada.
- **Catatan jujur:** sejauh ini diuji tanpa Steam Deck sungguhan. Fokus kontroler, papan ketik di layar, dan mode siaga adalah tempat yang paling mungkin menyimpan kejutan.

## Di luar rumah

### Remote HP di luar rumah (tanpa VPN) (2.1.6)

Jangkau PC ini dari mana saja. HP dan PC bertemu di sebuah kotak surat di akun Cloudflare gratismu sendiri. Cloudflare hanya mengantar surat tersegel: suratnya terenkripsi, dan hanya PC ini serta HP-mu yang disandingkan yang punya kuncinya.

1. Buat akun gratis di Cloudflare (atau pakai yang sudah kamu punya).
2. Buka halaman token. Semuanya sudah terisi: "Continue to summary", lalu "Create Token", dan salin.
3. Tempelkan di sini dan siapkan. Program memakai tokennya sekali dan tidak menyimpannya.
4. Lalu sandingkan HP-mu dengan kode QR. Sekali sudah cukup, untuk di rumah dan di luar rumah.

- **Jangkau PC-mu dari mana saja:** HP dan PC bertemu di kotak surat kecil di akun Cloudflare gratismu sendiri. Siapkan sekali dengan beberapa klik di Pengaturan, kelompok Remote HP. Aplikasi HP mempelajari jalurnya sendiri saat berikutnya kamu membukanya di rumah, tanpa kode QR baru. Di rumah aplikasi tetap berbicara langsung dengan PC.
- **Tidak ada yang ikut membaca:** setiap pesan disegel dengan AES-256 sebelum meninggalkan PC atau HP. Cloudflare hanya mengantar amplop tertutup. Tidak ada port yang dibuka di router-mu, dan kamu yang memutuskan apakah di luar rumah HP boleh mengendalikan, masuk ke Steam, dan melihat log, atau hanya melihat.
- **Sudah diuji di iPhone sungguhan:** jalur lewat Cloudflare berfungsi dengan data seluler, bahkan saat PC dan HP masing-masing ada di VPN-nya sendiri (Proton VPN). VPN boleh tetap aktif, di kedua perangkat.
- **Satu kartu, bukan dua:** Wi-Fi di rumah dan Cloudflare di luar rumah sekarang berdiri bersama, dengan penjelasan yang lebih sederhana. Begitu kotak suratnya siap, langkah-langkah penyiapannya menghilang.
- **Alamatnya tetap:** alamat di kode QR diingat. Alamat lain baru dipakai setelah kamu mengonfirmasinya. HP yang sudah disandingkan tidak terpengaruh.
- **Jalur mana yang dipakai?** Kartunya menunjukkan apakah HP-mu saat ini terhubung lewat Wi-Fi, Tailscale, atau Cloudflare, atau kapan terakhir ada di sana. Di ketiga jendela PC.
- Biasanya kamu membiarkan ini apa adanya. Alamat lain hanya diperlukan untuk Tailscale atau jaringan kedua, dan program bertanya sebelum alamatnya berubah. Cloudflare tidak ada di daftar ini karena HP menemukan jalur itu sendiri. (2.2.3)

### Sandingkan HP dari mana saja (2.7.2)

- **Tidak perlu jaringan rumah:** *Pengaturan → Remote HP → Di rumah dan di luar* menampilkan kode QR. Pindai dengan aplikasi HP, lewat data seluler, di Wi-Fi lain, atau dengan VPN aktif. Sampai sekarang sebuah HP harus pernah ada di Wi-Fi yang sama satu kali.
- **Undangan, bukan kunci induk:** kode QR memasukkan satu HP, selama 10 menit, dan tidak bisa melakukan hal lain. Kedua angkanya bisa diatur. Kode penyandingan bersama tidak ada di dalamnya. HP langsung mendapat kuncinya sendiri, jadi kamu bisa memberinya hak dan mengeluarkannya seperti HP lain.
- **VPN disebut dengan namanya:** saat PC tidak menjawab dan sebuah VPN aktif, aplikasi HP sekarang mengatakannya dan memberitahumu apa yang membantu, bukan hanya “tidak bisa dijangkau”.
- **Apa yang dibutuhkan:** kotak surat di akun Cloudflare-mu sendiri. PC memberitahumu kalau milikmu terlalu lama dan harus disiapkan sekali lagi.

### HP bisa memasukkan HP lain (2.8.8)

- **Tidak ada yang harus ada di depan PC:** HP yang berstatus admin menampilkan kode QR di *Kelola HP → Sandingkan HP lain*. HP lain memindainya, atau kamu mengirimnya sebagai tautan. Ini berfungsi dari mana saja, lewat kotak surat Cloudflare-mu sendiri.
- **Kamu yang memutuskan apa yang boleh dilakukan HP baru:** hanya lihat atau kendali, berapa lama kode QR berlaku, dan berapa HP yang boleh masuk. Kode ini tidak pernah menghasilkan admin; itu kamu lakukan sesudahnya di daftar. Kalau HP yang mengundang kehilangan hak adminnya, kode QR-nya langsung tidak berlaku.
- **Apa yang dibutuhkan:** versi ini di PC dan di HP admin, serta kotak suratnya. HP baru butuh versi 2.7.2 atau lebih baru.

### Daftar HP: seberapa lama pembaruan keamanan Android? (2.9.4)

- **Umur sebenarnya dari sebuah HP Android:** Pixel selalu hanya mengatakan “Android 17”, bahkan setelah pembaruan besar. Daftar HP yang disandingkan di PC sekarang juga menampilkan tanggal pembaruan keamanan. Aplikasi HP hanya mengirimnya ke PC-mu, dan lagi setelah setiap pembaruan.
- **HP yang tertinggal langsung terlihat:** kalau pembaruannya lebih tua dari 90 hari, sebuah ⚠ muncul di sebelahnya. Kamu bisa mengatur jumlah harinya (“Tandai pembaruan keamanan yang lebih tua dari sekian hari”) atau mematikan tanggalnya (“Tampilkan tanggal pembaruan keamanan HP Android”), keduanya di *Remote HP → Lanjutan*. Aplikasi di HP juga butuh versi ini.

### Cara lain: Tailscale (VPN)

Pasang [Tailscale](https://tailscale.com/) di PC dan HP dan pakai alamat yang bertanda *Tailscale* (100.x.x.x). Jangan membuka port di router-mu.

**Proton VPN dan kawan-kawan tidak membantu di sini:** VPN seperti itu membawa HP-mu ke internet, bukan ke perangkatmu sendiri, dan Android hanya menjalankan satu VPN pada satu waktu. Tailscale (gratis untuk pemakaian pribadi) menghubungkan perangkatmu sendiri secara langsung dan terenkripsi.

Pengembang: API-nya dijelaskan di [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Perayaan kecil saat total waktu bermainmu mencapai target, di PC dan di HP (3.0.7)

- **20.000 jam hanya terjadi sekali:** saat total waktu bermainmu mencapai target, PC dan aplikasi HP mengatakannya. Setiap target dirayakan tepat satu kali, juga setelah mulai ulang. Kalau kamu melewatinya sampai 7 hari sebelum pembaruan ini, perayaannya disusulkan.
- **Tidak mengganggu:** sebuah catatan kecil dengan tombol “Tampilkan gambar”, tidak lebih. Catatan itu menunggu selama kamu bermain sendiri, dan di malam hari sampai pagi.
- **Gambar untuk dibagikan:** jam-mu, hari-hari tanpa jeda, tanggal, dan jumlah game, melebar, persegi, atau tegak. Di PC kamu menyimpan atau menyalinnya, di HP kamu membagikannya. Gambarnya tetap di perangkatmu sampai kamu melakukannya. Semua target yang tercapai disimpan di *Target yang tercapai*.
