# Geliştirici kılavuzu

## Depo yapısı

| Yol | İçerik |
|---|---|
| `src/steam_idle/` | Python/Qt programı (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = tek oyun, `library.py`, `freepackages.py`, araçlar …) |
| `mobile/` | telefon uygulaması (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python testleri (`unittest`), C ile sahte Steam kütüphaneleri |
| `packaging/` | PyInstaller/Inno Setup betikleri, derleme yardımcıları |
| `docs/` | `REMOTE_API.md`, `docs/i18n/<lang>/` içinde çeviriler, **bu wiki `docs/wiki/` içinde** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Çalıştırma ve test

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI unittest kullanır – testleri unittest.TestCase olarak yazın
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Worker `STATUS starting|achievements|running|finished|stopped|error` yazdırır; çıkış kodları `0` bitti/durduruldu, `2` kütüphane sorunu, `3` Steam init failed.

## Projenin kuralları

- Her şey **İngilizce**, artı 40 çeviri: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml` içinde tek ortak sürüm numarası. Asla iki haneli parçalar yok (2.10.0 yok); küçük şeyler = yama adımı.
- Her sürüm: `CHANGELOG.md`, `CHANGELOG-Python.md` (ve telefon uygulaması değiştiyse `CHANGELOG-Mobile.md`) kayıtları artı 40 çevirisi.
- Depo **SHA-256 nesne kimlikleri** kullanır: `actions/checkout` çalışmaz, iş akışları `git init --object-format=sha256` kullanır.
- Veri dosyalarını yalnızca **safe_store** üzerinden kaydedin (`src/steam_idle/safe_store.py`): benzersiz geçici dosya, kontrol, `.bak`, kilit ve birden çok program (pencere, sunucu modu) kaydettiğinde birleştirme. Ortak test verileri: `tests/fixtures/shared/`.

## Sürüm

`main`'e her push tek bir `v<VERSION>` sürümü derler: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, imzasız iOS `.ipa`, kaynak ZIP ve bir GHCR Docker paketi. Mac ve iPhone dosyaları sürümden sonra eklenir (`mac-files.yml`).

Bir sürüm ancak `verify` işi (`python -m unittest`) başarılı olduktan sonra derlenir.

## SQLite (1.3.3)

Program, `third_party/sqlite` içinde sabitlenen SQLite'ı kullanır (`VERSION.json`, sürümü ve sqlite.org'daki her dosyanın SHA3-256 değerini tutar). Python uygulamasının Windows derlemesi o sürümün resmî `sqlite3.dll` dosyasını alır. sqlite.org'da daha yenisi çıkınca *SQLite is the newest release* CI işi kırmızı olur: `python packaging/sqlite_latest.py --update` çalıştırıp `third_party/sqlite` değişikliğini commit edin.

## Türe göre Free Packages önbelleği (1.3.4)

Mağaza araması her içerik türü için bir kez çalışır (`stream_all_kinds` / `FreeScanOptions.onlyKind`), gösterilen türler önce; filtre gösterirken uygulanır (`cached_kinds_view` / `filterAndSort`). `cache_store` her kayıttan sonra pasif bir `wal_checkpoint` ve kapanışta `TRUNCATE` yapar; `info()` `items` bölümünü girdi, her satırı boyut olarak sayar.

## Pull request başına ön izleme kurulumu (1.3.5)

`.github/workflows/preview-setup.yml` x64 kurulumunu derler, ardından `installer_combo.iss` ile birleşik `…-Windows-Setup.exe` dosyasını oluşturur (ARM64 programları yoktur; betik onları yalnızca varsa ekler), kurulum penceresinin kendi testini çalıştırır ve `preview-windows-setup` yapıtı olarak yükler (7 gün saklanır). Aynı pull request'e gelen daha yeni bir push eski derlemeyi iptal eder.

## Dil ekleme (3.6.0)

Masaüstü uygulamasının bütün metinleri `languages/<code>.json` içindedir; dil başına bir dosya, konulara göre sıralı. Yeni bir dil için kod gerekmez:

1. `python packaging/languages.py new <code> <ad> <İngilizce ad>` İngilizce metinlerle dosyayı oluşturur. İlk satırı dilin adını ve sistemlerin ona ne dediğini söyler; başka liste yoktur (3.6.5).
2. Çevir ve `{süslü parantez}` içindeki her şeyi olduğu gibi bırak. `python packaging/languages.py open <code>` neyin eksik olduğunu gösterir.
3. `python packaging/languages.py write`, ardından `check`. Bu, dili kurulumlara da ekler.
4. Telefon uygulamaları, tarayıcı eklentisi, eklentiler, bu wiki, README ve değişiklik günlükleri de buna dahildir. `python packaging/language_complete.py <code>` eksikleri gösterir; bir dil ancak hiçbir eksik kalmayınca yayımlanır. Yalnızca bir lehçe (`dialect_of`) wiki, değişiklik günlükleri ve Setup'taki soru olmadan olur. Kendi README'si de yoktur: dilinin README'si onu birkaç satırda tanıtır, gerisini `<dil>-Dialects` wiki sayfası anlatır.

## Bu wiki'yi güncel tutmak

Wiki depoda **`docs/wiki/`** içinde yaşar. `wiki.yml` iş akışı, `docs/wiki/`'ye dokunan her `main` push'unda onu GitHub wiki'sine kopyalar. **Wiki web sitesinde sayfa düzenlemeyin** – üzerine yazılır.

- İngilizce sayfalar: `docs/wiki/<Page>.md`
- Çeviriler: `docs/wiki/<lang>-<Page>.md` (wiki sayfa adları benzersiz olmalı)
- Bir özellik veya ayardaki her değişiklik → İngilizce sayfayı **ve** 40 çeviriyi aynı pull request'te güncelleyin.
- `tests/test_wiki.py` her sayfanın 41 dilde de var olduğunu ve wiki bağlantılarının mevcut sayfalara gittiğini kontrol eder.
