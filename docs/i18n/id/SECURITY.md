# Kebijakan Keamanan

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · **Bahasa Indonesia** · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Ini adalah terjemahan. Yang berlaku adalah versi bahasa Inggris.

## Versi yang didukung
Hanya **rilis terbaru** yang mendapat perbaikan keamanan. Mohon perbarui sebelum melapor – program PC dan aplikasi HP mencari pembaruan sendiri.

| Versi | Didukung |
|---|---|
| Rilis 3.x terbaru | ✅ |
| Rilis yang lebih lama | ❌ |

## Laporkan kerentanan
**Mohon jangan membuka issue publik untuk masalah keamanan.**

1. Buka [tab Security](https://github.com/Rheinwolf/steam-idle-automation/security) dan klik **Report a vulnerability** (laporan pribadi, hanya pengelola yang melihatnya).
2. Jelaskan apa yang terdampak (program, versi, sistem), cara mengulanginya, dan apa yang bisa dilakukan penyerang.
3. Jangan pernah menyertakan kunci API asli, cookie Steam, atau kata sandimu.

## Apa yang terjadi selanjutnya
- Kamu mendapat jawaban pertama dalam **7 hari**.
- Masalah yang terkonfirmasi diperbaiki di rilis baru secepat mungkin; yang serius didahulukan.
- Namamu disebut di catatan perubahan kalau kamu mau.
- Mohon beri kami waktu yang wajar untuk memperbaiki masalahnya sebelum kamu membicarakannya di depan umum.

## Area yang sangat sensitif
- **Cookie login Steam** untuk Free Packages (disimpan di Windows Credential Manager).
- **Kunci Steam Web API** di `config.json`.
- **Remote HP:** server web lokal, kode penyandingan, sertifikat TLS, dan pinning.
- **Proses worker** yang memuat `steam_api64.dll` / `steamclient64.dll`.
- **Pengecekan pembaruan dan installer.**

## Di luar cakupan
- Masalah yang butuh seseorang yang sudah menguasai PC atau akun Windows-mu.
- Aturan atau batas Steam sendiri (misalnya batas lisensi gratis).
- Bug di Steam, Windows, atau perangkat lunak lain yang tidak kami sertakan.
