# ڈویلپر گائیڈ

## ریپوزٹری کی ترتیب

| پاتھ | مواد |
|---|---|
| `src/steam_idle/` | Python/Qt پروگرام (`app.py` انٹرفیس, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = ایک گیم, `library.py`, `freepackages.py`، ٹولز …) |
| `mobile/` | فون ایپ (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Python ٹیسٹ (`unittest`)، C میں نقلی Steam لائبریریاں |
| `packaging/` | PyInstaller/Inno Setup اسکرپٹس، بلڈ کے مددگار |
| `docs/` | `REMOTE_API.md`، ترجمے یہاں `docs/i18n/<lang>/`, **یہ وکی یہاں `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## چلائیں اور آزمائیں

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: گرافیکل انٹرفیس
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI میں unittest چلتا ہے – ٹیسٹ unittest.TestCase کے طور پر لکھیں
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

ورکر `STATUS starting|achievements|running|finished|stopped|error` چھاپتا ہے؛ ایگزٹ کوڈ `0` مکمل/روکا گیا، `2` لائبریری کا مسئلہ، `3` Steam شروع نہیں ہو سکا۔

## پروجیکٹ کے قواعد

- سب کچھ یہاں **انگریزی**، ساتھ میں 40 ترجمے: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- ایک ہی مشترکہ ورژن نمبر `VERSION`، `src/steam_idle/__init__.py`، `mobile/ios-native/project.yml` میں۔ کبھی دو ہندسوں والے حصے نہیں (2.10.0 نہیں)؛ چھوٹی چیزیں = پیچ کا قدم۔
- ہر ورژن: `CHANGELOG.md`، `CHANGELOG-Python.md` (اور فون ایپ بدلی ہو تو `CHANGELOG-Mobile.md`) میں اندراجات، نیز ان کے 40 ترجمے۔
- ریپوزٹری **SHA-256 آبجیکٹ IDs** استعمال کرتی ہے: `actions/checkout` کام نہیں کرتا، ورک فلوز `git init --object-format=sha256` استعمال کرتے ہیں۔
- ڈیٹا فائلیں صرف **safe_store** (`src/steam_idle/safe_store.py`) سے محفوظ کریں: منفرد عارضی فائل، جانچ، `.bak`، لاک اور انضمام جب کئی پروگرام محفوظ کر رہے ہوں (ونڈو، سرور موڈ)۔ مشترکہ ٹیسٹ ڈیٹا: `tests/fixtures/shared/`۔

## ریلیز

`main` پر ہر پش ایک ریلیز `v<VERSION>` بناتا ہے: Windows Setup/Portable، macOS `.dmg`/Portable، Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64)، Android `.apk`، بغیر دستخط iOS `.ipa`، سورس ZIP اور ایک GHCR Docker پیکیج۔ Mac اور iPhone کی فائلیں ریلیز کے بعد آتی ہیں (`mac-files.yml`)۔

ریلیز تبھی بنتی ہے جب جاب `verify` (`python -m unittest`) کامیاب ہو چکا ہو۔

## SQLite (1.3.3)

پروگرام `third_party/sqlite` میں مقرر کردہ SQLite استعمال کرتا ہے (`VERSION.json` میں ورژن اور sqlite.org کی ہر فائل کا SHA3-256 ہے)۔ Python ایپ کا Windows بلڈ اسی ورژن کی سرکاری `sqlite3.dll` لیتا ہے۔ CI جاب *SQLite is the newest release* تب سرخ ہوتا ہے جب sqlite.org کے پاس نیا ورژن ہو: `python packaging/sqlite_latest.py --update` چلائیں اور `third_party/sqlite` کمٹ کریں۔

## Free Packages کا کیش ہر قسم کے لیے (1.3.4)

اسٹور کی تلاش ہر قسم کے مواد کے لیے ایک بار چلتی ہے (`stream_all_kinds` / `FreeScanOptions.onlyKind`)، دکھائی جانے والی اقسام پہلے؛ فلٹر دکھاتے وقت لگتا ہے (`cached_kinds_view` / `filterAndSort`)۔ `cache_store` ہر بار محفوظ کرنے کے بعد غیر فعال `wal_checkpoint` اور بند ہوتے وقت `TRUNCATE` چلاتا ہے؛ `info()` `items` والے حصے کو اندراجات اور ہر قطار کو سائز کے طور پر گنتا ہے۔

## ہر پل ریکویسٹ کے لیے جھلک والا Setup (1.3.5)

`.github/workflows/preview-setup.yml` پہلے x64 Setup بناتا ہے، پھر `installer_combo.iss` سے مشترکہ `…-Windows-Setup.exe` (ARM64 پروگرام چھوڑ دیے جاتے ہیں، اسکرپٹ انہیں صرف موجود ہونے پر شامل کرتا ہے)، Setup کی ونڈو کی خود جانچ چلاتا ہے اور اسے آرٹیفیکٹ `preview-windows-setup` کے طور پر اپ لوڈ کرتا ہے (7 دن رہتا ہے)۔ اسی پل ریکویسٹ پر نیا پش پرانے بلڈ کو منسوخ کر دیتا ہے۔

## زبان شامل کریں (3.6.0)

ڈیسک ٹاپ ایپ کے تمام متن `languages/<code>.json` میں ہیں، ہر زبان کی ایک فائل، موضوع کے حساب سے ترتیب شدہ۔ نئی زبان کے لیے کوئی کوڈ نہیں چاہیے:

1. `python packaging/languages.py new <code> <نام> <انگریزی نام>` انگریزی متن والی فائل بناتا ہے۔ اس کی پہلی سطر زبان کا نام اور سسٹموں میں اس کا نام بتاتی ہے؛ کوئی اور فہرست نہیں (3.6.5)۔
2. اس کا ترجمہ کریں اور `{curly brackets}` میں جو کچھ ہے اسے ویسا ہی رہنے دیں۔ `python packaging/languages.py open <code>` دکھاتا ہے کہ ابھی کیا باقی ہے۔
3. `python packaging/languages.py write` اور پھر `check`۔ اس سے زبان Setups میں بھی شامل ہو جاتی ہے۔
4. فون ایپس، براؤزر ایکسٹینشن، پلگ اِن، یہ وکی، README اور تبدیلیوں کی فہرستیں بھی اس میں شامل ہیں۔ `python packaging/language_complete.py <code>` دکھاتا ہے کہ کیا باقی ہے؛ زبان تبھی جاری ہوتی ہے جب کچھ باقی نہ ہو۔ صرف بولی (`dialect_of`) کو وکی، تبدیلیوں کی فہرستوں اور Setup کے سوال کی ضرورت نہیں۔ اس کی اپنی README بھی نہیں ہوتی: اس کی زبان کی README چند سطروں میں اس کا تعارف کراتی ہے، اور باقی وکی صفحہ `<زبان>-Dialects` بتاتا ہے۔

## اس وکی کو تازہ رکھنا

وکی ریپوزٹری میں **`docs/wiki/`** میں رہتی ہے۔ ورک فلو `wiki.yml` اسے `main` پر ہر اس پش پر GitHub وکی میں کاپی کرتا ہے جو `docs/wiki/` کو چھیڑے۔ **وکی کی ویب سائٹ پر صفحات میں ترمیم نہ کریں** – وہ اوور رائٹ ہو جاتے ہیں۔

- انگریزی صفحات: `docs/wiki/<Page>.md`
- ترجمے: `docs/wiki/<lang>-<Page>.md` (وکی کے صفحوں کے نام منفرد ہونے چاہئیں)
- کسی خصوصیت یا سیٹنگ میں ہر تبدیلی → انگریزی صفحہ **اور** 40 ترجمے اسی پل ریکویسٹ میں اپ ڈیٹ کریں۔
- `tests/test_wiki.py` جانچتا ہے کہ ہر صفحہ تمام 41 زبانوں میں موجود ہے اور وکی کے لنکس موجودہ صفحوں کی طرف جاتے ہیں۔
