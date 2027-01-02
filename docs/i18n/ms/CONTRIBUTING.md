# Menyumbang

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · **Bahasa Melayu** · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Ini adalah terjemahan. Yang berlaku adalah versi bahasa Inggeris.

Terima kasih sudah mahu membantu! Setiap laporan pepijat, idea, dan terjemahan diterima dengan senang hati.

## Laporkan pepijat atau minta ciri
1. Isi borangnya: [Laporkan pepijat](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) atau [Usulkan idea](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Tidak mempunyai akaun GitHub? Tulis ke [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Beritahu kami program mana (Python atau aplikasi telefon), versinya, dan sistem anda.
3. Lampirkan `steam_idle.log` daripada `Documents/Steam Idle Automation` jika boleh – **padam dahulu kunci API, cookie, dan kata laluan.**

Masalah keselamatan jangan pernah ditulis di mesej biasa atau kiriman awam: lihat [SECURITY.md](SECURITY.md).

## Buat perubahan
Pull request di repositori ini hanya boleh dibuka oleh pengurus, kerana setiap nombor pull request adalah nombor versi. Anda tetap boleh mengubah kod di salinan anda sendiri dan menunjukkannya:
1. Fork repositorinya dan buat branch daripada `main`.
2. Jalankan ujiannya:
   - Python: `python -m unittest discover -s tests` (tulis ujian baru sebagai `unittest.TestCase`).
   - Aplikasi telefon: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Hantar pautan ke branch anda: [Mula perbincangan](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Peraturan projek
- **Bahasa:** kod, ulasan, dan dokumentasi dalam bahasa Inggeris. Teks untuk pengguna dan dokumentasi juga ada dalam 40 terjemahan (`docs/i18n/<lang>/`); mohon kemas kini atau sebutkan di kiriman anda bahawa itu masih perlu dilakukan.
- **Nombor versi:** setiap perubahan di `main` adalah satu versi, dan nombornya adalah kiraannya: yang ke-306 adalah 3.0.6, yang ke-1648 adalah 16.4.8. Pull request-nya mempunyai nombor yang sama, jadi pengurus membukanya hanya jika sudah gilirannya.
- **Hanya akaun anda sendiri:** tiada ciri untuk akaun orang lain, untuk menipu di berbilang pemain, atau untuk memperdaya anti-cheat.
- **Pencapaian tetap mati secara lalai.**
- **Tiada rahsia di repositori:** jangan pernah melakukan commit kunci, cookie, kata laluan, atau fail penandatanganan.

## Kod Etik
Dengan ikut serta anda meluluskan [Kod Etik](CODE_OF_CONDUCT.md).
