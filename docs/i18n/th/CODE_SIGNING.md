# นโยบายการลงลายเซ็นโค้ด

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · **ไทย** · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ นี่คือคำแปล ฉบับภาษาอังกฤษคือฉบับที่ใช้อ้างอิง

**ลงลายเซ็นโค้ดฟรีโดย [SignPath.io](https://about.signpath.io/) ใบรับรองโดย [SignPath Foundation](https://signpath.org/)**

**สถานะ:** ยื่นคำขอต่อ SignPath Foundation แล้วและกำลังรอผล จนกว่าจะได้รับอนุมัติ ไฟล์ Windows จะยังไม่มีลายเซ็น

## อะไรบ้างที่ลงลายเซ็น

เฉพาะไฟล์ Windows ที่ GitHub Actions บิลด์จากซอร์สโค้ดของ repository นี้เอง: ไฟล์ `.exe` แบบ Portable ของ Python ตัวติดตั้ง และตัวติดตั้งรวม สิ่งที่บิลด์บนคอมพิวเตอร์ส่วนตัวจะไม่ถูกลงลายเซ็น และโปรเจกต์นี้ไม่เคยลงลายเซ็นให้ไฟล์ที่คนอื่นทำ

## บทบาทในทีม

- **ผู้คอมมิตและผู้ตรวจทาน:** [Rheinwolf](https://github.com/Rheinwolf) (เจ้าของ) การเปลี่ยนแปลงจากคนอื่นทุกคนจะถูกตรวจทานก่อน merge
- **ผู้อนุมัติ:** [Rheinwolf](https://github.com/Rheinwolf) คำขอลงลายเซ็นทุกครั้งอนุมัติด้วยมือ
- ทุกคนที่มีสิทธิ์เข้าถึงใช้การยืนยันตัวตนหลายปัจจัยบน GitHub และ SignPath

## ความเป็นส่วนตัว

โปรแกรมนี้จะไม่ส่งข้อมูลใด ๆ ไปยังระบบอื่นในเครือข่าย เว้นแต่ผู้ใช้หรือผู้ที่ติดตั้งหรือดูแลโปรแกรมจะสั่งโดยเฉพาะ โปรแกรมคุยกับ Steam (ร้านค้า ชุมชน Web API) เพราะนั่นคืองานของมัน และคุยกับ IsThereAnyDeal (ราคา) กับ GitHub (หาอัปเดต) เฉพาะเมื่อคุณเปิดใช้ ไม่มีการเก็บข้อมูลการใช้งาน

## รายงานปัญหา

เจอไฟล์ที่ลงลายเซ็นแล้วแต่ทำสิ่งที่ไม่ควรทำ? กรุณาทำตาม[นโยบายความปลอดภัย](SECURITY.md)
