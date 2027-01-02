# นโยบายความปลอดภัย

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · **ไทย** · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ นี่คือคำแปล ฉบับภาษาอังกฤษคือฉบับที่ใช้อ้างอิง

## เวอร์ชันที่รองรับ
มีเพียง**รีลีสล่าสุด**ที่ได้รับการแก้ไขด้านความปลอดภัย กรุณาอัปเดตก่อนรายงาน – โปรแกรมพีซีและแอปมือถือหาอัปเดตเอง

| เวอร์ชัน | รองรับ |
|---|---|
| รีลีส 3.x ล่าสุด | ✅ |
| รีลีสเก่ากว่า | ❌ |

## รายงานช่องโหว่
**กรุณาอย่าเปิด issue สาธารณะสำหรับปัญหาด้านความปลอดภัย**

1. ไปที่[แท็บ Security](https://github.com/Rheinwolf/steam-idle-automation/security) แล้วคลิก **Report a vulnerability** (รายงานส่วนตัว มีเพียงผู้ดูแลโครงการที่เห็น)
2. อธิบายว่าอะไรได้รับผลกระทบ (โปรแกรม เวอร์ชัน ระบบ) ทำซ้ำได้อย่างไร และผู้โจมตีทำอะไรได้บ้าง
3. ห้ามใส่ API key จริง คุกกี้ Steam หรือรหัสผ่านของคุณ

## หลังจากนั้นเกิดอะไรขึ้น
- คุณจะได้คำตอบแรกภายใน **7 วัน**
- ปัญหาที่ยืนยันแล้วจะแก้ในรีลีสใหม่โดยเร็วที่สุด เรื่องร้ายแรงมาก่อน
- ถ้าคุณต้องการ เราจะใส่ชื่อคุณไว้ในบันทึกการเปลี่ยนแปลง
- กรุณาให้เวลาเราแก้ปัญหาตามสมควรก่อนพูดถึงมันในที่สาธารณะ

## ส่วนที่อ่อนไหวเป็นพิเศษ
- **คุกกี้เข้าสู่ระบบ Steam** สำหรับ Free Packages (เก็บไว้ใน Windows Credential Manager)
- **Steam Web API key** ใน `config.json`
- **รีโมตมือถือ:** เว็บเซิร์ฟเวอร์ในเครื่อง รหัสจับคู่ ใบรับรอง TLS และการตรึงใบรับรอง
- **โปรเซสตัวทำงาน** ที่โหลด `steam_api64.dll` / `steamclient64.dll`
- **การหาอัปเดตและตัวติดตั้ง**

## นอกขอบเขต
- ปัญหาที่จะเกิดได้ก็ต่อเมื่อมีคนควบคุมพีซีหรือบัญชี Windows ของคุณอยู่แล้ว
- กฎหรือขีดจำกัดของ Steam เอง (เช่น ขีดจำกัดไลเซนส์ฟรี)
- บั๊กใน Steam, Windows หรือซอฟต์แวร์อื่นที่เราไม่ได้แจกจ่าย
