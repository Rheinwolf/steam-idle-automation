# บรรทัดคำสั่งและโหมดเซิร์ฟเวอร์ ⌨️

เริ่ม หยุด และเฝ้าดูทุกอย่างด้วยการพิมพ์คำสั่ง หรือให้โปรแกรมรันแบบไม่มีหน้าต่าง เช่นบนเซิร์ฟเวอร์ที่บ้าน Steam ต้องรันที่นั่นและเข้าสู่ระบบอยู่ ใช้ได้เฉพาะคอมพิวเตอร์นี้และบัญชีผู้ใช้ของคุณ

นึกภาพหน้าต่างเป็นหน้าปัดรถ บรรทัดคำสั่งคือกุญแจรีโมต ส่วนโหมดเซิร์ฟเวอร์คือเครื่องยนต์ตัวเดียวกันที่ไม่มีหน้าปัด

> เฉพาะโปรแกรม Python (ตั้งแต่ 1.5.5) บน Windows, macOS และ Linux ใช้การตั้งค่าและความคืบหน้าเดียวกับหน้าต่าง

## คำสั่งอยู่ที่ไหน?

*การตั้งค่า → บรรทัดคำสั่งและโหมดเซิร์ฟเวอร์* แสดงบรรทัดที่ถูกต้องสำหรับคอมพิวเตอร์ของคุณ โดยทั่วไป:

| | คำสั่ง |
|---|---|
| Windows (ในโฟลเดอร์โปรแกรม) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (จากซอร์สโค้ด) | `python -m steam_idle.cli status` |

## คำสั่ง

| คำสั่ง | ทำอะไร |
|---|---|
| `steam-idle status` | แสดงว่าอะไรรันอยู่ ไปถึงไหนแล้ว และจะเสร็จเมื่อไร |
| `steam-idle start playtime` | เริ่มเวลาเล่น |
| `steam-idle start achievements --yes` | เริ่มปลดล็อกรางวัลความสำเร็จ เฉพาะเมื่อใส่ `--yes` |
| `steam-idle stop` | หยุดฟังก์ชันเดียวหรือทุกอย่าง |
| `steam-idle game 220` | เริ่มเกมเดียว หรือหยุดถ้ากำลังรันอยู่ |
| `steam-idle slots 10` | ปั่นเวลา 10 เกมพร้อมกัน |
| `steam-idle list` | แสดงรายการเกม; รวมถึง `running`, `open`, `done`, `checked` |
| `steam-idle log` | แสดงบรรทัดบันทึกล่าสุด |
| `steam-idle remote on` | เปิดรีโมตมือถือ แสดงที่อยู่ รหัส และ QR code |
| `steam-idle relay show` | รีโมตมือถือตอนอยู่นอกบ้าน: รวมถึง `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR code ที่จับคู่มือถือได้จากทุกที่ (`--no-qr`: เฉพาะลิงก์) |
| `steam-idle notify-test` | ข้อความทดสอบไปที่ Discord, Telegram, Home Assistant หรือที่อยู่ของคุณเอง (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | แสดงมือถือที่จับคู่ไว้ มี `role`, `rename` และ `remove` สำหรับแต่ละเครื่องด้วย |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | แสดงการตั้งค่า หรือเปลี่ยนหนึ่งค่า |
| `steam-idle check` | ตรวจ Steam การเข้าสู่ระบบ และโฟลเดอร์ข้อมูล |
| `steam-idle quit` | จบโหมดเซิร์ฟเวอร์และปิดเกมของมันอย่างเรียบร้อย |

`--json` พิมพ์คำตอบสำหรับสคริปต์ `--help` อธิบายทุกคำสั่ง

## รหัสจบการทำงานสำหรับสคริปต์

| รหัส | ความหมาย |
|---|---|
| 0 | เสร็จแล้ว |
| 1 | ถูกปฏิเสธ หรือเกิดข้อผิดพลาด |
| 2 | คำสั่งผิด |
| 3 | ไม่มีทั้งหน้าต่างและโหมดเซิร์ฟเวอร์รันอยู่ |
| 4 | ไม่มี Steam หรือไม่มีใครเข้าสู่ระบบ |
| 5 | โปรแกรมกำลังรันอยู่แล้ว |

## โหมดเซิร์ฟเวอร์: ไม่มีหน้าต่างเลย

Steam ต้องเปิดอยู่และเข้าสู่ระบบแล้วบนคอมพิวเตอร์เครื่องนี้ จากนั้น:

```bash
steam-idle serve playtime
```

อย่างอื่นทั้งหมดมาจากการตั้งค่า `steam-idle serve --help` แสดงตัวเลือกสำหรับการรันครั้งเดียว ถ้า Steam ปิดหรือออกจากระบบ เซิร์ฟเวอร์จะหยุดพักแล้วทำต่อเองหลังจากนั้น *Ctrl+C* หรือ `steam-idle quit` จบอย่างเรียบร้อย

`steam-idle serve playtime --playlist "Name"` เริ่มเพลย์ลิสต์ด้วยชื่อ `paid` ใช้เฉพาะเกมที่ซื้อ `library` ใช้ทั้งคลัง (2.0.8) `free` ใช้เฉพาะเกมฟรี `free-first` และ `paid-first` ทำทีละประเภท `touch` เล่นทุกเกมไม่กี่นาที (3.0.3)

เริ่มเองบน Linux: บันทึกสิ่งนี้เป็น `~/.config/systemd/user/steam-idle.service`แล้วรัน `systemctl --user enable --now steam-idle`.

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

1. ดาวน์โหลด [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) แล้วเริ่มด้วย `docker compose up -d`
2. `docker compose logs` แสดงรหัสผ่านของหน้าต่างในเบราว์เซอร์
3. เปิด `http://localhost:6080/vnc.html` ยอมรับการติดตั้ง Steam แล้วเข้าสู่ระบบเองโดยเลือก "Remember me" โปรแกรมไม่เคยทำขั้นตอนเหล่านี้แทนคุณและไม่เคยเห็นรหัสผ่านของคุณ
4. จากนี้ไปมันทำงานเอง ดูได้ด้วย `docker compose exec steam-idle steam-idle status`
5. อัปเดต: `docker compose pull && docker compose up -d` Steam การเข้าสู่ระบบ และความคืบหน้ายังอยู่ในโวลุ่ม

## อะไรที่ใช้ไม่ได้

- **ยังไม่ได้ทดสอบกับบัญชีจริง:** การเริ่ม หน้าต่าง Steam หน้าเข้าสู่ระบบ และการหยุดอย่างเรียบร้อยทดสอบในคอนเทนเนอร์แล้ว ส่วนการเข้าสู่ระบบและปั่นเวลาในนั้นยังไม่ได้ทดสอบ เพราะเครื่องทดสอบของผู้พัฒนาไม่มีบัญชี Steam
- ไม่มี Steam ก็ไม่มีอะไรทำงาน: ตัว Steam ต้องเปิดอยู่และเข้าสู่ระบบแล้ว บนเซิร์ฟเวอร์ก็เช่นกัน บางครั้ง Steam อยากให้เข้าสู่ระบบใหม่ ก็ต้องทำขั้นที่ 3 อีกครั้ง
- Free Packages และการ์ดสะสมต้องใช้หน้าต่าง เพราะใช้การเข้าสู่ระบบในเบราว์เซอร์
- อิมเมจต้องใช้โปรเซสเซอร์ x86-64 Raspberry Pi รันไม่ได้
- Steam สร้างแซนด์บ็อกซ์ของตัวเอง คอนเทนเนอร์จึงต้องใช้ `seccomp=unconfined` (บน Ubuntu 24.04 ต้องใช้ `apparmor=unconfined` ด้วย) ซึ่งทำให้กำแพงของคอนเทนเนอร์บางลงนิดหน่อย

## ความปลอดภัย

- เฉพาะคอมพิวเตอร์เครื่องนี้และบัญชีผู้ใช้ของคุณเท่านั้นที่ใช้บรรทัดคำสั่งได้
- การปลดล็อกรางวัลความสำเร็จต้องใส่ `--yes` ทุกครั้ง และห้ามโดยสิ้นเชิงได้ในการตั้งค่า
- อย่าเปิดพอร์ต 6080 สู่อินเทอร์เน็ตเด็ดขาด: ใครเข้ามาได้ก็เท่ากับนั่งอยู่หน้าบัญชี Steam ของคุณ จากคอมพิวเตอร์เครื่องอื่นให้ใช้ `ssh -L 6080:localhost:6080 user@server`
- คีย์และรหัสผ่านไม่เคยแสดงออกมา ใส่ด้วย `steam-idle config set KEY --stdin` เพื่อไม่ให้ค้างอยู่ในประวัติคำสั่ง
