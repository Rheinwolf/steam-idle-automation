# Langkah awal

## Awal pertama dalam 4 langkah

1. **Mulai Steam** dan masuk.
2. **Mulai Steam Idle Automation.** Akunmu ditemukan otomatis (`loginusers.vdf`) dan pustakamu dimuat dari cache lokal Steam – tidak perlu kunci API.
3. **Tes:** klik **Tes (2 menit)**. Di daftar teman Steam-mu sekarang seharusnya terlihat "Playing Spacewar" (AppID 480, game uji gratis dari Valve). Kalau ya, semuanya berfungsi.
4. **Mulai:** pilih ⏱ **Waktu bermain** atau 🏆 **Pencapaian** dan klik **▶ Mulai**.

Kamu bisa menutup jendela kapan saja. Game yang berjalan berhenti dengan rapi, dan awal berikutnya melanjutkan dari tempat kamu berhenti.

## Asisten penyiapan: langkah demi langkah melewati pengaturan terpenting (2.9.1)

- **Pada awal pertama** asisten mengajukan satu pertanyaan setiap kali, dalam sembilan langkah singkat: bahasa, akun Steam, waktu bermain, tampilan, HP, AI, gambar, dan apa yang terjadi saat jendela ditutup. Saran yang bagus sudah dipilih atau ditandai “disarankan”.
- **Tidak ada yang wajib:** “Lewati” menutupnya kapan saja, dan semuanya bisa diubah nanti di pengaturan. Yang sudah memakai program tidak diganggu. Kamu menemukannya lagi kapan saja di pengaturan di bawah “Umum”.

## Tab-tabnya

| Tab | Isinya |
|---|---|
| 📊 Ringkasan | daftar untuk Waktu bermain dan Pencapaian, kemajuan, sisa waktu, mulai/berhenti |
| 🎁 Free Packages | mencari dan mengklaim paket gratis, wishlist, kunci |
| ⚙ Pengaturan | semua yang bisa diatur, plus alat (save game, ruang disk, koleksi …) |
| 📜 Log | apa yang sedang dilakukan program, file log, batas log |

## Dengan atau tanpa kunci API?

| | tanpa kunci (lokal) | dengan kunci *(disarankan)* |
|---|---|---|
| Penyiapan | tidak ada | kunci gratis, 1 menit |
| Profil privat | berfungsi | *Detail game* harus publik |
| Waktu bermain | yang disinkronkan di PC ini | waktu bermain cloud yang persis dari semua PC |
| Jumlah pencapaian | hanya game yang ada di cache Steam | setiap game, sekaligus |
| Idle / membuka pencapaian | sama | sama |

**Mendapatkan kunci:** buka <https://steamcommunity.com/dev/apikey>, masuk, ketik `localhost` sebagai domain, centang kotaknya, klik **Register**. Salin kunci 32 karakter ke *Pengaturan → Kunci API*, klik **Simpan**. SteamID64-mu yang 17 digit terisi sendiri.

> 🔐 Perlakukan kunci ini seperti kata sandi: jangan pernah mempostingnya di chat atau tangkapan layar.

## Pengaturan awal yang bagus

- **Target waktu bermain:** berapa jam yang harus dicapai setiap game (misalnya 26). Game yang sudah di atasnya dilewati.
- **Game sekaligus:** sampai 30 (Steam mengizinkan 32 per akun; program menyisakan 2 untukmu).
- **Daftar pengecualian:** biarkan game dengan anti-cheat di dalamnya.

Rincian setiap kolom: [Referensi pengaturan](id-Settings-Reference).

## Simpul hidup di ikhtisar (4.0.0)

- **Sekali lihat langsung tahu apa yang berjalan:** setiap game yang berjalan adalah titik cahaya yang menyusuri kawat baja, oranye untuk jam main dan biru untuk pencapaian. Titik hijau ikut bergerak selama paket gratis ditambahkan. Selama ada yang berjalan, simpulnya sendiri berayun di ruang; jika tidak ada, ia diam seperti baja dingin dan tidak memakai daya komputasi.
- **Kabar baru sebagai cahaya:** setiap pencapaian baru mengirim cincin cahaya biru melewati seluruh simpul, setiap paket gratis baru cincin hijau.
- **Terserah kamu:** di setelan bagian “Desain”, simpul bisa bergerak, diam, atau dimatikan. Di jendela kecil ia pindah ke kotak “Sedang berjalan”, jadi daftar tidak kehilangan satu baris pun.

## Jendela baru berjalan mulus (2.0.7)

- **Desain dan halaman:** desain baru tidak lagi membekukan jendela. Yang kamu lihat langsung berubah, sisanya menyusul. Halaman dan menu terbuka tanpa animasi lambat, dan kelompok pengaturan yang besar tersusun sedikit demi sedikit.
- **Cahaya berjalan:** komet yang lambat sekarang meluncur merata, tidak lagi tersendat-sendat.
- **Daftar:** semua game yang berjalan berwarna hijau. Klik di ruang kosong menghapus tandanya, dan tanda tetap pada game-nya saat daftar memanjang atau memendek. Enter membuka game yang ditandai, menu game mengatakan kalau sebuah lisensi tidak ada, dan penyalinan AppID dikonfirmasi.
