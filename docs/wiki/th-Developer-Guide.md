# คู่มือนักพัฒนา

## โครงสร้าง repository

| ที่อยู่ | เนื้อหา |
|---|---|
| `src/steam_idle/` | โปรแกรม Python/Qt (`app.py` GUI, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = หนึ่งเกม, `library.py`, `freepackages.py`, เครื่องมือ …) |
| `mobile/` | แอปมือถือ (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | การทดสอบ Python (`unittest`) ไลบรารี Steam จำลองใน C |
| `packaging/` | สคริปต์ PyInstaller/Inno Setup ตัวช่วยบิลด์ |
| `docs/` | `REMOTE_API.md`, คำแปลใน `docs/i18n/<lang>/`, **วิกินี้ใน `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## รันและทดสอบ

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: GUI
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: CI ใช้ unittest – เขียนการทดสอบเป็น unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

ตัวทำงานพิมพ์ `STATUS starting|achievements|running|finished|stopped|error` รหัสจบการทำงาน `0` เสร็จ/หยุด `2` ปัญหาไลบรารี `3` เริ่มต้น Steam ไม่สำเร็จ

## กฎของโปรเจกต์

- ทุกอย่างใน **ภาษาอังกฤษ**, พร้อมคำแปล 40 ภาษา: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- หมายเลขเวอร์ชันเดียวใช้ร่วมกันใน `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml` แต่ละส่วนไม่เคยมีสองหลัก (ไม่มี 2.10.0) เรื่องเล็ก = ขยับเลขท้าย
- ทุกเวอร์ชัน: เขียนรายการใน `CHANGELOG.md`, `CHANGELOG-Python.md` (และ `CHANGELOG-Mobile.md` ถ้าแอปมือถือเปลี่ยน) พร้อมคำแปล 40 ภาษา
- repository ใช้ **SHA-256 object ID**: `actions/checkout` ใช้ไม่ได้ เวิร์กโฟลว์จึงใช้ `git init --object-format=sha256`
- บันทึกไฟล์ข้อมูลผ่าน **safe_store** เท่านั้น (`src/steam_idle/safe_store.py`): ไฟล์ชั่วคราวชื่อไม่ซ้ำ ตรวจสอบ `.bak` ล็อกและรวมเมื่อหลายโปรแกรมบันทึกพร้อมกัน (หน้าต่าง โหมดเซิร์ฟเวอร์) ข้อมูลทดสอบที่ใช้ร่วมกัน: `tests/fixtures/shared/`

## วางขาย

ทุก push ไปที่ `main` สร้างหนึ่งรีลีส `v<VERSION>`: Windows Setup/Portable, macOS `.dmg`/Portable, Linux `.AppImage`/`.tar.gz`/`.deb` (x86_64 + arm64), Android `.apk`, iOS `.ipa` ที่ไม่มีลายเซ็น, ZIP ของซอร์ส และแพ็กเกจ Docker บน GHCR ไฟล์สำหรับ Mac และ iPhone ตามมาหลังรีลีส (`mac-files.yml`)

รีลีสจะบิลด์ก็ต่อเมื่องาน `verify` (`python -m unittest`) ผ่านแล้ว

## SQLite (1.3.3)

โปรแกรมใช้ SQLite ที่ตรึงไว้ใน `third_party/sqlite` (`VERSION.json` เก็บเวอร์ชันและ SHA3-256 ของทุกไฟล์จาก sqlite.org) บิลด์ Windows ของแอป Python ใช้ `sqlite3.dll` ทางการของเวอร์ชันนั้น งาน CI *SQLite is the newest release* จะเป็นสีแดงเมื่อ sqlite.org มีตัวใหม่กว่า: รัน `python packaging/sqlite_latest.py --update` แล้วคอมมิต `third_party/sqlite`

## แคช Free Packages แยกตามประเภท (1.3.4)

การค้นหาร้านค้ารันหนึ่งครั้งต่อประเภทเนื้อหา (`stream_all_kinds` / `FreeScanOptions.onlyKind`) ประเภทที่แสดงมาก่อน ตัวกรองใช้ตอนแสดงผล (`cached_kinds_view` / `filterAndSort`) `cache_store` รัน `wal_checkpoint` แบบ passive หลังบันทึกทุกครั้งและ `TRUNCATE` ตอนปิด `info()` นับส่วน `items` เป็นรายการและนับทุกแถวเป็นขนาด

## ตัวอย่างตัวติดตั้งต่อ pull request (1.3.5)

`.github/workflows/preview-setup.yml` สร้างตัวติดตั้ง x64 แล้วสร้าง `…-Windows-Setup.exe` แบบรวมด้วย `installer_combo.iss` (ไม่รวมโปรแกรม ARM64 สคริปต์จะเพิ่มให้เฉพาะเมื่อมี) รันการทดสอบตัวเองของหน้าต่างติดตั้ง แล้วอัปโหลดเป็น artifact `preview-windows-setup` (เก็บ 7 วัน) push ใหม่ไปที่ pull request เดียวกันจะยกเลิกบิลด์เก่า

## เพิ่มภาษา (3.6.0)

ข้อความทั้งหมดของแอปเดสก์ท็อปอยู่ใน `languages/<code>.json` หนึ่งไฟล์ต่อภาษา เรียงตามหัวข้อ ภาษาใหม่ไม่ต้องใช้โค้ดเลย:

1. `python packaging/languages.py new <code> <ชื่อ> <ชื่อภาษาอังกฤษ>` สร้างไฟล์พร้อมข้อความภาษาอังกฤษ บรรทัดแรกบอกชื่อภาษาและชื่อที่ระบบต่าง ๆ ใช้เรียก ไม่มีรายการอื่นอีก (3.6.5)
2. แปลไฟล์นั้นและปล่อยทุกอย่างใน `{curly brackets}` ไว้ตามเดิม `python packaging/languages.py open <code>` แสดงว่ายังขาดอะไร
3. `python packaging/languages.py write` แล้วตามด้วย `check` ขั้นตอนนี้เพิ่มภาษาลงในตัวติดตั้งด้วย
4. แอปมือถือ ส่วนขยายเบราว์เซอร์ ปลั๊กอิน วิกินี้ README และบันทึกการเปลี่ยนแปลงก็รวมอยู่ด้วย `python packaging/language_complete.py <code>` จะแสดงสิ่งที่ยังขาด ภาษาหนึ่งจะเผยแพร่ก็ต่อเมื่อไม่ขาดอะไรแล้ว มีเพียงภาษาถิ่น (`dialect_of`) ที่ไม่ต้องมีวิกิ บันทึกการเปลี่ยนแปลง และคำถามใน Setup และไม่มี README ของตัวเองเช่นกัน: README ของภาษาหลักแนะนำไว้สั้น ๆ ส่วนที่เหลืออยู่ในหน้าวิกิ `<ภาษา>-Dialects`

## ดูแลวิกินี้ให้เป็นปัจจุบัน

วิกิอยู่ใน **`docs/wiki/`** ใน repository เวิร์กโฟลว์ `wiki.yml` คัดลอกไปที่วิกิ GitHub ทุกครั้งที่ push ไป `main` และแตะ `docs/wiki/` **อย่าแก้หน้าบนเว็บไซต์วิกิ** – มันจะถูกเขียนทับ

- หน้าภาษาอังกฤษ: `docs/wiki/<Page>.md`
- คำแปล: `docs/wiki/<lang>-<Page>.md` (ชื่อหน้าวิกิต้องไม่ซ้ำกัน)
- ทุกการเปลี่ยนแปลงของฟีเจอร์หรือการตั้งค่า → อัปเดตหน้าภาษาอังกฤษ **และ** คำแปล 40 ภาษาใน pull request เดียวกัน
- `tests/test_wiki.py` ตรวจว่าทุกหน้ามีครบทั้ง 41 ภาษา และลิงก์วิกิชี้ไปยังหน้าที่มีอยู่จริง
