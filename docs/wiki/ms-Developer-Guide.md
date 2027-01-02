# Panduan pembangun

## Susun letak repositori

| Path | Isi |
|---|---|
| `src/steam_idle/` | Program Python/Qt (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = satu permainan, `library.py`, `freepackages.py`, alat …) |
| `mobile/` | aplikasi telefon (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Ujian Python (`unittest`), pustaka Steam tiruan dalam C |
| `packaging/` | Skrip PyInstaller/Inno Setup, pembantu build |
| `docs/` | `REMOTE_API.md`, terjemahan di `docs/i18n/<lang>/`, **wiki ini di `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Menjalankan dan menguji

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI-nya
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI menggunakan unittest – tulis ujian sebagai unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Worker mencetak `STATUS starting|achievements|running|finished|stopped|error`; kod keluar `0` selesai/dihentikan, `2` masalah pustaka, `3` pemulaan Steam gagal.

## Peraturan projek

- Semua yang ada di **Bahasa Inggeris**, ditambah 40 terjemahan: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Satu nombor versi bersama di `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Tidak pernah bahagian dua digit (tiada 2.10.0); perkara kecil = langkah tampalan.
- Setiap versi: entri di `CHANGELOG.md`, `CHANGELOG-Python.md` (dan `CHANGELOG-Mobile.md` jika aplikasi telefon berubah) ditambah 40 terjemahannya.
- Repositori menggunakan **ID objek SHA-256**: `actions/checkout` tidak berfungsi, workflow menggunakan `git init --object-format=sha256`.
- Simpan fail data hanya melalui **safe_store** (`src/steam_idle/safe_store.py`): fail sementara unik, semakan, `.bak`, penguncian, dan penggabungan semasa beberapa program menyimpan (tetingkap, mod pelayan). Data ujian bersama: `tests/fixtures/shared/`.

## Keluaran

Setiap push ke `main` membina satu keluaran `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, iOS `.ipa` tanpa tanda tangan, ZIP kod sumber, dan pakej Docker GHCR. Fail Mac dan iPhone menyusul selepas keluaran (`mac-files.yml`).

Keluaran baru dibina selepas job `verify` (`python -m unittest`) terlepas.

## SQLite (1.3.3)

Program menggunakan SQLite yang ditetapkan di `third_party/sqlite` (`VERSION.json` mengandungi versi dan SHA3-256 setiap fail daripada sqlite.org). Build Windows aplikasi Python menggunakan `sqlite3.dll` rasmi daripada versi itu. Job CI *SQLite is the newest release* menjadi merah jika sqlite.org mempunyai yang lebih baru: jalankan `python packaging/sqlite_latest.py --update` dan lakukan commit `third_party/sqlite`.

## Cache Free Packages per jenis (1.3.4)

Carian gedung berjalan sekali per jenis kandungan (`stream_all_kinds` / `FreeScanOptions.onlyKind`), jenis yang dipaparkan dahulu; filternya diterapkan semasa memaparkan (`cached_kinds_view` / `filterAndSort`). `cache_store` menjalankan `wal_checkpoint` pasif selepas setiap penyimpanan dan `TRUNCATE` semasa ditutup; `info()` mengira bahagian `items` sebagai entri dan setiap baris sebagai saiz.

## Setup pratonton per pull request (1.3.5)

`.github/workflows/preview-setup.yml` membina Setup x64, kemudian `…-Windows-Setup.exe` gabungan dengan `installer_combo.iss` (program ARM64 tidak disertakan, skrip hanya menambahnya jika ada), menjalankan ujian berdikari tetingkap Setup, dan memuat naiknya sebagai artifak `preview-windows-setup` (disimpan 7 hari). Push yang lebih baru ke pull request yang sama membatalkan build yang lama.

## Menambah bahasa (3.6.0)

Semua teks aplikasi desktop ada di `languages/<code>.json`, satu fail per bahasa, disusun menurut topik. Bahasa baru tidak perlu kod:

1. `python packaging/languages.py new <code> <name> <English name>` membuat fail dengan teks bahasa Inggeris. Baris pertamanya menyebut nama bahasa itu dan sebutannya di pelbagai sistem; tiada senarai lain (3.6.5).
2. Terjemahkan dan biarkan semua yang ada di dalam `{curly brackets}` apa adanya. `python packaging/languages.py open <code>` menunjukkan apa yang masih kurang.
3. `python packaging/languages.py write` kemudian `check`. Ini juga menambah bahasanya ke Setup.
4. Aplikasi telefon, pelanjutan pelayar, plugin, wiki ini, README, dan log perubahan juga termasuk. `python packaging/language_complete.py <code>` menunjukkan apa yang kurang; sebuah bahasa baru dikeluarkan bila tiada yang kurang. Hanya dialek (`dialect_of`) yang tidak memerlukan wiki, log perubahan, dan pertanyaan di Setup. Dialek juga tidak mempunyai README sendiri: README bahasanya memperkenalkannya dalam beberapa baris, dan halaman wiki `<language>-Dialects` menceritakan bakinya.

## Menjaga wiki ini tetap terbaru

Wiki tinggal di **`docs/wiki/`** di repositori. Workflow `wiki.yml` menyalinnya ke wiki GitHub pada setiap push ke `main` yang menyentuh `docs/wiki/`. **Jangan menyunting halaman di laman wiki** – halaman itu akan ditulis ganti.

- Halaman bahasa Inggeris: `docs/wiki/<Page>.md`
- Terjemahan: `docs/wiki/<lang>-<Page>.md` (nama halaman wiki perlu unik)
- Setiap perubahan pada ciri atau tetapan → kemas kini halaman Inggeris **dan** ke-40 terjemahannya di pull request yang sama.
- `tests/test_wiki.py` menyemak bahawa setiap halaman ada dalam semua 41 bahasa dan bahawa pautan wiki mengarah ke halaman yang ada.
