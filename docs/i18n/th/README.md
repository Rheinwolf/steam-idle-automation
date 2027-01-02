<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 เกมพร้อมกัน ไม่ต้องออกแรง" width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · **ไทย** · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## สะสมเวลาเล่นโดยไม่ต้องเล่น

โปรแกรมนี้สะสมเวลาเล่นให้เกม Steam ของคุณ **ได้พร้อมกันสูงสุด 32 เกม โดยไม่ต้องเปิดเกมเลยสักเกม** คุณกดเริ่ม ไปหยิบกาแฟ แล้วคลังเกมก็ทำงานของมันไปเอง

นอกจากนี้ยังมีรางวัลความสำเร็จ เกมฟรี การ์ดสะสม สถิติ และแอปสำหรับมือถือ ทุกอย่างอยู่ในหน้าต่างจริง ๆ ไม่ต้องใช้เทอร์มินัล ไม่ต้องแก้ไฟล์ตั้งค่า และไม่ต้องจบวิทยาการคอมพิวเตอร์

**[⬇️ ดาวน์โหลด](#ดาวน์โหลด)** · **[🚀 เริ่มต้นใช้งาน](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **อ่านสักครั้งก่อนเริ่มใช้**
>
> **ใครเป็นคนสร้าง** โค้ดทั้งหมดเขียนโดย AI (Claude) ไม่มีสักบรรทัดที่ผมเขียนเอง ไอเดีย ฟีเจอร์ ดีไซน์ และการทดสอบมาจากผม ผมเขียนโปรแกรมไม่เป็น แต่ก็สนุกกับมันมาก ผมบอกตรง ๆ เพื่อให้คุณตัดสินใจเองได้ว่าจะเชื่อใจโปรแกรมนี้ไหม ซอร์สโค้ดทั้งหมดอยู่ที่นี่ ใครก็ตรวจดูได้
>
> **ทำไมถึงมีโปรแกรมนี้** เครื่องมือคล้ายกันหลายตัวมีแต่ข้อความ เทอร์มินัล และไฟล์ตั้งค่า ผมอยากได้หน้าจอที่ทุกคนเข้าใจทันที ควบคุมจากมือถือได้ และมีทุกอย่างครบ
>
> **Steam คิดอย่างไร** ไม่ปลื้ม ข้อ 4 ของ[ข้อตกลงผู้สมัครใช้งาน Steam](https://store.steampowered.com/subscriber_agreement/) ห้ามโปรแกรมอัตโนมัติ และยกเวลาเล่นปลอมเป็นตัวอย่าง Valve จึงอาจจำกัดหรือปิดบัญชีได้ แม้ไม่เตือนล่วงหน้า บางเกมอาจมีกฎของตัวเองด้วย ดังนั้นใช้โปรแกรมนี้กับบัญชี**ของคุณเอง**เท่านั้น และ**อย่าใช้กับเกมที่มีระบบป้องกันการโกงเด็ดขาด** เพราะอาจโดนแบนได้ การปลดล็อกรางวัลความสำเร็จปิดไว้ตั้งแต่แรก
>
> **ความรับผิดชอบและสัญญาอนุญาต** คุณใช้โปรแกรมโดยรับความเสี่ยงเอง ไม่มีการรับประกัน ซอร์สโค้ดใช้[สัญญาอนุญาต MIT](../../../LICENSE) คุณใช้ แก้ไข และแบ่งปันได้ ตราบใดที่แนบข้อความสัญญาอนุญาตไปด้วย ส่วนโปรแกรม PC สำเร็จรูปอยู่ภายใต้ GPLv3 เพราะไลบรารีหน้าต่างที่อยู่ข้างใน โปรเจกต์นี้ไม่เกี่ยวข้องกับ Valve Corporation โดย Steam และโลโก้ Steam เป็นเครื่องหมายการค้าของ Valve Corporation
>
> **ยินดีรับความช่วยเหลืออย่างยิ่ง** เพราะผมเขียนโปรแกรมไม่เป็น ทุกคำแนะนำจึงมีค่าสองเท่า ไม่ว่าจะเป็นบั๊ก ไอเดีย หรือประโยคแปลก ๆ เพราะ AI เป็นคนเขียนคำแปลด้วย ช่องทางทั้งหมดอยู่ใน [ชุมชน](#ชุมชน)

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## ดาวน์โหลด

| อุปกรณ์ของคุณ | ไฟล์นี้จาก[หน้ารุ่นที่เผยแพร่](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

จากนั้นเปิด Steam เปิดโปรแกรม แล้วกด **ทดสอบ (2 นาที)** ถ้า Steam แสดงว่ามีเกมกำลังทำงาน แปลว่าทุกอย่างใช้ได้ ที่เหลือให้ **▶ เริ่ม** จัดการ โปรแกรมไม่เคยถามรหัสผ่าน Steam ของคุณ

📖 [การติดตั้ง](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Installation)

# ทำอะไรได้บ้าง

<sub>เกม ชื่อ และตัวเลขในทุกภาพเป็นเรื่องสมมติ</sub>

## ⏱ เวลาเล่น

คุณตั้งเป้าหมาย โปรแกรมทำตามรายการให้ จะเป็นจำนวนชั่วโมงคงที่ เวลาจบเกมโดยทั่วไป หรือจนกว่าจะคุ้มราคา ถ้าคุณเปิดเกมเล่นเอง มันจะหลีกทางให้

<img src="../../../docs/screenshots/th/playtime.webp" alt="เวลาเล่น" width="100%">

📖 [เวลาเล่น](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Playtime)

## 🏆 รางวัลความสำเร็จ

ดูว่าแต่ละเกมยังขาดอะไร และปลดล็อกถ้าคุณต้องการ ความเร็วและลำดับคุณกำหนดเอง จะค่อยเป็นค่อยไปเหมือนผู้เล่นจริงแทนที่จะได้ทั้งหมดในวินาทีเดียวก็ได้

<img src="../../../docs/screenshots/th/achievements.webp" alt="รางวัลความสำเร็จ" width="100%">

📖 [รางวัลความสำเร็จ](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Achievements)

## 🎁 เกมฟรีและการ์ดสะสม

ค้นหาแพ็กเกจฟรีของ Steam แล้วรับให้เบื้องหลังภายในขีดจำกัดของ Steam แจ้งเกมฟรีจาก Epic, GOG และ Prime และเก็บการ์ดสะสมไปด้วยถ้าคุณต้องการ

<img src="../../../docs/screenshots/th/free-packages.webp" alt="เกมฟรีและการ์ดสะสม" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Free-Packages)

## 📚 กองดอง

ทุกอย่างที่คุณซื้อแล้วไม่เคยแตะ พร้อมเวลาที่ต้องใช้ในการเล่นจบ นับเฉพาะชั่วโมงจริง หักเวลาที่ปล่อยทิ้งไว้ออก โกงตัวเองก็คงตลกดี

<img src="../../../docs/screenshots/th/library.webp" alt="กองดอง" width="100%">

## 🎲 คืนเล่นเกม

ติ๊กว่าคืนนี้ใครเล่นบ้าง แล้วดูว่าเกมไหนมีครบทุกคน ใครขาดอะไร และราคาเท่าไร ถ้าตกลงกันไม่ได้ โปรแกรมจับฉลากให้

<img src="../../../docs/screenshots/th/friends.webp" alt="คืนเล่นเกม" width="100%">

## 📊 สถิติ

เวลาเล่นทั้งหมด อันดับ และวันที่คุณจะถึงหลักถัดไป จากตรงนี้ยังเปิดย้อนดูทั้งปี บันทึกการเล่น DLC ที่ยังขาด และเครื่องมืออื่นอีกกว่าสิบอย่างได้

<img src="../../../docs/screenshots/th/statistics.webp" alt="สถิติ" width="100%">

📖 [เครื่องมือเสริม](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Extra-Tools)

## 📱 แอป Android

ดูและควบคุมทุกอย่างจากโซฟา ทั้งที่บ้านและนอกบ้าน เข้ารหัสและไม่ต้องมีบัญชี มีวิดเจ็ต การแจ้งเตือน และย้อนดูทั้งปี แถมอัปเดตตัวเองได้

<img src="../../../docs/screenshots/th/android.webp" alt="แอป Android" width="100%">

📖 [รีโมตมือถือ](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Phone-Remote)

## 🍏 iPhone, iPad และ Mac

**iPhone และ iPad:** แอปเฉพาะในสไตล์กระจกของ Apple มีทุกอย่างที่แอป Android แสดง พร้อม Siri และกิจกรรมสด แอปนี้ไม่อยู่ใน App Store คุณติดตั้งด้วย [Sideloadly](https://sideloadly.io/) และ Apple ID ฟรีของคุณ จากนั้น Apple จะให้แอปทำงานครั้งละ 7 วัน และ Sideloadly ต่ออายุให้จาก PC เมื่อใช้ Apple ID ฟรี วิดเจ็ตและการแจ้งเตือนแบบพุชจริงมักใช้ไม่ได้

<img src="../../../docs/screenshots/th/iphone.webp" alt="iPhone, iPad และ Mac" width="100%">

**Mac:** โปรแกรมเดียวกับบน Windows สำหรับ Mac ที่ใช้ Apple Silicon ครั้งแรกให้คลิกขวาแล้วเลือก **เปิด** เพราะ Apple ไม่รู้จักแอปนี้ บน Mac Steam ไม่บอกว่าคุณกำลังเล่นเกมไหนเอง ฟีเจอร์ที่รอข้อมูลนั้นจึงไม่มีบน Mac

## 🧭 ส่วนขยายเบราว์เซอร์

แสดงบนหน้า Steam โดยตรงว่าเกมไปถึงไหน มีมูลค่าเท่าไร และกำลังทำงานอยู่หรือไม่ เริ่มและหยุดจากตรงนั้นได้ด้วย

<img src="../../../docs/screenshots/th/browser.webp" alt="ส่วนขยายเบราว์เซอร์" width="100%">

## 🤖 ผู้ช่วย AI

ถาม Claude, ChatGPT หรือตัวอื่นว่า “คลังเกมของฉันไปถึงไหนแล้ว” พวกมันอ่านได้เมื่อคุณเปิดให้เท่านั้น และควบคุมได้ต่อเมื่อคุณอนุญาตอีกครั้ง

<img src="../../../docs/screenshots/th/assistants.webp" alt="ผู้ช่วย AI" width="100%">

📖 [ผู้ช่วย AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-AI-Assistants) · [บรรทัดคำสั่งและโหมดเซิร์ฟเวอร์](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Command-Line-and-Server)

## 🎨 หน้าตา

สิบดีไซน์หรือสีของคุณเอง ฟอนต์กว่า 1,800 แบบ 41 ภาษา และ 3 ภาษาถิ่น รวมถึงภาษาเยอรมันต่ำ เพราะว่าทำได้

<img src="../../../docs/screenshots/th/designs.webp" alt="หน้าตา" width="100%">

## 🔑 ต้องมีคีย์ API ไหม

ไม่ต้อง ถ้าไม่มีคีย์ โปรแกรมจะอ่านคลังเกมจาก Steam โดยตรง ถ้ามี[คีย์ฟรี](https://steamcommunity.com/dev/apikey) โปรแกรมจะรู้ชั่วโมงจากอุปกรณ์อื่นของคุณด้วย หากรายละเอียดเกมของคุณเป็นสาธารณะ

📖 [มีหรือไม่มี API key?](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Getting-Started#มีหรือไม่มี-api-key) · [ข้อมูลและความเป็นส่วนตัว](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Data-and-Privacy)

# ทุกอย่างเริ่มต้นอย่างไร

รุ่นแรกมีข้อความเพียงบรรทัดเดียว วันนั้นคือ 13 ธันวาคม 2026

**0.0.6 · หน้าต่างจริงบานแรก** · 13 ธันวาคม ค.ศ. 2026

<img src="../../../docs/history/v0.0.6.webp" alt="หน้าต่างจริงบานแรก" width="100%">

**0.6.5 · แอปมือถือ** · 19 ธันวาคม ค.ศ. 2026

<img src="../../../docs/history/v0.6.5.webp" alt="แอปมือถือ" width="100%">

**1.5.8 · หน้าต่างใหม่** · 22 ธันวาคม ค.ศ. 2026

<img src="../../../docs/history/v1.5.8.webp" alt="หน้าต่างใหม่" width="100%">

**3.6.8 · เซิร์ฟเวอร์ Discord ช่วยเล่าด้วย** · 31 ธันวาคม ค.ศ. 2026

<img src="../../../docs/history/v3.6.8.webp" alt="เซิร์ฟเวอร์ Discord ช่วยเล่าด้วย" width="100%">

**📜 [เรื่องราวทั้งหมดพร้อมทุกอัปเดตใหญ่และรูปภาพ](HISTORY.md)** · [แผนงาน](ROADMAP.md) · [บันทึกการเปลี่ยนแปลง](CHANGELOG.md)

# ชุมชน

**[💬 มาที่เซิร์ฟเวอร์ Discord](https://discord.gg/tMVYPW7TgJ)**: ฟอรัมสำหรับคำถาม บั๊ก และสิ่งที่อยากได้ พร้อมทุกอัปเดตในภาษาของคุณ

| 🐞 [แจ้งบั๊ก](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [เสนอไอเดีย](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [แก้คำแปล](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [เริ่มพูดคุย](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [คำถามที่พบบ่อยและการแก้ปัญหา](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-FAQ) | 🆘 [ความช่วยเหลือและการติดต่อ](SUPPORT.md) |

ใช้[หลักปฏิบัติ](CODE_OF_CONDUCT.md) สรุปสั้น ๆ คือ ใจดีต่อกัน

# สำหรับนักพัฒนา

| 🛠️ [การมีส่วนร่วม](CONTRIBUTING.md) | 📘 [คู่มือนักพัฒนา](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [นโยบายความปลอดภัย](SECURITY.md) |
| ✍️ [นโยบายการลงลายเซ็นโค้ด](CODE_SIGNING.md) | ♿ [การเข้าถึงสำหรับทุกคน](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/th-Home) |

# สัญญาอนุญาต

[MIT](../../../LICENSE) – คำแปลของ README นี้มีไว้เพื่อความสะดวก; ฉบับภาษาอังกฤษคือฉบับที่ใช้อ้างอิง

โปรแกรม Python แบบสำเร็จรูปมี PySide6 (LGPLv3) และ PySide6-Fluent-Widgets (GPLv3) อยู่ด้วย จึงเผยแพร่ต่อภายใต้เงื่อนไขของ GPLv3 ซอร์สโค้ดใน repository นี้ยังเป็น MIT QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT) RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT)

<sub>นี่คือคำแปล ฉบับภาษาอังกฤษคือฉบับที่ใช้อ้างอิง</sub>
