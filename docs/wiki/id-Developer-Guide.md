# Panduan pengembang

## Tata letak repositori

| Path | Isi |
|---|---|
| `src/steam_idle/` | Program Python/Qt (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = satu game, `library.py`, `freepackages.py`, alat …) |
| `mobile/` | aplikasi HP (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Tes Python (`unittest`), pustaka Steam tiruan dalam C |
| `packaging/` | Skrip PyInstaller/Inno Setup, pembantu build |
| `docs/` | `REMOTE_API.md`, terjemahan di `docs/i18n/<lang>/`, **wiki ini di `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Menjalankan dan menguji

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI-nya
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI memakai unittest – tulis tes sebagai unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Worker mencetak `STATUS starting|achievements|running|finished|stopped|error`; kode keluar `0` selesai/dihentikan, `2` masalah pustaka, `3` inisialisasi Steam gagal.

## Aturan proyek

- Semua yang ada di **Bahasa Inggris**, ditambah 40 terjemahan: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Satu nomor versi bersama di `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Tidak pernah bagian dua digit (tidak ada 2.10.0); hal kecil = langkah patch.
- Setiap versi: entri di `CHANGELOG.md`, `CHANGELOG-Python.md` (dan `CHANGELOG-Mobile.md` kalau aplikasi HP berubah) ditambah 40 terjemahannya.
- Repositori memakai **ID objek SHA-256**: `actions/checkout` tidak berfungsi, workflow memakai `git init --object-format=sha256`.
- Simpan file data hanya lewat **safe_store** (`src/steam_idle/safe_store.py`): file sementara unik, pemeriksaan, `.bak`, penguncian, dan penggabungan saat beberapa program menyimpan (jendela, mode server). Data tes bersama: `tests/fixtures/shared/`.

## Rilis

Setiap push ke `main` membangun satu rilis `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, iOS `.ipa` tanpa tanda tangan, ZIP kode sumber, dan paket Docker GHCR. File Mac dan iPhone menyusul setelah rilis (`mac-files.yml`).

Rilis baru dibangun setelah job `verify` (`python -m unittest`) lolos.

## SQLite (1.3.3)

Program memakai SQLite yang ditetapkan di `third_party/sqlite` (`VERSION.json` berisi versi dan SHA3-256 setiap file dari sqlite.org). Build Windows aplikasi Python memakai `sqlite3.dll` resmi dari versi itu. Job CI *SQLite is the newest release* menjadi merah kalau sqlite.org punya yang lebih baru: jalankan `python packaging/sqlite_latest.py --update` dan lakukan commit `third_party/sqlite`.

## Cache Free Packages per jenis (1.3.4)

Pencarian toko berjalan sekali per jenis konten (`stream_all_kinds` / `FreeScanOptions.onlyKind`), jenis yang ditampilkan dulu; filternya diterapkan saat menampilkan (`cached_kinds_view` / `filterAndSort`). `cache_store` menjalankan `wal_checkpoint` pasif setelah setiap penyimpanan dan `TRUNCATE` saat ditutup; `info()` menghitung bagian `items` sebagai entri dan setiap baris sebagai ukuran.

## Setup pratinjau per pull request (1.3.5)

`.github/workflows/preview-setup.yml` membangun Setup x64, lalu `…-Windows-Setup.exe` gabungan dengan `installer_combo.iss` (program ARM64 tidak disertakan, skrip hanya menambahkannya kalau ada), menjalankan tes mandiri jendela Setup, dan mengunggahnya sebagai artefak `preview-windows-setup` (disimpan 7 hari). Push yang lebih baru ke pull request yang sama membatalkan build yang lama.

## Menambahkan bahasa (3.6.0)

Semua teks aplikasi desktop ada di `languages/<code>.json`, satu file per bahasa, diurutkan menurut topik. Bahasa baru tidak butuh kode:

1. `python packaging/languages.py new <code> <nama> <nama Inggris>` membuat file dengan teks bahasa Inggris. Baris pertamanya menyebut nama bahasa itu dan sebutannya di berbagai sistem; tidak ada daftar lain (3.6.5).
2. Terjemahkan dan biarkan semua yang ada di dalam `{curly brackets}` apa adanya. `python packaging/languages.py open <code>` menunjukkan apa yang masih kurang.
3. `python packaging/languages.py write` lalu `check`. Ini juga menambahkan bahasanya ke Setup.
4. Aplikasi HP, ekstensi browser, plugin, wiki ini, README, dan catatan perubahan juga termasuk. `python packaging/language_complete.py <code>` menunjukkan apa yang kurang; sebuah bahasa baru dirilis bila tidak ada yang kurang. Hanya dialek (`dialect_of`) yang tidak memerlukan wiki, catatan perubahan, dan pertanyaan di Setup. Dialek juga tidak punya README sendiri: README bahasanya memperkenalkannya dalam beberapa baris, dan halaman wiki `<bahasa>-Dialects` menceritakan sisanya.

## Menjaga wiki ini tetap terbaru

Wiki tinggal di **`docs/wiki/`** di repositori. Workflow `wiki.yml` menyalinnya ke wiki GitHub pada setiap push ke `main` yang menyentuh `docs/wiki/`. **Jangan mengedit halaman di situs wiki** – halaman itu akan ditimpa.

- Halaman bahasa Inggris: `docs/wiki/<Page>.md`
- Terjemahan: `docs/wiki/<lang>-<Page>.md` (nama halaman wiki harus unik)
- Setiap perubahan pada fitur atau pengaturan → perbarui halaman Inggris **dan** ke-40 terjemahannya di pull request yang sama.
- `tests/test_wiki.py` memeriksa bahwa setiap halaman ada dalam semua 41 bahasa dan bahwa tautan wiki mengarah ke halaman yang ada.
