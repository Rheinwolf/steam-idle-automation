# การมีส่วนร่วม

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · **ไทย** · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ นี่คือคำแปล ฉบับภาษาอังกฤษคือฉบับที่ใช้อ้างอิง

ขอบคุณที่อยากช่วย! ยินดีรับทุกรายงานบั๊ก ทุกไอเดีย และทุกคำแปล

## รายงานบั๊กหรือขอฟีเจอร์
1. กรอกแบบฟอร์ม: [รายงานบั๊ก](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) หรือ [เสนอไอเดีย](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) ไม่มีบัญชี GitHub? เขียนถึง [support@rheinwolf.net](mailto:support@rheinwolf.net)
2. บอกเราว่าโปรแกรมไหน (Python หรือแอปมือถือ) เวอร์ชัน และระบบของคุณ
3. ถ้าทำได้ให้แนบ `steam_idle.log` จาก `Documents/Steam Idle Automation` – **ลบ API key คุกกี้ และรหัสผ่านออกก่อน**

ปัญหาด้านความปลอดภัยห้ามส่งในข้อความธรรมดาหรือโพสต์สาธารณะ: ดู [SECURITY.md](SECURITY.md)

## แก้ไขโค้ด
ใน repository นี้มีเพียงผู้ดูแลโครงการที่เปิด pull request ได้ เพราะหมายเลข pull request แต่ละอันคือหมายเลขเวอร์ชัน คุณยังแก้โค้ดในสำเนาของตัวเองแล้วนำมาให้ดูได้:
1. Fork repository แล้วสร้าง branch จาก `main`
2. รันการทดสอบ:
   - Python: `python -m unittest discover -s tests` (เขียนการทดสอบใหม่เป็น `unittest.TestCase`)
   - แอปมือถือ: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`
3. โพสต์ลิงก์ไปยัง branch ของคุณ: [เริ่มการสนทนา](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)

## กฎของโปรเจกต์
- **ภาษา:** โค้ด คอมเมนต์ และเอกสารเป็นภาษาอังกฤษ ข้อความที่ผู้ใช้เห็นและเอกสารมีคำแปลอีก 40 ภาษาด้วย (`docs/i18n/<lang>/`) กรุณาอัปเดตด้วย หรือบอกในโพสต์ของคุณว่ายังต้องแปล
- **หมายเลขเวอร์ชัน:** ทุกการเปลี่ยนแปลงบน `main` คือหนึ่งเวอร์ชัน และหมายเลขคือลำดับที่: อันที่ 306 คือ 3.0.6 อันที่ 1648 คือ 16.4.8 pull request ใช้หมายเลขเดียวกัน ผู้ดูแลโครงการจึงเปิดเฉพาะเมื่อถึงคิวของมันเป็นอันถัดไป
- **เฉพาะบัญชีของตัวเอง:** ไม่มีฟีเจอร์สำหรับบัญชีของคนอื่น การโกงในเกมผู้เล่นหลายคน หรือการหลบระบบกันโกง
- **รางวัลความสำเร็จปิดไว้เป็นค่าเริ่มต้นเสมอ**
- **ห้ามมีความลับใน repository:** ห้ามคอมมิตคีย์ คุกกี้ รหัสผ่าน หรือไฟล์สำหรับลงลายเซ็น

## หลักปฏิบัติ
เมื่อเข้าร่วม คุณยอมรับ[หลักปฏิบัติ](CODE_OF_CONDUCT.md)
