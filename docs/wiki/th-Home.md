# Steam Idle Automation – วิกิ

> 🌍 **ภาษา:** [English](Home) · [Deutsch](de-Home) · [Français](fr-Home) · [Español](es-Home) · [Italiano](it-Home) · [Português (BR)](pt-BR-Home) · [Nederlands](nl-Home) · [Polski](pl-Home) · [Русский](ru-Home) · [Українська](uk-Home) · [Türkçe](tr-Home) · [日本語](ja-Home) · [简体中文](zh-CN-Home) · [繁體中文](zh-TW-Home) · [한국어](ko-Home) · [العربية](ar-Home) · [हिन्दी](hi-Home) · [Bahasa Indonesia](id-Home) · [Tiếng Việt](vi-Home) · **ไทย** · [বাংলা](bn-Home) · [اردو](ur-Home) · [Español (Latinoamérica)](es-419-Home) · [Português (Portugal)](pt-PT-Home) · [Bahasa Melayu](ms-Home) · [Čeština](cs-Home) · [Magyar](hu-Home) · [Română](ro-Home) · [Svenska](sv-Home) · [Ελληνικά](el-Home) · [Български](bg-Home) · [Dansk](da-Home) · [Suomi](fi-Home) · [Norsk bokmål](nb-Home) · [Hrvatski](hr-Home) · [Slovenčina](sk-Home) · [Lietuvių](lt-Home) · [Slovenščina](sl-Home) · [Latviešu](lv-Home) · [Eesti](et-Home) · [Gaeilge](ga-Home)

Steam Idle Automation ไล่ไปตามไลบรารี Steam **ของคุณเอง**: เก็บเวลาเล่น ปลดล็อกรางวัลความสำเร็จถ้าคุณต้องการ รับแพ็กเกจ Steam ฟรี และเก็บการ์ดสะสม – โดยไม่เริ่มเกมจริง Steam เห็นแค่โปรเซสช่วยเล็ก ๆ ที่มองไม่เห็นซึ่ง "เป็น" เกมนั้น

คิดเสียว่าเป็นตัวแทนมารยาทดี: มันนั่งที่ของเกมให้นาฬิกาเดินต่อ แต่ไม่เคยแตะตัวเกมเลย

## ฉันต้องการหน้าไหน?

| ฉันอยาก … | หน้า |
|---|---|
| ดาวน์โหลดและติดตั้งโปรแกรม | [การติดตั้ง](th-Installation) |
| เริ่มเป็นครั้งแรก | [เริ่มต้นใช้งาน](th-Getting-Started) |
| เก็บเวลาเล่น | [เวลาเล่น](th-Playtime) |
| ปลดล็อกรางวัลความสำเร็จ | [รางวัลความสำเร็จ](th-Achievements) |
| รับเกมและไลเซนส์ฟรี | [Free Packages](th-Free-Packages) |
| ใช้การ์ด สิ่งที่อยากได้ คีย์ เซฟเกม พื้นที่ดิสก์ … | [เครื่องมือเสริม](th-Extra-Tools) |
| ควบคุมพีซีจากมือถือ | [รีโมตมือถือ](th-Phone-Remote) |
| ดูสถานะการปั่นเวลาบน Steam Deck | [Steam Deck](th-Phone-Remote#steam-deck-435) |
| ถามหรือควบคุมโปรแกรมจากแอป AI (Claude, ChatGPT …) | [ผู้ช่วย AI (MCP)](th-AI-Assistants) |
| ใช้คำสั่งพิมพ์หรือรันบนเซิร์ฟเวอร์โดยไม่มีหน้าต่าง | [บรรทัดคำสั่งและโหมดเซิร์ฟเวอร์](th-Command-Line-and-Server) |
| หาการตั้งค่าสักอย่าง | [คู่มืออ้างอิงการตั้งค่า](th-Settings-Reference) |
| รู้ว่าโปรแกรมเขียนไฟล์อะไรบ้าง | [ข้อมูลและความเป็นส่วนตัว](th-Data-and-Privacy) |
| แก้ปัญหา | [คำถามที่พบบ่อยและการแก้ปัญหา](th-FAQ) |
| สร้างหรือเปลี่ยนโค้ด | [คู่มือนักพัฒนา](th-Developer-Guide) |

## โปรแกรมเดียวสำหรับพีซี

Steam Idle Automation เป็น **โปรแกรมเดียว** สำหรับ Windows, macOS และ Linux หน้าต่างเหมือนกันทุกที่

**โปรแกรม Flutter สำหรับพีซีสิ้นสุดแล้ว:** เวอร์ชันสุดท้ายคือ v2.2.8 และยังหาได้บน[หน้าของมันเอง](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8) ที่ติดตั้งไว้แล้วยังใช้ได้แต่ไม่ได้อัปเดตอีก การตั้งค่าและความคืบหน้าใช้ร่วมกัน: ติดตั้งโปรแกรมจากรีลีสนี้แล้วทำต่อได้เลย แอปมือถือยังอยู่และมากับทุกรีลีส

## สำคัญ

- สำหรับบัญชี Steam **ของคุณเอง** เท่านั้น
- อย่าปั่นเวลาเกมที่มีระบบกันโกงเด็ดขาด (CS2, Dota 2, PUBG, Rust …) เกมเหล่านี้อยู่ในรายการยกเว้นตั้งแต่ต้น
- รางวัลความสำเร็จ **ปิด** ไว้เป็นค่าเริ่มต้น
- โปรแกรมไม่เคยต้องใช้รหัสผ่าน Steam ของคุณ

## เพิ่มเติม
- [README](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/th/README.md) – ทุกฟีเจอร์โดยละเอียด
- [ดาวน์โหลด (รีลีสล่าสุด)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
- [จรรยาบรรณ](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/th/CODE_OF_CONDUCT.md) · [การมีส่วนร่วม](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/th/CONTRIBUTING.md) · [นโยบายความปลอดภัย](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/th/SECURITY.md) · [การเข้าถึง](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/th/ACCESSIBILITY.md) · [ความช่วยเหลือ](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/th/SUPPORT.md)

*วิกินี้เก็บอยู่ใน repository ใต้ `docs/wiki/` และเผยแพร่อัตโนมัติทุกครั้งที่มีการเปลี่ยนแปลง เวอร์ชันปัจจุบัน: ดูที่ [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases)*
