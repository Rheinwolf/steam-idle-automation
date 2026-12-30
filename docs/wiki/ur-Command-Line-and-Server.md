# کمانڈ لائن اور سرور موڈ ⌨️

کمانڈز لکھ کر سب کچھ شروع کریں، روکیں اور دیکھیں، یا پروگرام کو ونڈو کے بغیر چلنے دیں، مثلاً گھر کے سرور پر۔ وہاں Steam چل رہا ہو اور لاگ ان ہو۔ اسے صرف یہ کمپیوٹر اور آپ کا صارف اکاؤنٹ استعمال کر سکتے ہیں۔

ونڈو کو گاڑی کا ڈیش بورڈ سمجھیں۔ کمانڈ لائن ریموٹ والی چابی ہے، اور سرور موڈ وہی انجن ہے، بس ڈیش بورڈ کے بغیر۔

> صرف Python پروگرام (1.5.5 سے)، Windows، macOS اور Linux۔ یہ وہی سیٹنگز اور وہی پیش رفت استعمال کرتا ہے جو ونڈو کرتی ہے۔

## کمانڈ کہاں ہے؟

*سیٹنگز → کمانڈ لائن اور سرور موڈ* آپ کے کمپیوٹر کے لیے بالکل درست لائن دکھاتا ہے۔ عام طور پر:

| | کمانڈ |
|---|---|
| Windows (پروگرام کے فولڈر میں) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb، .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (سورس کوڈ سے) | `python -m steam_idle.cli status` |

## کمانڈز

| کمانڈ | کیا کرتی ہے |
|---|---|
| `steam-idle status` | دکھاتی ہے کہ کیا چل رہا ہے، کہاں تک پہنچا اور کب مکمل ہو گا |
| `steam-idle start playtime` | کھیل کا وقت شروع کرتی ہے |
| `steam-idle start achievements --yes` | اچیومنٹس ان لاک کرنا شروع کرتی ہے، صرف `--yes` کے ساتھ |
| `steam-idle stop` | ایک کام یا سب کچھ روکتی ہے |
| `steam-idle game 220` | ایک گیم شروع کرتی ہے، یا چل رہی ہو تو روک دیتی ہے |
| `steam-idle slots 10` | ایک ساتھ 10 گیمز آئیڈل کرتی ہے |
| `steam-idle list` | گیمز کی فہرست دکھاتی ہے; نیز `running`, `open`, `done`, `checked` |
| `steam-idle log` | لاگ کی تازہ ترین لائنیں دکھاتی ہے |
| `steam-idle remote on` | فون ریموٹ آن کرتی ہے، پتہ، کوڈ اور QR کوڈ دکھاتی ہے |
| `steam-idle relay show` | باہر سے فون ریموٹ: نیز `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR کوڈ جو فون کو کہیں سے بھی جوڑتا ہے (`--no-qr`: صرف لنک) |
| `steam-idle notify-test` | Discord، Telegram، Home Assistant یا آپ کے اپنے پتے پر ٹیسٹ پیغام (`discord`، `telegram`، `home`، `web`) |
| `steam-idle phones` | جوڑے گئے فون دکھاتی ہے؛ ایک فون کے لیے `role`، `rename` اور `remove` بھی |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | سیٹنگز دکھاتی ہے، یا کوئی ایک بدلتی ہے |
| `steam-idle check` | Steam، لاگ ان اور ڈیٹا فولڈر جانچتی ہے |
| `steam-idle quit` | سرور موڈ ختم کرتی ہے اور اس کی گیمز صاف طریقے سے بند کرتی ہے |

`--json` جواب اسکرپٹس کے لیے چھاپتا ہے، `--help` ہر کمانڈ سمجھاتا ہے۔

## اسکرپٹس کے لیے ایگزٹ کوڈ

| کوڈ | مطلب |
|---|---|
| 0 | ہو گیا |
| 1 | انکار، یا کوئی خرابی ہوئی |
| 2 | غلط کمانڈ |
| 3 | نہ ونڈو چل رہی ہے نہ سرور موڈ |
| 4 | Steam موجود نہیں یا کوئی لاگ ان نہیں |
| 5 | پروگرام پہلے ہی چل رہا ہے |

## سرور موڈ: سرے سے کوئی ونڈو نہیں

اس کمپیوٹر پر Steam کھلا اور سائن ان ہونا چاہیے۔ پھر:

```bash
steam-idle serve playtime
```

باقی سب سیٹنگز سے آتا ہے؛ `steam-idle serve --help` ایک رن کے آپشنز دکھاتا ہے۔ اگر Steam بند یا سائن آؤٹ ہو جائے تو سرور وقفہ کرتا ہے اور بعد میں خود جاری رہتا ہے۔ *Ctrl+C* یا `steam-idle quit` اسے صاف طریقے سے ختم کرتا ہے۔

`steam-idle serve playtime --playlist "Name"` کسی پلے لسٹ کو نام سے شروع کرتا ہے۔ `paid` صرف خریدی ہوئی گیمز لیتا ہے، `library` پوری لائبریری۔ (2.0.8) `free` صرف مفت گیمز لیتا ہے، `free-first` اور `paid-first` ایک قسم کے بعد دوسری۔ `touch` ہر گیم کو چند منٹ چلاتا ہے۔ (3.0.3)

Linux پر خود شروع ہونا: اسے اس نام سے محفوظ کریں `~/.config/systemd/user/steam-idle.service`، پھر چلائیں `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) ڈاؤن لوڈ کریں اور `docker compose up -d` سے شروع کریں۔
2. `docker compose logs` براؤزر ونڈو کا پاس ورڈ دکھاتا ہے۔
3. `http://localhost:6080/vnc.html` کھولیں، Steam کی انسٹالیشن سے اتفاق کریں اور ”Remember me“ کے ساتھ خود سائن ان کریں۔ پروگرام یہ قدم آپ کی جگہ کبھی نہیں اٹھاتا اور آپ کا پاس ورڈ کبھی نہیں دیکھتا۔
4. اس کے بعد یہ خود کام کرتا ہے۔ `docker compose exec steam-idle steam-idle status` سے دیکھیں۔
5. اپ ڈیٹ: `docker compose pull && docker compose up -d`۔ Steam، سائن ان اور پیش رفت والیوم میں رہتے ہیں۔

## کیا نہیں چلتا

- **اصل اکاؤنٹ سے نہیں آزمایا گیا:** آغاز، Steam کی ونڈو، سائن ان کا صفحہ اور صاف بندش کنٹینر میں آزمائے گئے ہیں۔ وہاں سائن ان کرنا اور آئیڈل کرنا نہیں، کیونکہ ڈویلپرز کی ٹیسٹ مشین پر کوئی Steam اکاؤنٹ نہیں۔
- Steam کے بغیر کچھ نہیں چلتا: خود Steam کا چلنا اور سائن ان ہونا ضروری ہے، سرور پر بھی۔ کبھی کبھی Steam نیا سائن ان مانگتا ہے، تب قدم 3 دوبارہ کرنا ہوتا ہے۔
- Free Packages اور ٹریڈنگ کارڈز کو ونڈو چاہیے، کیونکہ وہ براؤزر میں سائن ان استعمال کرتے ہیں۔
- امیج کو x86-64 پروسیسر چاہیے۔ Raspberry Pi اسے نہیں چلا سکتا۔
- Steam اپنا سینڈ باکس خود بناتا ہے، اس لیے کنٹینر کو `seccomp=unconfined` چاہیے (Ubuntu 24.04 پر `apparmor=unconfined` بھی)۔ اس سے کنٹینر کی دیواریں تھوڑی پتلی ہو جاتی ہیں۔

## حفاظت

- کمانڈ لائن صرف یہ کمپیوٹر اور آپ کا صارف اکاؤنٹ استعمال کر سکتا ہے۔
- اچیومنٹس ان لاک کرنے کے لیے ہر بار `--yes` چاہیے، اور سیٹنگز میں اسے مکمل طور پر منع کیا جا سکتا ہے۔
- پورٹ 6080 کبھی انٹرنیٹ پر نہ کھولیں: جو اندر آ گیا وہ آپ کے Steam اکاؤنٹ کے سامنے بیٹھا ہے۔ کسی اور کمپیوٹر سے `ssh -L 6080:localhost:6080 user@server` استعمال کریں۔
- کلیدیں اور پاس ورڈ کبھی نہیں دکھائے جاتے۔ انہیں `steam-idle config set KEY --stdin` سے درج کریں، تاکہ وہ کمانڈز کی ہسٹری میں نہ رہ جائیں۔
