# Free Packages 🎁

Steam rutin berkongsi permainan, DLC, dan alat secara percuma ("lesen percuma"). Program menemuinya dan menambahnya ke akaun anda – seperti pengumpul yang berjalan keliling gedung dan mengambil setiap sampel percuma.

## Daftar masuk

Menuntut perlu daftar masuk gedung Steam (cookie `sessionid` + `steamLoginSecure`).

1. Tab 🎁 → **🌐 Daftar masuk Steam**. Sebuah tetingkap pelayar kecil (Edge/Chrome/Brave) terbuka.
2. Masuk seperti biasa (termasuk Steam Guard). Tetingkapnya menutup sendiri.
3. Cookie disimpan di `config.json`, disulitkan dengan AES-256-GCM di setiap sistem (sejak 1.3.6; sebelumnya Windows menyimpannya di Credential Manager), tidak pernah sebagai teks biasa. *Ingat saya* mengemas kininya setiap 24 jam di latar belakang.
4. **Sejak 1.2.7** daftar masuk juga bertahan melepasi kemas kini dan mula semula: apabila program mula tanpa cookie, program membacanya daripada pelayar mini di latar belakang (pelayar itu menyimpan daftar masuk Steam-nya sendiri). Menutup tetingkap daftar masuk dikira sebagai *dibatalkan*.
5. **Dikemas kini tepat masa:** hingga tiga jam sebelum daftar masuk Steam habis masa berlakunya, program mengambil yang baru di latar belakang, tanpa mengganggu Free Packages. Untuk ini, tandakan *Ingat saya* sekali apabila anda masuk. Tetingkap pelayar kecil sekarang ditutup dengan betul, jadi daftar masuknya sungguh tersimpan. **Hanya Free Packages yang menunggu:** jika anda memang perlu masuk lagi, masa bermain dan pencapaian terus berjalan. Selepas masuk, Free Packages disambung dengan pakej yang sama. Tiada lagi mesej yang menahan seluruh program. (2.0.0)

## Carian dan filter

- Jenis: permainan, demo (mati secara lalai), DLC, perisian, soundtrack, mod.
- Hanya dengan pencapaian (aktif), hanya dengan kad dagangan, kata carian.
- **Hanya giveaway** (`free_only_promos`): hanya tawaran -100 % berhad masa, tanpa free-to-play.
- **Hanya senarai hajat**, langkau aplikasi yang diabaikan, langkau yang sudah anda miliki.
- Tampal senarai SubID daripada **SteamDB**.

### Filter halus untuk Free Packages (1.5.1)

- **Tapis menurut nilai, tag, dan bahasa:** Free Packages boleh disempitkan menurut nilai minimum (bahagian ulasan positif, jumlah ulasan minimum), tag yang dimahukan dan tidak dimahukan, serta bahasa, jika anda mahu hanya dengan audio penuh. Untuk DLC dan demo tanpa ulasan sendiri, nilai permainan asasnya yang dikira. Tiada yang dibuang: longgarkan filternya dan judul-judulnya terus kembali.
- **Playtest adalah jenis tersendiri:** dimatikan secara lalai. Playtest terbuka terus diikuti, yang tertutup hanya diminta jika anda membenarkannya. Playtest tidak dikira ke had pengaktifan Steam.
- **Tuntut dijeda selama anda bermain:** apabila sebuah permainan yang tidak dimulakan program sedang berjalan, tuntut menunggu dan disambung sebaik sahaja anda menutupnya, jika anda mahu baru selepas beberapa minit tambahan. Aktif secara lalai.
- **Selepas mengemas kini:** katalog bertanya tentang bahasa semua tajuk ke Steam satu kali (kira-kira 25 minit di latar belakang). Semua pilihan ada di `config.json` (`free_*`).

### Pakej percuma baru terus daripada Steam (1.8.4)

- **Kiraan minit, bukan carian berikutnya:** Steam mempunyai senarai awam tentang semua yang berubah di gedungnya. Program sekarang membacanya setiap lima minit, dan pakej percuma baru masuk ke depan baris gilir di Free Packages, mendahului ribuan yang sudah menunggu. Sebelumnya pakej seperti itu baru muncul semasa seluruh senarai dicari semula.
- **Tanpa daftar masuk:** senarainya dibaca secara tanpa nama, tanpa akaun, nama, atau kata laluan anda. Hanya tuntut yang perlu daftar masuk Steam anda, seperti sebelumnya.
- **Percuma, tetapi belum dikeluarkan:** pakej seperti itu diingat dan ditambah sebaik sahaja keluaran. Yang terlepas selama program tertutup dikejar pada awal berikutnya.
- **Katalog Steam juga tetap segar:** senarai yang sama menyebut setiap permainan, DLC, dan demo yang baru sahaja berubah. Jika katalog Steam aktif, program mencarinya di gedung dan menulis jawapannya terus ke cache: harga, diskaun, tarikh keluaran, ulasan, tajuk baru. Kemas kini katalog yang biasa tetap aktif untuk apa yang tidak lagi dirangkumi senarai Steam.
- **Anda yang memutuskan:** sembilan pilihan di kotak baru *Terus daripada Steam* di Free Packages: sekerap mana, apa yang masuk ke depan, apa yang dilaporkan, sama ada penemuan terus dituntut malah semasa Free Packages tidak berjalan (mati secara lalai), dan berapa lama semuanya diingat.

### Setiap permainan membawa DLC percumanya (2.4.6)

- **Permainan dahulu, DLC tepat di belakangnya:** Setiap kali sebuah permainan ditambah, program bertanya tentang ke Steam mana DLC-nya yang percuma dan meletakkannya pada baris gilir berikutnya. Jadi permainan asasnya sudah ada, dan “perlu permainan dasar” tidak lagi menulis ganti mereka.
- **Permainan yang sudah anda miliki:** Semuanya dijejaki di latar belakang, dan lagi selepas 14 hari. Yang dijumpai muncul dalam senarai dengan jumlah pencapaiannya. Apa pun yang berbayar disingkirkan.
- **Percuma, tetapi hanya melalui Steam:** Beberapa DLC percuma tidak mempunyai pakej di web, jadi hanya Steam sendiri yang boleh menambahnya. Senarai menyimpannya di *Dilangkau*, klik kanan membukanya di Steam, dan jika diminta program melakukannya sendiri.
- **Pilihan anda:** Sembilan pilihan di kotak baru *DLC percuma untuk permainan anda*: permainan yang mana, apa yang masuk ke depan, apa yang ditambah tanpa *Mula*, pemberitahuan, dan sekerap mana mencari lagi.

### “19 belum dimuatkan”, walhal semuanya ada (2.4.7)

- **Dikira dengan betul:** Pakej daripada aliran terus dan DLC percuma ada dalam senarai, tetapi tiada di angka *dimuatkan*. Jadi halaman meminta pakej yang tidak dapat dimuatkan dengan klik apa pun. Sekarang semua yang ada dalam senarai dikira, dan sesuatu baru kurang jika cariannya memang belum selesai.
- ***Muatkan SEMUA* menjawab:** Selama pakej ditambah atau program menunggu Steam, mengkliknya tidak memaparkan apa pun. Sekarang sebuah mesej pendek memberitahu hasilnya.

### Tetingkap diam walhal hanya latar belakang yang sibuk (2.5.3)

- **Free Packages:** Halamannya membaca senarai pakej Steam yang panjang berulang kali dalam tetingkap itu sendiri. Sekarang itu berlaku di latar belakang, dan hanya apabila Steam mengubah senarainya.
- **Inventori dan statistik:** Harga selepas kos dikira sekali per harga, bukan sekali per baris. Statistiknya dikira di sebelah tetingkap.
- **Tiada permainan yang hilang semasa kemas kini:** Jika Windows atau alat pembersih mengosongkan folder sementara, beberapa permainan tidak dapat diserahkan ke versi baru. Sekarang foldernya dibuat lagi begitu sahaja.
- **Log menyebut pelakunya:** Jika tetingkap tidak menjawab lebih daripada 1.5 saat, log juga mencatat bahagian program lain mana yang sedang sibuk.

## Semakan sebelum menuntut (0.6.2)

Program bertanya tentang ke Steam apa yang sudah anda miliki, apa yang ada dalam senarai hajat dan senarai abaikan anda, dan melepasi pakej yang memang akan ditolak Steam (DLC tanpa permainan dasar, tanpa halaman gedung). Menjimatkan masa dan pengaktifan.

**DLC, soundtrack, dan mod (0.9.2):** permainan asasnya berasal daripada data gedung Steam atau, untuk mod komuniti, daripada halaman gedung. Steam menolak pakej seperti itu tanpa permainan asasnya dengan HTTP 500 kosong; program kemudian menyemak gedung, melepasi pakej itu selamanya (*perlu permainan dasar …*), dan tidak mengiranya sebagai tanda masa jeda.

**Daripada katalog** (1.2.0): dengan *Simpan seluruh katalog Steam dalam cache* aktif, permainan dasar dan semakan berbayar/percuma pertama-tama berasal daripada katalog, dan aplikasi percuma daripada katalog yang belum anda miliki (0 € dengan pakej, free to play) ditambah ke senarai.

**Free Packages: permainan dasar percuma, permainan berbayar, butang cuba lagi (0.9.3):**

- **Permainan dasar percuma dahulu:** apabila sebuah DLC perlu permainan dasar yang percuma juga (free to play atau giveaway -100 %), program menambah permainan asasnya dahulu, baru DLC-nya, bukan melepasi DLC itu selamanya. Beberapa permainan free-to-play (contohnya *Simutrans*) hanya boleh ditambah di klien Steam – maka DLC-nya mengatakan itu, dan klik kanan › *Tambah permainan dasar di Steam (klien)* membuka tetingkap pemasangan Steam (tutup sahaja, permainannya tetap ada di pustaka anda).
- **Yang dilangkau kembali sendiri:** DLC yang menunggu permainan dasar kembali ke *Berbaki* sebaik sahaja anda memiliki permainan asasnya.
- **Permainan berbayar tidak dicuba lagi:** carian "percuma" di Steam juga menyenaraikan permainan pada akhir minggu percuma atau versi percubaan (contohnya *Battlefield 6* seharga 17,49 €). Sekarang permainan itu dilangkau sebagai *Berbayar* malah sebelum program mencari lesennya.
- **Butang cuba lagi dibaiki:** *Cuba lagi yang dilangkau ▾* membuka menu: semua pakej yang dilangkau (kecuali yang sudah dimiliki dan yang dilangkau manual) atau satu jenis sahaja, masing-masing dengan jumlahnya. Sebelumnya butang ini hanya mengambil kembali pakej yang "ditolak", jadi seolah-olah tidak melakukan apa-apa. Yang dilangkau kerana "Berbayar" disemak lagi selepas seminggu.

**Cuba lagi pencapaian terlindungi, muat semula Free Packages yang betul-betul, serlahan baris (0.9.4):**

- **🔄 Muat semula benar-benar bermula daripada sifar:** dialog pendek bertanya tentang apa yang dipadam: cache carian (senarai, jumlah, jumlah pencapaian), cache butiran aplikasi (harga, permainan dasar), yang dilangkau automatik (berbayar, permainan dasar tiada, tiada pakej percuma …), dan, jika anda mahu, yang anda langkau sendiri secara manual. Pilihannya diingat. Tajuk yang sudah ditambah selalu tetap ada. Pembilangnya bermula daripada 0 dan bertambah lagi selama seluruh gedung dicari. *⚡ Muatkan SEMUA* sebaliknya mengekalkan semuanya dan hanya meneruskan daripada tempat carian terakhir berhenti.
- **Serlahan baris hilang:** mengklik di mana sahaja di luar senarai (di atasnya, pada butang, dalam senarai lain) atau di bahagian kosong senarai sekarang memadam baris yang diserlahkan. Memilih entri daripada menu klik kanan mengekalkannya.

**Pembilang semasa mencari, tetingkap di monitor yang betul (0.9.7):**

- **Pembilang selama carian berjalan:** *Dimuatkan / Jumlah* memaparkan jumlah dari Steam dengan *~* hingga setiap halaman dimuatkan (Steam hanya menganggarkannya), dan *berbaki* hanya mengira tajuk yang sudah dimuatkan – angka yang sama dengan tab *Berbaki*, contohnya *10,530 berbaki · ~13,104 belum dimuatkan*. Sebelumnya, tajuk yang belum dimuatkan dikira sebagai berbaki (23,634, bukan 10,530). Baris kemajuannya berbunyi *Dimuatkan: 11,600 / ~24,704*.
- **Tetingkap terbuka di monitor yang betul:** tetingkap tambahan (dialog muat semula, sejarah, pembersihan lesen …) dan kotak mesej terbuka di tengah tetingkap program, di monitor yang sama. Sebelumnya Windows meletakkannya di kiri atas monitor utama – dengan program skrin penuh di monitor kedua, itu kelihatan seperti ranap.

**Alasan yang jelas, bukan "no free SubID" (0.9.8):**

- **Alasan yang jelas, bukan "no free SubID":** semasa halaman gedung tidak menawarkan apa pun untuk ditambah, senarainya sekarang mengatakan alasannya: *berbayar (17,49€, -75%)* untuk permainan yang hanya diskaun atau pada akhir minggu percuma, *Early Access tanpa pilihan pembelian – tidak lagi dijual ke pemain baru*, *ditarik daripada jualan*, *belum dikeluarkan (segera hadir)*, *free to play hanya melalui klien Steam*, atau *tiada pilihan pembelian di halaman gedung – dipadam daripada gedung atau tidak dijual di wilayah anda*. Tajuk berbayar masuk ke kumpulan *berbayar* dan disemak lagi selepas seminggu.
- Entri yang dilangkau sebelumnya mengekalkan teks lamanya hingga anda menggunakan *Cuba lagi yang dilangkau*.

**Early Access, playtest tertutup, Steam yang memutuskan tentang had (1.0.0):**

- **Early Access sekarang dikenali:** 0.9.8 masih menulis "no free SubID" untuk Idle Medieval Tavern. Alasannya: setiap halaman gedung Steam membawa peraturan gaya yang menyebut kotak pembelian, malah semasa halamannya tidak mempunyai kotak pembelian sama sekali, dan semakannya menganggap itu kotak betul-betul. Sekarang hanya kotak pembelian betul-betul yang dikira, jadi senarainya mengatakan *Early Access tanpa pilihan pembelian – tidak lagi dijual ke pemain baru*. Semasa `/api/appdetails` tidak tahu apa-apa tentang sebuah aplikasi (permainan yang dipadam daripada gedung), halaman gedungnya sendiri juga dibaca, bukan lagi "tiada halaman gedung untuk akaun anda".
- **Playtest tertutup:** Gridiron, NightSpawn, dan halaman serupa hanya menawarkan *Request access* – senarainya sekarang mengatakan *playtest tertutup – hanya melalui "Request access" di halaman gedung*.
- **Steam yang memutuskan tentang had, bukan pembilang kami:** pembilang sendiri (kira-kira 30 per 90 minit) hanya meneka had Steam; penambahan manual dan aplikasi lain boleh membuatnya mendahului kenyataan (tertulis 32/30 walhal menambah secara manual masih boleh). Semasa pembilang mengatakan "penuh", pakej berikutnya tetap dicuba: jika Steam menerimanya, sejak ketika itu Steam yang memutuskan hingga Steam sendiri melaporkan hadnya; baru selepas itu masa jeda dimulakan.

**Susunan tuntut = susunan senarai (1.0.3):**

- **Yang kelihatan paling atas diambil lebih dahulu:** dengan *Pengimbasan gedung: terbaru* dan senarai yang disusun menurut pencapaian, penuntut mengambil tajuk terbaru (sering kali tanpa jumlah pencapaian yang diketahui, jadi jauh di bawah senarai) sementara bahagian atas senarai tidak pernah bergerak. Sekarang pakej diambil tepat dalam susunan yang dipaparkan senarai: tajuk di paling atas disemak, ditambah, dan meninggalkan senarai *Berbaki*, kemudian yang berikutnya naik.

**Halaman daftar masuk walhal sudah masuk = had pengaktifan (1.0.5):**

- **Tiada lagi "sesi tamat tempoh" palsu:** selepas kira-kira 30 tuntut dalam beberapa minit, Steam menjawab yang berikutnya dengan menghantarnya ke halaman daftar masuk – walhal daftar masuknya sendiri baik-baik sahaja (semakannya mengatakan *sudah masuk* setiap kali). Aplikasi menganggap itu sesi yang tamat tempoh, mengemas kininya berulang kali, dan akhirnya meminta cookie baru. Sekarang aplikasi menyemak daftar masuknya: sudah masuk, tetapi dihantar ke halaman daftar masuk = had pengaktifan Steam, jadi masa jeda biasa dimulakan dan sesinya dibiarkan.

## Had daripada Steam

Steam membenarkan kira-kira **30 pengaktifan per 90 minit** (tetingkap berjalan). Program mengiranya sendiri (`free_window_limit` / `free_window_minutes`, boleh ditetapkan) dan menunggu selama masa jeda (lalai 91 minit), bukan mengetuk pintu Steam terus.

## Penjelasan ralat

Setiap jawapan Steam (semua 84 kod hasil pembelian) dipaparkan dengan kata-kata mudah, dikelompokkan (had, sudah dimiliki, kunci wilayah, …). **HTTP 403 dengan daftar masuk yang valid** = pakej ini disekat dan dilangkau. Jika satu pakej ditolak, pakej rawak lain menentukan (`free_random_checks`, asalnya 2): jika satu lulus, pakej yang ditolak dilangkau, jika tidak program berhenti seketika. Klik kanan › *Langkau* / *Cuba lagi* secara manual.

**Tiada internet (0.8.9):** jika Steam sama sekali tidak dapat dicapai, itu tidak dikira sebagai penolakan. Program memaparkan *Tiada internet*, menunggu hingga sambungannya kembali, kemudian mencuba lagi pakej yang sama. Jadi gangguan tidak pernah mencetuskan masa jeda atau pelangkauan automatik.

## Hanya menuntut (sejak 1.0.5)

*Mula* hanya menuntut pakej. Dengan pusingan tanpa akhir (`pipeline_loop`) aktif, pakej berikutnya diambil automatik selepas masa jeda. Pencapaian dan Masa bermain dimulakan berasingan di tabnya masing-masing; rantai automatik yang dahulu (muat semula pustaka → pencapaian → masa bermain) dipadam di 1.0.5.

## Monitor (0.6.9)

Menyemak giveaway baru setiap N jam (`free_watch_hours`, 0 = mati) dan menuntutnya (atau hanya melaporkannya).

## Bersihkan lesen percuma (0.7.0)

Menyenaraikan lesen percuma dalam akaun anda dengan jenis (permainan, demo, DLC, perisian) dan pencapaian. Padam yang tidak anda inginkan (contohnya semua demo). **Permainan dengan pencapaian dilindungi** secara lalai.

**Kenapa Free Packages tiba-tiba memaparkan ~29,000 entri, bukan ~24,700?** Hingga 1.4.4, katalog seluruh Steam menambah kira-kira 4,600 permainan yang sudah diumumkan tetapi belum dikeluarkan (*Segera hadir*) yang disebut percuma oleh Steam. Tiada demo yang ditambah. Sejak 1.4.5 permainan itu tetap dalam cache dan baru muncul selepas keluaran.

## Permainan percuma di gedung lain (2.6.4)

Melihat apa yang sedang dikongsi percuma oleh Epic, GOG, dan Prime Gaming kemudian memberitahu anda. Tidak perlu daftar masuk di gedung-gedung itu, dan tiada yang dituntut untuk anda: butangnya membuka halaman gedung, bakinya terpulang anda. Prime perlu keahlian Amazon Prime berbayar, dan Amazon tidak menyebutkan tarikh berakhirnya.

- **Satu senarai untuk tiga gedung:** *Free Packages → Epic, GOG, Prime* menunjukkan apa yang sedang dikongsi Epic, GOG, dan Prime Gaming sekarang, hingga bila, dan apa yang sudah diumumkan. Satu klik membuka halaman gedungnya.
- **Memberitahu anda tepat masa:** Permainan percuma baru dilaporkan di PC, di telefon, dan, jika anda mahu, di Discord dan sejenisnya. Di bawah “Lanjutan” anda boleh menambah peringatan sebelum berakhir dan permainan yang diumumkan. Yang anda tandakan tidak pernah disebut lagi.
- **Tanpa daftar masuk, tanpa tuntut:** Aplikasi hanya membaca halaman awam gedung-gedung itu. Mengambil permainannya tetap tugas anda; anggap sahaja rakan yang menjerit “pizza percuma” tetapi tidak membawakannya pulang untuk anda.
- **Jujur tentang Prime:** Amazon hanya menyebut hari sebuah permainan dimulakan, tidak pernah akhirnya, jadi senarainya menulis “akhir tidak disebutkan”. Permainan Prime perlu keahlian Amazon Prime berbayar.
