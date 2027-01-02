# Kawalan telefon 📱

Kawal program PC dari telefon anda – tanpa awan, tanpa akaun. Telefon bercakap terus dengan PC anda.

## Dua cara

| | Halaman pelayar | Aplikasi telefon |
|---|---|---|
| Pasang | tiada – buka halamannya, *Tambah ke Skrin Utama* | `.apk` Android / `.ipa` iPhone daripada keluaran |
| Beberapa PC | tidak | ya |
| Pemberitahuan di latar belakang | terhad | ya |

## Aktifkan (PC)

*Tetapan → Kawalan telefon* (2.8.9)

**1. Aktifkan**

Lihat dan kawal program ini dari telefon anda. Tiga langkah, kemudian selesai.

**2. Di mana anda mahu menggunakan telefon anda?**

- **Hanya di rumah:** telefon dan PC ada di Wi-Fi yang sama. Tiada lagi yang perlu disiapkan.
- **Di rumah dan di luar:** Di rumah semuanya tetap berjalan melalui Wi-Fi anda. Di luar rumah, peti mel Cloudflare percuma milik anda sendiri ikut membantu. Anda menggandingkan telefon hanya sekali, dan telefon bertukar di antara kedua-duanya dengan sendirinya.

## Gandingkan (telefon)

### Hanya di rumah

1. Telefon perlu ada di Wi-Fi yang sama dengan PC ini.  
2. Buka aplikasi telefon, ketik “Tambah PC”, dan imbas kod QR ini. Tanpa aplikasinya: imbas dengan kamera dan buka pautannya di pelayar.  
3. Jika Windows bertanya tentang firewall, klik “Benarkan akses”.  
Ini hanya anda lakukan sekali per telefon.  

### Di rumah dan di luar

1. Buka aplikasi telefon. Di mana pun anda berada tiada masalah, data mudah alih dan VPN juga boleh.  
2. Ketik “Tambah PC” dan imbas kod QR ini.  
Sekali per telefon sudah cukup. Selepas itu telefon bertukar sendiri: Wi-Fi anda di rumah, peti mel anda di luar rumah.  
Jangan tunjukkan kodnya kepada orang lain, kerana kod itu memasukkan sebuah telefon.  

## Pasang aplikasinya

- **Android:** muat turun `SteamIdleAutomation-vX.Y.Z-Android.apk`, buka, benarkan *Pasang aplikasi yang tidak dikenal* sekali. Kemas kini dipasang menulis ganti versi lama.
- **iPhone:** muat turun `…-iOS-unsigned.ipa`, pasang dengan [Sideloadly](https://sideloadly.io/) dan Apple ID percuma anda. Apple membiarkan aplikasi seperti itu berjalan 7 hari; Sideloadly mengemas kininya selama berjalan di PC.

## Apa yang boleh anda lakukan

Ringkasan dengan kemajuan dan baki masa; mula/hentikan Masa bermain, Pencapaian, dan Free Packages; senarai dengan carian; mula satu permainan; ubah jumlah permainan sekali gus; baca log; dapatkan pemberitahuan (sasaran tercapai, pakej ditambah, pusingan selesai). Pencapaian baru dimulakan selepas pengesahan di telefon.

**Alarm luar talian:** jika sebuah PC tidak dapat dicapai selama 30 minit (15–240, ditetapkan per PC), telefon memberitahu anda sekali, dan sekali lagi apabila PC-nya kembali.

## Keselamatan

- **Mati secara lalai.**
- Setiap permintaan perlu kod penggandingan; 10 kod salah mengunci alamat itu selama satu minit. *Kod baru* memutus setiap telefon.
- **Disulitkan (0.7.7):** HTTPS dengan sijil yang dibuat PC sendiri. Kod QR membawa cap jarinya, jadi aplikasi hanya menerima PC *milik anda* (pinning) – tiada orang di Wi-Fi yang sama yang boleh menguping. Sejak 0.8.2 sijilnya dibuat dengan pustaka `cryptography`/OpenSSL yang sudah teruji.
- **Sijil baru:** tidak pernah / pada setiap awal (lalai) / setiap X hari atau minggu. Telefon yang digandingkan mengambilnya sendiri.
- Pelayar memberi amaran sekali per sijil (buatan sendiri) – itu perkara biasa.

## Tetap digandingkan (1.2.2)

- Kod penggandingan, kata laluan penggandingan, kunci Steam API, kunci IsThereAnyDeal, dan kunci AI disimpan **disulitkan** di `config.json` (Windows DPAPI – hanya akaun Windows anda di PC ini yang boleh membukanya). Nilai biasa daripada versi lama disulitkan pada awal pertama. Selepas aplikasi atau PC dimulakan semula, telefon bersambung lagi begitu sahaja.
- Aplikasi telefon menyimpan penggandingannya di penyimpanan selamat telefon (Keystore / Keychain).
- **Alamat IP baru?** Aplikasi bertanya tentang PC-nya ke rangkaian rumah (dengan ID yang dibuat daripada kata laluan penggandingan) dan mengambil alamat barunya sendiri. iPhone: aplikasi yang di-sideload mungkin tidak boleh menghantar carian ini – taip alamat barunya sekali.

## Kod sekali guna (1.2.2)

- Aplikasi tidak lagi menghantar kod tetap, melainkan **kod sekali guna 8 digit** (TOTP, RFC 6238, HMAC-SHA256) yang berubah setiap 30 saat dan dibuat daripada kata laluan penggandingan. Kod yang ditangkap orang sudah tidak berharga setengah minit kemudian.
- Penggandingan baru mendapat **kata laluan 128 aksara** rawak. *🔑 Kata laluan untuk kod sekali guna …* membuat yang baru atau menggunakan milik anda sendiri (16–128 aksara yang kelihatan). Mengubahnya memutus setiap telefon – imbas lagi kod QR-nya.
- Jam telefon dan PC boleh sedikit berbeza; aplikasi membetulkannya sendiri. Halaman pelayar tetap menggunakan kod penggandingan.

## Tetapan aplikasi (1.2.2)

Ikon roda gear dalam aplikasi: **Skrin awal** – automatik (terus ke PC jika hanya satu yang dipaparkan), selalu ringkasan, PC yang terakhir dibuka, atau satu PC tetap. **PC yang dipaparkan** – sembunyikan PC yang tidak anda guna; PC itu tetap digandingkan.

## Aplikasi telefon: terus ke PC utama (2.2.4)

- **Ringkasannya boleh dimatikan:** Jika dimatikan, aplikasi selalu terbuka dengan PC utama anda dan anak panah di kiri atas hilang. PC lain anda dan “Tambah PC” kemudian ada di tab Tetapan. Anda menemuinya di bahagian atas tetapan aplikasi, di bawah *Skrin awal*, dan PC utamanya juga dipilih di sana.
- **Laluannya dipaparkan:** Di bawah nama PC anda sekarang melihat bagaimana telefon bersambung: rangkaian rumah, Tailscale, atau Cloudflare.

## Aplikasi telefon: ping dan log perubahan (2.2.6)

- **Butang ping:** Di ringkasan, di bawah kad-kadnya. Tekan, tunggu, dan milisaat untuk seluruh perjalanan dari telefon ke PC dan kembali muncul, bersama laluan yang ditempuh. Ketikan pada kadnya memaparkan pengukuran terakhir, apa yang diukur, dan pilihannya.
- **Log perubahan dalam aplikasi:** Ketik versi aplikasi dalam tetapan: setiap versi, yang terbaru dahulu, dalam bahasa anda, dengan carian dan tanda untuk versi di telefon dan di PC. Salinannya tetap di telefon, jadi boleh juga dibaca tanpa internet.

## Aplikasi telefon: sejarah ping (2.3.3)

- **Setiap ping disimpan:** PC menulis setiap pengukuran ke pangkalan data cache-nya, dan telefon memuatkan sejarahnya dari sana, untuk sehari, seminggu, atau semuanya. Telefon baru atau aplikasi yang dipasang semula terus memaparkan pengukuran lama. Di PC anda boleh mematikannya atau menetapkan berapa lama ping disimpan.
- **Dua arah:** telefon ke PC diukur oleh telefon, PC ke telefon oleh PC. Kedua-duanya perjalanan pulang pergi, kerana masa satu arah perlu dua jam yang sesuai hingga milisaat.

## Aplikasi telefon: log sebagai terminal mini (2.4.8)

- **Memuatkan seperti di film penggodam:** Buka *Log* dan log asal PC meluncur baris demi baris. Setiap baris statusnya diukur: laluan ke PC, penyulitannya, secepat mana PC menjawab, dan berapa baris yang sudah ada, sebagai angka dan dalam peratus.
- **Tetap terus:** Baris baru muncul di bawah dengan sendirinya. Tatal ke atas untuk membaca dengan tenang, dan satu ketikan membawa anda kembali ke baris terbaru. Seluruh log boleh disalin. Selepas program dimulakan semula, PC juga memaparkan baris terakhir daripada sebelumnya.
- **Tiada lagi “kosong” kerana silap:** Halamannya mengatakan “Lognya kosong” malah semasa masih memuatkan atau PC tidak menjawab. Sekarang halaman mengatakan apa yang berlaku dan kenapa. Di iPhone latarnya juga kembali mengisi seluruh lebar.
- **Semuanya boleh ditetapkan:** Kelajuan (atau tanpa persembahan sama sekali), sekali per kunjungan atau setiap kali, hijau, kuning sawo, putih, atau warna aplikasi, jumlah baris, saiz fon, dan pelipatan baris.

### Log di telefon berjalan terus dan sepanjang yang anda suka (2.7.4)

- **Secara real time:** baris baru muncul di telefon pada masa PC menulisnya, juga di luar rumah melalui peti mel Cloudflare anda. Sebelumnya baris-baris tiba dalam rombongan setiap beberapa saat.
- **Sebanyak baris yang anda suka:** pilih 100, 200, 500, 1000, 2000, 5000, atau semua yang ada dalam fail log, tepat di bahagian atas halaman log. Semuanya meluncur, dan malah fail gergasi cepat ada pada skrin.
- **Seluruh fail log:** telefon sekarang memaparkan apa yang ditulis PC ke fail log-nya, bukan hanya baris dalam tetingkap program. Anda boleh beralih kembali, dan anda boleh memilih terus, setiap 3, 5, atau 15 saat, atau hanya secara manual.
- **Apa yang diperlukan:** PC dan aplikasi telefon mulai versi ini. Dengan PC yang lebih lama, halamannya mencari baris baru setiap 3 saat.

### Log tidak lagi terputus semasa memuatkan (2.8.3)

- **Semuanya benar-benar tiba:** dengan “Semua”, log boleh berhenti selepas beberapa ribu baris, kerana satu jawapan yang hilang mengakhiri seluruh pemuatan. Dengan data mudah alih, melalui VPN, atau peti mel Cloudflare anda, itu mudah berlaku. Sekarang aplikasi bertanya lagi sendiri dan disambung tepat pada baris yang sama, tanpa ada yang hilang dan tanpa ada yang berganda.
- **Menyesuaikan diri dengan laluannya:** kepingannya membesar di sambungan yang cepat dan mengecil di sambungan yang buruk. Jika sambungannya hilang lebih lama, semua yang sudah dimuatkan tetap ada, dan log disambung sendiri sebaik sahaja sambungannya kembali, atau dengan “Disambung memuatkan”. Hanya aplikasi telefon yang perlu baru untuk ini.

## Katakan ke PC anda apa yang perlu dilakukan: arahan suara dalam aplikasi telefon (3.1.1)

- **Ucapkan atau taip:** butang mikrofon di ringkasan membuka halamannya. “Mula Portal 2”, “Hentikan semuanya”, dan “12 permainan sekali gus” berfungsi, dan PC menemui permainannya walaupun namanya hanya setengah difahami.
- **Dipaparkan dahulu, baru dijalankan:** anda melihat apa yang didengar dan apa yang akan dilakukan PC, dan hanya ketikan anda yang menjalankannya. Jika anda mahu, arahannya berjalan selepas 3 saat atau hanya bertanya semasa ragu. Membuka pencapaian selalu perlu ketikannya sendiri.
- **Tanpa perkhidmatan baru, tanpa kos:** pengenalan suara telefon yang mendengarkan, PC anda yang memahami ayatnya, dalam 35 bahasa. Aplikasi Android tidak mendapat akses ke mikrofon; iPhone bertanya sekali.
- **iPhone: juga dengan Siri dan Pintasan:** “Arahan untuk GAMING-PC” bertanya tentang ayatnya, mengulang apa yang difahami, kemudian melakukannya.

## Aplikasi Android: dibina semula dari dasar dengan paparan Pixel (2.5.0)

- **Bar bangunan daripada Google sendiri:** Aplikasi Android sekarang menggunakan reka bentuk terbaru Google, Material 3 Expressive: warna kertas dinding anda, angka besar, gelombang kemajuan yang bergerak, dan kulit permainan sebenar. Paparan dan pergerakannya seperti aplikasi di telefon Pixel.
- **Semuanya ada lagi:** Setiap halaman, pemberitahuan, dan tetapan ikut pindah, ditambah jumlah jam yang berjalan terus dengan dua perpuluhan dan sebuah kad untuk tetapan cepat. Muat turunnya mengecil daripada 58 MB menjadi di bawah 4 MB.
- **Gandingkan sekali lagi:** Pasang menulis ganti aplikasi lama dan imbas lagi kod QR PC anda. Aplikasi mengingatkan anda. Di PC tiada yang berubah. Android 17 juga bertanya sama ada aplikasi boleh bercakap dengan peranti di rangkaian rumah anda.
- **Dua aplikasi betul-betul:** Kedua-dua aplikasi telefon sekarang ditulis dalam bahasa telefonnya masing-masing, kod Flutter bersama sudah tiada. Kerana itu fail iPhone tambahan untuk iOS yang lebih lama daripada 17 berakhir dengan v2.4.9.

## Imbas balik tahunan sekarang juga ada di telefon (2.7.7)

- **Fail pekerja PC anda, untuk dianjak halaman demi halaman:** kulit, kad tidak hadir, giliran, tugas, anugerah, dan surat rujukan, dengan angka yang sama seperti dalam aplikasi desktop. Capnya juga mendarat di sini, dan anda boleh merasakannya.
- **Dengan Steam Replay:** angka Steam sendiri berdiri di sebelah angka PC anda. PC yang bertanya kepada Steam, jadi daftar masuk anda tetap di PC.
- **Di mana menemuinya:** di halaman “Pustaka” sepanjang tahun, dan kira-kira Tahun Baru terus di halaman pertama aplikasi telefon. Anda juga boleh melihat kembali tahun-tahun sebelumnya.
- **Pilihan anda di PC juga berlaku di sini:** nama yang disembunyikan, surat yang serius, dan halaman dengan Steam Replay diambil alih. PC dan aplikasi telefon perlu versi ini atau yang lebih baru.

## Papan maklumat selepas internet terputus (2.5.1)

- **Papan maklumat di telefon:** Apabila anda membuka aplikasi telefon berikutnya, sebuah papan muncul di atasnya satu kali: berapa lama PC hilang, apa yang terus berjalan, dan apa yang tiba. Sebuah pemberitahuan memberitahu anda apabila PC kembali dan bagaimana perbandingannya berakhir.

### Tandakan gangguan internet, cari lagi nanti, dan lihat semua alamat IP (2.8.5)

- **Ditandakan bermaksud hilang:** catatan tentang sebuah gangguan mempunyai butang “Tandakan sudah dibaca”. Selepas itu catatannya hilang daripada ringkasan, di PC dan di setiap telefon. Sebelumnya catatan itu bertahan seharian penuh.
- **Sejarah gangguan:** PC mencatat bila internet hilang, berapa lama, dan sama ada semuanya hingga di Steam selepas itu. PC dan telefon memaparkannya di bawah “Internet dan alamat IP”, dengan jumlah, jumlah masa, dan yang terlama. Berapa lama sejarahnya disimpan, sama ada gangguan pendek dikira, dan sama ada dicatat sama sekali terpulang anda (*Tetapan → Cache*).
- **Peranti mana mempunyai IP mana:** halaman yang sama menyenaraikan alamat PC dan telefon anda: rangkaian rumah, rangkaian mudah alih, VPN, dan alamat yang dilihat internet beserta negaranya. Satu ketikan menyalinnya. Alamat di internet berasal daripada Cloudflare; itu boleh anda matikan.
- **Cloudflare tetap Cloudflare:** aplikasi telefon kadang-kadang mengatakan “rangkaian rumah” walhal bersambung melalui Cloudflare. Aplikasi menganggap “belum diketahui” sebagai “di rumah”. Sekarang aplikasi menunjukkan laluan yang sungguh ditempuh jawapan terakhir, dan tidak memaparkan apa pun selama belum ada jawapan.

### Dawai perangkap: berapa yang kurang, kenapa, dan cara membaikinya (2.8.6)

- **Tiada lagi “ada yang salah”:** dawai perangkap menyebut setiap permainan yang terjejas, dengan jam dalam aplikasi, jam di Steam, beza di antaranya, dan sejak bila Steam tidak lagi mengira. Di bawahnya tertulis kemungkinan puncanya, contohnya gangguan internet beserta jamnya, di PC dan di telefon.
- **Betulkan dengan satu ketikan:** “Mula semula permainan” mengakhiri permainan, memulakannya lagi, dan mengejar masa yang kurang. Dengan “Betulkan secara automatik”, aplikasi melakukannya sendiri, paling banyak dua kali per permainan; selepas itu aplikasi mengatakan apa lagi yang membantu. Kedua-duanya boleh dimatikan, dan halamannya menunjukkan apa yang dibaiki dan sama ada Steam mengira lagi.
- **Alarm lebih awal:** kemas kini aplikasi tidak lagi memulakan penantiannya dari awal. Untuk permainan yang sudah berakhir, 30 minit yang kurang sudah cukup untuk alarm, bukan tiga jam. Kedua-dua had ada dalam tetapan.

## Aplikasi Android mengemas kini dirinya sendiri (2.5.2)

- **Kemas kini sendiri (Android):** Aplikasi mencari versi baru di GitHub, memuat turunnya, dan memasangnya. Benarkan sekali untuk memasang aplikasi; mulai Android 12 selepas itu tidak bertanya lagi. Telefon yang lebih lama memaparkan pertanyaan Android setiap kali. Butang untuk terus melakukannya ada di atas “Apa yang baru”.
- **Sesukamu:** Pasang sendiri, muat turun kemudian tanya, beritahu sahaja, atau mati. Di bawah “Lanjutan”: sekerap mana aplikasi melihat, hanya melalui Wi-Fi, bila boleh memasang, hanya semasa mengisi daya.
- **Disemak sebelum dipasang:** Aplikasi membandingkan checksum fail dengan milik GitHub dan tanda tangannya dengan miliknya sendiri. Fail yang tidak sesuai dipadam.
- **iPhone:** Apple tidak membiarkan aplikasi yang dipasang daripada komputer menukar dirinya sendiri. Aplikasi mengatakan bila ada versi baru dan menghantar anda ke failnya.

## Aplikasi Android: kembali ke versi lama, dan nama baru (2.7.5)

- **Kembali ke versi lama:** buka versi yang lebih lama dalam log perubahan aplikasi Android dan ketik “Turun versi ke …”. Sebuah amaran mengatakan apa yang boleh salah dan apa yang hilang daripada anda. “Teruskan” tetap terkunci selama 10 saat. Aplikasi menyemak fail daripada GitHub sebelum menggunakannya.
- **Mulai v2.7.5, semuanya tetap ada:** versi-versi ini saling menggantikan ke dua arah, dengan PC yang digandingkan, tetapan, dan mesej anda. Aplikasi mencatat tetapan anda dahulu dan mengisi apa yang dibuang versi lama apabila anda kembali.
- **Lebih lama daripada v2.7.5:** Android hanya membenarkan ini selepas aplikasinya dinyahpasang, dan itu memadam PC yang digandingkan, tetapan, dan mesej di telefon. Aplikasi meletakkan fail yang sudah disemak ke “Download” dan menunjukkan tiga langkah yang berbaki. Di PC tiada yang berubah.
- **Kemas kini automatik selepas itu:** secara lalai aplikasi hanya memberitahu anda tentang versi baru, jadi aplikasi tidak memanjat naik lagi dengan sendirinya. Anda memilihnya di *Tetapan aplikasi → Kemas kini aplikasi → Lanjutan*.
- **Nama baru:** aplikasi telefon sekarang bernama *SIA: Remote Control* di Android dan iPhone, pendeknya *SIA Remote* di bawah ikonnya. SIA adalah singkatan daripada Steam Idle Automation. PC anda yang digandingkan tetap ada. Jalan kembali ini tiada di iPhone, kerana Apple tidak membenarkannya.

## Android: widget untuk skrin utama (3.1.0)

- **PC anda pada skrin utama:** widget memaparkan kemajuan, baki masa, dan permainan yang berjalan dengan kulitnya, yang terisi warna makin dekat ke sasaran. Widget menyesuaikan diri dengan saiznya, dari reben sempit hingga senarai lengkap. Ketikan membuka halaman yang sesuai atau permainannya, satu butang bertanya lagi, butang lain memulakan atau menghentikan. Widget hanya boleh menghentikan pencapaian, kerana aplikasi bertanya sebelum membuka satu pun.
- **Setiap widget dengan tetapannya sendiri:** PC mana, masa bermain, pencapaian, Free Packages, atau semuanya sekali gus, terang atau gelap, ketelusan, saiz teks, jumlah dan susunan permainan, dan banyak lagi. Tambah dalam tetapan aplikasi atau dengan menahan tempat kosong pada skrin utama; mulai Android 12, tahan widget untuk mengubahnya.
- **Jimat bateri, juga jauh dari rumah:** widget bertanya setiap 30 minit (boleh ditetapkan, atau hanya semasa diketik), berhenti sebentar semasa bateri lemah, dan juga berfungsi melalui peti mel Cloudflare anda. Selama aplikasi atau “Laporkan terus” aktif, widget cukup ikut mendengarkan. Jika PC tidak dapat dicapai, angka terakhir tetap ada beserta masanya. Di demo widget hanya memaparkan PC karangan.
- **Android: “Paparkan kulit permainan” boleh dimatikan:** selepas itu baik aplikasi mahupun widget tidak memuatkan gambar daripada Steam. Dasar privasi sudah menjanjikan suis ini, tetapi hingga sekarang hanya aplikasi iPhone yang memilikinya.

## iPhone: widget mengejar Android (3.1.3)

- **Versi besar, baki masa, dan butang:** widget sekarang juga ada dalam saiz besar, dan tambahan besar di iPad, dengan senarai permainan yang berjalan yang kulitnya terisi warna. Widget memaparkan baki masa. Satu butang bertanya lagi, butang lain memulakan atau menghentikan, kedua-duanya tanpa membuka aplikasi. Pencapaian hanya boleh dihentikan di sana, kerana aplikasi bertanya sebelum membuka satu pun.
- **Setiap widget dengan tetapannya sendiri:** tahan widget dan pilih “Sunting Widget”. PC mana, area mana atau semuanya sekali gus, terang atau gelap, warna, saiz teks, jumlah dan susunan permainan, sekerap mana bertanya, dan banyak lagi.
- **Bertanya ke PC sendiri:** setiap 30 minit kecuali anda memilih lain, juga melalui peti mel Cloudflare anda. Dalam Mod Daya Rendah widget berhenti sebentar. Jika PC tidak dapat dicapai, angka terakhir tetap ada beserta masanya.
- **Widget kosong mengatakan alasannya:** ketikan menghantar anda ke halaman baru dalam aplikasi dengan alasan, petunjuk, dan pratonton. Fail iPhone sekarang menyebut nama laci yang digunakan bersama oleh aplikasi dan widget, supaya AltStore dan SideStore boleh menyiapkannya. Dengan Sideloadly dan Apple ID percuma, widget mungkin tetap kosong.

## Tetapan telefon dalam susunan baru, sama di mana-mana sejak awal (3.1.5)

- **Semua tetapan PC di satu tempat:** paling bawah di halaman PC dalam aplikasi telefon sekarang ada entri “Semua tetapan PC”. Di dalamnya juga ada halaman reka bentuk PC, dan banyak butang juga berfungsi dari sana, contohnya semakan baru atau mesej uji. Apa yang hanya berfungsi di PC, seperti memasukkan kunci, masuk, dan memadam, disebutkan namanya di sana, bukan sekadar tiada.
- **Tetapan yang sama di mana-mana, aktif sejak awal:** tepat di atasnya anda memilih sama ada dan apa yang dikongsi. PC dan telefon anda sekarang bersepakat dengan sendirinya. Telefon mengatakannya sekali, dan satu ketikan membatalkannya dan mengembalikan tetapannya sendiri. Yang sebelumnya menolak dibiarkan.
- **Suis baru di PC:** “Ikutkan telefon dalam penyegerakan” dalam tetapan kawalan telefon, aktif sejak awal. Telefon yang tidak boleh mengubah tetapan tidak diikutkan.
- **Tetap tidak pernah dikongsi:** reka bentuk, warna, dan semua yang rahsia. Apa yang boleh membuat telefon mengunci dirinya sendiri di luar tetap hanya diubah di PC.

## Aplikasi Android dan iPhone setara (3.1.4)

- **Android, tanpa membuka aplikasi:** kemajuan terus boleh dihadkan pada masa bermain, pencapaian, atau pakej percuma, menghentikan semuanya dengan satu butang, dan memaparkan kira detik ke permainan berikutnya yang selesai. Menahan ikon aplikasi menawarkan status, masa bermain, pakej percuma, dan berhenti.
- **Android, di dalam aplikasi:** mula dan hentikan permainan terus daripada senarai, kongsi halaman gedungnya, tapis pencapaiannya, dan lihat bila anda membukanya. Tetapan baru: sekerap mana angkanya disegar semula, pertanyaan sebelum berhenti, getaran, dan pratonton yang disembunyikan di pengalih aplikasi (Android 13 dan lebih baru).
- **iPhone:** senarai terus memuatkan sendiri apabila anda hingga di ujungnya. Jika iOS menyekat kamera atau pemberitahuan, aplikasi sekarang mengatakannya dan menghantar anda ke tetapan yang tepat, bukan memaparkan gambar hitam atau tidak apa-apa.
- **Seirama:** tetapan ini sekarang berpindah antara Android dan iPhone, termasuk jam mana yang dikira kedudukan. Warna dan reka bentuk tetap berasingan di setiap peranti. Apa yang hanya dibenarkan satu sistem tetap di sana, contohnya mengemas kini diri sendiri di Android.

## Butang Simpan, bukan terus mengubah semuanya (3.1.6)

- **Butang simpan:** tetapan yang menyusun semula senarai yang berjalan (minit per permainan, sasaran, susunan, pengecualian, dan lain) sekarang menunggu hingga anda menekan “Simpan”. Menyimpan menghentikan semua permainan yang berjalan dan mula lagi dengan tetapan baru. Masa yang sudah berjalan tetap dikira.
- **Android dan iPhone:** tetapan yang sama mempunyai butang yang sama di sana. Beberapa perubahan pergi ke PC bersama-sama.

## Bandingkan pencapaian (3.2.6)

- **Juga di Android dan iPhone:** “Bandingkan pencapaian” di halaman statistik aplikasi dan di halaman setiap permainan: kedudukan, satu rakan, dan setiap pencapaian sebuah permainan dengan tarikhnya. Anda memutuskan di PC telefon mana yang boleh melihatnya (`remote_friend_achievements`): seperti untuk jam, semua, yang mempunyai “Kawalan”, hanya telefon admin, atau tiada. Selama perjalanan datanya disulitkan, dan telefon tidak menyimpan apa pun dari situ.

## Seluruh aplikasi telefon dalam masa nyata (3.7.1)

- **Yang berlaku di PC terus ada di telefon:** setiap halaman yang memaparkan sesuatu daripada PC anda ikut berjalan sendiri, hingga sekali per saat. Ini berlaku untuk ringkasan, senarai, statistik, muat turun, dan semua halaman lain. Sebelumnya setiap halaman bertanya lagi setiap beberapa saat.
- **Hanya perubahan yang dihantar:** PC menunggu hingga ada yang berbeza, kemudian hanya menghantar bahagian itu. Selama tidak berlaku apa-apa, hampir tiada yang dihantar.
- **Di luar rumah juga percuma:** melalui peti mel Cloudflare anda, aplikasi kini membiarkan satu laluan terbuka selama anda melihatnya. Cloudflare mengira dua puluh mesej di laluan itu sebagai satu permintaan. PC juga ikut mengira: selepas berjam-jam dalam satu hari ia menghantar lebih jarang, setiap 5 kemudian setiap 30 saat, supaya had percumanya cukup.
- **Siapkan peti mel anda sekali lagi:** laluan terbuka memerlukan versi barunya. PC akan memberitahu, cukup beberapa klik, dan tiada telefon yang perlu dipasangkan semula. Sehingga itu, di luar rumah aplikasi bertanya setiap beberapa saat seperti sebelumnya.
- **Android dan iPhone:** kedua-dua aplikasi boleh melakukannya. Dalam tetapan aplikasi, “Kemas kini masa nyata” menawarkan “Selalu”, “Hanya melalui laluan terus”, dan “Mati”. Belum dicuba di iPhone betul-betul.

## Malam permainan bersama rakan-rakan Steam anda (3.6.7)

- **Di Android dan iPhone:** kumpulan, filter, dan cabutan yang sama, juga di demo. Di PC anda menentukan telefon mana yang boleh melihatnya (`remote_night`): sama seperti untuk jam, semua, yang mempunyai “Kawalan”, hanya telefon admin, atau tiada. Nama dihantar disulitkan, dan telefon tidak menyimpan apa pun.
- Nama rakan-rakan anda dan permainan yang mereka mempunyai kemudian dihantar dari PC ini ke telefon, selalu melalui laluan disulitkan. Steam memang memaparkan kedua-duanya kepada semua orang, dan telefon tidak menyimpan apa pun.

## Bandingkan masa bermain anda dengan rakan juga di telefon (3.2.1)

- **Android dan iPhone:** perbandingan dengan rakan Steam anda sekarang terbuka daripada halaman statistik aplikasi: tempat anda, siapa yang tepat di atas dan di bawah anda, semua orang secara berturutan, dan setiap permainan di sebelah rakan yang paling banyak memainkannya. Semua jam atau dua minggu terakhir, dengan carian.
- **Satu rakan:** ketik sebuah nama untuk melihat setiap permainan yang sama-sama anda semua miliki sebelah-menyebelah, semuanya atau hanya yang salah satu daripada anda semua unggul. “Baca semula” bertanya lagi ke Steam, melalui PC.
- **Nama tetap di tangan anda:** nama hanya pergi ke telefon yang digandingkan dan hanya melalui laluan disulitkan, dan telefon tidak menyimpan apa pun dari situ. Telefon mana yang boleh melihatnya ditetapkan di PC: semua, yang mempunyai “Kawalan”, hanya telefon admin, atau tiada (`remote_friends`).

## Kedua masa di telefon: untuk permainan sekarang, dan dengan semua pakej percuma (3.7.2)

- **Separuh jalan, tetapi jujur:** selama Free Packages berjalan, halaman masa main di telefon memaparkan dua masa, masing-masing dengan peratusannya, sama di Android dan iPhone: hingga permainan sekarang selesai, dan hingga semua yang masih akan dibawa Free Packages juga selesai. Di bawahnya tertulis berapa pakej yang masih akan datang dan bila semuanya dianggarkan selesai. Halaman pelayar juga memaparkannya.
- **Satu anggaran untuk semua:** aplikasi desktop, telefon, dan halaman pelayar kini mengira dengan angka yang sama. Sebelumnya telefon tidak tahu bahawa Free Packages terus menambah permainan, atau bahawa pencapaian mengambil slot daripada masa main.

## Daftar masuk Steam melalui telefon berfungsi lagi, dengan amaran sebelum berakhir (3.7.3)

- **Steam mahu melihat dengan mata sendiri:** aplikasi Steam tidak lagi menerima pautan daftar masuk yang dibuka aplikasi lain, ia berkeras untuk mengimbas. Kerana itu PC kini memaparkan kod QR besar di depan semuanya, dan aplikasi telefon menghantar ke pengimbas Steam, sama di Android dan iPhone. Jika aplikasi Steam ada di peranti kedua, telefon juga boleh memaparkan kodnya sendiri.
- **Diberi amaran sebelum lampu padam:** jika daftar masuk tidak dapat lagi dikemas kini automatik, contohnya selepas Windows baru, PC dan telefon memberitahu selagi masih berlaku, lengkap dengan baki jamnya. Selama ini daftar masuk berhenti begitu sahaja sehari kemudian. Kedua-duanya boleh dimatikan.

## Masa bermain disusun daripada bar, di halamannya sendiri (3.1.7)

- **Bar, bukan senarai tetapan yang panjang:** apa yang berjalan, berapa lama, dan dalam susunan apa sekarang ditetapkan di halaman Masa bermain itu sendiri. Sebuah rancangan terdiri daripada bar-bar yang berjalan satu demi satu, contohnya: permainan berbayar hingga 36 hingga 384 jam dahulu, kemudian setiap permainan percuma hingga 10 jam. Anda boleh menyimpan beberapa rancangan dan bertukar di antaranya.
- **Android dan iPhone:** bar yang sama terbuka daripada halaman Masa bermain dalam aplikasi.

## Pengawal kad (3.3.1)

- **Juga di Android dan iPhone:** halaman kad dagangan menunjukkan bila PC terakhir menyemak, bila menyemak lagi, dan kenapa menunggu. Semua tetapannya juga ada di sana.

## Pantau dan simpan mod Workshop anda (3.5.9)

- **Di Android dan iPhone:** senarai yang sama dengan carian dan filter, juga di demo. Dari sana anda boleh memulakan semakan baru atau penyalinan; failnya selalu tetap di PC, dan folder tidak pernah dihantar.
- Telefon melihat mod dengan status dan saiznya, tidak pernah melihat folder di PC ini. Salinan selalu berakhir di PC. Permainan tersembunyi tetap tersembunyi.

## Program yang mula dan berakhir bersama permainan anda (3.5.8)

- **Di Android dan iPhone:** anda melihat program mana yang terbuka dan apa yang terakhir berlaku, juga di demo, dan boleh mengaktifkan atau mematikan masing-masing. Telefon tidak dapat menambah atau memulakan program, dan tidak pernah melihat fail atau folder.
- Telefon melihat nama program, sama ada terbuka, dan apa yang terakhir berlaku, tidak pernah fail atau folder. Telefon yang boleh mengawal boleh mengaktifkan atau mematikan sebuah program. Telefon tidak dapat menambah atau memulakannya.

## Permainan anda daripada gedung lain, dibandingkan dengan Steam (3.5.6)

- **Di Android dan iPhone:** senarai yang sama dengan carian dan filter, juga di demo. Folder tidak pernah dihantar, permainan tersembunyi tidak ikut, dan anda yang memutuskan telefon mana yang boleh melihatnya.
- Telefon mendapat nama, gedung, sama ada sebuah permainan dipasang, jam bermain anda, dan keserasian dengan Steam. Telefon tidak pernah mendapat folder. Permainan tersembunyi tidak ikut.

## Catatan, nilai, dan status milik anda sendiri untuk setiap permainan (3.5.5)

- **Di Android dan iPhone:** baca, tulis, nilai, dan semat dari sofa, juga di demo. Jika catatannya sudah diubah di PC sementara itu, tiada yang ditulis ganti; anda diberitahu. Telefon tidak menyimpan salinan, dan anda yang memutuskan telefon mana yang boleh melihat catatannya.
- Telefon mendapat semua yang anda tulis, nilai anda, statusnya, dan jam anda, selalu disulitkan. Telefon tidak menyimpan apa pun. Telefon yang boleh mengawal juga boleh menulis. Permainan tersembunyi tidak ikut.

## Lihat simpanan permainan di Steam Cloud anda dan salin ke PC anda (3.5.3)

- **Di Android dan iPhone:** senarai yang sama dengan carian dan filter, juga di demo, dan butang yang menyuruh PC menyalin satu permainan atau semuanya. Salinannya selalu mendarat di PC, dan telefon tidak melihat nama fail.
- Telefon melihat permainan beserta jumlah dan saiz failnya, tidak pernah nama fail atau isinya. Salinan selalu masuk ke PC. Permainan tersembunyi tidak ikut.

## Berapa orang yang memainkan permainan anda sekarang (3.5.2)

- **Di Android dan iPhone:** senarai yang sama dengan carian dan filter, juga di demo. Permainan tersembunyi tidak ikut.
- Telefon mendapat nama permainan anda, berapa orang yang memainkannya, dan jam bermain anda sendiri. Permainan tersembunyi tidak ikut.

## Lihat, ubah, dan kembalikan pilihan pelancaran semua permainan anda (3.5.0)

- **Di Android dan iPhone, hanya untuk dibaca:** pilihan pelancaran boleh memulakan program apa pun, jadi tiada telefon yang boleh mengubahnya. Kata laluan dan kunci di dalamnya dihitamkan sebelum PC menghantarnya.
- Hanya untuk dibaca: pilihan pelancaran boleh memulakan program apa pun, jadi hanya diubah di PC. Kata laluan dan kunci di dalamnya dihitamkan, permainan tersembunyi tidak ikut.

## Lihat DLC mana yang kurang dalam permainan anda dan berapa harganya (3.4.9)

- **Juga di Android dan iPhone:** halaman “DLC permainan anda” di pustaka memaparkan senarai yang sama. Telefon tidak menyimpan apa pun dari situ.
- Telefon mendapat nama dan harga DLC yang kurang, serta jumlah DLC yang anda miliki di setiap permainan. Permainan tersembunyi tidak ikut.

## Lihat permainan anda yang mana yang tidak dapat dibeli lagi (3.4.7)

- **Juga di Android dan iPhone:** halaman “Tidak dijual lagi” di pustaka memaparkan senarai yang sama. Telefon tidak menyimpan apa pun dari situ.
- Telefon mendapat nama permainan ini, sejak bila hilang, dan jam bermain anda di dalamnya, jika diminta juga daripada senarai hajat anda. Permainan tersembunyi tidak ikut.

## Muat turun Steam dalam sekali pandang (3.4.6)

- **Juga di Android dan iPhone:** halaman “Muat turun Steam” di pustaka memaparkan perkara yang sama. Telefon yang boleh mengawal boleh menyuruh idle memberi jalan atau disambung. Telefon tidak menyimpan apa pun dari situ.
- Telefon mendapat nama dan saiz daripada apa yang sedang dan sudah dimuat turun Steam, kelajuannya, dan sama ada idle memberi jalan. Tiada folder. Telefon yang boleh mengawal boleh menyuruh idle memberi jalan atau diteruskan.

## Kurangkan timbunan memalukan anda (3.4.4)

- **Juga di Android dan iPhone:** halaman “Timbunan memalukan” di pustaka memaparkan senarai yang sama. Telefon yang boleh mengawal juga boleh menetapkan status sebuah permainan. Telefon tidak menyimpan apa pun dari situ.
- Telefon mendapat nama permainan anda dengan statusnya, jam bermain anda sendiri, masa tamat, dan bila anda terakhir benar-benar bermain. Telefon juga boleh menetapkan status sebuah permainan.

## Almari trofi dengan pencapaian paling jarang ditemui anda (3.4.3)

- **Juga di Android dan iPhone:** halaman “Almari trofi” di pustaka memaparkan senarai yang sama dan suisnya. Telefon tidak menyimpan apa pun dari situ.
- Telefon mendapat nama pencapaian anda yang paling jarang ditemui beserta permainannya, mata, dan jumlahnya. Permainan tersembunyi tidak ikut.

## Buku harian tentang apa yang benar-benar anda mainkan (3.4.1)

- **Juga di Android dan iPhone:** halaman “Buku harian bermain” di pustaka memaparkan senarai yang sama. Telefon tidak menyimpan apa pun dari situ dan tidak dapat memadam apa pun.
- Telefon mendapat bila anda memainkan permainan apa dan berapa lama, serta jam sebenar pustaka anda. Dari telefon tiada yang boleh diubah atau dipadam.

## Permainan mana yang boleh pergi apabila sebuah pemacu penuh (3.4.0)

- **Juga di Android dan iPhone:** halaman “Kosongkan ruang” di pustaka memaparkan setiap pemacu dan senarai yang sama. Telefon yang boleh mengawal PC boleh melindungi sebuah permainan. Tiada yang boleh dipadam pemasangannya dari telefon.
- Telefon mendapat nama pendek setiap pemacu, ruang kosongnya, serta nama, saiz, jam bermain sendiri, terakhir dimainkan, dan umur sandaran simpanan permainan daripada setiap permainan. Tanpa folder. Tiada yang boleh dipadam pemasangannya dari telefon.

## Tangkapan skrin tersalin sendiri ke folder anda (3.3.8)

- **Juga di Android dan iPhone:** halaman “Tangkapan skrin” di pustaka menunjukkan berapa gambar yang dimiliki setiap permainan dan berapa yang mempunyai salinan. Telefon yang boleh mengawal PC boleh menyuruh yang baru disalin. Pratonton kecil di telefon mati hingga anda membenarkannya di PC, kerana tangkapan skrin boleh memaparkan sembang atau nama.
- Yang dihantar ke telefon-telefon itu hanya nama permainan, jumlah, tarikh, dan saiz. Telefon yang boleh mengawal juga boleh menyuruh gambar baru disalin.
- Mati hingga anda mengaktifkannya, kerana tangkapan skrin boleh memperlihatkan chat atau nama. Yang dihantar hanya pratonton kecil daripada Steam, lebarnya kira-kira 200 piksel, melalui laluan disulitkan, dan hanya apabila anda membuka sebuah permainan dalam aplikasi. Telefon tidak menyimpannya.

## Semakan Steam menyedari apabila Steam mengubah sesuatu (3.3.7)

- **Juga di Android dan iPhone:** halaman “Semakan Steam” di pustaka memaparkan setiap baris, yang perlu diperhatikan di paling atas. Telefon yang boleh mengawal PC boleh memulakan semakan. Di PC anda memilih telefon mana yang boleh melihatnya.
- Halaman ini hanya memaparkan jawapan mana yang sesuai harapan, tidak pernah isinya.

## Tahap Steam anda dan jalan termurah ke atas (3.3.5)

- **Juga di Android dan iPhone:** halaman “Tahap Steam” di pustaka memaparkan tahap, sasaran, dan senarainya. Telefon yang boleh mengawal PC boleh menyuruhnya bertanya lagi ke Steam dan mencari set yang lebih murah. Di PC anda memilih telefon mana yang boleh melihatnya.
- Tahap anda, XP anda, dan lencana dari cara termurah dihantar ke telefon-telefon itu. Telefon yang boleh mengawal juga boleh menyuruh PC bertanya lagi ke Steam.

## Simpanan permainan yang disandarkan sendiri (3.3.4)

- **Juga di Android dan iPhone:** halaman “Simpanan permainan” di pustaka menunjukkan permainan mana yang mempunyai sandaran, daripada bila, dan sebesar mana. Telefon yang boleh mengawal PC boleh memulakan penyandaran di sana. Tiada fail yang pernah berpindah ke telefon, dan sandaran hanya dikembalikan di PC.
- Yang dihantar ke telefon-telefon itu hanya nama permainan serta tarikh dan saiz sandarannya, tidak pernah fail. Telefon yang boleh mengawal juga boleh memulakan penyandaran.

## Harga hajat untuk senarai hajat anda (3.3.3)

- **Juga di Android dan iPhone:** halaman “Senarai hajat dan alarm diskaun” di pustaka memaparkan harga, harga terendah, dan bila sebuah tawaran berakhir, dengan carian dan filter. Telefon yang boleh mengawal PC boleh menetapkan harga hajat di sana. Di PC anda memilih telefon mana yang melihat senarainya, dan telefon tidak menyimpan apa pun.
- Senarainya, harganya, dan kemahuan anda kemudian dihantar dari PC ini ke telefon-telefon itu, hanya melalui laluan disulitkan. Mengubah hajat perlu telefon yang boleh mengawal.

## Beli kad yang kurang (3.2.7)

- **Juga di Android dan iPhone:** “Beli kad yang kurang” di statistik dan di halaman kad dagangan. PC yang mengira, telefon membuka halaman Steam di pelayarnya, dan di sana anda perlu sudah masuk.
- Di Steam, semak harganya kemudian tekan butang di sana. Steam memasang pesanan beli dan perlu baki yang cukup di Dompet Steam anda. Kad yang anda beli tidak dapat dijual atau ditukar selama seminggu. Pesanan beli yang masih terbuka tidak dikira di sini.
- **Semuanya, bukan sepuluh yang pertama sahaja:** PC kini membaca harga semua set yang sesuai sedikit demi sedikit, sama ada telefon dibuka atau tidak. PC bertanya cukup perlahan untuk Steam, jadi senarai yang panjang mengambil masa beberapa jam. Selepas dimulakan semula, PC menyambung dari tempat ia berhenti. (3.9.8)
- **Harga lama kekal kelihatan bersama tarikhnya:** dahulu harga itu hilang selepas enam jam dan kembali menjadi “harga tidak diketahui”. Troli tetap tidak pernah diisi mengikut harga lama; PC bertanya kepada Steam sekali lagi dahulu. (3.9.8)
- **Anda nampak sejauh mana kemajuannya:** PC dan telefon menunjukkan contohnya “120 daripada 507” dan memberitahu sebab sesuatu harga masih tiada. (3.9.8)
- **Siapkan dahulu yang telah dimulakan:** senarai kini hanya menunjukkan apa yang masih kurang untuk lencana seterusnya bagi setiap set, jadi 22 kad setiap set tinggal segenggam. Kiraan hingga tahap lencana yang dipilih hanya satu ketikan jauhnya. (4.0.1)
- **Susun ikut kemahuan anda:** kad kurang paling sedikit, termurah, paling banyak dimainkan atau mengikut nama, kini di telefon juga. (4.0.1)
- **Hasilnya:** halaman ini menyatakan berapa lencana, dan lebih kurang berapa wang, yang diperlukan untuk tahap Steam seterusnya, serta berapa XP yang diberi oleh semua set terbuka bersama-sama. Set yang lengkap dan kad yang masih boleh jatuh percuma dikira berasingan. (4.0.1)

## Tidak kelihatan oleh rakan (3.2.9)

- **Juga di Android dan iPhone:** halaman masa bermain dan pencapaian menunjukkan sama ada anda tersembunyi, dan “Paparkan saya sekarang” atau “Sembunyikan saya lagi” mengubahnya untuk pusingan ini. Semua tetapannya juga ada di telefon.
- Apabila permainan di-idle, Steam memaparkan anda luar talian kepada rakan-rakan anda. Selepas itu status lama anda kembali. Ini tidak mengubah apa pun pada profil anda: jam dan permainan yang baru dimainkan tetap kelihatan di sana, sesuai tetapan privasi anda.

## Harga yang dibayar (3.3.0)

- **Juga di Android dan iPhone:** halaman “Harga yang dibayar” di pustaka memaparkan jumlah, pembelian, dan tarikh akhir, dengan carian dan filter. Hanya telefon admin yang melihatnya kecuali anda memilih lain di PC, dan telefon tidak menyimpan apa pun.
- Apa yang anda beli dan berapa harganya kemudian dihantar dari PC ini ke telefon-telefon itu, hanya melalui laluan disulitkan. Tiada data pembayaran yang dibaca atau dihantar.

## Jual seluruh inventori dengan kelajuan anda sendiri (3.2.5)

- **Android dan iPhone:** selama PC menjual, halaman utama memaparkan perkara yang sama dengan jeda, berhenti, dan kelajuan. Telefon tidak pernah memulakan jualan dan tidak pernah mengesahkannya.
- **Supaya Steam Guard boleh mengimbangi:** jika anda mahu, ambil jeda lebih panjang selepas sejumlah item, tunggu selama terlalu banyak tawaran belum disahkan, dan pilih susunannya (seperti dalam senarai, termahal atau termurah dahulu, permainan demi permainan). Mengesahkan tetap urusan anda, dalam aplikasi Steam.

## Sembunyikan permainan tertentu di setiap senarai (3.2.2)

- **Android dan iPhone:** ketik sebuah permainan, kemudian “Sembunyikan permainan”. Halaman *Senarai* menunjukkan berapa yang tersembunyi dan mengembalikan satu atau semuanya.
- **Terus berjalan:** permainan yang tersembunyi tetap idle dan tetap dikira di jumlah. Itulah bezanya dengan senarai pengecualian, yang menghentikan sebuah permainan tetapi tetap memaparkannya.

## Aplikasi Android: cuba tanpa PC (2.9.0)

- **Demo:** *Cuba demo* di halaman awal yang kosong (atau di bahagian bawah tetapan aplikasi) membuka PC karangan dengan permainan karangan. Setiap halaman boleh dibuka dan digunakan, tiada yang dihantar. Aplikasi iPhone sudah mempunyai ini sejak lama.
- **Apa yang dilakukan aplikasi, di satu tempat:** Di bahagian bawah tetapan aplikasi anda sekarang menemui untuk apa aplikasinya, apa kata peraturan Steam tentangnya, dasar privasi, dan kod sumbernya.
- **Siap untuk Google Play:** Setiap keluaran sekarang juga mengandungi fail untuk gedung itu (`Google-Play.aab`). Aplikasi di dalamnya tidak mempunyai pengemas kini sendiri, kerana di sana Google Play yang melakukannya. Aplikasi daripada GitHub tetap mengemas kini dirinya seperti sebelumnya.
- **Di demo anda hanya melihat demo:** selama demo terbuka, pemberitahuan, mesej permanen, kad, dan widget hanya tentang PC karangan. PC asal anda terus idle, tetapi telefon tidak melaporkannya. Apabila anda meninggalkan demo, semuanya kembali sendiri, dan masa di demo tidak dikira sebagai gangguan. Jika anda membiarkan demo terbuka dan meletakkan telefon, PC anda melapor lagi selepas kira-kira satu jam. (2.9.9)
- **Android: “Kemajuan terus” terus hilang:** kemajuan di bar status dahulu bertahan hingga empat minit selepas anda mematikannya, kerana telefon masih menunggu jawapan PC. Sekarang terus hilang dan tetap hilang, juga selepas pemberitahuan dimatikan dan dihidupkan. Mesej kecil yang senyap milik “Laporkan terus”; Android mewajibkannya selama laluannya terbuka. (2.9.9)

## Urus telefon: setiap telefon dengan kunci dan haknya sendiri (2.5.7)

- **Setiap telefon tersendiri:** *Tetapan → Kawalan telefon* menyenaraikan semua telefon yang digandingkan dengan nama, peranti, bila terakhir kelihatan, dan melalui laluan mana. Masing-masing boleh ditukar namanya dan dikeluarkan sendiri, yang lain tetap digandingkan.
- **Hak:** Hanya lihat, Kawalan, atau Admin untuk setiap telefon. Hanya telefon admin yang boleh mengurus yang lain. PC menyemak haknya pada setiap permintaan; aplikasi hanya menyembunyikan apa yang tidak dibenarkan.
- **Dikeluarkan bermaksud keluar, di luar rumah juga:** Setiap telefon sekarang mempunyai kuncinya sendiri untuk PC dan untuk peti mel Cloudflare. Hingga sekarang kod baru tidak menutup peti mel bagi telefon lama. PC meminta anda menyiapkan peti mel yang lebih lama sekali lagi; telefon-telefonnya tidak merasakan apa pun.
- **Tidak perlu menggandingkan lagi:** telefon yang sudah digandingkan disambung seperti sebelumnya dan mengambil kuncinya sendiri dengan aplikasi baru. Telefon yang dikeluarkan mengatakannya dengan mesra dan menawarkan untuk menggandingkan lagi.
- **Juga tanpa tetingkap:** `steam-idle phones` melakukan perkara yang sama pada baris arahan, dan telefon admin melakukannya dalam aplikasi telefon.

## Tetapan program di telefon (2.9.8)

- **Hampir setiap suis, angka, dan pilihan program PC sekarang ada di telefon:** di *Tetapan → Tetapan program*, dengan halaman yang sama seperti dalam tetingkapnya. Yang anda ubah terus berlaku di PC, di rumah dan di luar rumah.
- **Cari, bukan menatal:** satu carian menelusuri semua halaman. Setiap tetapan menunjukkan apa fungsinya dan apa yang disyorkan, dan satu ketikan mengembalikan cadangannya.
- **Anda yang memutuskan siapa yang boleh:** telefon dengan “Hanya lihat” hanya melihat. *telefon dengan “Kawalan” boleh mengubah tetapan program* boleh dimatikan. Halaman tentang akses, daftar masuk, dan perkhidmatan lain selalu perlu telefon admin.
- **Masih hanya di PC:** jadual, daftar masuk, butang, reka bentuk, dan beberapa perkara yang boleh mengunci anda di luar. Kata laluan dan kunci tidak pernah dihantar, telefon hanya melihat sama ada terdapat yang tersimpan. Lain menyusul selangkah demi selangkah.

## Nama peranti ini (2.7.3)

- **Tiada lagi “iPhone” tanpa nama:** PC sekarang memaparkan model tepatnya sendiri, contohnya “iPhone 17 Pro”. Telefon yang sudah digandingkan melaporkannya semasa berikutnya mencapai PC, tiada yang perlu menggandingkan lagi.
- **Nama daripada tetapan iPhone:** Apple menyembunyikannya daripada aplikasi. Aplikasi Pintasan boleh membacanya dan menyerahkannya: *Tetapan → Nama peranti ini* dalam aplikasi telefon menunjukkan keempat langkahnya. Dengan sebuah automasi, namanya selalu terkini dengan sendirinya.
- **Atau nama buatan anda:** di tempat yang sama anda boleh menaipnya, atau selalu memaparkan modelnya. Nama yang diberikan di PC didahulukan.

### Telefon Android memaparkan modelnya (2.8.7)

- **“Galaxy S24 Ultra”, bukan “SM-S928B”:** dalam senarai telefon, sebuah telefon Android sekarang muncul sendiri dengan nama model jualannya. Aplikasi membawa lebih daripada 12,000 telefon dan tablet daripada senarai peranti awam Google, tiada yang dicari secara dalam talian.
- **Anda yang memutuskan:** *Tetapan aplikasi → Nama peranti ini* menawarkan modelnya (disyorkan), nama daripada tetapan Android, atau nama buatan anda sendiri. Nama yang diberikan di PC didahulukan.
- **Pembuat di depan, jika anda mahu:** suis baru mengubah “Pixel 8” menjadi “Google Pixel 8” dan “iPhone 17 Pro” menjadi “Apple iPhone 17 Pro”. Suisnya ada di Android dan di iPhone, dan awalnya mati.
- **Tidak perlu menggandingkan lagi:** telefon yang sudah digandingkan melaporkannya semasa berikutnya mencapai PC. Mulai sekarang telefon juga melaporkan nama baru atau versi Android baru.
- **iPhone: suis pembuat kelihatan jelas:** “Paparkan pembuatnya sebelum model” sekarang ada terus di *Tetapan aplikasi*, tidak hanya di balik “Nama peranti ini”. Jika telefon anda menggunakan namanya sendiri, suisnya mengatakan bahawa sekarang tidak mengubah apa pun. Android juga mengatakannya. (2.9.3)

## Messenger antara PC dan telefon, disulitkan ujung ke ujung (2.5.8)

- **Saling menulis:** Halaman baru *Messenger* menghantar mesej dari PC ke telefon dan kembali. Dengan beberapa telefon ada sembang peribadi dan kumpulan, juga dari telefon ke telefon. Di rumah melalui Wi-Fi, di luar rumah melalui peti mel Cloudflare anda sendiri.
- **Disulitkan ujung ke ujung:** Peranti penghantar memeterai setiap mesej, dan hanya peranti penerima yang boleh membukanya. Baik Cloudflare mahupun, di antara dua telefon, PC di tengah tidak dapat membacanya. Kunci lama dibuang secara teratur, dan telefon yang sudah dikeluarkan tidak mendapat mesej baru.
- **Sangat rahsia:** Tutupi mesej hingga ada yang mengetiknya, biarkan mesej hancur sendiri selepas dibaca, bandingkan nombor keselamatan 60 digit, atau musnahkan semuanya dengan satu butang.
- **Anda yang memutuskan:** Apa yang dibocorkan sebuah pemberitahuan, sama ada orang lain melihat bahawa anda sudah membaca sesuatu, berapa lama mesej bertahan, dan sekerap mana kuncinya bertukar. Dalam aplikasi, “Apa yang dilindungi” mengatakan apa yang selamat dan apa yang tidak.

**Apa yang dilindungi**

- Setiap mesej dimeterai di peranti penghantar dan hanya terbuka di peranti penerima (HPKE dengan X25519 dan AES-256, ditandatangani Ed25519). Cloudflare tidak dapat membacanya, dan di antara dua telefon, PC di tengahnya pun tidak.
- PC melihat siapa menulis ke siapa dan bila, serta kira-kira sebanyak mana. Cloudflare hanya melihat ada sesuatu yang melalui.
- Kunci surat ditukar secara berkala kemudian dibuang. Apa yang dirakam seseorang hari ini tidak dapat lagi dibuka beberapa minggu kemudian, malah dengan peranti curian.
- Tidak dilindungi: peranti yang terbuka atau terinfeksi, tangkapan skrin, orang yang mengintip daripada balik bahu anda. Hingga anda membandingkan nombor keselamatan, kunci pertama dipercayai begitu sahaja. Komputer kuantum masa depan mungkin boleh membuka surat yang dirakam.
- Dengan tetapan yang sama di semua peranti, yang ikut serta saling memaklumkan tetapannya, dimeterai seperti setiap mesej. Tiada yang ikut tanpa persetujuan di peranti itu sendiri. Yang ikut juga boleh mengubah tetapan untuk yang lain, contohnya bila mesej lama dipadam.
- Belum ada pakar dari luar yang menyemak messenger ini. Untuk kod pelancaran betul-betul, sila tetap guna telefon merah.

**Messenger: tetapan yang sama di semua peranti (2.9.5)**

- **Satu suis, dan semua peranti sepakat:** aktifkan “Tetapan sama di semua peranti” dalam tetapan messenger. Ubah sesuatu di satu peranti, contohnya berapa lama mesej bertahan, dan itu berubah di PC dan di setiap telefon yang ikut serta, baik sembang peribadi mahupun kumpulan.
- **Ditanya sekali, kemudian tidak pernah lagi:** setiap peranti lain memaparkan pertanyaannya sekali, dan di sana tiada yang berubah sebelum anda mengatakan ya. Selepas itu semuanya berjalan sendiri, juga di luar rumah. Peranti yang asalnya mati menyusul semasa berikutnya dalam talian.
- **Kumpulan juga:** anda boleh menukar nama kumpulan dan mengubah siapa ahlinya daripada setiap peranti yang ikut serta, tidak hanya daripada peranti yang membuatnya.
- **Anda yang memutuskan apa yang dikongsi:** di “Apa yang dikongsi peranti ini ke yang lain” setiap peranti boleh menyimpan tetapan tertentu untuk dirinya sendiri, atau keluar lagi bila-bila masa. Tetapannya dihantar bermeterai seperti setiap mesej. Semua peranti perlu versi ini.

**Tetapan yang sama di semua peranti, tidak hanya di messenger (2.9.7)**

- **Satu perubahan, dan berlaku di mana-mana:** “Tetapan sama di semua peranti” sekarang mempunyai halamannya sendiri dalam tetapan PC dan telefon. Selain messenger, halaman ini merangkumi apa yang dimaklumkan kepada anda, log, ping, log perubahan, kemas kini, laluan ke PC, dan lain. PC ikut serta dengan tetapan yang sama-sama dimilikinya dengan telefon.
- **Apa yang tetap di setiap peranti:** reka bentuk, warna, saiz teks, daftar masuk, kunci, dan folder tidak pernah dikongsi. Di “Dikongsi daripada tetapan lain” setiap peranti juga boleh meninggalkan satu topik penuh.
- **Sudah diaktifkan?** Maka setiap peranti bertanya sekali lagi sama ada tetapan lain boleh ikut. Hingga anda mengatakan ya, hanya messenger yang dikongsi. Semua peranti perlu versi ini.

## Aplikasi iPhone dengan Liquid Glass (1.4.2)

- Sejak 1.4.2 aplikasi iPhone bersifat native (SwiftUI). Di **iOS 26** aplikasi digambar dengan *Liquid Glass* daripada Apple; di iOS 17–18 dengan kaca kabur. Pasang `…-iOS-unsigned.ipa` dengan Sideloadly seperti sebelumnya – PC anda yang digandingkan tetap ada.
- **Tetapan → Reka bentuk** memilih paparannya (automatik, Liquid Glass, kaca kabur, kad solid), kaca bening atau biasa, warna aksen, latar belakang (aurora, kecerunan, kulit permainan, ringkas), gelap/terang, dan getaran. **Lanjutan** membuka radius sudut, jarak, morphing, bar tab dan bar status (iOS 26), kulit, gelang atau bar, selang penyegaran semula, saiz log, *tanya sebelum menghentikan*. Nilai yang disyorkan diberi tanda.
- Ikon aplikasi mengikuti Skrin Utama: terang, gelap, berwarna, dan di iOS 26 kaca bening atau berwarna. iPhone yang lebih lama daripada iOS 17 boleh menggunakan versi Flutter klasik (`…-iOS-Flutter-classic.ipa` di ZIP All-Files daripada v2.4.9, yang terakhir).

## Aplikasi iPhone dengan setiap butiran dan reka bentuk baru (2.0.5)

- **Setiap kad boleh dibuka:** masa bermain, pencapaian, Free Packages, pustaka, jumlah jam, dawai perangkap, dan acara Steam sekarang masing-masing mempunyai halaman sendiri. Begitu juga setiap permainan, dengan harga, masa tamat, ProtonDB, dan pencapaiannya. Yang rahsia tetap tertutup hingga anda mengetiknya. Aplikasi Android mempunyai halaman yang sama.
- **Paparan baru untuk iOS 27:** kulit terisi warna dari bawah hingga sasarannya tercapai, angka besar menunjukkan sepintas kemudian apa yang sedang berlaku, dan kad serta butangnya menggunakan Liquid Glass. iPhone yang lebih lama bermula iOS 17 mendapat kaca kabur.
- **Di luar aplikasi juga:** Live Activity pada skrin Terkunci dan di Dynamic Island, widget, suis di Pusat Kawalan, Siri dan Pintasan, serta getaran. Semuanya boleh dimatikan atau ditetapkan dalam tetapan.
- **Catatan jujur:** jika dipasang dengan Sideloadly, widget mungkin hanya memaparkan petunjuk, bukan angka, kerana fail tanpa tanda tangan tidak mempunyai kebenaran Apple untuk folder bersama. Sejauh ini tambahan itu hanya berjalan di simulator Apple, belum di iPhone betul-betul.

## Aplikasi iPhone: nama, demo, dan AltStore (2.0.6)

- **Nama baru di iPhone:** aplikasinya sekarang bernama *Idle Kawalan jauh*. Ini bukan produk rasmi Valve. Program PC dan aplikasi Android mengekalkan namanya, dan PC anda yang digandingkan tetap ada.
- **Cuba tanpa PC:** *Cuba demo* pada skrin awal atau di bawah *Tentang* membuka setiap halaman dengan PC karangan dan permainan karangan. Sebuah sepanduk mengatakannya, tiada yang dihantar ke Steam, dan satu saat dikira sebagai satu minit.
- **TestFlight dan AltStore PAL sudah disiapkan, tetapi belum dibuka.** Kedua-duanya perlu akaun Apple berbayar dan semakan Apple untuk setiap versi. Sehingga itu pasang dengan Sideloadly seperti sebelumnya. AltStore PAL hanya tersedia di Kesatuan Eropah, Jepun, dan Brazil.

## Pemberitahuan – terus daripada aplikasi telefon (2.3.7)

- **Android: terus, tanpa aplikasi kedua:** Aplikasi telefon menjaga laluannya sendiri ke PC, di rumah secara terus dan di luar rumah melalui peti mel anda sendiri. Android memaparkan mesej kecil senyap untuk itu, yang boleh anda sembunyikan. Anda memilih apa yang dilaporkan.
- **iPhone: sudah disiapkan, belum selesai:** Push betul-betul perlu akaun pembangun Apple berbayar dan sebuah kunci di peti mel Cloudflare anda sendiri. Sehingga itu iOS yang memutuskan bila aplikasi boleh melihat, jadi sebuah pemberitahuan boleh lewat.
- **Butang uji:** Di PC dan dalam aplikasi telefon. Aplikasi ntfy tetap ada sebagai jalan lain, tetapi tidak diperlukan lagi.
- **Jika anda menggunakan peti mel:** Siapkan sekali lagi di PC, kemudian pemberitahuan juga terus tiba di luar rumah. telefonnya tetap digandingkan.

**Aplikasi telefon memaklumkan versi baharu (4.0.2)**

- **Telefon anda memberitahu apabila ada versi baharu:** pemberitahuan menyebut versinya dan menyatakan dalam satu baris apa yang baharu, dalam bahasa aplikasi. Ketik untuk membuka log perubahan.
- **Tiada banjir baharu:** versi pertama dimaklumkan serta-merta, semua yang menyusul dalam masa enam jam datang bersama dalam satu pemberitahuan. Sekali sehari, satu demi satu atau tidak langsung juga boleh.
- **Android dan iPhone:** kedua-dua aplikasi boleh melakukannya. Tanpa push daripada Apple, iOS yang menentukan bila iPhone boleh memeriksa, jadi di sana pemberitahuan mungkin lewat berjam-jam. Aplikasi menyatakannya di sebelah suis.
- **PC anda yang menemui versi itu:** aplikasi desktop menyampaikannya sebaik sahaja failnya siap, walaupun ia baru sahaja mengemas kini dirinya sendiri. Untuk itu, carian kemas kini di sana mesti dihidupkan.

**Pemberitahuan: satu mesej, bukan 29, dan tetapan yang lebih kemas (2.9.6)**

- **Satu mesej, bukan 29:** pakej percuma baru dan permainan yang selesai dikumpulkan dan tiba bersama, contohnya “29 pakej percuma baru sudah ada 💸”, dengan nama-nama pertama di bawahnya. Pakej yang ditambah program sendiri sebaik sahaja muncul sekarang juga dikira.
- **Apa dahulu, baru bila:** halaman pemberitahuan dalam aplikasi telefon sekarang bertanya dalam susunan ini tentang apa yang mahu anda dengar dan bila: sebaik sahaja keadaan tenang, dengan jarak tetap, sekali sehari, atau terus. “Bila”-nya berlaku untuk semua telefon daripada PC ini dan boleh diubah di telefon dan di PC.
- **Untuk para pencinta spam:** setiap pakej sebagai mesej tersendiri masih ada, sebagai “Terus, satu demi satu (banyak mesej)”. Hanya sahaja itu bukan lagi lalainya.
- **ntfy pindah ke belakang:** aplikasi tambahan ini dilipat dan dijelaskan dengan lebih baik. Di Android tiada yang memerlukannya, aplikasi telefon melapor sendiri. Ini hanya membantu di iPhone jika mesej perlu tiba ketika itu juga.

## Push ke telefon (1.8.8)

Hingga ke telefon malah apabila aplikasi telefon tertutup atau anda tidak di rumah. Aplikasi percuma ntfy memaparkan mesejnya. Mesej melalui pelayannya, yang boleh membacanya dan melihat alamat internet PC ini.

1. Pasang aplikasi percuma ntfy di telefon (App Store atau Google Play).
2. Ketik + di sana dan masukkan nama saluran di bawah.
3. Hantar percubaan.

- **Cara kerjanya:** Apple tidak membenarkan push untuk aplikasi yang dipasang dengan Sideloadly, jadi aplikasi percuma *ntfy* (iPhone dan Android) yang menerima mesejnya. Aktifkan, masukkan saluran peribadinya di ntfy sekali, hantar percubaan.
- **Alarm apabila PC senyap:** jika PC membeku atau kehilangan elektrik atau internet, telefon berdering selepas 30 minit (boleh ditetapkan). Alarmnya sudah siap di pelayan, dan PC terus menangguhkannya selama masih hidup.
- **Dari telefon juga:** aplikasi telefon mempunyai bahagian baru yang mengaktifkan push, memaparkan dan menyalin salurannya, dan menghantar percubaan.
- **Anda yang memutuskan:** mati secara lalai, kerana mesejnya melepasi pelayan ntfy. Apa yang dilaporkan, jam tenang, pengumpulan, tahap penting, had harian, pelayan sendiri, dan lain boleh ditetapkan, juga dalam mod pelayan tanpa tetingkap.
- ntfy.sh membenarkan jumlah mesej terhad per alamat internet dan hari. Di balik VPN anda berkongsi kuota itu dengan orang asing. Dengan akaun ntfy percuma dan tokennya, anda mempunyai kuota sendiri.

## Laporan selamat pagi (1.9.6)

Mesej pendek setiap pagi: berapa jam yang masuk sejak laporan terakhir, permainan percuma baru, pencapaian, dan ralat. Yang dihantar ke telefon anda melalui pelayan push pihak luar hanya mengandungi angka, kecuali jika anda membenarkan nama permainan di sana.

- **Setiap pagi di telefon anda:** berapa jam yang masuk sejak laporan terakhir dan untuk permainan apa, permainan percuma baru, pencapaian, ralat, dan apa yang sedang berjalan. Laporannya tiba dalam aplikasi telefon, dan juga melalui ntfy jika mesej push diaktifkan.
- **Tiada yang dikira dua kali:** program mengingat gambaran pustaka anda dan membandingkannya keesokan paginya. Penghentian, jeda, dan kemas kini di antaranya tidak mengubah apa pun.
- **Sedikit yang meninggalkan rumah anda:** yang melepasi pelayan ntfy hanya mengandungi angka. Nama permainan hanya pergi ke sana jika anda sendiri mengaktifkannya.
- **Anda yang memutuskan:** jam dan hari, apa isinya, berapa banyak nama, seterlambat apa laporan masih boleh datang jika PC asalnya mati, tanpa pemberitahuan jika tidak berlaku apa-apa. Sebuah butang memaparkan laporannya bila-bila masa.

## Masuk ke Steam dengan telefon (2.0.3)

Jika Free Packages perlu daftar masuk baru, satu ketikan dalam aplikasi telefon memulakannya. PC memaparkan kod QR, anda mengimbasnya dengan aplikasi Steam rasmi dan meluluskannya di sana. Tiada kata laluan yang melalui program ini. Perlu kawalan telefon disulitkan.

- **Mula di telefon, imbas di PC:** semasa daftar masuk Steam sudah berakhir, aplikasi telefon menunjukkan PC mana yang meminta. Satu ketikan dan PC itu memaparkan kod QR, anda mengimbas dan meluluskannya dalam aplikasi Steam rasmi, kemudian Free Packages meneruskan daripada tempat terakhir.
- **Kata laluan anda tetap di Steam:** kata laluan tidak pernah melepasi program ini. Pautannya hanya berjalan melalui sambungan disulitkan ke telefon anda, tidak pernah melalui ntfy dan tidak pernah masuk ke log. Luluskan hanya jika anda sendiri yang baru sahaja mengetik.
- **Mengemas kini dirinya sendiri:** PC menyimpan daftar masuk yang diluluskan dengan penyulitan AES-256 dan mengemas kininya tanpa pelayar. Anda boleh mematikannya, dan juga menetapkan pemberitahuan ke telefon, masa tunggu, dan nama yang dipaparkan Steam.
- **Catatan jujur:** meminta pautannya ke Steam sudah diuji betul-betul. Semua yang berlaku selepas persetujuan sejauh ini hanya diuji dengan Steam simulasi.

## Steam Deck (1.9.2)

Sebuah plugin untuk [Decky Loader](https://decky.xyz/) memaparkan status idle di Permainan Mod. Deck hanya melihat dan memberi arahan; idle-nya sendiri tetap berlaku di PC.

1. **Ambil Decky:** pasang Decky Loader di Desktop Mod, jika anda belum mempunyai.
2. **Muat turun plugin-nya:** masih di Desktop Mod, muat turun `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` daripada keluaran. Jangan diekstrak.
3. **Pasang:** kembali di Permainan Mod, tekan butang **…** → Decky (ikon soket) → roda gear. Aktifkan *Developer mod* di *General*, kemudian pilih *Developer → Install Plugin from ZIP Fail → Browse*.
4. **Gandingkan:** hidupkan kawalan telefon di PC. Di plugin, pilih *Cari di rangkaian rumah* atau taip alamatnya, bandingkan cap jarinya dengan yang ada di PC, dan taip kod 8 aksara.

- **Memaparkan:** masa bermain, pencapaian, dan Free Packages dengan kemajuan dan baki masa, permainan yang sedang berjalan, dan kenapa ada yang dijeda. Titik di ikonnya menunjukkannya sepintas kemudian: hijau = berjalan, kuning = menunggu, kelabu = mati, merah = PC tidak dapat dicapai.
- **Pemberitahuan:** sasaran tercapai, semuanya selesai, pakej ditambah, berhenti; lain di *Tetapan*, pilihan selebihnya di *Lanjutan*.
- **Keselamatan:** penyulitan, semakan sijil, dan kod sekali guna yang sama seperti aplikasi telefon. Penggandingannya disimpan di Deck dalam fail yang hanya boleh dibaca pengguna Deck; failnya sendiri tidak disulitkan. *Kod baru* atau kata laluan baru di PC mengunci Deck yang hilang di luar.
- **Kemas kini:** Decky tidak mengemas kini plugin daripada fail ZIP dengan sendirinya. Pasang ZIP baru dengan cara yang sama; penggandingan anda tetap ada.
- **Catatan jujur:** sejauh ini diuji tanpa Steam Deck betul-betul. Fokus pengawal, papan taip pada skrin, dan mod siap sedia adalah tempat yang paling mungkin menyimpan kejutan.

## Di luar rumah

### Kawalan telefon di luar rumah (tanpa VPN) (2.1.6)

Capai PC ini dari mana sahaja. Telefon dan PC bertemu di sebuah peti mel dalam akaun Cloudflare percuma anda sendiri. Cloudflare hanya menghantar surat bermeterai: suratnya disulitkan, dan hanya PC ini serta telefon anda yang digandingkan yang mempunyai kuncinya.

1. Buat akaun percuma di Cloudflare (atau guna yang sudah anda miliki).
2. Buka halaman token. Semuanya sudah terisi: "Continue to summary", kemudian "Create Token", dan salin.
3. Tampal di sini dan siapkan. Program menggunakan tokennya sekali dan tidak menyimpannya.
4. Kemudian gandingkan telefon anda dengan kod QR. Sekali sudah cukup, untuk di rumah dan di luar rumah.

- **Capai PC anda dari mana sahaja:** telefon dan PC bertemu di peti mel kecil dalam akaun Cloudflare percuma anda sendiri. Siapkan sekali dengan beberapa klik di Tetapan, kumpulan Kawalan telefon. Aplikasi telefon mempelajari laluannya sendiri semasa berikutnya anda membukanya di rumah, tanpa kod QR baru. Di rumah aplikasi tetap bercakap terus dengan PC.
- **Tiada yang ikut membaca:** setiap mesej dimeterai dengan AES-256 sebelum meninggalkan PC atau telefon. Cloudflare hanya menghantar sampul surat tertutup. Tiada port yang dibuka di penghala anda, dan anda yang memutuskan sama ada di luar rumah telefon boleh mengawal, masuk ke Steam, dan melihat log, atau hanya melihat.
- **Sudah diuji di iPhone betul-betul:** laluan melalui Cloudflare berfungsi dengan data mudah alih, malah apabila PC dan telefon masing-masing ada di VPNnya sendiri (Proton VPN). VPN boleh tetap aktif, di kedua-dua peranti.
- **Satu kad, bukan dua:** Wi-Fi di rumah dan Cloudflare di luar rumah sekarang berdiri bersama, dengan penjelasan yang lebih mudah. Sebaik sahaja peti melnya siap, langkah-langkah penyiapannya hilang.
- **Alamatnya tetap:** alamat di kod QR diingat. Alamat lain baru digunakan selepas anda mengesahkannya. Telefon yang sudah digandingkan tidak terjejas.
- **Laluan mana yang digunakan?** Kadnya menunjukkan sama ada telefon anda sekarang bersambung melalui Wi-Fi, Tailscale, atau Cloudflare, atau bila terakhir ada di sana. Di ketiga tetingkap PC.
- Biasanya anda membiarkan ini apa adanya. Alamat lain hanya diperlukan untuk Tailscale atau rangkaian kedua, dan program bertanya sebelum alamatnya berubah. Cloudflare tiada dalam senarai ini kerana telefon menemui laluan itu sendiri. (2.2.3)

### Gandingkan telefon dari mana sahaja (2.7.2)

- **Tidak perlu rangkaian rumah:** *Tetapan → Kawalan telefon → Di rumah dan di luar* memaparkan kod QR. Imbas dengan aplikasi telefon, melalui data mudah alih, di Wi-Fi lain, atau dengan VPN aktif. Hingga sekarang sebuah telefon perlu pernah ada di Wi-Fi yang sama satu kali.
- **Jemputan, bukan kunci induk:** kod QR memasukkan satu telefon, selama 10 minit, dan tidak dapat melakukan perkara lain. Kedua-dua angkanya boleh ditetapkan. Kod penggandingan bersama tiada di dalamnya. Telefon terus mendapat kuncinya sendiri, jadi anda boleh memberinya hak dan mengeluarkannya seperti telefon lain.
- **VPN disebut dengan namanya:** apabila PC tidak menjawab dan sebuah VPN aktif, aplikasi telefon sekarang mengatakannya dan memberitahu anda apa yang membantu, bukan hanya “tidak dapat dicapai”.
- **Apa yang diperlukan:** peti mel dalam akaun Cloudflare anda sendiri. PC memberitahu anda jika milik anda terlalu lama dan perlu disiapkan sekali lagi.

### Telefon boleh memasukkan telefon lain (2.8.8)

- **Tiada yang perlu ada di depan PC:** telefon yang berstatus admin memaparkan kod QR di *Urus telefon → Gandingkan telefon lain*. Telefon lain mengimbasnya, atau anda menghantarnya sebagai pautan. Ini berfungsi dari mana sahaja, melalui peti mel Cloudflare anda sendiri.
- **Anda yang memutuskan apa yang boleh dilakukan telefon baru:** hanya lihat atau kawalan, berapa lama kod QR berlaku, dan berapa telefon yang boleh masuk. Kod ini tidak pernah menghasilkan admin; itu anda lakukan selepas itu dalam senarai. Jika telefon yang menjemput kehilangan hak adminnya, kod QR-nya terus tidak berlaku.
- **Apa yang diperlukan:** versi ini di PC dan di telefon admin, serta peti melnya. Telefon baru perlu versi 2.7.2 atau lebih baru.

### Senarai telefon: berapa lama kemas kini keselamatan Android? (2.9.4)

- **Umur sebenarnya daripada sebuah telefon Android:** Pixel selalu hanya mengatakan “Android 17”, malah selepas kemas kini besar. Senarai telefon yang digandingkan di PC sekarang juga memaparkan tarikh kemas kini keselamatan. Aplikasi telefon hanya menghantarnya ke PC anda, dan lagi selepas setiap kemas kini.
- **Telefon yang tertinggal terus kelihatan:** jika kemas kininya lebih tua daripada 90 hari, sebuah ⚠ muncul di sebelahnya. Anda boleh menetapkan jumlah harinya (“Tandakan kemas kini keselamatan yang lebih tua daripada sekian hari”) atau mematikan tarikhnya (“Paparkan tarikh kemas kini keselamatan telefon Android”), kedua-duanya di *Kawalan telefon → Lanjutan*. Aplikasi di telefon juga perlu versi ini.

### Cara lain: Tailscale (VPN)

Pasang [Tailscale](https://tailscale.com/) di PC dan telefon dan guna alamat yang bertanda *Tailscale* (100.x.x.x). Jangan membuka port di penghala anda.

**Proton VPN dan rakan-rakan tidak membantu di sini:** VPN seperti itu membawa telefon anda ke internet, bukan ke peranti anda sendiri, dan Android hanya menjalankan satu VPN pada satu masa. Tailscale (percuma untuk penggunaan peribadi) menyambungkan peranti anda sendiri secara terus dan disulitkan.

Pembangun: APInya dijelaskan di [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Perayaan kecil semasa jumlah masa bermain anda mencapai sasaran, di PC dan di telefon (3.0.7)

- **20,000 jam hanya berlaku sekali:** semasa jumlah masa bermain anda mencapai sasaran, PC dan aplikasi telefon mengatakannya. Setiap sasaran diraikan tepat satu kali, juga selepas mula semula. Jika anda melepasinya hingga 7 hari sebelum kemas kini ini, perayaannya ditambah kemudian.
- **Tidak mengganggu:** sebuah catatan kecil dengan butang “Paparkan gambar”, tidak lebih. Catatan itu menunggu selama anda bermain sendiri, dan pada malam hari hingga pagi.
- **Gambar untuk dikongsi:** jam anda, hari-hari tanpa jeda, tarikh, dan jumlah permainan, melebar, segi empat, atau tegak. Di PC anda menyimpan atau menyalinnya, di telefon anda berkongsinya. Gambarnya tetap di peranti anda hingga anda melakukannya. Semua sasaran yang tercapai disimpan di *Sasaran yang tercapai*.
