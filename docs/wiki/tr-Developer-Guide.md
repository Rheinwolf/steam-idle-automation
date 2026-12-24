# Geliştirici kılavuzu

## Depo yapısı

| Yol | İçerik |
|---|---|
| `src/steam_idle/` | Python/Tkinter programı (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = tek oyun, `library.py`, `freepackages.py`, araçlar …) |
| `mobile/` | telefon uygulaması (Flutter, Android + iOS) |
| `tests/` | Python testleri (`unittest`), C ile sahte Steam kütüphaneleri |
| `packaging/` | PyInstaller/Inno Setup betikleri, derleme yardımcıları |
| `docs/` | `REMOTE_API.md`, `docs/i18n/<lang>/` içinde çeviriler, **bu wiki `docs/wiki/` içinde** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## Çalıştırma ve test

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI unittest kullanır – testleri unittest.TestCase olarak yazın
cd mobile && flutter test                :: the phone app
```

Worker `STATUS starting|achievements|running|finished|stopped|error` yazdırır; çıkış kodları `0` bitti/durduruldu, `2` kütüphane sorunu, `3` Steam init failed.

## Projenin kuralları

- Her şey **İngilizce**, artı 16 çeviri: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`.
- `VERSION`, `src/steam_idle/__init__.py`, `mobile/pubspec.yaml`, `mobile/lib/version.dart` içindeki `kAppVersion` içinde tek ortak sürüm numarası. Asla iki haneli parçalar yok (2.10.0 yok); küçük şeyler = yama adımı.
- Her sürüm: `CHANGELOG.md`, `CHANGELOG-Python.md` (ve telefon uygulaması değiştiyse `CHANGELOG-Mobile.md`) kayıtları artı 16 çevirisi.
- Depo **SHA-256 nesne kimlikleri** kullanır: `actions/checkout` çalışmaz, iş akışları `git init --object-format=sha256` kullanır.
- Veri dosyalarını yalnızca **safe_store** üzerinden kaydedin (`src/steam_idle/safe_store.py`): benzersiz geçici dosya, kontrol, `.bak`, kilit ve birden çok program (pencere, sunucu modu) kaydettiğinde birleştirme. Ortak test verileri: `tests/fixtures/shared/`.

## Sürüm

`main`'e her push tek bir `v<VERSION>` sürümü derler: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, imzasız iOS `.ipa`, kaynak ZIP ve bir GHCR Docker paketi. Mac ve iPhone dosyaları sürümden sonra eklenir (`mac-files.yml`).

Bir sürüm ancak `verify` işi (`python -m unittest`, `flutter test`) başarılı olduktan sonra derlenir.

## SQLite (3.7.6)

Program, `third_party/sqlite` içinde sabitlenen SQLite'ı kullanır (`VERSION.json`, sürümü ve sqlite.org'daki her dosyanın SHA3-256 değerini tutar). Python uygulamasının Windows derlemesi o sürümün resmî `sqlite3.dll` dosyasını alır. sqlite.org'da daha yenisi çıkınca *SQLite is the newest release* CI işi kırmızı olur: `python packaging/sqlite_latest.py --update` çalıştırıp `third_party/sqlite` değişikliğini commit edin.

## Türe göre Free Packages önbelleği (3.7.7)

Mağaza araması her içerik türü için bir kez çalışır (`stream_all_kinds` / `FreeScanOptions.onlyKind`), gösterilen türler önce; filtre gösterirken uygulanır (`cached_kinds_view` / `filterAndSort`). `cache_store` her kayıttan sonra pasif bir `wal_checkpoint` ve kapanışta `TRUNCATE` yapar; `info()` `items` bölümünü girdi, her satırı boyut olarak sayar.

## Pull request başına ön izleme kurulumu (3.7.8)

`.github/workflows/preview-setup.yml` x64 kurulumunu derler, ardından `installer_combo.iss` ile birleşik `…-Windows-Setup.exe` dosyasını oluşturur (ARM64 programları yoktur; betik onları yalnızca varsa ekler), kurulum penceresinin kendi testini çalıştırır ve `preview-windows-setup` yapıtı olarak yükler (7 gün saklanır). Aynı pull request'e gelen daha yeni bir push eski derlemeyi iptal eder.

## Bu wiki'yi güncel tutmak

Wiki depoda **`docs/wiki/`** içinde yaşar. `wiki.yml` iş akışı, `docs/wiki/`'ye dokunan her `main` push'unda onu GitHub wiki'sine kopyalar. **Wiki web sitesinde sayfa düzenlemeyin** – üzerine yazılır.

- İngilizce sayfalar: `docs/wiki/<Page>.md`
- Çeviriler: `docs/wiki/<lang>-<Page>.md` (wiki sayfa adları benzersiz olmalı)
- Bir özellik veya ayardaki her değişiklik → İngilizce sayfayı **ve** 16 çeviriyi aynı pull request'te güncelleyin.
- `tests/test_wiki.py` her sayfanın 17 dilde de var olduğunu ve wiki bağlantılarının mevcut sayfalara gittiğini kontrol eder.
