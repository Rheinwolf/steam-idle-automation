# Dasar Keselamatan

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · **Bahasa Melayu** · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Ini adalah terjemahan. Yang berlaku adalah versi bahasa Inggeris.

## Versi yang disokong
Hanya **keluaran terbaru** yang mendapat pembaikan keselamatan. Sila kemas kini sebelum melapor – program PC dan aplikasi telefon mencari kemas kini sendiri.

| Versi | Disokong |
|---|---|
| Keluaran 3.x terbaru | ✅ |
| Keluaran yang lebih lama | ❌ |

## Laporkan kerentanan
**Sila jangan membuka issue awam untuk masalah keselamatan.**

1. Buka [tab Security](https://github.com/Rheinwolf/steam-idle-automation/security) dan klik **Report a vulnerability** (laporan peribadi, hanya pengurus yang melihatnya).
2. Jelaskan apa yang terjejas (program, versi, sistem), cara mengulanginya, dan apa yang boleh dilakukan penyerang.
3. Jangan pernah menyertakan kunci API asal, cookie Steam, atau kata laluan anda.

## Apa yang berlaku seterusnya
- Anda mendapat jawapan pertama dalam **7 hari**.
- Masalah yang disahkan dibaiki di keluaran baru secepat mungkin; yang serius didahulukan.
- Nama anda disebut dalam log perubahan jika anda mahu.
- Sila beri kami masa yang munasabah untuk membaiki masalahnya sebelum anda bercakap tentangnya di depan umum.

## Area yang sangat sensitif
- **Cookie daftar masuk Steam** untuk Free Packages (disimpan di Windows Credential Manager).
- **Kunci Steam Web API** di `config.json`.
- **Kawalan telefon:** pelayan web setempat, kod penggandingan, sijil TLS, dan pinning.
- **Proses worker** yang memuatkan `steam_api64.dll` / `steamclient64.dll`.
- **Semakan kemas kini dan installer.**

## Di luar liputan
- Masalah yang perlu seseorang yang sudah menguasai PC atau akaun Windows anda.
- Peraturan atau had Steam sendiri (contohnya had lesen percuma).
- Pepijat di Steam, Windows, atau perisian lain yang tidak kami sertakan.
