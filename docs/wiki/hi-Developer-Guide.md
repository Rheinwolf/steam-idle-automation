# डेवलपर गाइड

## रिपॉज़िटरी की बनावट

| पथ | सामग्री |
|---|---|
| `src/steam_idle/` | Python/Tkinter प्रोग्राम (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = एक गेम, `library.py`, `freepackages.py`, टूल …) |
| `flutter_preview/` | Flutter/Dart प्रोग्राम (`lib/main.dart`, `lib/core/*`, Dart वर्कर `bin/steam_worker.dart`) |
| `mobile/` | फ़ोन ऐप (Flutter, Android + iOS) |
| `tests/` | Python टेस्ट (`unittest`), C में बनी नकली Steam लाइब्रेरी |
| `packaging/` | PyInstaller/Inno Setup स्क्रिप्ट, बिल्ड सहायक |
| `docs/` | `REMOTE_API.md`, `docs/i18n/<lang>/` में अनुवाद, **यह विकी `docs/wiki/` में** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `wiki.yml` |

## चलाना और टेस्ट

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI unittest इस्तेमाल करता है – टेस्ट unittest.TestCase के रूप में लिखें
cd flutter_preview && flutter test
```

वर्कर `STATUS starting|achievements|running|finished|stopped|error` छापता है; exit code `0` पूरा/रुका, `2` लाइब्रेरी समस्या, `3` Steam init failed।

## प्रोजेक्ट के नियम

- सब कुछ **अंग्रेज़ी** में, साथ में 16 अनुवाद: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi`।
- **दोनों प्रोग्राम** को हर सुविधा मिलती है (सुविधा समानता)।
- एक साझा संस्करण संख्या `VERSION`, `src/steam_idle/__init__.py`, `flutter_preview/pubspec.yaml`, `mobile/pubspec.yaml`, `flutter_preview/lib/main.dart` में `kAppVersion` और `mobile/lib/version.dart` में। कभी दो अंकों वाले हिस्से नहीं (2.10.0 नहीं); छोटी चीज़ें = पैच कदम।
- हर संस्करण: `CHANGELOG-Python.md`, `CHANGELOG-Flutter.md` (और फ़ोन ऐप बदला हो तो `CHANGELOG-Mobile.md`) में प्रविष्टियाँ और उनके 16 अनुवाद।
- रिपॉज़िटरी **SHA-256 ऑब्जेक्ट ID** इस्तेमाल करती है: `actions/checkout` काम नहीं करता, वर्कफ़्लो `git init --object-format=sha256` इस्तेमाल करते हैं।
- डेटा फ़ाइलें सिर्फ़ **safe_store** (`src/steam_idle/safe_store.py` / `flutter_preview/lib/core/safe_store.dart`) से सहेजें: अनोखी अस्थायी फ़ाइल, जाँच, `.bak`, लॉक और दोनों प्रोग्राम के सहेजने पर मिलान। दोनों ऐप के साझा टेस्ट डेटा: `tests/fixtures/shared/`।

## रिलीज़

`main` पर हर push एक रिलीज़ `v<VERSION>` बनाता है: दोनों प्रोग्राम के Windows Setup/Portable + Combo Setup, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, बिना साइन iOS `.ipa`, सोर्स ZIP और एक GHCR Docker पैकेज। Mac और iPhone की फ़ाइलें रिलीज़ के बाद जोड़ी जाती हैं (`mac-files.yml`)।

रिलीज़ तभी बनती है जब `verify` जॉब (सभी Python और Flutter टेस्ट और `flutter analyze`) पास हो जाए।

## SQLite (3.7.6)

दोनों प्रोग्राम `third_party/sqlite` में तय SQLite इस्तेमाल करते हैं (`VERSION.json` में संस्करण और sqlite.org की हर फ़ाइल का SHA3-256 है)। Flutter ऐप `flutter_preview/pubspec.yaml` के `hooks` हिस्से से `sqlite3.c` कंपाइल करता है; Python ऐप का Windows बिल्ड उसी संस्करण की आधिकारिक `sqlite3.dll` लेता है। sqlite.org पर नया संस्करण आते ही CI जॉब *SQLite is the newest release* लाल हो जाता है: `python packaging/sqlite_latest.py --update` चलाएँ और `third_party/sqlite` कमिट करें। `sqlite3.c` और `sqlite3.h` git में नहीं रखे जाते (कोड स्कैनर SQLite कोड को हमारा मान लेते): `python packaging/sqlite_latest.py --fetch` हर Flutter बिल्ड से पहले इन्हें तय SHA3-256 से जाँचकर डाउनलोड करता है – इसे स्थानीय रूप से भी एक बार चलाएँ।

## प्रकार के अनुसार Free Packages कैश (3.7.7)

Store खोज हर सामग्री-प्रकार के लिए एक बार चलती है (`stream_all_kinds` / `FreeScanOptions.onlyKind`), दिखाए गए प्रकार पहले; फ़िल्टर दिखाते समय लगता है (`cached_kinds_view` / `filterAndSort`)। `cache_store` हर सेव के बाद passive `wal_checkpoint` और बंद करते समय `TRUNCATE` करता है; `info()` `items` हिस्से को एंट्री और हर पंक्ति को आकार में गिनता है।

## हर पुल रिक्वेस्ट का प्रीव्यू सेटअप (3.7.8)

`.github/workflows/preview-setup.yml` Python और Flutter के x64 सेटअप समानांतर बनाता है, फिर `installer_combo.iss` से साझा `…-Windows-Setup.exe` (ARM64 प्रोग्राम छोड़कर; स्क्रिप्ट उन्हें तभी जोड़ती है जब वे मौजूद हों), सेटअप विंडो का सेल्फ़-टेस्ट चलाता है और उसे `preview-windows-setup` आर्टिफ़ैक्ट के रूप में अपलोड करता है (7 दिन तक)। उसी पुल रिक्वेस्ट पर नया पुश पुराना बिल्ड रद्द कर देता है।

## इस विकी को अद्यतन रखना

विकी रिपॉज़िटरी में **`docs/wiki/`** में रहती है। वर्कफ़्लो `wiki.yml` उसे `main` पर हर उस push पर GitHub विकी में कॉपी करता है जो `docs/wiki/` को छूता है। **विकी वेबसाइट पर पेज संपादित न करें** – वे ओवरराइट हो जाते हैं।

- अंग्रेज़ी पेज: `docs/wiki/<Page>.md`
- अनुवाद: `docs/wiki/<lang>-<Page>.md` (विकी पेज नाम अद्वितीय होने चाहिए)
- किसी सुविधा या सेटिंग में हर बदलाव → उसी pull request में अंग्रेज़ी पेज **और** 16 अनुवाद अपडेट करें।
- `tests/test_wiki.py` जाँचता है कि हर पेज सभी 17 भाषाओं में मौजूद है और विकी लिंक मौजूद पेजों की ओर जाते हैं।
