# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **Bagaimana aplikasi ini dibuat**
>
> Semua kodenya ditulis oleh AI (Claude). Aku sendiri tidak menulis satu baris pun. Ide, fitur, dan desainnya dariku.
>
> Aku tidak bisa memprogram, tapi aku sangat menikmati mengembangkan dan menguji aplikasi ini.
>
> Kenapa aplikasi ini ada? Banyak alat serupa kebanyakan berupa teks, terminal, dan file konfigurasi. Aku ingin tampilan sungguhan yang bisa dimengerti siapa saja, dengan kendali dari HP dan semua ekstranya.
>
> **Bantuanmu sangat diterima!** Menemukan bug, punya ide, atau tahu kata-kata yang lebih tepat? AI juga yang menulis terjemahannya, jadi koreksi dalam bahasamu sangat membantu. Beri tahu aku di [server Discord](https://discord.gg/tMVYPW7TgJ) atau lewat salah satu cara di [Bantuan dan kontak](SUPPORT.md). Aku senang dengan dukungan sekecil apa pun.
>
> **🐞 [Laporkan bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [Usulkan ide](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [Perbaiki terjemahan](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [Mulai diskusi](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-22-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · **Bahasa Indonesia** · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)
>
> ℹ️ Ini adalah terjemahan. Yang berlaku adalah versi bahasa Inggris.

Kotak peralatan desktop serbaguna dengan tampilan grafis untuk pustaka Steam **milikmu sendiri**: mengumpulkan waktu bermain, membuka pencapaian dengan kecepatan dan urutan pilihanmu (opsional, mati secara bawaan), mengklaim paket Steam gratis di latar belakang, dan menawarkan banyak bantuan Steam lainnya – tanpa benar-benar meluncurkan game, tanpa terminal, dan tanpa mengedit file konfigurasi secara manual. Ini satu program untuk Windows, macOS (Apple Silicon), dan Linux, ditambah remote HP opsional (Android/iOS).

> ✅ **Rilis saat ini: [GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)** untuk Windows (x64 & ARM64), macOS (Apple Silicon), Linux (x86_64 & ARM64), Android, dan iPhone.

<!-- tour:start -->
## 📸 Lihat ke dalam

<a href="../../../docs/screenshots/id/playtime.webp"><img src="../../../docs/screenshots/id/playtime.webp" alt="Waktu bermain" width="100%"></a>

**Waktu bermain:** Sampai 30 game berjalan sekaligus. Baris hijau sedang berjalan, batangnya menunjukkan seberapa jauh masing-masing dari targetnya, dan kotak di atas memberi tahu kapan semuanya selesai.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/id/achievements.webp"><img src="../../../docs/screenshots/id/achievements.webp" alt="Pencapaian" width="100%"></a><br>
<b>Pencapaian</b><br>
Lihat berapa pencapaian yang masih tersisa di setiap game. Pembukaan mati secara bawaan; kamu yang mengatur kecepatan dan urutannya.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/id/free-packages.webp"><img src="../../../docs/screenshots/id/free-packages.webp" alt="Free Packages" width="100%"></a><br>
<b>Free Packages</b><br>
Mencari paket Steam gratis dan mengklaimnya di latar belakang, dalam batas Steam. Filter di sebelah kanan menentukan apa yang kamu dapat.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/id/statistics.webp"><img src="../../../docs/screenshots/id/statistics.webp" alt="Statistik" width="100%"></a><br>
<b>Statistik</b><br>
Total waktu bermainmu dengan hitung mundur ke tonggak berikutnya, peringkatmu, dan tanggal kamu seharusnya mencapainya.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/id/designs.webp"><img src="../../../docs/screenshots/id/designs.webp" alt="Desain" width="100%"></a><br>
<b>Desain</b><br>
Sepuluh desain siap pakai atau warnamu sendiri. Satu klik cukup, jendelanya langsung berubah.
</td>
</tr>
</table>

<sub>Klik gambar untuk melihatnya besar. Game dan angka di gambar hanya karangan.</sub>
<!-- tour:end -->

## Satu program untuk PC

Steam Idle Automation adalah **satu program** untuk Windows, macOS, dan Linux, dengan jendela yang sama di mana-mana.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Catatan perubahan | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

Hanya dua file pembaruan `…-Python-Tkinter-…-Update.zip` yang masih memuat nama lama, supaya versi sampai 2.7.0 menemukan pembaruannya. Tkinter sendiri sudah tidak ada sejak 2.2.8.

**🧩 Satu Setup per sistem:** Windows `…-Windows-Setup.exe` (dengan animasi, memilih x64 atau ARM64 sendiri), Linux `…-Linux-Setup.run` (dengan animasi, memilih x86_64 atau ARM64 sendiri, mulai dengan `sh <file>`), dan macOS `…-macOS-Setup.dmg`. Semua file satuan dari tabel di atas (Setup, Portable, paket) ada di `…-All-Files.zip` di halaman rilis.

**🎒 Portabel di Linux & Mac:** `…-linux-x86_64-Portable.AppImage` (atau `-arm64-`) adalah SATU file – jadikan bisa dijalankan (`chmod +x`, atau *Properti → Izinkan dijalankan*) dan klik dua kali, tidak ada yang perlu dipasang. Di Mac, ekstrak `…-macos-arm64-Portable.zip` dan mulai `SteamIdleAutomation.app` (pertama kali: klik kanan → **Buka**, karena tidak ditandatangani Apple).

Program mencari pembaruan sendiri. Sejak 1.2.5 program memperbarui dirinya dalam hitungan detik tanpa Setup: ia mengunduh `…-Update.zip` di latar belakang, dan **⟳ Perbarui sekarang** memasangnya sementara game yang berjalan tetap berjalan.

**Program Flutter untuk PC sudah berakhir:** Versi terakhirnya adalah v2.2.8 dan tetap tersedia di [halamannya sendiri](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Salinan yang terpasang tetap berfungsi tetapi tidak mendapat pembaruan lagi. Pengaturan dan kemajuan dipakai bersama: pasang program dari rilis ini dan lanjutkan. Aplikasi HP tetap ada dan hadir di setiap rilis.

## Yang dilakukannya

- Memuat pustaka Steam lengkapmu dari Steam Web API (`IPlayerService/GetOwnedGames`) dan dari cache klien Steam lokal (`appinfo.vdf`, `packageinfo.vdf`, `localconfig.vdf`) – termasuk lisensi gratis yang belum atau jarang dimainkan, aplikasi, dan alat yang dilewatkan Web API.
- Memulai satu proses latar belakang tak terlihat per game. Proses itu mendaftar ke Steam dengan AppID game lewat pustaka Steamworks asli (`steam_api64.dll` di Windows, `libsteam_api.dylib` di macOS ARM64, `libsteam_api.so` di Linux lewat `ctypes`), jadi Steam menampilkan game sebagai "sedang berjalan" dan menghitung waktu bermain.
- **Opsional:** membuka pencapaian sebuah game (**mati secara bawaan**) – jumlah maksimum per game dan jeda dalam detik antarpembukaan bisa diatur.
- Menjalankan setiap game selama waktu yang bisa diatur (bawaan: 12 jam), lalu menutupnya dengan rapi.
- Sampai 30 game pada saat yang sama (batas Steam adalah 32), bisa diatur.
- Melewati game yang sudah selesai (kemajuan disimpan, jadi kamu bisa berhenti dan melanjutkan nanti), game di atas batas waktu bermain, dan daftar pengecualian (bawaannya game multipemain/anti-cheat seperti CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege, dan GTA V).
- **🎁 Free Packages:** Mencari paket Steam gratis dengan filter terperinci (**SEMUA paket**, **Semua tanpa Demo**, **Tanpa Demo + Pencapaian**, filter jenis/fitur sendiri, atau daftar SubID **SteamDB** yang ditempel), mengklaim di latar belakang sambil menghitung batas aktivasi Steam (sekitar 30 per 90 menit, bisa diatur) (tidak pernah berhenti seperti tab browser), dan langsung menyerahkan setiap game baru ke daftar Waktu bermain dan Pencapaian (keduanya kamu mulai sendiri di tabnya).
- Otomatis membersihkan folder kosong `steamapps/shadercache/<appid>` dan kunci registry yatim yang dibuat Steam untuk game yang tidak terpasang (tanpa pernah menyentuh game yang benar-benar terpasang), ditambah tombol sekali klik **Bersihkan sisa Steam sekarang** dan **Mulai ulang Steam** di Pengaturan.
- Jendela log langsung, baris status, pengaturan disimpan di `config.json`, mulai lewat `start.bat` (Windows) atau `./start.sh` (macOS / Linux).

## Yang dibutuhkan

- **Windows 10/11 (64-bit, x64 atau ARM64)**, **macOS 14+ (Apple Silicon ARM64)**, atau **Linux (`x86_64` — termasuk Steam Deck/SteamOS — atau `arm64`)**
- Klien Steam, berjalan dan sudah masuk *(diperlukan untuk idle dan membuka pencapaian; Free Packages & fitur Web API juga berfungsi tanpa klien Steam lokal; kata sandi Steam / kode Steam Guard-mu tidak pernah dibutuhkan aplikasi)*
- *(Opsional, disarankan untuk ketepatan tertinggi)* Kunci Steam Web API dan SteamID64-mu – lihat perbandingan di bawah
- *(Hanya kalau menjalankan dari kode sumber, bukan dari paket installer)* [Python 3.10 atau lebih baru](https://www.python.org/downloads/); `start.bat` / `start.sh` memasang sendiri pustaka jendelanya (Qt)
- Pustaka Steamworks asli (`steam_api64.dll` / Universal2 `libsteam_api.dylib` / `libsteam_api.so`) ditemukan **otomatis** di game Steam yang terpasang (kalau perlu kamu tetap bisa menyalinnya sendiri ke folder datamu; pustaka ini **tidak** disertakan di repositori ini karena milik Valve)

## Mode lokal (tanpa kunci API) vs. kunci Steam Web API

| Aspek | ⚡ Klien Steam lokal (tanpa kunci API) | ✔ Kunci Steam Web API + cache lokal *(disarankan)* |
|---|---|---|
| **Persiapan** | Tanpa persiapan – langsung mulai, akun dikenali otomatis dari `loginusers.vdf` | Kunci API gratis dari <https://steamcommunity.com/dev/apikey> (akun tanpa pembatasan) |
| **Profil Steam pribadi** | ✅ Berfungsi juga dengan Detail game pribadi | ❌ Butuh *Detail game → Publik* |
| **Kelengkapan pustaka** | Semua game milik sendiri/gratis, aplikasi & alat yang ada di cache lokal (`packageinfo.vdf` / `appinfo.vdf`) | Web API lengkap + cache lokal digabung (tidak ada yang terlewat) |
| **Ketepatan waktu bermain** | Waktu bermain lokal yang tersinkron di **PC ini** (`localconfig.vdf`) | ✅ **Waktu bermain cloud** yang tepat dari semua PC / Steam Deck |
| **Jumlah pencapaian sejak awal** | Hanya game yang sudah ada di cache `appcache/stats/*.bin` (yang lain menampilkan `?` sampai dijalankan) | ✅ `terbuka / total` yang tepat untuk **setiap** game sejak awal (~3 dtk), otomatis melewati game 100 % |
| **Idle & pembukaan** | ✅ 100 % sama (lewat klien Steam yang berjalan + `steam_api64.dll`) | ✅ 100 % sama (lewat klien Steam yang berjalan + `steam_api64.dll`) |

## Pemasangan (langkah demi langkah)

1. **Unduh:** Buka [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) dan pilih paket untuk sistemmu:

| Platform | Unduhan siap pakai | Catatan |
|---|---|---|
| **Windows (x64)** | `SteamIdleAutomation-v…-Setup.exe` *(installer)* atau `…-Portable.exe` *(satu file)* | Installer, atau satu file tanpa pemasangan |
| **Windows ARM64 (mis. Snapdragon X)** | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | Jendela ARM64 natif. Proses Steam per game tetap x64 (Valve hanya menyediakan `steam_api64.dll` untuk x64) dan berjalan di emulasi x64 Windows, seperti Steam sendiri. |
| **macOS Apple Silicon (ARM64)** | `SteamIdleAutomation-v…-macos-arm64.dmg` | Seret `.app` ke *Applications*. Peluncuran pertama (ditandatangani ad hoc): klik kanan → **Buka** atau jalankan `xattr -cr /Applications/SteamIdleAutomation.app`. Idle lokal butuh `libsteam_api.dylib` Universal2/ARM64 (Steamworks SDK 1.52+). |
| **Linux (`x86_64` / Steam Deck)** | `SteamIdleAutomation-v…-linux-amd64.deb` atau `…-linux-x86_64.tar.gz` *(termasuk `install.sh`)* | Pasang `.deb` lewat `sudo apt install ./SteamIdleAutomation-…deb`, atau ekstrak `.tar.gz` dan jalankan `./install.sh` (tanpa `sudo`). Mendukung Steam natif, Flatpak & Snap. |
| **Linux (`arm64`)** | `SteamIdleAutomation-v…-linux-arm64.deb` atau `…-linux-arm64.tar.gz` *(termasuk `install.sh`)* | Tampilan lengkap, Free Packages & Web API natif di Linux ARM64 |
| **Kode sumber (semua OS)** | `steam-idle-automation-….zip` | Ekstrak dan jalankan `start.bat` (Windows) atau `./start.sh` (macOS / Linux) |

   *(Secara bawaan semua varian memakai bersama `Documents/Steam Idle Automation` untuk pengaturan dan kemajuan – kamu bisa beralih ke folder portabel lokal, AppData/Application Support/`~/.config` sistem, atau folder sendiri di **Pengaturan**.)*
2. **Langsung mulai (tanpa kunci API):** Pastikan Steam berjalan dan sudah masuk, lalu buka **Steam Idle Automation** – pustaka Steam lokalmu dimuat otomatis.
3. *(Opsional, untuk ketepatan cloud penuh)* **Tambahkan kunci API & SteamID64:** Buka <https://steamcommunity.com/dev/apikey>, masuk, isi `localhost` sebagai nama domain, dan klik **Register**. Masukkan kuncinya di **Pengaturan** (SteamID64 17 digitmu dikenali otomatis dari Steam, atau ada di Steam → **Detail akun**) dan klik **Simpan**.
4. **Jalankan:** Pakai **Tes (2 mnt)** untuk memastikan Steam menampilkan game uji sebagai sedang berjalan, beralih antara **⏱ Waktu bermain** dan **🏆 Pencapaian** sesuai keinginan, dan klik **▶ Mulai**. Jendelanya bisa kamu tutup kapan saja – game yang berjalan berhenti dengan rapi dan peluncuran berikutnya melanjutkan dari tempat terakhir.

## 📱 Remote HP (baru di 0.5.7)

Kendalikan program dari browser HP-mu – tanpa toko aplikasi, tanpa akun, tanpa apa pun di cloud.

1. **Di PC:** *Pengaturan → Remote HP* → aktifkan. Muncul kode QR dan kode penyandingan 8 karakter.
2. **Di HP (Wi-Fi yang sama):** pindai kode QR dengan kamera. Saat pertama kali, Windows bertanya soal firewall – klik *Izinkan akses*.
3. **Seperti aplikasi:** iPhone: *Bagikan → Tambah ke Layar Utama*; Android: *Pasang aplikasi*.

Kamu mendapat ringkasan dengan kemajuan dan sisa waktu, mulai/hentikan untuk ⏱ Waktu bermain, 🏆 Pencapaian, dan 🎁 Free Packages, daftar dengan pencarian, game satuan dengan satu ketukan, jumlah game paralel, log, dan pemberitahuan (game mencapai target, paket ditambahkan, putaran selesai).

- **Di luar rumah:** pasang [Tailscale](https://tailscale.com/) di PC dan HP, lalu pakai alamat yang bertanda *Tailscale* (100.x.x.x).
- **Keamanan:** mati secara bawaan. Setiap permintaan butuh kode penyandingan, 10 kode salah mengunci alamat itu selama satu menit, *Kode baru* memutus semua HP. Pencapaian hanya dimulai setelah konfirmasi di HP.
- **Enkripsi (baru di 0.7.7):** koneksinya HTTPS dengan sertifikat yang dibuat PC sendiri; aplikasi HP memeriksa sidik jarinya dari kode QR, jadi tidak ada yang bisa menguping di tengah atau menyamar sebagai PC. *Sertifikat baru* bisa *tidak pernah*, *setiap program dimulai*, atau *setiap X hari/minggu* – HP yang sudah disandingkan mengambilnya sendiri. Browser memperingatkan sekali per sertifikat (buatan sendiri); itu wajar.
- **Pengembang:** API-nya (dipakai halaman web dan aplikasi HP) dijelaskan di [docs/REMOTE_API.md](../../../docs/REMOTE_API.md).

### 📱 Aplikasi HP untuk Android dan iPhone (baru di 0.6.5)

Aplikasi sungguhan sebagai ganti halaman browser – fitur yang sama, ditambah pemindai QR, beberapa PC, dan pemberitahuan di latar belakang. Aplikasi natif di setiap HP: Kotlin dengan Material 3 Expressive dari Google di Android, SwiftUI dengan Liquid Glass di iPhone (`mobile/`); setiap rilis menyertakannya dengan nomor versi yang sama dengan program PC.

- **Android:** unduh `SteamIdleAutomation-vX.Y.Z-Android.apk` dari rilis, buka, izinkan sekali *Pasang aplikasi tidak dikenal*. Pembaruan dipasang di atas versi lama.
- **iPhone:** unduh `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` dan pasang dengan [Sideloadly](https://sideloadly.io/) dan Apple ID-mu sendiri (gratis). Apple mengizinkan aplikasi seperti itu berjalan 7 hari; Sideloadly memperpanjangnya otomatis selama berjalan di PC.
- **Sandingkan:** di PC aktifkan *Pengaturan → Remote HP*, di aplikasi ketuk *Tambah PC → Pindai kode QR*.
- **Pemberitahuan – langsung dari aplikasi HP (2.3.7):** Aplikasi HP menjaga jalurnya sendiri ke PC, di rumah secara langsung dan di luar rumah lewat kotak suratmu sendiri. Android menampilkan pesan kecil tanpa suara untuk itu, yang bisa kamu sembunyikan. Kamu yang memilih apa yang dilaporkan. Push sungguhan butuh akun pengembang Apple berbayar dan sebuah kunci di kotak surat Cloudflare-mu sendiri. Sampai saat itu iOS yang menentukan kapan aplikasi boleh memeriksa, jadi pesan bisa terlambat.
- **Pesan push ke HP (1.8.8):** sebuah game mencapai targetnya, semuanya selesai, ada yang berhenti, paket gratis baru ditambahkan. Pesannya sekarang juga sampai di luar rumah, tanpa aplikasi HP berjalan. Apple tidak mengizinkan push untuk aplikasi yang dipasang dengan Sideloadly, jadi aplikasi gratis *ntfy* (iPhone dan Android) yang menerima pesannya. Aktifkan, masukkan kanal pribadinya sekali di ntfy, kirim uji coba.

## 🤖 Asisten AI (MCP) (baru di 1.1.0)

Tanyakan idle-mu kepada AI daripada mengeklik daftar: *"Sejauh mana pustakaku?"*, *"10 game mana yang paling dekat selesai?"*, *"Kenapa Free Packages dijeda?"* – dan, kalau kamu mengizinkannya, *"Hentikan waktu bermain"*.

Program ini berbicara **MCP** (Model Context Protocol), standar terbuka yang dimengerti Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio, dan banyak lagi. Satu antarmuka untuk setiap AI – tidak ada yang butuh miliknya sendiri.

1. *Pengaturan → Asisten AI (MCP) → Izinkan asisten AI.*
2. Klik **Hubungkan Claude** → **Buka ekstensi di Claude** dan konfirmasi *Install* di Claude. Aplikasi AI lain: **Aplikasi AI lain…**, pilih, dan salin teks yang ditampilkan.
3. Jendelanya menampilkan tiga lampu; yang ketiga menjadi hijau begitu Claude datang. Tanya Claude: *"Sejauh mana pustaka Steam-ku?"*

- **Selalu (hanya baca):** status ketiga mode dengan sisa waktu · mencari di daftar besar (ribuan game) menurut nama, status, kemajuan, jam, atau pencapaian yang belum terbuka · statistik sebuah daftar · menemukan satu game di mana-mana · log (rahasia disaring) · kejadian (putaran selesai, target tercapai, paket ditambahkan) · panduan ini dalam 22 bahasa.
- **Hanya dengan *Izinkan kendali*:** mulai/hentikan Waktu bermain, Pencapaian, dan Free Packages · muat ulang pustaka · game sekaligus · mulai/hentikan satu game. Pencapaian juga butuh *ya* darimu di obrolan: AI harus bertanya dulu.
- **Mati secara bawaan.** Kendali adalah sakelar kedua yang terpisah (bertanya sekali).
- Hanya mendengarkan di **127.0.0.1** – tidak ada apa pun di jaringanmu atau internet yang bisa menjangkaunya.
- Tidak pernah memberikan kunci Steam Web API, cookie login, kode HP, atau rahasianya. Baris log disaring.
- 📖 [Wiki: Asisten AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Plugin Claude](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Baris perintah & mode server (baru di 1.5.5)

Mulai, hentikan, dan pantau semuanya dengan mengetik perintah, atau biarkan program berjalan tanpa jendela, misalnya di server rumah. Steam harus berjalan di sana dan sudah masuk. Hanya komputer ini dan akun penggunamu yang bisa memakainya.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Image Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` dengan Steam dan jendela browser untuk masuk. Kamu masuk sendiri. Masuk dan idle di dalam kontainer belum diuji dengan akun sungguhan.
- 📖 [Wiki: Baris perintah & mode server](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Command-Line-and-Server)

## Peta jalan

| Versi | Isi | Status |
|---|---|---|
| 0.0.1 | Commit pertama: repositori beserta README-nya | ✅ |
| 0.0.2 | Kerangka proyek, lisensi, dokumentasi, terjemahan | ✅ |
| 0.0.3 | Perbaikan: workflow rilis untuk repositori SHA-256 | ✅ |
| 0.0.4 | Worker latar belakang (`steam_api64.dll` lewat `ctypes`, beberapa versi SDK, pencapaian opsional) | ✅ |
| 0.0.5 | Antarmuka Tkinter, pemuatan pustaka, filter, antrean, file kemajuan, `start.bat` | ✅ |
| 0.0.6 | Antarmuka gelap modern dengan ringkasan langsung: game yang berjalan, sisa waktu, bilah kemajuan | ✅ |
| 0.0.7 | Target waktu bermain: setiap game hanya berjalan sampai sedikit melewati target, yang terpendek dulu | ✅ |
| 0.0.8 | Mode “Hanya pencapaian”: buka pencapaian tanpa mengumpulkan waktu bermain | ✅ |
| 0.0.9 | Seluruh pustaka: lisensi gratis, aplikasi/alat yang terpasang, AppID sendiri, filter, kemajuan seluruh pustaka | ✅ |
| 0.1.0 | Pustaka Steam lokal yang lengkap (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), `steam_api64.dll` dicari otomatis, `.exe` Portable & Installer | ✅ |
| 0.1.1 | Perbaikan: tes singkat rilis Windows di GitHub Actions | ✅ |
| 0.1.2 | Perbaikan: pencapaian dengan DLL Steam SDK 1.35–1.49 (lewat ISteamClient) | ✅ |
| 0.1.3 | Tempo pencapaian (paling banyak per game + jeda dalam detik) & folder data bersama yang bisa dipilih (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Ringkasan pencapaian yang lengkap (`unlocked / total`, bilah kemajuan, game tersisa & selesai, pembaruan langsung) | ✅ |
| 0.1.5 | Tombol Mulai yang tahu mode saat ini, pratinjau tempo pencapaian | ✅ |
| 0.1.6 | Jumlah sekaligus tersendiri untuk Pencapaian (`Games at once`, bawaan 1), terpisah dari idle waktu bermain | ✅ |
| 0.1.7 | Kunci API opsional (mode lokal instan lewat klien Steam + perbandingan kelebihan/kekurangan, mode hibrida tetap aktif) | ✅ |
| 0.1.8 | Pembersihan otomatis sisa Steam (cache shader kosong & registry terbengkalai dari game yang tidak terpasang), petunjuk di antarmuka & mulai ulang Steam sekali klik | ✅ |
| 0.1.9 | **🎁 Free Packages & rangkaian otomatis:** Pencarian & filter paket gratis yang rinci (SEMUA / tanpa demo / pencapaian / impor SteamDB) → Klaim (putaran latar belakang 50/jam) → Muat ulang → Pencapaian → Waktu bermain | ✅ |
| 0.2.0 | **🎁 Ringkasan langsung Free Packages & urutan pencapaian terbanyak dulu:** Tabel langsung 6 kolom berwarna, peringkat `🏆 Most Achievements first`, perbaikan sesi CookieJar, `✔ Test session`, dan pengenalan masa jeda 50/jam yang andal | ✅ |
| 0.2.1 | **🎁 Free Packages di bawah Ringkasan, pengaturan yang rapi & tes masa jeda otomatis:** Tampilan Free Packages yang ringkas di dalam Ringkasan (`⏱` / `🏆` / `🎁`), pengaturan sesi & rangkaian pindah ke Pengaturan, tes masa jeda otomatis 60 dtk yang bisa diatur & mulai ulang dari depan tanpa kehilangan apa pun | ✅ |
| 0.2.2 | **32 tempat bersama, Mulai/Berhenti terpisah, `0 = off` / mode tanpa akhir & aliran langsung SEMUA Free Packages + cache:** Waktu bermain / Pencapaian / Free Packages berjalan mandiri dengan peringatan `32/32`, kotak centang pencapaian lama di Ekstra dihapus, aliran waktu nyata & cache `free_cache.json` untuk SEMUA paket gratis tanpa batas `x/50` | ✅ |
| 0.2.3 | **ETA yang belajar di ketiga mode (`eta_stats.json`):** Lama & waktu selesai untuk Waktu bermain, Pencapaian & Free Packages (mempelajari ritme beberapa hari dan makin lama makin tepat) + sisa waktu pindaian langsung | ✅ |
| 0.2.4 | **Tabel tervirtualisasi untuk seluruh katalog (`VirtualTable`, 60 FPS untuk 66.000+ baris):** Batas 450 baris dihapus, jadi setiap paket gratis yang dimuat bisa digulir, dengan kolom peringkat `#` & penunjuk baris langsung (`Rows 1–18 of 66,122`), ditambah tabel Waktu bermain/Pencapaian tervirtualisasi & pencarian `packageinfo.vdf` lewat cache | ✅ |
| 0.2.5 | **Penyegaran otomatis (saat mulai & selama berjalan) + mode siaga:** Selalu memuat ulang pustaka saat mulai, secara berkala selama berjalan (bisa diatur, bawaan 3 mnt), dan otomatis saat Free Packages mengklaim game baru – setelah selesai, Waktu bermain/Pencapaian tetap **⏸ Siaga** menunggu game baru sampai dihentikan secara manual | ✅ |
| 0.2.6 | **Pemindai Free Packages 100 % yang tahan banting:** Menunggu `HTTP 429` dengan sabar, dengan hitung mundur langsung & tempo yang menyesuaikan, mencoba lagi otomatis pada `5xx` / waktu habis / `IncompleteRead` & halaman kosong di tengah katalog, sehingga pindaian 10.000–66.000+ entri berjalan sampai 100 % tanpa berhenti di tengah jalan | ✅ |
| 0.2.7 | **Sorotan baris + klik dua kali ke Steam, perbaikan UTF-8 worker & pindaian 100 % yang pasti:** Klik menyorot seluruh baris, klik dua kali (`Enter`) membuka halaman toko Steam-nya; crash `cp1252` pada worker karena nama pencapaian Unicode diperbaiki; pindaian katalog `Released_DESC` yang pasti (tanpa ~30 % duplikat) + peringatan sesi kedaluwarsa yang tidak menghalangi | ✅ |
| 0.2.8 | **Login lewat browser mini Steam bawaan & pembaruan sesi otomatis tiap 24 jam (`steam_login.py`):** Jendela `🌐 Steam Login` sekali klik (Edge/Chrome/Brave) membaca & memeriksa `sessionid` + `steamLoginSecure` secara otomatis tanpa DevTools F12, ditambah pembaruan cookie 24 jam diam-diam di latar belakang kalau "Ingat saya" aktif | ✅ |
| 0.2.9 | **Perbaikan browser mini dengan Edge di Windows 11:** Memperbaiki pembatalan terlalu dini akibat Edge memulai ulang dirinya (`--edge-skip-compat-layer-relaunch`), memantau browser lewat CDP, menutup dengan bersih lewat `Browser.close` tanpa proses yatim, dan mengarahkan ke beranda toko Steam, bukan `/account/licenses/` | ✅ |
| 0.3.0 | **Log debug berkelanjutan yang bisa diatur (`debug_log.py`):** 3 tingkat (**Mati** / **Hanya yang penting** / **Semuanya**, jejak lengkap termasuk `worker --debug`, HTTP/CDP/pool/crash) dalam satu `steam_idle.log` berkelanjutan dengan baris kosong di setiap mulai ulang, rahasia disamarkan otomatis & bilah alat cepat di tab **📜 Log** | ✅ |
| 0.3.1 | **Lewati otomatis setelah 3× yang aman terhadap masa jeda & daftar terlewati yang bisa diklik:** Melewati otomatis Free Packages yang tidak bisa diklaim / terkunci wilayah setelah 3 penolakan yang dipastikan bukan masa jeda, menyimpan alasan persisnya di `claimed_free.json`, dan membuat **`X skipped ↗`** di bawah **Ditambahkan** bisa diklik, dengan filter kategori, pencarian, tautan toko Steam & **↻ Coba lagi** | ✅ |
| 0.3.2 | **Bilah gulir yang selalu terlihat, lebih besar, dan kontras:** Tinggi pegangan minimal 10 % (`virtual_table.py`), jadi daftar 25.000–100.000+ baris tidak pernah menciutkannya sampai 1 px, gaya Steam biru baja permanen ~19 px dengan garis pegangan, tidak pernah terpotong, dan juga menggantikan bilah gulir tab Log yang suka bersembunyi | ✅ |
| 0.3.3 | **Menu klik kanan untuk melewati Free Packages secara manual:** Klik kanan baris paket mana pun untuk melewati (atau membatalkannya), membuka halaman Steam-nya, atau menyalin AppID/SubID – langsung berlaku bahkan selama masa jeda dan muncul di **👤 Dilewati manual** dalam dialog **`X skipped ↗`** | ✅ |
| 0.3.4 | **Tes acak dari seluruh katalog melawan 3+ paket terkunci berturut-turut:** Sebelum menyatakan masa jeda pada 3× `HTTP 500` berturut-turut, sampai 2 paket acak baru dari seluruh katalog dites – tidak macet lagi bahkan dengan 10+ game terkunci wilayah di paling atas (tes masa jeda juga diacak) | ✅ |
| 0.3.5 | **Tes acak yang gagal dirapikan & warna tabel lebih jelas:** Tes acak yang gagal langsung kembali ke `"waiting"` di tempat asalnya (tidak ada baris hijau yang tersangkut); kuning hangat untuk permintaan yang sedang berjalan, hijau hanya untuk paket yang sudah ditambahkan | ✅ |
| 0.3.6 | **Urutan pencapaian yang bisa dipilih (7 mode + acak ulang langsung):** Daftar pilihan di **🏆 Pencapaian** & Pengaturan (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`) dengan pengurutan ulang antrean secara langsung | ✅ |
| 0.3.7 | **Tabel Pencapaian sama 1:1 dengan antrean & antre lagi lewat klik kanan:** Judul yang sudah diperiksa dengan pencapaian yang dilindungi server berada rapi di `✔ checked (protected)` di bawah game yang benar-benar tersisa, dengan klik kanan **↻ Periksa ulang pencapaian** | ✅ |
| 0.3.8 | **Rilis stabil lintas platform (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64):** Steamworks lengkap untuk macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 & `libsteam_api.so` ELF64), folder Steam (termasuk Flatpak/Snap), antarmuka yang dirapikan, paket `.dmg` / `.tar.gz` / `.deb` & rangkaian CI/rilis di 4 sistem | ✅ |
| 0.3.9 | **Bilah judul Windows gelap, daftar pilihan rapi & mulai/klaim satu entri lewat klik kanan:** Bilah judul Windows 10/11 tetap gelap juga tanpa fokus, tidak ada lagi sorotan biru yang menempel, dan mulai & klaim satu game/paket lewat klik kanan di ketiga mode (**⏱ Waktu bermain**, **🏆 Pencapaian**, **🎁 Free Packages**) | ✅ |
| 0.4.0 | Free Packages langsung mendorong game baru ke Waktu bermain dan Pencapaian | ✅ |
| 0.4.1 | Perbaikan: menutup jendela yang dimaksimalkan tidak lagi ikut mengklik jendela di belakangnya | ✅ |
| 0.4.2 | Edisi baru: aplikasi desktop native Flutter/Dart | ✅ |
| 0.4.3 | Edisi Flutter: semua fungsi aplikasi Python, ditambah tes regresi | ✅ |
| 0.4.4 | Edisi Flutter: semua pengaturan, cache sampul, log debug lengkap, dan installer Windows | ✅ |
| 0.4.5 | Free Packages: statistik langsung, pengaturan pindaian langsung di tempat, 8 urutan | ✅ |
| 0.4.6 | Daftar Free Packages diperbaiki: pencapaian, pengurutan, alasan jeda, nama, AppID, dan pilihan | ✅ |
| 0.4.7 | Flutter: pengaturan yang tadinya hanya disimpan sekarang benar-benar bekerja, pertanyaan pengaman, "Tampilkan daftar" dan "Tes sesi" | ✅ |
| 0.4.8 | Flutter: menu klik kanan, daftar terlewati lengkap, penjelasan, folder data sendiri, urutan pindaian toko | ✅ |
| 0.4.9 | Aplikasi Flutter dalam bahasa Inggris dan Jerman dengan sakelar bahasa | ✅ |
| 0.5.0 | Aplikasi Python: urutan daftar Free Packages, tab status, dan kotak yang bisa diklik | ✅ |
| 0.5.1 | Game yang ditolak Steam dilewati selama putaran Pencapaian | ✅ |
| 0.5.2 | Installer terpisah untuk Python dan Flutter, label versi yang benar | ✅ |
| 0.5.3 | Python/Tkinter dan Flutter/Dart menjadi dua program terpisah | ✅ |
| 0.5.4 | Seluruh pustaka ditemukan lagi (cache appinfo Steam yang baru dan terbagi) | ✅ |
| 0.5.5 | Urutan waktu bermain (sisa waktu paling sedikit dulu) dan berhenti di target dengan andal | ✅ |
| 0.5.6 | Satu daftar dalam urutan mulai, tab Pencapaian, Flutter Portable sebagai satu EXE | ✅ |
| 0.5.7 | 📱 Remote HP untuk kedua program | ✅ |
| 0.5.8 | Setup gabungan untuk kedua program; setiap Setup sekaligus menjadi pembaru | ✅ |
| 0.5.9 | Kotak pencarian di setiap kolom tabel | ✅ |
| 0.6.0 | Batas lisensi gratis Steam yang sebenarnya, perbaikan HTTP 403, semua 84 kode hasil | ✅ |
| 0.6.1 | Versi portable untuk Linux (AppImage) dan macOS (ZIP) | ✅ |
| 0.6.2 | Game yang dimiliki dari akun Steam, pemeriksaan sebelum klaim, filter abaikan/wishlist | ✅ |
| 0.6.3 | Pencapaian yang terlindungi dilewati, perlindungan pengembalian dana | ✅ |
| 0.6.4 | Cookie login Steam disimpan di Windows Credential Manager | ✅ |
| 0.6.5 | 📱 Aplikasi HP untuk Android dan iPhone | ✅ |
| 0.6.6 | Free Packages: hanya pembagian gratis, demo benar-benar mati | ✅ |
| 0.6.7 | Tampilan pencapaian untuk setiap game: buka atau kunci pencapaian satu per satu | ✅ |
| 0.6.8 | Pembukaan pencapaian yang alami: yang paling umum dulu, jeda acak | ✅ |
| 0.6.9 | Mode penjaga: mengklaim pembagian gratis berbatas waktu secara otomatis | ✅ |
| 0.7.0 | Bersihkan lisensi gratis | ✅ |
| 0.7.1 | Kumpulkan kartu trading | ✅ |
| 0.7.2 | Idle dijeda selama kamu bermain sendiri | ✅ |
| 0.7.3 | Memakai steamclient64.dll milik Steam sendiri | ✅ |
| 0.7.4 | Tukarkan banyak kunci Steam sekaligus | ✅ |
| 0.7.5 | Wishlist dan alarm diskon | ✅ |
| 0.7.6 | Ruang disk dan pemasangan | ✅ |
| 0.7.7 | Remote HP terenkripsi (TLS dengan pinning sertifikat) | ✅ |
| 0.7.8 | Pengelola save game | ✅ |
| 0.7.9 | Game yang berjalan tidak lagi menampilkan putaran saat ini dua kali | ✅ |
| 0.8.0 | Perapian pustaka opsional, pembersihan lisensi gratis yang lebih pintar | ✅ |
| 0.8.1 | Perkiraan sisa waktu bertahap yang lebih pintar dan mempelajari ritmemu | ✅ |
| 0.8.2 | Sertifikat dari pustaka kode yang teruji (tanpa kriptografi buatan sendiri) | ✅ |
| 0.8.3 | Target idle "harga per jam" | ✅ |
| 0.8.4 | Pembaruan yang diverifikasi, remote HP yang lebih aman, pindaian kode ditinjau | ✅ |
| 0.8.5 | Dasbor statistik dengan nilai akun | ✅ |
| 0.8.6 | Standar komunitas, templat, dan wiki dalam 17 bahasa | ✅ |
| 0.8.7 | Wiki lengkap: 12 halaman dalam 17 bahasa | ✅ |
| 0.8.8 | Wiki ditarik kembali untuk sementara | ✅ |
| 0.8.9 | Free Packages tetap lanjut setelah internet terputus | ✅ |
| 0.9.0 | Wiki lengkap: 12 halaman dalam 17 bahasa | ✅ |
| 0.9.1 | Mulai otomatis bersama PC, lanjut setelah mulai ulang, alarm offline di HP | ✅ |
| 0.9.2 | DLC dan mod tanpa game dasarnya dikenali | ✅ |
| 0.9.3 | Game dasar gratis dulu, game berbayar dilewati, "Coba lagi yang dilewati" diperbaiki | ✅ |
| 0.9.4 | Coba lagi pencapaian yang terlindungi, dialog muat ulang Free Packages | ✅ |
| 0.9.5 | Cache Free Packages disimpan agar mudah dibaca (satu entri per baris) | ✅ |
| 0.9.6 | Coba lagi pencapaian yang terlindungi lewat menu di tabnya sendiri | ✅ |
| 0.9.7 | Penghitung yang jujur saat mencari, dialog terbuka di atas jendela aplikasi | ✅ |
| 0.9.8 | Alasan yang jelas untuk setiap halaman toko tanpa lisensi gratis | ✅ |
| 0.9.9 | Setup menutup program yang berjalan lebih dulu, mempertahankan pintasan desktop, tampilan Design Alpha | ✅ |
| 1.0.0 | Early Access dikenali, Steam yang memutuskan soal batas aktivasi | ✅ |
| 1.0.1 | Setup Design Alpha menampilkan daftar langsung file yang disalin | ✅ |
| 1.0.2 | Penyimpanan tahan crash di kedua aplikasi, gerbang rilis | ✅ |
| 1.0.3 | Paket diklaim dalam urutan yang ditampilkan daftar | ✅ |
| 1.0.4 | Setiap rilis dibuat persis dari commit yang memulainya | ✅ |
| 1.0.5 | Tidak ada lagi "sesi kedaluwarsa" palsu saat batas Steam tercapai | ✅ |
| 1.0.6 | Halaman pengaturan dalam sampai tiga kolom di layar lebar | ✅ |
| 1.0.7 | Total sisa waktu untuk ketiga mode | ✅ |
| 1.0.8 | Target gabungan, ubah target langsung selama putaran berjalan | ✅ |
| 1.0.9 | Jumlah pencapaian seperti di profil Steam (bisa dimatikan) | ✅ |
| 1.1.0 | 🤖 Asisten AI (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … bisa membaca dan (opsional) mengendalikan program | ✅ |
| 1.1.1 | "Hubungkan Claude Desktop" menemukan folder data Claude yang baru | ✅ |
| 1.1.2 | Tetap berjalan di sebelah jam (ikon tray dengan ringkasan), mengingat jendelanya | ✅ |
| 1.1.3 | Pemeriksaan profil Steam dijelaskan di pengaturan dan bisa dimulai dari awal; angka profil diperbaiki | ✅ |
| 1.1.4 | Peta jalan lengkap lagi, setiap rilis menjadi deployment GitHub | ✅ |
| 1.1.5 | .exe Windows dengan bootloader dan detail file sendiri (penerbit Rheinwolf), lebih sedikit alarm palsu Defender | ✅ |
| 1.1.6 | Setiap rilis juga mendapat package-nya; rilis lama dicatat sebagai deployment | ✅ |
| 1.1.7 | Setiap file JSON mudah dibaca dan diurutkan A–Z / 0–∞, entri baru langsung di tempatnya | ✅ |
| 1.1.8 | Unduhan native Windows ARM64 untuk kedua program (worker Steam tetap x64) | ✅ |
| 1.1.9 | Simpan seluruh katalog Steam di cache (perbarui / bangun ulang) dan folder cache sendiri | ✅ |
| 1.2.0 | Katalog mencatat setiap aplikasi (demo, DLC, mod …) dengan detail toko dan jendela statistik | ✅ |
| 1.2.1 | Satu catatan perubahan bersama: perubahan bersama ditulis sekali saja | ✅ |
| 1.2.2 | Penyandingan HP dienkripsi dengan Windows, kode sekali pakai, PC ditemukan lagi, kata sandi TOTP sendiri, layar awal aplikasi | ✅ |
| 1.2.3 | Perbaikan Flutter: mengenkripsi pengaturan lama tidak lagi memblokir config.json | ✅ |
| 1.2.4 | Satu Setup Windows beranimasi untuk kedua program (x64/ARM64), file satuan dalam satu ZIP | ✅ |
| 1.2.5 | Pembaruan dalam hitungan detik tanpa installer: unduhan di latar belakang, satu klik, game yang berjalan tetap lanjut | ✅ |
| 1.2.6 | Program Flutter di Linux dan macOS, masing-masing satu Setup untuk Linux (.run) dan macOS (.dmg) | ✅ |
| 1.2.7 | Login Steam bertahan melewati pembaruan, menutup jendela login tidak lagi membuat tombolnya macet | ✅ |
| 1.2.8 | Pemeriksaan profil Steam kembali mencakup seluruh katalog (jumlah dulu, 429 memperlambat) | ✅ |
| 1.2.9 | steamclient64.dll milik Steam sendiri menjadi bawaan di mana-mana (DLL game = opsi debug) | ✅ |
| 1.3.0 | Setiap deployment menyebut versinya, tidak ada celah lagi | ✅ |
| 1.3.1 | Semua cache dalam satu file SQLite (steam_cache.db), pengelolaan cache di pengaturan | ✅ |
| 1.3.2 | Rilis Windows lengkap dari 1.3.1 (tes Flutter juga di Windows) | ✅ |
| 1.3.3 | Selalu SQLite terbaru di kedua program, versinya ditampilkan di pengelolaan cache | ✅ |
| 1.3.4 | Pengelolaan cache langsung dan benar, cache Free Packages dengan semua jenis | ✅ |
| 1.3.5 | Setup Windows pratinjau untuk setiap pull request (coba sebelum rilis) | ✅ |
| 1.3.6 | Enkripsi AES-256 untuk semua rahasia di setiap sistem + paket pemindahan (Argon2id) | ✅ |
| 1.3.7 | Editor statistik & pencapaian (ubah nilai seperti SAM/SGI, cadangan, 20 opsi) | ✅ |
| 1.3.8 | Jadwal idle: kapan setiap fungsi boleh berjalan (aturan, per fungsi, rentang tanggal) | ✅ |
| 1.3.9 | Lokasi save game di luar Steam Cloud dari basis data Ludusavi | ✅ |
| 1.4.0 | Antarmuka Python dalam 17 bahasa, mengikuti bahasa sistem | ✅ |
| 1.4.1 | Editor save game (JSON/INI/XML/plist/SQLite/registry/hex, cadangan sebelum setiap perubahan, 22 opsi) | ✅ |
| 1.4.2 | Aplikasi iPhone native dengan Liquid Glass (iOS 26), ikon aplikasi baru, 26 opsi desain | ✅ |
| 1.4.3 | Antarmuka Flutter dalam 17 bahasa, mengikuti bahasa sistem | ✅ |
| 1.4.4 | Perbaikan: jendela Python membeku saat "Cari pembaruan" | ✅ |
| 1.4.5 | Perbaikan: Free Packages tidak lagi mencantumkan game yang belum rilis ("Segera hadir") | ✅ |
| 1.4.6 | Cache & katalog Steam di satu tempat, pemeriksaan profil tidak lagi mulai ulang dari pustaka | ✅ |
| 1.4.7 | Tab Save game sendiri: cari di seluruh pustaka, edit, cadangkan, atau buka save game sekali klik; klik kanan → Edit save game | ✅ |
| 1.4.8 | Perbaikan: roda mouse ikut menggulir jendela di belakang dialog | ✅ |
| 1.4.9 | Tab pencarian toko: seluruh katalog Steam, filter, preset, sembunyikan game yang dimiliki | ✅ |
| 1.5.0 | Jendela pembaruan menampilkan perubahan bersama; pembaruan sekali klik untuk pemasangan bagi semua pengguna | ✅ |
| 1.5.1 | Free Packages: filter halus menurut nilai, tag, dan bahasa, playtest, jeda selama kamu bermain | ✅ |
| 1.5.2 | Idle dijeda selama kamu bermain di perangkat lain (misalnya Steam Deck) | ✅ |
| 1.5.3 | Koleksi terisi sendiri menurut aturan (demo, 100 %, genre, tag, nilai …), dengan pratinjau dan cadangan | ✅ |
| 1.5.4 | Tempo pembukaan seperti benar-benar ditamatkan: urutan dan jeda dari persentase dunia atau profil publik seorang teman | ✅ |
| 1.5.5 | Baris perintah dan mode server tanpa jendela, ditambah image Docker dengan Steam | ✅ |
| 1.5.6 | Asisten AI juga di program Flutter; plugin Claude sungguhan di setiap rilis; jendela penghubung dengan lampu | ✅ |
| 1.5.7 | Save game dalam bahasa yang jelas, menu cheat untuk 20 game, mod dari repositori GitHub-nya sendiri (hanya game offline) | ✅ |
| 1.5.8 | Jendela Python baru (Qt) dengan desain, cahaya berjalan, dan guliran mulus; jendela klasik tetap tersedia | ✅ |
| 1.5.9 | Berganti di antara akun Steam-mu sendiri tanpa kata sandi; setiap akun dengan daftar dan pengaturannya sendiri | ✅ |
| 1.6.0 | Satu Setup beranimasi untuk Linux: kedua program, x86_64 dan ARM64 dalam satu file | ✅ |
| 1.6.1 | Kartu trading, inventaris, dan Pasar Komunitas dalam satu jendela: harga, nilai permata, kartu yang kurang, menjual hanya setelah kamu bilang ya | ✅ |
| 1.6.2 | Pembantu acara Steam: apa yang dibagikan gratis saat obral, apa yang masih tersisa, tanggal dan pengingat; antrean penemuan kalau diminta | ✅ |
| 1.6.3 | Kelola tangkapan layar (cadangkan, pulihkan, ekspor, tambahkan) dan file Workshop, termasuk sisa game yang sudah dihapus | ✅ |
| 1.6.4 | Target idle “selama orang butuh untuk menamatkan gamenya” (IGDB atau waktumu sendiri) dengan kolom di pustaka | ✅ |
| 1.6.5 | 100 % tercepat di pustakamu, pencarian panduan untuk setiap pencapaian, grafik pencapaian yang kamu buka dari waktu ke waktu | ✅ |
| 1.6.6 | Pakai tempat pencapaian yang kosong untuk waktu bermain | ✅ |
| 1.6.7 | Program Flutter: langsung bisa dipakai setelah pembaruan, game yang berjalan tetap terlihat, jendela terbuka di monitor yang benar | ✅ |
| 1.6.8 | Gambar game yang kurang dilengkapi dari Steam dan SteamGridDB, gambar di daftar pustaka Python | ✅ |
| 1.6.9 | Keluarga Steam: game pinjaman beserta pemiliknya dan aturan hati-hati untuk meng-idle-nya | ✅ |
| 1.7.0 | Semua fungsi baru diuji bersama: tempat bersama, jendela kecil, dan sisa teks bahasa Jerman diperbaiki | ✅ |
| 1.7.1 | Jendela pembaruan dengan seluruh catatan perubahan dalam bahasamu; rilis yang belum selesai dilewati | ✅ |
| 1.7.2 | Jendela baru: guliran mulus, filter tanpa menunggu, gambar dibaca lebih dulu; game tetap berjalan saat kamu berganti jendela | ✅ |
| 1.7.3 | Setup memperbarui selagi game berjalan | ✅ |
| 1.7.4 | Gambar seluruh toko Steam di muka, kalau mau: ukurannya diukur dulu, bisa dijeda dan dilanjutkan | ✅ |
| 1.7.5 | Game tanpa lisensi dianggap sudah diperiksa, bukan tersisa selamanya | ✅ |
| 1.7.6 | Nomor baris di paling kiri setiap daftar game, hanya sebagai penunjuk selagi menggulir | ✅ |
| 1.7.7 | Pembaruan otomatis: mati, hanya unduh, atau pasang sendiri, dengan waktu pencarianmu sendiri dan tanpa pertanyaan Windows | ✅ |
| 1.7.8 | Gambar toko dimuat lagi setelah Steam memindahkan server gambarnya, dan kesalahan menyebut alasan yang sebenarnya | ✅ |
| 1.7.9 | Jendela baru kini tertata dan ringkas: entri menu sendiri, pengaturan di tengah, zoom untuk daftar dan jendela | ✅ |
| 1.8.0 | Pembaruan otomatis tidak lagi menunggu Free Packages, yang sesudahnya lanjut dari tempatnya semula | ✅ |
| 1.8.1 | Free Packages juga lanjut setelah pembaruan kalau login Steam tidak disimpan | ✅ |
| 1.8.2 | Waktu bermain dihitung satu kali: jam yang benar setelah pembaruan, berhenti, atau jeda | ✅ |
| 1.8.3 | Semua folder dalam satu ringkasan: pindahkan masing-masing ke tempatnya sendiri, disalin dan dibandingkan dengan aman | ✅ |
| 1.8.4 | Paket gratis baru datang langsung dari daftar perubahan Steam dan masuk ke depan antrean | ✅ |
| 1.8.5 | Pembaruan bisa diumumkan lewat push, bukan dicari; waktu pencarian tetap sudah hilang | ✅ |
| 1.8.6 | Setelah pembaruan, jendela kembali dimaksimalkan dan di monitornya, bahkan kalau tadinya diperkecil | ✅ |
| 1.8.7 | Ikon di samping jam ada selama program berjalan | ✅ |
| 1.8.8 | Pesan push ke HP, bahkan saat aplikasi HP ditutup, ditambah alarm kalau PC mendadak diam | ✅ |
| 1.8.9 | Pasar kartu: penawaran beli tertinggi, harga baru untuk jualanmu, membuat dan membuka booster pack, login komunitas diperbaiki | ✅ |
| 1.9.0 | Waktu tamat, Steam Deck, dan ProtonDB di pencarian toko dan aturan koleksi, templat “Dikuasai” dan “Ditinggalkan” | ✅ |
| 1.9.1 | Lencana menunjukkan kartu kurang mana yang ada di stok bot SteamCardExchange, dengan tautan (tidak ada tawaran tukar yang dikirim) | ✅ |
| 1.9.2 | Steam Deck: plugin Decky menampilkan status idle di Mode Game dan memulai atau menghentikan PC | ✅ |
| 1.9.3 | Inventaris sebagai halaman utama: saring, lindungi, dan jual semua yang tidak pernah kamu pakai | ✅ |
| 1.9.4 | Kawat jebakan: aplikasi menyadari sendiri kalau Steam tidak menambah waktu bermain atau menampilkan jam lain | ✅ |
| 1.9.5 | Pemburu peringkat di halaman statistik: total waktu bermain, hitung mundur langsung ke target berikutnya, gelar peringkat sendiri | ✅ |
| 1.9.6 | Laporan setiap pagi di HP-mu: jam, game gratis baru, pencapaian, dan kesalahan sejak kemarin | ✅ |
| 1.9.7 | Satu tombol menghentikan semuanya, tombol kedua juga benar-benar menutup programnya | ✅ |
| 1.9.8 | Kilas balik tahunan: berkas kepegawaian PC-mu dengan jam, giliran kerja, dan surat referensi, hanya dari data yang tercatat | ✅ |
| 1.9.9 | Pemberitahuan kalau kamu sendiri memulai game ke-33; game yang di-idle bisa memberi tempat | ✅ |
| 2.0.0 | Login Steam memperbarui dirinya tepat waktu; kalau tetap berakhir, hanya Free Packages yang menunggu | ✅ |
| 2.0.1 | Pemburu peringkat juga di jendela klasik, satu total waktu bermain di mana-mana, batas Steam dijelaskan dalam bahasamu | ✅ |
| 2.0.2 | Memori jauh lebih sedikit: katalog Steam hanya ada satu kali di RAM, atau hanya bagian aktifnya kalau mau | ✅ |
| 2.0.3 | Masuk ke Steam dari HP: satu ketukan membuka aplikasi Steam, Free Packages lanjut | ✅ |
| 2.0.4 | Program Python mulai lebih cepat: jendela, ringkasan, dan game yang berjalan dulu, sisanya satu per satu | ✅ |
| 2.0.5 | Aplikasi iPhone: setiap kartu dan setiap game membuka halaman, desain iOS 27, Aktivitas Langsung, widget, Siri; halaman yang sama di Android | ✅ |
| 2.0.6 | Aplikasi iPhone sekarang bernama *Idle Remote*, demo tanpa PC, siap untuk TestFlight dan AltStore PAL | ✅ |
| 2.0.7 | Jendela baru program Python yang mulus: desain, halaman, dan daftar langsung bereaksi, game yang berjalan berwarna hijau | ✅ |
| 2.0.8 | Playlist berisi sampai 32 game favorit yang berjalan sampai kamu menghentikannya, dan mode khusus game berbayar | ✅ |
| 2.0.9 | Pencahayaan PC (RGB): keyboard, mouse, dan kipas menampilkan cahaya berjalan dari jendela | ✅ |
| 2.1.0 | Daftar waktu bermain dengan tab Semua, Tersisa, Selesai, dan Dilewati, selalu langsung | ✅ |
| 2.1.1 | Pencarian toko untuk paket game murah dengan harga per game baru, dan game yang ditandai masuk bersama ke keranjang Steam | ✅ |
| 2.1.2 | Steam Ladder di pemburu peringkat: tempatmu di dunia, wilayah, dan negara, dan siapa yang kamu salip berikutnya | ✅ |
| 2.1.3 | Memindahkan folder: bilahnya berjalan terus; popup terbuka di tempat programnya berada; seluruh catatan perubahan tersimpan offline | ✅ |
| 2.1.4 | Satu penyimpanan gambar untuk semua jendela; daftar game, wishlist, inventaris, dan harga langsung ada setelah mulai; semua cache dalam satu tabel | ✅ |
| 2.1.5 | Hubungkan folder data lama setelah Windows baru: dikenali dan digabungkan, tidak ada yang ditimpa | ✅ |
| 2.1.6 | Remote HP di perjalanan tanpa VPN: lewat kotak surat di akun Cloudflare gratis milikmu sendiri; Tailscale tetap jadi opsi dengan bantuan langkah demi langkah | ✅ |
| 2.1.7 | Game yang di-idle memberi tempat sendiri saat kamu memulai game, jadi tetap 32; tidak ada 33 game setelah pembaruan | ✅ |
| 2.1.8 | Pencapaian dihitung satu kali selama putaran; waktu bermain dan baris status mengikuti tampilan yang terbuka; jendela klasik menggambar ulang tanpa tersendat | ✅ |
| 2.1.9 | Katalog paket: setiap paket di Steam ada di basis data cache, dijaga tetap segar oleh daftar perubahan Steam | ✅ |
| 2.2.0 | Jendela catatan perubahan: versi yang belum selesai ditandai, dan setiap versi lama bisa dikembalikan | ✅ |
| 2.2.1 | Tabel di tab Pencapaian: pustaka, paket gratis, dan setiap game di Steam, masing-masing dengan apa yang dihitung profil Steam | ✅ |
| 2.2.2 | Remote HP: daftar alamat mengatakan apa peran Cloudflare dan apakah sudah disiapkan | ✅ |
| 2.2.3 | Remote HP: satu kartu untuk di rumah dan di perjalanan, alamat tetap, dan jalur mana yang sedang dipakai | ✅ |
| 2.2.4 | Aplikasi HP: langsung terbuka dengan PC utama, ringkasannya bisa dimatikan, jalur koneksinya ditampilkan | ✅ |
| 2.2.5 | README baru: lencana, ikon aplikasi, dan gambar | ✅ |
| 2.2.6 | Aplikasi HP: tombol ping dengan milidetik ke PC dan kembali, catatan perubahan dengan mengetuk versi aplikasi | ✅ |
| 2.2.7 | Tempat bersama: game yang paling jauh dari targetnya dijeda, yang hampir selesai tidak lagi menunggu setelah mulai ulang | ✅ |
| 2.2.8 | Satu jendela untuk program PC, yang memakai Qt; jendela klasik dan program Flutter untuk PC mendapat rilis perpisahan | ✅ |
| 2.2.9 | Satu program untuk PC, bagian 1: Program Flutter tidak lagi dibangun | ✅ |
| 2.3.0 | Satu program untuk PC, bagian 2: Kode sumber dihapus | ✅ |
| 2.3.1 | Satu program untuk PC, bagian 3: Sisanya dihapus | ✅ |
| 2.3.2 | Satu program untuk PC: program Flutter tidak lagi disertakan, aplikasi HP tetap ada | ✅ |
| 2.3.3 | Riwayat ping: setiap pengukuran disimpan di PC, dua arah, dan ditampilkan di aplikasi HP | ✅ |
| 2.3.4 | Gambar baru di README: Satu program untuk PC | ✅ |
| 2.3.5 | Pembaruan terlihat jelas: tombol di bilah judul, notifikasi Windows dengan hitung mundur, dan kartu selagi jendelanya tidak tampak | ✅ |
| 2.3.6 | Kesalahan dari pemakaian sehari-hari: file yang sedang dipakai, game yang ditolak Steam, dan login pasar | ✅ |
| 2.3.7 | Notifikasi langsung dari aplikasi HP, tanpa ntfy: seketika di Android, disiapkan untuk iPhone | ✅ |
| 2.3.8 | Inventaris disimpan selamanya: isi, harga, riwayat harga, dan seluruh pasar Steam kalau mau | ✅ |
| 2.3.9 | Jendela tidak lagi membeku saat kamu membuka catatan perubahan | ✅ |
| 2.4.0 | Riwayat setiap item inventaris: berapa yang kamu punya, berapa harganya, dan kapan | ✅ |
| 2.4.1 | Hanya tersisa dua nama: aplikasi desktop dan aplikasi HP | ✅ |
| 2.4.2 | Jendela tidak lagi membeku selagi inventaris dimuat; pasar Steam mengatakan apa yang ditunggunya | ✅ |
| 2.4.3 | Semua pengaturan cache dari seluruh aplikasi berdiri tertata di satu tempat di pengaturan | ✅ |
| 2.4.4 | Riwayat harga setiap item di pasar Steam kalau mau, dan jarak pembaruan terpisah untuk item-mu sendiri dan seluruh pasar | ✅ |
| 2.4.5 | Pencapaian dari DLC yang kurang tidak lagi menahan putaran, dan program menunjukkan DLC mana yang menyimpan sisanya dan berapa harganya | ✅ |
| 2.4.6 | Free Packages mencari DLC gratis dari setiap game dan menambahkannya tepat sesudahnya | ✅ |
| 2.4.7 | Free Packages menghitung dengan benar lagi: tidak ada lagi paket “belum dimuat” yang sebenarnya sudah ada di daftar | ✅ |
| 2.4.8 | Aplikasi HP: log sebagai terminal mini | ✅ |
| 2.4.9 | Pemburu peringkat: bandingkan game berbayar saja, jam langsung di iPhone | ✅ |
| 2.5.0 | Aplikasi Android: dibangun ulang dari nol dengan tampilan Pixel | ✅ |
| 2.5.1 | Internet putus: game tetap berjalan, sesudahnya aplikasi membandingkan dengan Steam, dan papan info di HP menampilkan hasilnya | ✅ |
| 2.5.2 | Aplikasi Android memperbarui dirinya sendiri, tepat di samping catatan perubahan; aplikasi iPhone mengatakan kalau ada versi baru | ✅ |
| 2.5.3 | Lebih jarang macet: Free Packages, inventaris, dan statistik tidak lagi menahan jendela | ✅ |
| 2.5.4 | Tempo membuka pencapaian menurut profil sungguhan: beberapa profil, pratinjau per game, profil sendiri per game, malam yang tenang | ✅ |
| 2.5.5 | Save game dari game yang bukan dari Steam, dan cadangan yang lebih aman untuk save di registry Windows | ✅ |
| 2.5.6 | Mulai kilat: jendela terbuka begitu ringkasannya siap, halaman lain menyusul di saat yang tenang | ✅ |
| 2.5.7 | Kelola HP: daftar semua HP yang disandingkan, hak untuk masing-masing (hanya lihat, kendalikan, admin), keluarkan HP satu per satu | ✅ |
| 2.5.8 | Messenger antara PC dan HP: obrolan pribadi dan grup, terenkripsi ujung ke ujung | ✅ |
| 2.5.9 | Set pencapaian dengan bilah dan targetnya sendiri; membuka secara manual melewati yang tidak terjangkau | ✅ |
| 2.6.0 | Kabar ke Discord, Telegram, Home Assistant, atau alamatmu sendiri, masing-masing dengan pilihan pesan sendiri dan tombol tes | ✅ |
| 2.6.1 | Daftar pantauan untuk item di pasar Steam dengan alarm harga di PC dan HP | ✅ |
| 2.6.2 | Tidak ada lagi crash langka saat jendela dibuka atau ditutup | ✅ |
| 2.6.3 | Aplikasi iPhone: messenger berfungsi di demo, dan mengatakan kalau Keychain tertutup | ✅ |
| 2.6.4 | Menampilkan dan melaporkan game gratis di Epic, GOG, dan Prime Gaming, dengan tanggal berakhir dan tautan ke halaman tokonya | ✅ |
| 2.6.5 | Tukar kartu trading yang berlebih satu lawan satu dengan teman | ✅ |
| 2.6.6 | Mode penghancuran diri: seluruh pustaka sekaligus | ✅ |
| 2.6.7 | Diperbaiki: Judul yang salah di pengaturan | ✅ |
| 2.6.8 | Kilas balik tahunan dengan halaman Steam Replay: angka Steam sendiri di samping angka aplikasi | ✅ |
| 2.6.9 | Diperbaiki: Mode penghancuran diri di Mac | ✅ |
| 2.7.0 | Diperbaiki: Satu entri di bilah tugas dan menu Start Windows | ✅ |
| 2.7.1 | Diperbaiki: Setup tidak lagi menyerah karena program yang sudah berakhir | ✅ |
| 2.7.2 | Sandingkan HP dari mana saja, lewat data seluler dan dengan VPN aktif | ✅ |
| 2.7.3 | iPhone menampilkan namanya sendiri, dan angka desimal pilihanmu berlaku di mana-mana | ✅ |
| 2.7.4 | Log di HP tampil langsung dan sepanjang yang kamu mau | ✅ |
| 2.7.5 | Aplikasi Android: kembali ke versi lama, dan nama baru | ✅ |
| 2.7.6 | Total waktu bermain dengan sampai 20 angka desimal, dipecah sampai atodetik | ✅ |
| 2.7.7 | Kilas balik tahunan sekarang juga ada di HP | ✅ |
| 2.7.8 | Ekstensi browser yang menunjukkan di halaman Steam sampai mana sebuah game di sini | ✅ |
| 2.7.9 | PC tetap terjaga selama idle dan boleh tidur setelah semuanya selesai | ✅ |
| 2.8.0 | Sebuah dadu memilih dari pustakamu sendiri apa yang kamu mainkan hari ini | ✅ |
| 2.8.1 | Kalender rilis menunjukkan kapan game di wishlist-mu keluar | ✅ |
| 2.8.2 | Aplikasi HP: Android 7.0 bisa menjangkau GitHub lagi | ✅ |
| 2.8.3 | Aplikasi HP: Log tidak lagi terputus saat dimuat | ✅ |
| 2.8.4 | Pemburu peringkat: hitung mundur polos, target kedua, dan total dalam hari | ✅ |
| 2.8.5 | Centang gangguan internet, lihat lagi nanti, dan lihat semua alamat IP | ✅ |
| 2.8.6 | Kawat jebakan: berapa yang kurang, kenapa, dan bagaimana memperbaikinya | ✅ |
| 2.8.7 | Aplikasi HP: HP Android menampilkan modelnya | ✅ |
| 2.8.8 | Sebuah HP bisa mengajak HP lain masuk | ✅ |
| 2.8.9 | Remote HP: semuanya di satu halaman yang jelas, dengan satu kode QR | ✅ |
| 2.9.0 | Aplikasi Android: demo tanpa PC, siap untuk Google Play | ✅ |
| 2.9.1 | Asisten penyiapan: langkah demi langkah melewati pengaturan terpenting | ✅ |
| 2.9.2 | Pemburu peringkat: setiap tempat berikutnya, juga jauh di bawah 100 besar | ✅ |
| 2.9.3 | Aplikasi HP: nilai yang panjang tidak lagi menggencet teksnya | ✅ |
| 2.9.4 | Daftar HP: seberapa tua pembaruan keamanan Android-nya? | ✅ |
| 2.9.5 | Messenger: pengaturan yang sama di semua perangkat | ✅ |
| 2.9.6 | Notifikasi: satu pesan, bukan 29, dan pengaturan yang lebih rapi | ✅ |
| 2.9.7 | Pengaturan yang sama di semua perangkat, bukan hanya di messenger | ✅ |
| 2.9.8 | Pengaturan program di HP | ✅ |
| 2.9.9 | Aplikasi HP: demo tidak lagi tercampur dengan PC-mu yang sungguhan | ✅ |
| 3.0.0 | Tanyakan Steam Ladder lagi dengan satu ketukan, di HP dan di PC | ✅ |
| 3.0.1 | Pemburu peringkat: peringkat dan jam dalam satu daftar, dan kartu angka di atas | ✅ |
| 3.0.2 | Mode penghancuran diri: game terpasang sungguhan, dan tidak ada HP yang boleh memulainya | ✅ |
| 3.0.3 | Game gratis dan berbayar di-idle bergantian, dan kamu memilih daftar pertamanya | ✅ |
| 3.0.4 | Semua kartu trading tersisa dalam sekali sapu, dengan pesan saat sebuah kartu tiba | ✅ |
| 3.0.5 | Daftar dengan ukuran sama di setiap mode, dan hanya baris utuh | ✅ |
| 3.0.6 | Satu nomor untuk setiap perubahan, dan halaman untuk bantuan dan kontak | ✅ |
| 3.0.7 | Pesta kecil saat total waktu bermainmu mencapai target, di PC dan di HP | ✅ |
| 3.0.8 | Kalkulator kejar-kejaran untuk peringkat waktu bermain sebuah game | ✅ |
| 3.0.9 | Berapa biaya listrik untuk idle | ✅ |
| 3.1.0 | Android: widget untuk layar utama | ✅ |
| 3.1.1 | Suruh PC-mu: perintah suara di aplikasi HP | ✅ |
| 3.1.2 | Bandingkan waktu bermainmu dengan teman Steam-mu | ✅ |
| 3.1.3 | iPhone: widgetnya menyusul Android | ✅ |
| 3.1.4 | Aplikasi Android dan iPhone setara | ✅ |
| 3.1.5 | Pengaturan HP dalam urutan baru, sama di mana-mana sejak awal | ✅ |
| 3.1.6 | Tombol Simpan, bukan langsung mengubah semuanya | ✅ |
| 3.1.7 | Waktu bermain disusun dari blok, di halamannya sendiri | ✅ |
| 3.1.8 | Temuan keamanan diperiksa dan celah ditutup | ✅ |
| 3.1.9 | Perbaikan untuk rencana Waktu bermain dan aplikasi HP | ✅ |
| 3.2.0 | 100 % yang hilang: game selesai yang mendapat pencapaian baru | ✅ |
| 3.2.1 | Bandingkan waktu bermainmu dengan teman juga di HP | ✅ |
| 3.2.2 | Sembunyikan game satuan di setiap daftar | ✅ |
| 3.2.3 | Ekstensi browser: harga dan harga terendah di halaman toko | ✅ |
| 3.2.4 | Berita dan catatan patch game-gamemu sendiri | ✅ |
| 3.2.5 | Jual seluruh inventaris dengan kecepatanmu sendiri | ✅ |
| 3.2.6 | Bandingkan pencapaianmu dengan teman Steam-mu | ✅ |
| 3.2.7 | Beli kartu trading yang kurang sebagai satu paket | ✅ |
| 3.2.8 | Perbaikan untuk penjualan, teman, berita, dan game tersembunyi | ✅ |
| 3.2.9 | Tidak terlihat oleh teman | ✅ |
| 3.3.0 | Harga yang dibayar | ✅ |
| 3.3.1 | Penjaga kartu | ✅ |
| 3.3.2 | Perbaikan untuk penjaga kartu, penghentian, dan pergantian akun | ✅ |
| 3.3.3 | Harga keinginan untuk wishlist-mu | ✅ |
| 3.3.4 | Save game dicadangkan dengan sendirinya | ✅ |
| 3.3.5 | Level Steam-mu dan jalan termurah untuk naik | ✅ |
| 3.3.6 | Cadangan save game yang lebih aman, perbaikan untuk harga keinginan dan level Steam | ✅ |
| 3.3.7 | Pemeriksaan Steam menyadari kalau Steam mengubah sesuatu | ✅ |
| 3.3.8 | Tangkapan layar disalin sendiri ke foldermu | ✅ |
| 3.3.9 | Salinan tangkapan layar yang lebih aman dan pemeriksaan Steam yang lebih lembut | ✅ |
| 3.4.0 | Game mana yang boleh pergi saat drive penuh | ✅ |
| 3.4.1 | Buku harian tentang apa yang benar-benar kamu mainkan | ✅ |
| 3.4.2 | “Kosongkan ruang” dan “Buku harian bermain” mengatakan hal yang sama, dan tidak ada yang pergi tanpa pertanyaan | ✅ |
| 3.4.3 | Lemari piala dengan pencapaianmu yang paling langka | ✅ |
| 3.4.4 | Kikis tumpukan memalukanmu | ✅ |
| 3.4.5 | “Lemari piala” terisi tanpa mode pencapaian, dan “Tumpukan memalukan” tahu lajumu yang sebenarnya | ✅ |
| 3.4.6 | Unduhan Steam dalam sekali lihat | ✅ |
| 3.4.7 | Lihat game-mu mana yang tidak bisa dibeli lagi | ✅ |
| 3.4.8 | Idle selalu kembali setelah unduhan, dan “Hentikan semuanya” menjangkau setiap pertanyaan ke Steam | ✅ |
| 3.4.9 | Lihat DLC mana yang kurang di game-mu dan berapa harganya | ✅ |
| 3.5.0 | Lihat, ubah, dan kembalikan opsi peluncuran semua game-mu | ✅ |
| 3.5.1 | Opsi peluncuran tetap utuh, kata sandi tetap tersembunyi, dan tidak ada DLC yang terlewat | ✅ |
| 3.5.2 | Berapa banyak orang yang sedang memainkan game-mu saat ini | ✅ |
| 3.5.3 | Lihat save game di Steam Cloud-mu dan salin ke PC-mu | ✅ |
| 3.5.4 | Steam Cloud benar-benar disalin, dan jumlah pemain tahu apa yang biasa | ✅ |
| 3.5.5 | Catatan, nilai, dan statusmu sendiri untuk setiap game | ✅ |
| 3.5.6 | Game-mu dari toko lain, dibandingkan dengan Steam | ✅ |
| 3.5.7 | Catatan tidak pernah ditimpa, dan tidak ada launcher yang kehilangan gamenya | ✅ |
| 3.5.8 | Program yang mulai dan berakhir bersama game-mu | ✅ |
| 3.5.9 | Pantau dan simpan mod Workshop-mu | ✅ |
| 3.6.0 | Setiap bahasa adalah filenya sendiri | ✅ |
| 3.6.1 | Pilih font-mu: 60 disertakan, lebih dari 1.800 lagi sekali klik | ✅ |
| 3.6.2 | Bahasa tetap ada, mod di drive yang dicabut tidak dianggap hilang, program mulai dengan andal | ✅ |
| 3.6.3 | Lima bahasa baru: Indonesia, Vietnam, Thailand, Bengali, dan Urdu | ✅ |
| 3.6.4 | Ekstensi browser: nilai pasar di halaman Steam | ✅ |
| 3.6.5 | Bahasa dan font hanya bergantung pada foldernya | ✅ |
| 3.6.6 | Dadu font: font lain setiap beberapa menit, jam, hari, minggu, atau bulan | ✅ |
| 3.6.7 | Malam game bersama teman-teman Steam-mu | ✅ |
| 3.6.8 | Pembaruan senyap mempertahankan pintasan desktop, Setup yang gagal mengatakannya | ✅ |
| 3.6.9 | Tiga dialek: Bavaria, Jerman Hilir, dan Jerman Swiss | ✅ |
| 3.7.0 | Malam game mengenal teman baru, browser bertanya dengan tenang, sistem berdialek mendapat bahasa Jerman | ✅ |
| 3.7.1 | Seluruh aplikasi HP dalam waktu nyata | ✅ |
| 3.7.2 | Kedua waktu di ponsel: untuk game saat ini, dan dengan semua paket gratis | ✅ |
| 3.7.3 | Login Steam lewat HP berfungsi lagi, dengan peringatan sebelum berakhir | ✅ |

## Untuk pengembang

```bat
set PYTHONPATH=src
python -m steam_idle.worker --appid 480 --minutes 2 [--achievements] [--dll PATH] [--stop-file PATH] [--parent-pid PID]
python -m steam_idle.app          # the GUI (same as start.bat)
python -m unittest discover -s tests
python packaging\build.py         # builds Portable .exe and Setup.exe (requires PyInstaller + Inno Setup)
```

Modul: `library` (Web API + cache Steam lokal), `freepackages` (pencarian gratis di toko Steam, pengurai SubID SteamDB & pengklaim dengan batas laju), `steam_login` (login CDP mini browser & perpanjangan 24 jam tanpa suara), `debug_log` (pencatat berkelanjutan 3 tingkat dengan penyamaran rahasia & penangkap crash), `config` (config.json / done.json / claimed_free.json), `cleanup` (pembersihan sisa yang aman & mulai ulang Steam), `scheduler` (pemilihan dan proses paralel), `worker` + `steamworks` (satu game), `app` + `i18n` (tampilan Tkinter, Inggris/Jerman).

Worker mencetak baris `STATUS starting|achievements|running|finished|stopped|error`; kode keluar: `0` selesai/dihentikan, `2` masalah DLL, `3` inisialisasi Steam gagal. Tesnya memakai pustaka Steam palsu yang dikompilasi dengan gcc (Linux/macOS).

## Komunitas

[Kode etik](CODE_OF_CONDUCT.md) · [Berkontribusi](CONTRIBUTING.md) · [Kebijakan keamanan](SECURITY.md) · [Kebijakan penandatanganan kode](CODE_SIGNING.md) · [Aksesibilitas](ACCESSIBILITY.md) · [Bantuan](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Home)

## Penafian

Proyek ini hanya untuk dipakai dengan akun Steam **milikmu sendiri**. Mengumpulkan waktu bermain dan membuka pencapaian bisa bertentangan dengan semangat Steam Subscriber Agreement dan aturan masing-masing game. Jangan pernah memakainya dengan game yang punya perlindungan anti-cheat. Risiko ditanggung sendiri. Proyek ini tidak berafiliasi dengan Valve Corporation. Steam dan logo Steam adalah merek dagang Valve Corporation.

## Lisensi

[MIT](../../../LICENSE) – terjemahan README ini disediakan untuk kemudahan; versi bahasa Inggris yang berlaku.

Program Python dalam paket juga berisi PySide6 (LGPLv3) dan PySide6-Fluent-Widgets (GPLv3), dan karena itu disebarkan dengan ketentuan GPLv3. Kode sumber di repositori ini tetap MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
