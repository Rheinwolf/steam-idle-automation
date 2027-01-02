# Langkah awal

## Awal pertama dalam 4 langkah

1. **Mula Steam** dan masuk.
2. **Mula Steam Idle Automation.** Akaun anda dijumpai automatik (`loginusers.vdf`) dan pustaka anda dimuatkan daripada cache setempat Steam – tidak perlu kunci API.
3. **Ujian:** klik **Ujian (2 minit)**. Dalam senarai rakan Steam anda sekarang sepatutnya kelihatan "Playing Spacewar" (AppID 480, permainan uji percuma daripada Valve). Jika ya, semuanya berfungsi.
4. **Mula:** pilih ⏱ **Masa bermain** atau 🏆 **Pencapaian** dan klik **▶ Mula**.

Anda boleh menutup tetingkap bila-bila masa. Permainan yang berjalan berhenti dengan kemas, dan awal berikutnya meneruskan daripada tempat anda berhenti.

## Pembantu penyiapan: langkah demi langkah melepasi tetapan terpenting (2.9.1)

- **Pada awal pertama** pembantu mengajukan satu pertanyaan setiap kali, dalam sembilan langkah pendek: bahasa, akaun Steam, masa bermain, paparan, telefon, AI, gambar, dan apa yang berlaku apabila tetingkap ditutup. Cadangan yang bagus sudah dipilih atau ditandakan “disyorkan”.
- **Tiada yang wajib:** “Langkau” menutupnya bila-bila masa, dan semuanya boleh diubah nanti dalam tetapan. Yang sudah menggunakan program tidak diganggu. Anda menemuinya lagi bila-bila masa dalam tetapan di bawah “Umum”.

## Tab-tabnya

| Tab | Isinya |
|---|---|
| 📊 Ringkasan | senarai untuk Masa bermain dan Pencapaian, kemajuan, baki masa, mula/berhenti |
| 🎁 Free Packages | mencari dan menuntut pakej percuma, senarai hajat, kunci |
| ⚙ Tetapan | semua yang boleh ditetapkan, plus alat (simpanan permainan, ruang cakera, koleksi …) |
| 📜 Log | apa yang sedang dilakukan program, fail log, had log |

## Dengan atau tanpa kunci API?

| | tanpa kunci (setempat) | dengan kunci *(disyorkan)* |
|---|---|---|
| Setup | tiada | kunci percuma, 1 minit |
| Profil peribadi | berfungsi | *Butiran permainan* perlu awam |
| Masa bermain | yang disegerakkan di PC ini | masa bermain awan yang tepat daripada semua PC |
| Jumlah pencapaian | hanya permainan yang ada dalam cache Steam | setiap permainan, sekali gus |
| Idle / membuka pencapaian | sama | sama |

**Mendapatkan kunci:** buka <https://steamcommunity.com/dev/apikey>, masuk, taip `localhost` sebagai domain, tandakan kotaknya, klik **Register**. Salin kunci 32 aksara ke *Tetapan → Kunci API*, klik **Simpan**. SteamID64 anda yang 17 digit terisi sendiri.

> 🔐 Layan kunci ini seperti kata laluan: jangan pernah menyiarkannya di chat atau tangkapan skrin.

## Tetapan awal yang bagus

- **Sasaran masa bermain:** berapa jam yang perlu dicapai setiap permainan (contohnya 26). Permainan yang sudah di atasnya dilangkau.
- **Permainan sekali gus:** hingga 30 (Steam membenarkan 32 per akaun; program meninggalkan 2 untuk anda).
- **Senarai pengecualian:** biarkan permainan dengan anti-cheat di dalamnya.

Perincian setiap lajur: [Rujukan tetapan](ms-Settings-Reference).

## Simpulan hidup pada gambaran keseluruhan (4.0.0)

- **Sekali pandang sudah tahu apa yang berjalan:** setiap permainan yang berjalan ialah titik cahaya yang menyusuri dawai keluli, jingga untuk jam main dan biru untuk pencapaian. Titik hijau bergerak selagi pakej percuma sedang ditambah. Selagi ada yang berjalan, simpulan itu sendiri berayun di ruang; jika tiada, ia pegun seperti keluli sejuk dan tidak menggunakan kuasa pengkomputeran.
- **Berita baharu sebagai cahaya:** setiap pencapaian baharu menghantar gelang cahaya biru melalui seluruh simpulan, setiap pakej percuma baharu gelang hijau.
- **Pilihan anda:** dalam tetapan di bawah “Reka bentuk”, simpulan boleh bergerak, pegun atau dimatikan. Dalam tetingkap kecil ia berpindah ke jubin “Sedang berjalan”, jadi senarai tidak kehilangan satu baris pun.

## Tetingkap baru berjalan lancar (2.0.7)

- **Reka bentuk dan halaman:** reka bentuk baru tidak lagi membekukan tetingkap. Yang anda lihat terus berubah, bakinya menyusul. Halaman dan menu terbuka tanpa animasi lambat, dan kumpulan tetapan yang besar tersusun sedikit demi sedikit.
- **Cahaya berjalan:** komet yang lambat sekarang meluncur merata, tidak lagi tersekat-sekat.
- **Senarai:** semua permainan yang berjalan berwarna hijau. Klik di ruang kosong memadam tandanya, dan tanda tetap pada permainannya semasa senarai memanjang atau memendek. Enter membuka permainan yang ditandakan, menu permainan mengatakan jika sebuah lesen tiada, dan penyalinan AppID disahkan.
