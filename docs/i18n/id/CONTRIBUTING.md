# Berkontribusi

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · **Bahasa Indonesia** · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Ini adalah terjemahan. Yang berlaku adalah versi bahasa Inggris.

Terima kasih sudah mau membantu! Setiap laporan bug, ide, dan terjemahan diterima dengan senang hati.

## Laporkan bug atau minta fitur
1. Isi formulirnya: [Laporkan bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) atau [Usulkan ide](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Tidak punya akun GitHub? Tulis ke [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Beri tahu kami program mana (Python atau aplikasi HP), versinya, dan sistemmu.
3. Lampirkan `steam_idle.log` dari `Documents/Steam Idle Automation` kalau bisa – **hapus dulu kunci API, cookie, dan kata sandi.**

Masalah keamanan jangan pernah ditulis di pesan biasa atau kiriman publik: lihat [SECURITY.md](SECURITY.md).

## Buat perubahan
Pull request di repositori ini hanya bisa dibuka oleh pengelola, karena setiap nomor pull request adalah nomor versi. Kamu tetap bisa mengubah kode di salinanmu sendiri dan menunjukkannya:
1. Fork repositorinya dan buat branch dari `main`.
2. Jalankan tesnya:
   - Python: `python -m unittest discover -s tests` (tulis tes baru sebagai `unittest.TestCase`).
   - Aplikasi HP: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Kirim tautan ke branch-mu: [Mulai diskusi](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Aturan proyek
- **Bahasa:** kode, komentar, dan dokumentasi dalam bahasa Inggris. Teks untuk pengguna dan dokumentasi juga ada dalam 40 terjemahan (`docs/i18n/<lang>/`); mohon perbarui atau sebutkan di kirimanmu bahwa itu masih perlu dilakukan.
- **Nomor versi:** setiap perubahan di `main` adalah satu versi, dan nomornya adalah hitungannya: yang ke-306 adalah 3.0.6, yang ke-1648 adalah 16.4.8. Pull request-nya punya nomor yang sama, jadi pengelola membukanya hanya kalau sudah gilirannya.
- **Hanya akunmu sendiri:** tidak ada fitur untuk akun orang lain, untuk curang di multipemain, atau untuk mengakali anti-cheat.
- **Pencapaian tetap mati secara bawaan.**
- **Tidak ada rahasia di repositori:** jangan pernah melakukan commit kunci, cookie, kata sandi, atau file penandatanganan.

## Kode Etik
Dengan ikut serta kamu menyetujui [Kode Etik](CODE_OF_CONDUCT.md).
