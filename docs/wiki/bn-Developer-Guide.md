# ডেভেলপার গাইড

## রিপোজিটরির গঠন

| পাথ | কী আছে |
|---|---|
| `src/steam_idle/` | Python/Qt প্রোগ্রাম (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = একটি গেম, `library.py`, `freepackages.py`, টুল …) |
| `mobile/` | ফোন অ্যাপ (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python পরীক্ষা (`unittest`), C-তে নকল Steam লাইব্রেরি |
| `packaging/` | PyInstaller/Inno Setup স্ক্রিপ্ট, বিল্ডের সহায়ক |
| `docs/` | `REMOTE_API.md`, অনুবাদ এখানে `docs/i18n/<lang>/`, **এই উইকি এখানে `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## চালানো ও পরীক্ষা

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI unittest ব্যবহার করে – পরীক্ষা unittest.TestCase হিসেবে লিখুন
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

ওয়ার্কার ছাপায় `STATUS starting|achievements|running|finished|stopped|error`; এক্সিট কোড `0` শেষ/থামানো, `2` লাইব্রেরির সমস্যা, `3` Steam init ব্যর্থ।

## প্রজেক্টের নিয়ম

- সবকিছু এই ভাষায়: **ইংরেজি**, সঙ্গে 40টি অনুবাদ: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`-এ একটিই অভিন্ন সংস্করণ নম্বর। কোনো অংশ কখনও দুই অঙ্কের নয় (2.10.0 নয়); ছোট জিনিস = প্যাচ ধাপ।
- প্রতিটি সংস্করণে: `CHANGELOG.md`, `CHANGELOG-Python.md`-এ (আর ফোন অ্যাপ বদলালে `CHANGELOG-Mobile.md`-এ) এন্ট্রি, সঙ্গে তাদের 40টি অনুবাদ।
- রিপোজিটরিটি **SHA-256 অবজেক্ট ID** ব্যবহার করে: `actions/checkout` কাজ করে না, ওয়ার্কফ্লোগুলো `git init --object-format=sha256` ব্যবহার করে।
- ডেটা ফাইল শুধু **safe_store** (`src/steam_idle/safe_store.py`) দিয়ে সংরক্ষণ করুন: আলাদা অস্থায়ী ফাইল, যাচাই, `.bak`, আর একাধিক প্রোগ্রাম (উইন্ডো, সার্ভার মোড) সংরক্ষণ করলে লক ও একত্র করা। অভিন্ন পরীক্ষার ডেটা: `tests/fixtures/shared/`।

## রিলিজ

`main`-এ প্রতিটি পুশ একটি রিলিজ `v<VERSION>` তৈরি করে: Windows সেটআপ/পোর্টেবল, macOS `.dmg`/পোর্টেবল, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, সাইন না করা iOS `.ipa`, সোর্স ZIP আর একটি GHCR Docker প্যাকেজ। Mac ও iPhone ফাইল রিলিজের পরে আসে (`mac-files.yml`)।

`verify` কাজটি (`python -m unittest`) পাস করলে তবেই রিলিজ তৈরি হয়।

## SQLite (1.3.3)

প্রোগ্রাম `third_party/sqlite`-এ বাঁধা SQLite ব্যবহার করে (`VERSION.json`-এ সংস্করণ ও sqlite.org-এর প্রতিটি ফাইলের SHA3-256 থাকে)। Python অ্যাপের Windows বিল্ড ওই সংস্করণের অফিশিয়াল `sqlite3.dll` নেয়। sqlite.org-এ আরও নতুনটি এলে CI-এর কাজ *SQLite is the newest release* লাল হয়: `python packaging/sqlite_latest.py --update` চালান আর `third_party/sqlite` কমিট করুন।

## ধরন অনুযায়ী Free Packages ক্যাশ (1.3.4)

স্টোরে খোঁজ প্রতি ধরনের কনটেন্টে একবার চলে (`stream_all_kinds` / `FreeScanOptions.onlyKind`), দেখানো ধরনগুলো আগে; দেখানোর সময় ফিল্টার প্রয়োগ হয় (`cached_kinds_view` / `filterAndSort`)। `cache_store` প্রতিবার সংরক্ষণের পর একটি প্যাসিভ `wal_checkpoint` আর বন্ধ করার সময় `TRUNCATE` চালায়; `info()` `items` অংশকে এন্ট্রি হিসেবে আর প্রতিটি সারিকে আকার হিসেবে গোনে।

## প্রতি পুল রিকোয়েস্টে প্রিভিউ সেটআপ (1.3.5)

`.github/workflows/preview-setup.yml` x64 সেটআপ তৈরি করে, তারপর `installer_combo.iss` দিয়ে সম্মিলিত `…-Windows-Setup.exe` (ARM64 প্রোগ্রাম বাদ থাকে, স্ক্রিপ্ট সেগুলো থাকলে তবেই যোগ করে), সেটআপ উইন্ডোর আত্মপরীক্ষা চালায় আর আর্টিফ্যাক্ট `preview-windows-setup` হিসেবে আপলোড করে (7 দিন থাকে)। একই পুল রিকোয়েস্টে নতুন পুশ হলে পুরোনো বিল্ড বাতিল হয়।

## একটি ভাষা যোগ করুন (3.6.0)

ডেস্কটপ অ্যাপের সব লেখা থাকে `languages/<code>.json`-এ, প্রতি ভাষায় একটি ফাইল, বিষয় অনুযায়ী সাজানো। নতুন ভাষার জন্য কোনো কোড লাগে না:

1. `python packaging/languages.py new <code> <নাম> <ইংরেজি নাম>` ইংরেজি লেখাসহ ফাইলটি তৈরি করে। প্রথম লাইনে ভাষার নাম এবং সিস্টেমগুলো তাকে কী নামে ডাকে তা থাকে; অন্য কোনো তালিকা নেই (3.6.5)।
2. অনুবাদ করুন আর `{curly brackets}`-এর ভেতরের সব যেমন আছে তেমনই রাখুন। `python packaging/languages.py open <code>` দেখায় এখনও কী বাকি।
3. `python packaging/languages.py write` আর তারপর `check`। এতে সেটআপগুলোতেও ভাষাটি যোগ হয়।
4. ফোন অ্যাপ, ব্রাউজার এক্সটেনশন, প্লাগইন, এই উইকি, README আর পরিবর্তনের তালিকাও এর অংশ। `python packaging/language_complete.py <code>` দেখায় কী বাকি আছে; কিছু বাকি না থাকলে তবেই ভাষাটি প্রকাশ পায়। শুধু উপভাষার (`dialect_of`) উইকি, পরিবর্তনের তালিকা আর Setup-এর প্রশ্ন লাগে না। এর নিজস্ব README-ও নেই: এর ভাষার README কয়েক লাইনে পরিচয় করিয়ে দেয়, বাকিটা বলে উইকি পাতা `<ভাষা>-Dialects`।

## এই উইকি হালনাগাদ রাখা

উইকি থাকে রিপোজিটরির **`docs/wiki/`**-এ। ওয়ার্কফ্লো `wiki.yml` `docs/wiki/` ছোঁয় এমন প্রতিটি `main` পুশে এটিকে GitHub উইকিতে কপি করে। **উইকি ওয়েবসাইটে পেজ সম্পাদনা করবেন না** – সেগুলোর ওপর লিখে ফেলা হয়।

- ইংরেজি পেজ: `docs/wiki/<Page>.md`
- অনুবাদ: `docs/wiki/<lang>-<Page>.md` (উইকি পেজের নাম আলাদা আলাদা হতে হবে)
- কোনো ফিচার বা সেটিংয়ে প্রতিটি পরিবর্তন → একই পুল রিকোয়েস্টে ইংরেজি পেজ **এবং** 40টি অনুবাদ আপডেট করুন।
- `tests/test_wiki.py` যাচাই করে প্রতিটি পেজ 41টি ভাষাতেই আছে কি না আর উইকির লিংকগুলো থাকা পেজে যায় কি না।
