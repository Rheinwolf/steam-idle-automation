<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 permainan sekali gus. Tanpa susah." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · **Bahasa Melayu** · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Kumpul masa bermain tanpa bermain

Program ini mengumpul masa bermain untuk permainan Steam anda, **hingga 32 sekali gus dan tanpa memulakan satu pun**. Klik Mula, pergi bancuh kopi, dan pustaka anda berjalan sendiri.

Selain itu ada pencapaian, permainan percuma, kad dagangan, statistik, dan aplikasi untuk telefon anda. Semuanya dalam tetingkap sebenar: tanpa terminal, tanpa fail konfigurasi, tanpa ijazah sains komputer.

**[⬇️ Muat turun](#muat-turun)** · **[🚀 Langkah awal](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Baca ini sekali sebelum mula**
>
> **Siapa yang membuatnya.** Seluruh kod ditulis oleh AI (Claude), tidak satu baris pun daripada saya. Idea, ciri, reka bentuk, dan ujian datang daripada saya. Saya tidak tahu memprogram, tetapi tetap sangat seronok. Saya berterus terang tentang hal ini supaya anda boleh memutuskan sendiri sama ada mahu mempercayai program ini. Seluruh kod sumber ada di sini dan sesiapa sahaja boleh menyemaknya.
>
> **Mengapa ini wujud.** Kebanyakan alat serupa hanyalah teks, terminal, dan fail konfigurasi. Saya mahukan antara muka yang terus difahami semua orang, dengan kawalan dari telefon dan segala kelengkapannya.
>
> **Apa pendapat Steam.** Tidak gembira. Bahagian 4 [Perjanjian Pelanggan Steam](https://store.steampowered.com/subscriber_agreement/) melarang program automatik dan menyebut masa bermain palsu sebagai contoh. Oleh itu Valve boleh mengehadkan atau menutup akaun, malah tanpa amaran. Sesetengah permainan juga mempunyai peraturannya sendiri. Jadi gunakan program ini hanya dengan akaun anda **sendiri** dan **jangan sekali-kali dengan permainan yang mempunyai perlindungan anti-cheat**: di sana anda boleh disekat. Pembukaan pencapaian dimatikan secara lalai.
>
> **Liabiliti dan lesen.** Anda menggunakan program ini atas risiko sendiri, tanpa jaminan. Kod sumber dilesenkan di bawah [MIT](../../../LICENSE): anda boleh menggunakan, mengubah, dan berkongsinya selagi teks lesen disertakan. Program PC yang siap dibina tertakluk pada GPLv3 kerana pustaka tetingkap di dalamnya. Projek ini tiada kaitan dengan Valve Corporation. Steam dan logo Steam ialah tanda dagangan Valve Corporation.
>
> **Bantuan amat dialu-alukan.** Oleh sebab saya tidak tahu memprogram, setiap maklum balas bernilai dua kali ganda: pepijat, idea, atau ayat yang janggal, kerana terjemahannya juga ditulis oleh AI. Semua caranya ada di bawah [Komuniti](#komuniti).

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

## Muat turun

| Peranti anda | Fail ini daripada [halaman keluaran](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Kemudian mulakan Steam, buka program, dan klik **Ujian (2 minit)**. Jika Steam memaparkan permainan yang sedang berjalan, semuanya beres, dan **▶ Mula** menguruskan selebihnya. Program ini tidak pernah meminta kata laluan Steam anda.

📖 [Pemasangan](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Installation)

# Boleh dimainkan bagaimana

<sub>Permainan, nama, dan angka dalam semua gambar hanyalah rekaan.</sub>

## ⏱ Masa bermain

Anda menetapkan sasaran, program menyelesaikan senarainya: bilangan jam yang tetap, masa tamat yang biasa, atau hingga harganya berbaloi. Jika anda sendiri memulakan permainan, program memberi laluan.

<img src="../../screenshots/ms/playtime.webp" alt="Masa bermain" width="100%">

📖 [Masa bermain](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Playtime)

## 🏆 Pencapaian

Lihat apa yang masih kurang dalam setiap permainan, dan buka jika anda mahu. Anda menetapkan kelajuan dan susunannya, setenang pemain sebenar dan bukan semuanya dalam sesaat.

<img src="../../screenshots/ms/achievements.webp" alt="Pencapaian" width="100%">

📖 [Pencapaian](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Achievements)

## 🎁 Permainan percuma dan kad dagangan

Mencari pakej Steam percuma dan menuntutnya di latar belakang, dalam had Steam. Anda diberitahu tentang permainan percuma di Epic, GOG, dan Prime, dan kad dagangan boleh dikumpul sekali.

<img src="../../screenshots/ms/free-packages.webp" alt="Permainan percuma dan kad dagangan" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Free-Packages)

## 📚 Timbunan memalukan

Semua yang anda beli tetapi tidak pernah disentuh, beserta masa yang diperlukan untuk menamatkannya. Hanya jam sebenar yang dikira, masa idle ditolak. Menipu diri sendiri memang mengarut.

<img src="../../screenshots/ms/library.webp" alt="Timbunan memalukan" width="100%">

## 🎲 Malam permainan

Tandakan siapa yang bermain malam ini dan lihat permainan yang dimiliki semua orang, siapa kurang apa, dan berapa harganya. Jika tiada kata sepakat, program akan mencabut undi.

<img src="../../screenshots/ms/friends.webp" alt="Malam permainan" width="100%">

## 📊 Statistik

Jumlah masa bermain anda, kedudukan anda, dan hari anda mencapai pencapaian penting berikutnya. Dari sini anda juga membuka imbas balik tahunan, diari bermain, DLC yang belum ada, dan lebih sedozen alat lain.

<img src="../../screenshots/ms/statistics.webp" alt="Statistik" width="100%">

📖 [Alat tambahan](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Extra-Tools)

## 📱 Aplikasi Android

Lihat dan kawal semuanya dari sofa, di rumah atau di luar, disulitkan dan tanpa akaun. Dengan widget, pemberitahuan, dan imbas balik tahunan; aplikasi mengemas kini dirinya sendiri.

<img src="../../screenshots/ms/android.webp" alt="Aplikasi Android" width="100%">

📖 [Kawalan telefon](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Phone-Remote)

## 🍏 iPhone, iPad, dan Mac

**iPhone dan iPad:** aplikasi tersendiri bergaya kaca Apple dengan semua yang ada dalam aplikasi Android, serta Siri dan Aktiviti Langsung. Aplikasi ini tiada di App Store. Anda memasangnya dengan [Sideloadly](https://sideloadly.io/) dan Apple ID percuma anda; Apple membenarkannya berjalan 7 hari setiap kali, dan Sideloadly memperbaharuinya dari PC. Dengan Apple ID percuma, widget dan pemberitahuan tolak sebenar biasanya tidak aktif.

<img src="../../screenshots/ms/iphone.webp" alt="iPhone, iPad, dan Mac" width="100%">

**Mac:** program yang sama seperti di Windows, untuk Mac dengan Apple Silicon. Pada kali pertama, klik kanan sekali dan pilih **Buka**, kerana Apple tidak mengenali aplikasi ini. Di Mac, Steam tidak memberitahu permainan yang sedang anda mainkan sendiri, jadi ciri yang bergantung padanya tiada di sana.

## 🧭 Pelanjutan pelayar

Memaparkan terus di halaman Steam sejauh mana kemajuan sebuah permainan, berapa nilainya, dan sama ada permainan itu sedang berjalan. Memulakan dan menghentikannya juga boleh dari sana.

<img src="../../screenshots/ms/browser.webp" alt="Pelanjutan pelayar" width="100%">

## 🤖 Pembantu AI

Tanya Claude, ChatGPT, atau yang lain: “Sejauh mana pustaka saya?” Mereka hanya boleh membaca selepas anda menghidupkannya, dan hanya boleh mengawal dengan kebenaran kedua.

<img src="../../screenshots/ms/assistants.webp" alt="Pembantu AI" width="100%">

📖 [Pembantu AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-AI-Assistants) · [Baris arahan & mod pelayan](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Command-Line-and-Server)

## 🎨 Paparan

Sepuluh reka bentuk atau warna anda sendiri, lebih 1,800 fon, 41 bahasa, dan 3 dialek. Termasuk bahasa Jerman Hilir, kerana kami boleh.

<img src="../../screenshots/ms/designs.webp" alt="Paparan" width="100%">

## 🔑 Perlukah saya kunci API?

Tidak. Tanpa kunci, program membaca pustaka anda terus daripada Steam. Dengan [kunci percuma](https://steamcommunity.com/dev/apikey), program juga mengetahui jam daripada peranti anda yang lain, asalkan butiran permainan anda ditetapkan kepada awam.

📖 [Dengan atau tanpa kunci API?](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Getting-Started#dengan-atau-tanpa-kunci-api) · [Data dan privasi](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Data-and-Privacy)

# Bagaimana semuanya bermula

Versi pertama hanya satu baris teks. Itu pada 13 Disember 2026.

**0.0.6 · Tetingkap betul-betul yang pertama** · 13 Disember 2026

<img src="../../history/v0.0.6.webp" alt="Tetingkap betul-betul yang pertama" width="100%">

**0.6.5 · Aplikasi telefon** · 19 Disember 2026

<img src="../../history/v0.6.5.webp" alt="Aplikasi telefon" width="100%">

**1.5.8 · Tetingkap baru** · 22 Disember 2026

<img src="../../history/v1.5.8.webp" alt="Tetingkap baru" width="100%">

**3.6.8 · Pelayan Discord ikut bercerita** · 31 Disember 2026

<img src="../../history/v3.6.8.webp" alt="Pelayan Discord ikut bercerita" width="100%">

**📜 [Kisah penuh dengan semua kemas kini besar dan gambarnya](HISTORY.md)** · [Peta jalan](ROADMAP.md) · [Log perubahan](CHANGELOG.md)

# Komuniti

**[💬 Sertai pelayan Discord](https://discord.gg/tMVYPW7TgJ)**: forum untuk soalan, pepijat, dan hajat, serta setiap kemas kini dalam bahasa anda.

| 🐞 [Laporkan pepijat](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Cadangkan idea](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Betulkan terjemahan](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Mula perbincangan](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Soalan lazim dan penyelesaian masalah](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-FAQ) | 🆘 [Bantuan dan hubungan](SUPPORT.md) |

[Kod etika](CODE_OF_CONDUCT.md) terpakai. Ringkasnya: berbudi bahasalah.

# Untuk pembangun

| 🛠️ [Menyumbang](CONTRIBUTING.md) | 📘 [Panduan pembangun](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Developer-Guide) | 🔌 [API kawalan jauh](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [API pelayar](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Dasar keselamatan](SECURITY.md) |
| ✍️ [Dasar penandatanganan kod](CODE_SIGNING.md) | ♿ [Kebolehcapaian](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ms-Home) |

# Lesen

[MIT](../../../LICENSE) – terjemahan halaman ini disediakan untuk kemudahan; versi bahasa Inggeris yang sahih.

Program Python yang dipakej juga mengandungi PySide6 (LGPLv3) dan PySide6-Fluent-Widgets (GPLv3), jadi diedarkan di bawah syarat GPLv3. Kod sumber dalam repositori ini kekal MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
