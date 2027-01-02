<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 game sekaligus. Tanpa repot." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · **Bahasa Indonesia** · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Kumpulkan waktu bermain tanpa bermain

Program ini mengumpulkan waktu bermain untuk game Steam-mu, **hingga 32 sekaligus dan tanpa menjalankan satu pun**. Kamu klik Mulai, mengambil kopi, dan perpustakaanmu berjalan sendiri.

Ditambah pencapaian, game gratis, kartu trading, statistik, dan aplikasi untuk ponsel. Semuanya dalam jendela sungguhan: tanpa terminal, tanpa file konfigurasi, tanpa gelar ilmu komputer.

**[⬇️ Unduh](#unduh)** · **[🚀 Langkah awal](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Baca ini sekali sebelum mulai**
>
> **Siapa yang membuatnya.** Seluruh kode ditulis oleh AI (Claude), tidak satu baris pun dariku. Ide, fitur, desain, dan pengujian berasal dariku. Aku tidak bisa memprogram, tetapi tetap sangat menikmatinya. Aku mengatakannya terus terang supaya kamu bisa memutuskan sendiri apakah memercayai program ini. Seluruh kode sumber ada di sini dan siapa pun boleh memeriksanya.
>
> **Mengapa ini ada.** Banyak alat serupa hanya berisi teks, terminal, dan file konfigurasi. Aku ingin tampilan yang langsung dipahami semua orang, dengan kendali dari ponsel dan semua pelengkapnya.
>
> **Apa pendapat Steam.** Tidak bagus. Bagian 4 dari [Perjanjian Pelanggan Steam](https://store.steampowered.com/subscriber_agreement/) melarang program otomatis dan menyebut waktu bermain palsu sebagai contoh. Karena itu Valve boleh membatasi atau menutup akun, bahkan tanpa peringatan. Game tertentu juga bisa punya aturan sendiri. Jadi gunakan program ini hanya dengan akunmu **sendiri** dan **jangan pernah dengan game yang punya perlindungan anti-cheat**: di sana bisa berujung banned. Membuka pencapaian dimatikan sejak awal.
>
> **Tanggung jawab dan lisensi.** Kamu memakai program ini dengan risiko sendiri, tanpa jaminan. Kode sumbernya berlisensi [MIT](../../../LICENSE): kamu boleh memakai, mengubah, dan membagikannya selama teks lisensinya disertakan. Program PC yang sudah jadi memakai GPLv3 karena pustaka jendela di dalamnya. Proyek ini tidak terafiliasi dengan Valve Corporation. Steam dan logo Steam adalah merek dagang Valve Corporation.
>
> **Bantuan sangat diterima.** Karena aku tidak bisa memprogram, setiap masukan bernilai ganda: bug, ide, atau kalimat yang janggal, sebab terjemahannya juga ditulis AI. Semua caranya ada di [Komunitas](#komunitas).

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## Unduh

| Perangkatmu | File ini dari [halaman rilis](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Lalu jalankan Steam, buka programnya, dan klik **Tes (2 menit)**. Jika Steam menampilkan game yang sedang berjalan, semuanya beres, dan **▶ Mulai** mengerjakan sisanya. Program ini tidak pernah menanyakan kata sandi Steam-mu.

📖 [Pemasangan](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Installation)

# Apa saja kemampuannya

<sub>Game, nama, dan angka di semua gambar hanya rekaan.</sub>

## ⏱ Waktu bermain

Kamu menentukan target, program menyelesaikan daftarnya: jumlah jam tetap, waktu tamat yang biasa, atau sampai harganya terbayar. Kalau kamu sendiri menjalankan game, program ini memberi tempat.

<img src="../../../docs/screenshots/id/playtime.webp" alt="Waktu bermain" width="100%">

📖 [Waktu bermain](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Playtime)

## 🏆 Pencapaian

Lihat apa yang masih kurang di tiap game, dan buka jika kamu mau. Kecepatan dan urutannya kamu yang atur, bisa sesantai pemain sungguhan dan bukan semuanya dalam satu detik.

<img src="../../../docs/screenshots/id/achievements.webp" alt="Pencapaian" width="100%">

📖 [Pencapaian](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Achievements)

## 🎁 Game gratis dan kartu trading

Menemukan paket Steam gratis dan mengambilnya di latar belakang, dalam batas Steam. Game gratis di Epic, GOG, dan Prime diberitahukan kepadamu, dan kartu trading bisa sekalian dikumpulkan.

<img src="../../../docs/screenshots/id/free-packages.webp" alt="Game gratis dan kartu trading" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Free-Packages)

## 📚 Tumpukan memalukan

Semua yang kamu beli dan tidak pernah disentuh, beserta waktu yang dibutuhkan untuk menamatkannya. Hanya jam sungguhan yang dihitung, waktu idle dikurangi. Menipu diri sendiri toh konyol.

<img src="../../../docs/screenshots/id/library.webp" alt="Tumpukan memalukan" width="100%">

## 🎲 Malam game

Centang siapa yang ikut main malam ini dan lihat game apa yang kalian semua punya, siapa kurang apa, dan berapa harganya. Kalau tidak sepakat, program yang mengundi.

<img src="../../../docs/screenshots/id/friends.webp" alt="Malam game" width="100%">

## 📊 Statistik

Total waktu bermainmu, peringkatmu, dan hari saat kamu mencapai tonggak berikutnya. Dari sini kamu juga membuka kilas balik tahunan, buku harian bermain, DLC yang belum ada, dan lebih dari selusin alat lain.

<img src="../../../docs/screenshots/id/statistics.webp" alt="Statistik" width="100%">

📖 [Alat tambahan](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Extra-Tools)

## 📱 Aplikasi Android

Lihat dan kendalikan semuanya dari sofa, di rumah maupun di jalan, terenkripsi dan tanpa akun. Dengan widget, notifikasi, dan kilas balik tahunan; bisa memperbarui dirinya sendiri.

<img src="../../../docs/screenshots/id/android.webp" alt="Aplikasi Android" width="100%">

📖 [Remote HP](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Phone-Remote)

## 🍏 iPhone, iPad, dan Mac

**iPhone dan iPad:** aplikasi tersendiri bergaya kaca Apple dengan semua yang ada di aplikasi Android, plus Siri dan Aktivitas Langsung. Aplikasi ini tidak ada di App Store. Kamu memasangnya dengan [Sideloadly](https://sideloadly.io/) dan Apple ID gratismu; Apple lalu mengizinkannya berjalan 7 hari setiap kali, dan Sideloadly memperbaruinya dari PC. Dengan Apple ID gratis, widget dan notifikasi push sungguhan biasanya tidak aktif.

<img src="../../../docs/screenshots/id/iphone.webp" alt="iPhone, iPad, dan Mac" width="100%">

**Mac:** program yang sama seperti di Windows, untuk Mac dengan Apple Silicon. Saat pertama kali, klik kanan sekali dan pilih **Buka**, karena Apple tidak mengenal aplikasi ini. Di Mac, Steam tidak memberi tahu game apa yang sedang kamu mainkan sendiri, jadi fitur yang menunggu itu tidak ada di sana.

## 🧭 Ekstensi browser

Menampilkan langsung di halaman Steam sejauh mana sebuah game, berapa nilainya, dan apakah sedang berjalan. Memulai dan menghentikan juga bisa dari sana.

<img src="../../../docs/screenshots/id/browser.webp" alt="Ekstensi browser" width="100%">

## 🤖 Asisten AI

Tanya Claude, ChatGPT, atau yang lain: “Sudah sejauh mana perpustakaanku?” Mereka baru boleh membaca setelah kamu menyalakannya, dan mengendalikan hanya dengan izin kedua.

<img src="../../../docs/screenshots/id/assistants.webp" alt="Asisten AI" width="100%">

📖 [Asisten AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-AI-Assistants) · [Baris perintah & mode server](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Command-Line-and-Server)

## 🎨 Tampilan

Sepuluh desain atau warnamu sendiri, lebih dari 1.800 font, 41 bahasa, dan 3 dialek. Termasuk bahasa Jerman Hilir, karena memang bisa.

<img src="../../../docs/screenshots/id/designs.webp" alt="Tampilan" width="100%">

## 🔑 Apakah aku perlu kunci API?

Tidak. Tanpa kunci, program membaca perpustakaanmu langsung dari Steam. Dengan [kunci gratis](https://steamcommunity.com/dev/apikey), program juga tahu jam dari perangkatmu yang lain, asalkan detail game-mu bersifat publik.

📖 [Dengan atau tanpa kunci API?](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Getting-Started#dengan-atau-tanpa-kunci-api) · [Data dan privasi](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Data-and-Privacy)

# Bagaimana semuanya dimulai

Versi pertama hanya berisi satu baris teks. Itu terjadi pada 13 Desember 2026.

**0.0.6 · Jendela sungguhan yang pertama** · 13 Desember 2026

<img src="../../../docs/history/v0.0.6.webp" alt="Jendela sungguhan yang pertama" width="100%">

**0.6.5 · Aplikasi ponsel** · 19 Desember 2026

<img src="../../../docs/history/v0.6.5.webp" alt="Aplikasi ponsel" width="100%">

**1.5.8 · Jendela baru** · 22 Desember 2026

<img src="../../../docs/history/v1.5.8.webp" alt="Jendela baru" width="100%">

**3.6.8 · Server Discord ikut bercerita** · 31 Desember 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Server Discord ikut bercerita" width="100%">

**📜 [Kisah lengkap dengan semua pembaruan besar dan gambarnya](HISTORY.md)** · [Peta jalan](ROADMAP.md) · [Catatan perubahan](CHANGELOG.md)

# Komunitas

**[💬 Gabung ke server Discord](https://discord.gg/tMVYPW7TgJ)**: forum untuk pertanyaan, bug, dan keinginan, plus setiap pembaruan dalam bahasamu.

| 🐞 [Laporkan bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Usulkan ide](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Perbaiki terjemahan](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Mulai diskusi](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Tanya jawab dan pemecahan masalah](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-FAQ) | 🆘 [Bantuan dan kontak](SUPPORT.md) |

[Kode etik](CODE_OF_CONDUCT.md) berlaku. Singkatnya: bersikaplah ramah.

# Untuk pengembang

| 🛠️ [Berkontribusi](CONTRIBUTING.md) | 📘 [Panduan pengembang](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Kebijakan Keamanan](SECURITY.md) |
| ✍️ [Kebijakan penandatanganan kode](CODE_SIGNING.md) | ♿ [Aksesibilitas](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/id-Home) |

# Lisensi

[MIT](../../../LICENSE) – terjemahan README ini disediakan untuk kemudahan; versi bahasa Inggris yang berlaku.

Program Python dalam paket juga berisi PySide6 (LGPLv3) dan PySide6-Fluent-Widgets (GPLv3), dan karena itu disebarkan dengan ketentuan GPLv3. Kode sumber di repositori ini tetap MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Ini terjemahan. Versi bahasa Inggris yang berlaku.</sub>
