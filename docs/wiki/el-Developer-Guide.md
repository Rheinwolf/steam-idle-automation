# Οδηγός προγραμματιστή

## Δομή του αποθετηρίου

| Διαδρομή | Περιεχόμενο |
|---|---|
| `src/steam_idle/` | Πρόγραμμα Python/Qt (`app.py` περιβάλλον, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = ένα παιχνίδι, `library.py`, `freepackages.py`, εργαλεία …) |
| `mobile/` | εφαρμογή κινητού (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Δοκιμές Python (`unittest`), ψεύτικες βιβλιοθήκες Steam σε C |
| `packaging/` | Script για PyInstaller/Inno Setup, βοηθοί χτισίματος |
| `docs/` | `REMOTE_API.md`, μεταφράσεις στο `docs/i18n/<lang>/`, **αυτό το wiki στο `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Εκτέλεση και δοκιμή

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: το περιβάλλον
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: το CI χρησιμοποιεί unittest – γράψτε τις δοκιμές ως unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Η διεργασία τυπώνει `STATUS starting|achievements|running|finished|stopped|error`· κωδικοί εξόδου `0` τελείωσε/σταμάτησε, `2` πρόβλημα βιβλιοθήκης, `3` η αρχικοποίηση του Steam απέτυχε.

## Κανόνες του έργου

- Όλα στα **αγγλικά**, συν 40 μεταφράσεις: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Ένας κοινός αριθμός έκδοσης στα `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Ποτέ διψήφια μέρη (όχι 2.10.0)· μικρά πράγματα = βήμα patch.
- Κάθε έκδοση: εγγραφές στα `CHANGELOG.md`, `CHANGELOG-Python.md` (και `CHANGELOG-Mobile.md` αν άλλαξε η εφαρμογή κινητού) συν οι 40 μεταφράσεις τους.
- Το αποθετήριο χρησιμοποιεί **αναγνωριστικά αντικειμένων SHA-256**: το `actions/checkout` δεν λειτουργεί, οι ροές εργασίας χρησιμοποιούν `git init --object-format=sha256`.
- Αποθηκεύετε αρχεία δεδομένων μόνο μέσω του **safe_store** (`src/steam_idle/safe_store.py`): μοναδικό προσωρινό αρχείο, έλεγχος, `.bak`, κλείδωμα και συγχώνευση όταν αποθηκεύουν πολλά προγράμματα (παράθυρο, λειτουργία διακομιστή). Κοινά δεδομένα δοκιμών: `tests/fixtures/shared/`.

## Κυκλοφορία

Κάθε push στο `main` χτίζει μία έκδοση `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, ανυπόγραφο iOS `.ipa`, ZIP πηγαίου κώδικα και ένα πακέτο Docker στο GHCR. Τα αρχεία για Mac και iPhone ακολουθούν μετά την έκδοση (`mac-files.yml`).

Μια έκδοση χτίζεται μόνο αφού περάσει η εργασία `verify` (`python -m unittest`).

## SQLite (1.3.3)

Το πρόγραμμα χρησιμοποιεί την SQLite που είναι καρφωμένη στο `third_party/sqlite` (το `VERSION.json` κρατά την έκδοση και το SHA3-256 κάθε αρχείου από το sqlite.org). Το χτίσιμο της εφαρμογής Python για Windows παίρνει την επίσημη `sqlite3.dll` αυτής της έκδοσης. Η εργασία CI *SQLite is the newest release* γίνεται κόκκινη όταν το sqlite.org έχει νεότερη: εκτελέστε `python packaging/sqlite_latest.py --update` και κάντε commit το `third_party/sqlite`.

## Cache Free Packages ανά είδος (1.3.4)

Η αναζήτηση καταστήματος τρέχει μία φορά ανά είδος περιεχομένου (`stream_all_kinds` / `FreeScanOptions.onlyKind`), πρώτα τα είδη που εμφανίζονται· το φίλτρο εφαρμόζεται στην εμφάνιση (`cached_kinds_view` / `filterAndSort`). Το `cache_store` εκτελεί ένα παθητικό `wal_checkpoint` μετά από κάθε αποθήκευση και `TRUNCATE` στο κλείσιμο· το `info()` μετρά το μέρος `items` ως εγγραφές και κάθε γραμμή ως μέγεθος.

## Δοκιμαστικό Setup ανά pull request (1.3.5)

Το `.github/workflows/preview-setup.yml` χτίζει το Setup x64, μετά το συνδυαστικό `…-Windows-Setup.exe` με το `installer_combo.iss` (τα προγράμματα ARM64 μένουν έξω, το script τα προσθέτει μόνο όταν υπάρχουν), τρέχει τον αυτοέλεγχο του παραθύρου Setup και το ανεβάζει ως τεχνούργημα `preview-windows-setup` (κρατιέται 7 μέρες). Ένα νεότερο push στο ίδιο pull request ακυρώνει το παλιότερο χτίσιμο.

## Προσθήκη γλώσσας (3.6.0)

Όλα τα κείμενα της εφαρμογής υπολογιστή βρίσκονται στα `languages/<code>.json`, ένα αρχείο ανά γλώσσα, ταξινομημένα κατά θέμα. Μια νέα γλώσσα δεν χρειάζεται κώδικα:

1. Το `python packaging/languages.py new <code> <name> <English name>` φτιάχνει το αρχείο με τα αγγλικά κείμενα. Η πρώτη του γραμμή λέει πώς ονομάζεται η γλώσσα και πώς την ονομάζουν τα συστήματα· άλλη λίστα δεν υπάρχει (3.6.5).
2. Μεταφράστε το και αφήστε όπως είναι ό,τι βρίσκεται σε `{curly brackets}`. Το `python packaging/languages.py open <code>` δείχνει τι λείπει ακόμη.
3. `python packaging/languages.py write` και μετά `check`. Αυτό προσθέτει τη γλώσσα και στα Setup.
4. Σε αυτά ανήκουν και οι εφαρμογές κινητού, η επέκταση προγράμματος περιήγησης, τα πρόσθετα, αυτό το wiki, το README και τα αρχεία αλλαγών. Το `python packaging/language_complete.py <code>` δείχνει τι λείπει· μια γλώσσα βγαίνει μόνο όταν δεν λείπει τίποτα. Μόνο μια διάλεκτος (`dialect_of`) κάνει χωρίς wiki, αρχεία αλλαγών και την ερώτηση στο Setup. Δεν έχει ούτε δικό της README: το README της γλώσσας της τη συστήνει με λίγες γραμμές, και η σελίδα wiki `<language>-Dialects` λέει τα υπόλοιπα.

## Πώς μένει ενημερωμένο αυτό το wiki

Το wiki ζει στο **`docs/wiki/`** μέσα στο αποθετήριο. Η ροή εργασίας `wiki.yml` το αντιγράφει στο wiki του GitHub σε κάθε push στο `main` που αγγίζει το `docs/wiki/`. **Μην επεξεργάζεστε σελίδες στον ιστότοπο του wiki** – θα αντικατασταθούν.

- Αγγλικές σελίδες: `docs/wiki/<Page>.md`
- Μεταφράσεις: `docs/wiki/<lang>-<Page>.md` (τα ονόματα σελίδων του wiki πρέπει να είναι μοναδικά)
- Κάθε αλλαγή σε λειτουργία ή ρύθμιση → ενημερώστε την αγγλική σελίδα **και** τις 40 μεταφράσεις στο ίδιο pull request.
- Το `tests/test_wiki.py` ελέγχει ότι κάθε σελίδα υπάρχει και στις 41 γλώσσες και ότι οι σύνδεσμοι του wiki δείχνουν σε σελίδες που υπάρχουν.
