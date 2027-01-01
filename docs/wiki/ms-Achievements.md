# Pencapaian 🏆

> Pencapaian **mati secara lalai**. Membukanya adalah keputusanmu – banyak pemain menganggapnya menipu pada profil sendiri, dan beberapa permainan bertindak balas terhadapnya.

## Mod

- **Hanya pencapaian:** program menelusuri permainan yang mempunyai pencapaian dan membukanya, tanpa idle masa bermain (sesi 5 saat per permainan).
- **Paparan pencapaian per permainan** (0.6.7): klik kanan sebuah permainan › *Pencapaian …* memaparkan setiap pencapaian dengan peratusan pembukaannya. Buka atau **kunci lagi** pencapaian satu demi satu.
- **Buka secara semula jadi** (0.6.8): pencapaian yang paling umum dahulu (menurut peratusan pembukaan seluruh dunia) dengan jeda rawak di antaranya – kelihatan seperti bermain betul-betul, bukan 50 trofi dalam satu saat.

## Tetapan

| Tetapan | Maksud |
|---|---|
| Permainan sekali gus (`achievements_max_parallel`) | berasingan daripada masa bermain, lalai 1 |
| Maksimum per permainan (`achievements_max`) | `0` = semua |
| Jeda di antaranya (`achievements_delay_seconds`) | saat antara dua pencapaian |
| Rawak hingga (`achievements_delay_max_seconds`) | dengan pembukaan semula jadi: jeda rawak di antara kedua-dua nilai |
| Susunan semula jadi (`achievements_natural`) | yang umum dahulu |
| Susunan (`achievements_order`) | kemajuan, pencapaian terbanyak/paling sedikit, paling banyak berbaki, nama, rawak |

## Kelajuan membuka seperti menamatkan permainan (1.5.4)

Untuk mod Pencapaian: susunan dan jeda mengikuti permainan sebenar, bukan jumlah saat yang tetap. Setiap permainan tetap terbuka selama seluruh masanya dan mengekalkan tempatnya. Dimaksudkan untuk pencapaian pemain tunggal dalam akaun anda sendiri; senarai pengecualian (permainan berbilang pemain dan anti-tipu) tetap berlaku.

- **Susunan dan jeda daripada peratusan pembukaan seluruh dunia:** pencapaian yang umum dahulu, dan makin jarang ditemui yang berikutnya, makin lama jedanya. Anda menetapkan jam per permainan atau purata minit per pencapaian.
- **Atau seperti profil awam seorang rakan:** susunan dan jeda yang sama seperti masa pembukaan si rakan, lebih cepat jika anda mahu. Pencapaian yang tidak dimiliki rakan dan permainan yang tidak dipaparkan profilnya mengikuti peratusan dunia atau tetap terkunci – terpulang anda.
- **Mati secara lalai, setiap nilai boleh ditetapkan:** kumpulan tetapan baru *Kelajuan membuka (seperti menamatkan permainan)* dengan variasi rawak, jeda terpendek dan terpanjang, serta pratonton terus (`ach_pace_*` di `config.json`). Senarai pengecualian tetap berlaku, pusingan yang dihentikan diteruskan nanti, dan Steam memaparkan tarikh pembukaan yang sebenarnya seperti biasa.

## Kelajuan membuka menurut profil betul-betul (2.5.4)

- **Beberapa profil:** Hingga lima profil awam boleh menjadi templat. Aplikasi mengambil yang pertama sesuai atau yang mempunyai pencapaian terbanyak. Profil yang peribadi, mempunyai terlalu sedikit masa pembukaan, atau mendapat sebahagian besar pencapaian pada masa yang sama akan dilangkau.
- **Sesuai masa anda:** Ambil susunan dan jedanya atau hanya susunannya, kemudian regangkan atau pendekkan seluruh templat ke jumlah jam yang anda mahu. Pencapaian yang tidak dimiliki profil boleh diselipkan di antaranya, di tempat yang sesuai dengan peratusan dunianya. Jika anda mahu, tiada yang dibuka pada malam hari.
- **Pratonton per permainan:** “Templat kelajuan” di pencapaian sebuah permainan memaparkan susunan, jeda, dan anggaran masa sebelum apa pun berlaku. Setiap permainan boleh mempunyai profilnya sendiri.
- **Sedikit yang disimpan:** Hanya nama pencapaian dan saat di antaranya, tanpa nama, tanpa SteamID, tanpa tarikh. Permainan yang dijeda diteruskan dengan templat yang sama, malah luar talian (30 hari, boleh ditetapkan, boleh dipadam di halaman cache).

## 100 % yang hilang: permainan tamat yang mendapat pencapaian baru (3.2.0)

Pembangun menambah pencapaian ke permainan yang sudah lama anda tamatkan, dan permainannya secara senyap turun di bawah 100 %. Program mengingat permainan sempurna anda, membandingkannya dengan Steam, dan memberitahu jika itu berlaku. Dengan kunci Web API, Steam sendiri yang ditanya; tanpa kunci, hanya fail klien Steam di PC ini yang dibaca, jadi beberapa perubahan kelihatan lewat.

- **Program memantau permainan sempurna anda:** semasa pembangun menambah pencapaian ke permainan yang sudah lama anda tamatkan, atau menetapkan semula beberapa di antaranya, permainan itu secara senyap turun di bawah 100 %. Sekarang anda mendapat pemberitahuan, dan sebuah senarai menunjukkan permainan yang mana, bila itu berlaku, dan berapa pencapaian yang kurang.
- **Kembali ke 100 %:** anda memilih sama ada mod Pencapaian terus mengambil permainan seperti itu, menunggu beberapa hari, atau menyerahkannya kepada anda. Sebuah butang dalam senarai menyerahkan satu permainan atau semuanya, selepas bertanya dahulu.
- **Dibaiki:** permainan yang pernah selesai tidak pernah dilihat lagi oleh mod Pencapaian, jadi pencapaian yang datang kebelakangan terkunci selamanya.
- **Semua boleh ditetapkan:** sekerap mana menyemak, apa yang dilaporkan dan bermula daripada berapa pencapaian baru, permainan Steam Family, pemberitahuan di PC dan di telefon.
- **Android dan iPhone:** senarai yang sama dengan butang yang sama, di halaman Pencapaian dan di halaman pertama sebaik sahaja ada permainan yang berbaki.

## 100 % tercepat, carian panduan, dan pencapaian dari semasa ke semasa (1.6.5)

- **Permainan mana yang hampir selesai?** *100 % tercepat …* di ringkasan dan di statistik menyusun permainan anda yang belum selesai menurut sebanyak mana yang masih menghalangi, daripada peratusan pembukaan dunia untuk pencapaian yang masih anda perlukan. Usaha adalah jumlah mata untuk membandingkan permainan, bukan jumlah jam.
- **Panduan untuk setiap pencapaian:** *Cari panduan* membuka carian untuk pencapaian ini sahaja, di Steam, Google, DuckDuckGo, Bing, YouTube, atau alamat anda sendiri.
- **Pencapaian dari semasa ke semasa:** diagram bar di statistik menunjukkan pembukaan anda per hari, minggu, bulan, atau tahun, dengan hari terbaik dan hari berturut-turut. Dengan kunci API masanya berasal daripada Steam, tanpa kunci daripada fail klien Steam di PC ini. Setiap pilihan ada dalam tetapan (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Senarai

Tab **Semua / Berbaki / Selesai / Disemak / Dilangkau**. *Disemak* adalah permainan yang tidak dapat dibuka apa-apanya (contohnya pencapaian yang dilindungi pelayan).

- **Cuba lagi yang terlindungi:** tab Pencapaian mempunyai butang baru *🔁 Cuba lagi yang terlindungi (n)*, seperti *Cuba lagi yang dilangkau* di Free Packages. Butang ini menghantar setiap tajuk dari *Disemak* kembali ke *Berbaki*, dan pusingan Pencapaian berikutnya menyemaknya lagi terhadap senarai Steam sekarang. Pencapaian yang ditandakan Steam sebagai terlindungi (hanya pelayan) tetap tidak dapat dibuka oleh alat apa pun – mencuba lagi membantu jika permainan sudah dikemas kini atau sesuatu gagal sebelumnya. (0.9.4) Sejak 0.9.6 butang *🔁 Cuba lagi ▾* hanya muncul di tab *Disemak*, berasingan dan tanpa angka; menunya menawarkan semua tajuk terlindungi, dan satu tajuk dicuba lagi dengan klik kanan.
- **Tanpa lesen:** Selepas akhir minggu percuma, bayaran balik, atau peminjaman, permainan tetap ada dalam senarai, tetapi Steam tidak memulakannya lagi. Permainan seperti itu dianggap sudah disemak, bukan gagal di setiap pusingan, dan kembali sendiri sebaik sahaja anda memilikinya. (1.7.5)
- **Pusingan terus maju:** Steam tidak membuka pencapaian daripada DLC yang tiada dalam akaun anda, dan program tetap sahaja mengetik pintunya satu demi satu. Sekarang program bertanya dahulu kepada Steam, melepasinya, menandakan permainan sebaik sahaja semua yang lain selesai, dan memberikan tempatnya ke permainan berikutnya. Pencapaian yang diarkibkan pembangun juga dilangkau. (2.4.5)
- **“DLC yang kurang”:** Butang di atas senarai pencapaian memaparkan setiap DLC seperti itu dengan permainannya, jumlah pencapaian, dan harganya. Yang percuma terbuka di Steam dengan satu klik; program tidak pernah membeli atau menambah apa pun sendiri. (2.4.5)
- **Kembali sendiri:** Sebaik sahaja DLC ada dalam akaun, 10 minit selepas anda membukanya di Steam, atau selepas 7 hari, permainan itu berbaki lagi. Semua ini boleh ditetapkan atau dimatikan. (2.4.5)
- **Tanpa jeda selepas penolakan:** Jika Steam menolak sebuah pencapaian, program tidak lagi menunggu sebelum yang berikutnya. (2.4.5)
- **Nombor baris:** nombor di paling kiri menunjukkan tempat dalam senarai seperti yang dipaparkan sekarang. Nombor itu hanya panduan semasa menatal dan tidak menyusun apa pun; susunannya berasal daripada menu. Boleh dimatikan dalam tetapan. (1.7.6)

## Pencapaian terlindungi

Beberapa permainan menyimpan pencapaian di pelayannya. Program membaca skema Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) dan melepasinya, bukan mencubanya berulang kali. Permainan yang ditolak Steam (contohnya ralat pemulaan) dilangkau untuk pusingan yang sedang berjalan.

## Jumlah di muka

Dengan kunci API anda melihat *terbuka / jumlah* untuk setiap permainan sekali gus, dan permainan di 100 % dilangkau automatik. Tanpa kunci, hanya permainan yang sudah ada dalam cache Steam yang memaparkan jumlah.

**Dua kiraan pencapaian** (1.0.9): *Seluruh pustaka* mengira setiap pencapaian daripada setiap permainan yang anda miliki. *Seperti profil Steam* melepasi permainan yang di gedung ditandakan "Steam is learning about this permainan" – Steam tidak mengiranya di pameran pencapaian profil dan dalam permainan yang selesai. Aktifkan atau matikan masing-masing di Tetapan di sebelah *Buka secara semula jadi*. Semakan pertama membaca satu halaman gedung setiap 2 saat dan selepas itu diingat (`profile_features_cache.json`). Permainan yang tidak mempunyai halaman gedung lagi tidak dapat disemak dan ikut dikira. Sejak 1.1.3 tetapan menunjukkan sejauh mana semakan ini (*x daripada y permainan disemak*), dan *Mula semula semakan …* memadam cache seluruhnya dan menyemak setiap permainan lagi. Sejak 1.1.3 halaman gedung setiap permainan dibaca; "lebih daripada 100 pencapaian" atau kad dagangan bukan bukti bahawa sebuah permainan dikira.

**Seluruh katalog Steam** (1.1.9): jika *Simpan seluruh katalog Steam dalam cache* aktif, aplikasi tidak hanya menyemak pustaka anda, tetapi setiap aplikasi di Steam – permainan anda sendiri dahulu, kemudian bakinya. Dengan begitu permainan baru sudah dikenal semasa datang. *Kemas kini katalog* hanya bertanya tentang aplikasi baru dan yang berubah (juga sekali sehari secara automatik), *Buat semula katalog …* memadam `steam_catalog.json` dan `profile_features_cache.json` kemudian bermula daripada sifar. Pusingan penuh pertama perlu kira-kira dua hari di latar belakang. Perlu kunci Web API dan SteamID64 anda.

**Semuanya ada dalam katalog** (1.2.0): katalog juga menyimpan butiran gedung setiap aplikasi – jenis (permainan, demo, DLC, mod, perisian, soundtrack …), harga, diskaun, dan sama ada terdapat pencapaian atau kad dagangan. Jumlah pencapaian dan semakan profil Steam hanya ditanya untuk aplikasi yang mempunyai pencapaian. *Statistik katalog …* memaparkan jumlahnya.

**Semakan profil Steam merangkumi seluruh katalog lagi (jumlah dahulu, 429 memperlahankan)** (1.2.8): permainan yang ditandakan gedung dengan *Steam Achievements* disemak walaupun jumlah pastinya belum diketahui, dan semakan merangkumi seluruh katalog sebaik sahaja jumlahnya masuk, bukan menunggu butiran gedung.

**Potensi pencapaian** (1.2.0): tab Pencapaian sekarang juga menunjukkan berapa pencapaian yang boleh anda miliki jika setiap pakej percuma dituntut dan setiap pencapaian di dalamnya dibuka (*Potensi …*: pencapaian anda, pakej percuma yang belum anda miliki, pencapaiannya, jumlahnya, apa yang masih berbaki, dan pakej percuma dengan pencapaian terbanyak). Aplikasi yang sudah anda miliki dikira sekali.

**Jadual: apa yang mungkin di seluruh Steam** (2.2.1): **Semua dalam sekali pandang:** jadual kecil di tab Pencapaian mempunyai tiga baris: *Pustaka*, *Dengan semua pakej percuma*, dan *Semua permainan di Steam*. Masing-masing memaparkan permainan, pencapaiannya, apa yang sudah anda miliki, dan di bawah *Dikira Steam* bahagian yang muncul pada profil anda. Setiap baris merangkumi baris di atasnya. **Tiada angka karangan:** baris terakhir perlu katalog Steam dalam cache; sebelum itu ada, jadual mengatakannya apa adanya dan bukannya memaparkan sifar. Selama masih ada permainan yang belum disemak, *≥* bermaksud "paling sedikit". Permainan yang tidak dijual lagi tidak dikira, dan sebuah catatan menyebutkan berapa pencapaiannya. **Boleh ditetapkan:** butang *Jadual* melipatnya, dan lajur, permainan yang tidak dijual lagi, serta demo boleh dihidupkan atau dimatikan dalam tetapan. Dalam tetingkap yang rendah senarai didahulukan, tetapi klik pada butangnya tetap memaparkan jadual.

## Editor statistik & pencapaian (1.3.7)

Klik kanan sebuah permainan → *Sunting statistik (ubah nilai) …* membuka setiap statistik permainan: nama, nilai sekarang, nilai lalai, dan had yang ditetapkan permainan. Klik sebuah baris, taip nilai baru (`1 000`, `1,5`, dan `1.5` semuanya boleh), kemudian tekan *Simpan*. Sebelum apa pun dihantar ke Steam, program menyemak peraturan permainan: di bawah minimum, di atas maksimum, atau lebih rendah daripada sebelumnya untuk statistik yang hanya boleh naik akan disekat; lonjakan yang lebih besar daripada yang dibenarkan permainan per simpan atau perubahan yang sangat besar memaparkan amaran. 🔒 menandakan statistik terlindungi (hanya pelayan permainan yang boleh mengubahnya), ⌀ laju purata (baca sahaja).

Sebelum setiap penyimpanan, nilai lama masuk ke `stats_backups/<AppID>/` dalam folder data; *Sandaran …* mengembalikannya. *Tetap semula semuanya …* (aktifkan dahulu dalam tetapan) menetapkan semula setiap statistik, dan jika mahu juga setiap pencapaian – Steam tidak dapat membatalkannya. Setiap pilihan ada di *Tetapan → Editor statistik & pencapaian*; lihat [rujukan tetapan](ms-Settings-Reference).

## Set pencapaian dengan sasaran (2.5.9)

- **Tab “Set”:** Klik kanan sebuah permainan → pencapaian → “Set”. Setiap kemas kini, DLC, atau kelas yang disenaraikan Steam sebagai set mendapat barisnya sendiri dengan bar kemajuan, apa yang masih berbaki, dan apa yang tak boleh dicapai.
- **Satu sasaran per set:** 50%, angka biasa, atau 0 untuk membiarkan sebuah set. “Buka hingga sasaran” membuka tepat sebanyak itu, secara lalai yang paling umum dahulu.
- **Pusingan mematuhinya:** Sebaik sahaja setiap set mencapai sasarannya, permainan ditandakan dan tempatnya diberikan ke permainan berikutnya. Sasaran baru membukanya lagi.
- **Juga secara manual:** Pencapaian daripada DLC yang kurang dan yang diarkibkan ditandakan 🧩 dan dilangkau apabila anda membukanya sendiri, seperti yang sudah dilakukan pusingan automatik.
- **Hasil yang jujur:** Program menyemak lagi selepas menyimpan dan memberitahu berapa yang dilangkau, ditolak, atau ditarik kembali oleh Steam.
