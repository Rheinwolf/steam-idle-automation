# Değişiklik Günlüğü

> 🌍 [English](../../../CHANGELOG.md) · Türkçe

Bu projedeki tüm önemli değişiklikler bu dosyada belgelenir. Biçim [Keep a Changelog](https://keepachangelog.com/tr-TR/1.1.0/) standardını izler ve proje [Anlamsal Sürümleme](https://semver.org/lang/tr/) kullanır.

## [0.2.0] – 2026-12-13

### Eklendi
- Arka plan işlemi `steam_idle.worker`: `steam_api64.dll` (ctypes) aracılığıyla bir oyunun AppID'si ile Steam'e kaydolur, belirlenen süre çalışır ve düzgünce kapanır.
- Farklı SDK sürümleri için destek (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 ve eski erişim yolu; isteğe bağlı `RequestCurrentStats`).
- Tüm başarımların isteğe bağlı olarak açılması (`--achievements`, varsayılan olarak kapalı).
- Durdurma dosyası, üst işlem izleme veya Ctrl+C ile durdurma.
- `test_worker.bat`: AppID 480 (Spacewar) ile 2 dakikalık çift tıklama testi.
- Taklit Steam kütüphaneleriyle otomatik testler ve bir test iş akışı.

## [0.1.1] – 2026-12-13

### Düzeltildi
- Sürüm iş akışı artık kodu doğrudan git ile alıyor, çünkü `actions/checkout` SHA-256 depolarını desteklemiyor.

## [0.1.0] – 2026-12-13

### Eklendi
- Proje iskeleti: README, MIT lisansı, `.gitignore`, değişiklik günlüğü.
- Otomatik sürüm ve paket iş akışı (GitHub Actions).
- Kurulum kılavuzu ve yol haritası.
- README ve değişiklik günlüğünün 16 dile çevirileri (`docs/i18n/`).
