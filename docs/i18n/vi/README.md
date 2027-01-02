<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 game cùng lúc. Không tốn công." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · **Tiếng Việt** · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Tích lũy giờ chơi mà không cần chơi

Chương trình này tích lũy giờ chơi cho các game Steam của bạn, **tối đa 32 game cùng lúc và không cần mở game nào**. Bạn bấm Chạy, đi pha cà phê, còn thư viện tự hoàn thành dần.

Thêm vào đó là thành tựu, game miễn phí, thẻ bài, thống kê và ứng dụng cho điện thoại. Tất cả nằm trong một cửa sổ đàng hoàng: không dòng lệnh, không tệp cấu hình, không cần bằng công nghệ thông tin.

**[⬇️ Tải về](#tải-về)** · **[🚀 Bắt đầu](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Hãy đọc một lần trước khi bắt đầu**
>
> **Ai làm ra nó.** Toàn bộ mã do một AI (Claude) viết, không có dòng nào của tôi. Ý tưởng, tính năng, thiết kế và việc thử nghiệm là của tôi. Tôi không biết lập trình nhưng vẫn thấy vô cùng thích thú. Tôi nói thẳng để bạn tự quyết định có tin chương trình hay không. Toàn bộ mã nguồn ở ngay đây, ai cũng có thể kiểm tra.
>
> **Vì sao có nó.** Nhiều công cụ tương tự chủ yếu là chữ, dòng lệnh và tệp cấu hình. Tôi muốn một giao diện ai nhìn cũng hiểu ngay, điều khiển được từ điện thoại và có đủ mọi thứ cần thiết.
>
> **Steam nghĩ gì.** Không hay ho gì. Mục 4 của [Thỏa thuận người đăng ký Steam](https://store.steampowered.com/subscriber_agreement/) cấm chương trình tự động và nêu giờ chơi giả làm ví dụ. Vì vậy Valve có thể hạn chế hoặc đóng tài khoản, kể cả không báo trước. Từng game cũng có thể có quy định riêng. Do đó chỉ dùng chương trình với tài khoản **của chính bạn** và **không bao giờ dùng với game có bảo vệ chống gian lận**: ở đó có thể bị cấm. Việc mở khóa thành tựu được tắt sẵn.
>
> **Trách nhiệm và giấy phép.** Bạn tự chịu rủi ro khi dùng chương trình, không có bảo hành. Mã nguồn theo [giấy phép MIT](../../../LICENSE): bạn được dùng, sửa và chia sẻ miễn là kèm theo văn bản giấy phép. Chương trình PC hoàn chỉnh theo GPLv3 vì thư viện cửa sổ bên trong. Dự án này không liên kết với Valve Corporation. Steam và logo Steam là nhãn hiệu của Valve Corporation.
>
> **Rất mong được giúp đỡ.** Vì tôi không biết lập trình nên mỗi góp ý đáng giá gấp đôi: một lỗi, một ý tưởng hay một câu lủng củng, bởi các bản dịch cũng do AI viết. Mọi cách liên hệ nằm ở [Cộng đồng](#cộng-đồng).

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

## Tải về

| Thiết bị của bạn | Tệp này trên [trang phát hành](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Sau đó mở Steam, mở chương trình và bấm **Thử (2 phút)**. Nếu Steam hiện một game đang chạy thì mọi thứ đều ổn, phần còn lại để **▶ Chạy** lo. Chương trình không bao giờ hỏi mật khẩu Steam của bạn.

📖 [Cài đặt chương trình](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Installation)

# Nó làm được gì

<sub>Game, tên và con số trong mọi hình đều là hư cấu.</sub>

## ⏱ Thời gian chơi

Bạn đặt mục tiêu, chương trình làm lần lượt theo danh sách: số giờ cố định, thời gian phá đảo thông thường, hoặc đến khi đáng đồng tiền. Nếu bạn tự mở game, nó sẽ nhường chỗ.

<img src="../../../docs/screenshots/vi/playtime.webp" alt="Thời gian chơi" width="100%">

📖 [Thời gian chơi](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Playtime)

## 🏆 Thành tựu

Xem mỗi game còn thiếu gì và mở khóa nếu bạn muốn. Tốc độ và thứ tự do bạn quyết định, có thể thong thả như người chơi thật thay vì tất cả trong một giây.

<img src="../../../docs/screenshots/vi/achievements.webp" alt="Thành tựu" width="100%">

📖 [Thành tựu](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Achievements)

## 🎁 Game miễn phí và thẻ bài

Tìm các gói Steam miễn phí và nhận chúng trong nền, trong giới hạn của Steam. Báo cho bạn game miễn phí ở Epic, GOG và Prime, và nếu muốn thì thu luôn cả thẻ bài.

<img src="../../../docs/screenshots/vi/free-packages.webp" alt="Game miễn phí và thẻ bài" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Free-Packages)

## 📚 Chồng game đáng xấu hổ

Mọi thứ bạn đã mua mà chưa từng động tới, kèm thời gian cần để phá đảo. Chỉ tính giờ chơi thật, giờ treo máy bị trừ đi. Tự lừa mình thì cũng thật ngớ ngẩn.

<img src="../../../docs/screenshots/vi/library.webp" alt="Chồng game đáng xấu hổ" width="100%">

## 🎲 Tối chơi game

Đánh dấu ai chơi tối nay và bạn thấy game nào cả nhóm đều có, ai thiếu gì và tốn bao nhiêu. Nếu không thống nhất được, chương trình sẽ bốc thăm.

<img src="../../../docs/screenshots/vi/friends.webp" alt="Tối chơi game" width="100%">

## 📊 Thống kê

Tổng giờ chơi, thứ hạng và ngày bạn đạt cột mốc tiếp theo. Từ đây bạn cũng mở được phần nhìn lại cả năm, nhật ký chơi, các DLC còn thiếu và hơn chục công cụ khác.

<img src="../../../docs/screenshots/vi/statistics.webp" alt="Thống kê" width="100%">

📖 [Công cụ thêm](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Extra-Tools)

## 📱 Ứng dụng Android

Xem và điều khiển mọi thứ từ ghế sofa, ở nhà lẫn trên đường, được mã hóa và không cần tài khoản. Có widget, thông báo và phần nhìn lại cả năm; tự cập nhật được.

<img src="../../../docs/screenshots/vi/android.webp" alt="Ứng dụng Android" width="100%">

📖 [Điều khiển từ điện thoại](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Phone-Remote)

## 🍏 iPhone, iPad và Mac

**iPhone và iPad:** một ứng dụng riêng theo phong cách kính của Apple, có mọi thứ ứng dụng Android hiển thị, thêm Siri và Hoạt động trực tiếp. Ứng dụng không có trên App Store. Bạn cài bằng [Sideloadly](https://sideloadly.io/) và Apple ID miễn phí; khi đó Apple cho chạy mỗi lần 7 ngày và Sideloadly gia hạn từ PC. Với Apple ID miễn phí, widget và thông báo đẩy thật thường không hoạt động.

<img src="../../../docs/screenshots/vi/iphone.webp" alt="iPhone, iPad và Mac" width="100%">

**Mac:** cùng chương trình như trên Windows, dành cho máy Mac dùng Apple Silicon. Lần đầu hãy bấm chuột phải và chọn **Mở**, vì Apple không biết ứng dụng này. Trên Mac, Steam không cho biết bạn đang tự chơi game nào, nên các tính năng chờ thông tin đó không có ở đấy.

## 🧭 Tiện ích trình duyệt

Hiện ngay trên trang Steam game đã tới đâu, đáng giá bao nhiêu và có đang chạy không. Cũng bắt đầu và dừng được từ đó.

<img src="../../../docs/screenshots/vi/browser.webp" alt="Tiện ích trình duyệt" width="100%">

## 🤖 Trợ lý AI

Hỏi Claude, ChatGPT hoặc trợ lý khác: “Thư viện của tôi tới đâu rồi?” Chúng chỉ được đọc khi bạn bật, và chỉ được điều khiển sau lần đồng ý thứ hai.

<img src="../../../docs/screenshots/vi/assistants.webp" alt="Trợ lý AI" width="100%">

📖 [Trợ lý AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-AI-Assistants) · [Dòng lệnh & chế độ máy chủ](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Command-Line-and-Server)

## 🎨 Giao diện

Mười thiết kế hoặc màu của riêng bạn, hơn 1.800 phông chữ, 41 ngôn ngữ và 3 phương ngữ. Có cả tiếng Hạ Đức, đơn giản vì làm được.

<img src="../../../docs/screenshots/vi/designs.webp" alt="Giao diện" width="100%">

## 🔑 Tôi có cần khóa API không?

Không. Không có khóa, chương trình đọc thư viện thẳng từ Steam. Với [khóa miễn phí](https://steamcommunity.com/dev/apikey), nó còn biết số giờ trên các thiết bị khác của bạn, nếu chi tiết game của bạn ở chế độ công khai.

📖 [Có hay không có khóa API?](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Getting-Started#có-hay-không-có-khóa-api) · [Dữ liệu và quyền riêng tư](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Data-and-Privacy)

# Mọi chuyện bắt đầu thế nào

Phiên bản đầu tiên chỉ đúng một dòng chữ. Đó là ngày 13 tháng 12 năm 2026.

**0.0.6 · Cửa sổ thật đầu tiên** · 13 tháng 12, 2026

<img src="../../../docs/history/v0.0.6.webp" alt="Cửa sổ thật đầu tiên" width="100%">

**0.6.5 · Ứng dụng điện thoại** · 19 tháng 12, 2026

<img src="../../../docs/history/v0.6.5.webp" alt="Ứng dụng điện thoại" width="100%">

**1.5.8 · Cửa sổ mới** · 22 tháng 12, 2026

<img src="../../../docs/history/v1.5.8.webp" alt="Cửa sổ mới" width="100%">

**3.6.8 · Máy chủ Discord cũng kể chuyện** · 31 tháng 12, 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Máy chủ Discord cũng kể chuyện" width="100%">

**📜 [Toàn bộ câu chuyện với mọi bản cập nhật lớn và hình ảnh](HISTORY.md)** · [Lộ trình](ROADMAP.md) · [Nhật ký thay đổi](CHANGELOG.md)

# Cộng đồng

**[💬 Vào máy chủ Discord](https://discord.gg/tMVYPW7TgJ)**: diễn đàn cho câu hỏi, lỗi và mong muốn, cùng mọi bản cập nhật bằng ngôn ngữ của bạn.

| 🐞 [Báo lỗi](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Đề xuất ý tưởng](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Sửa bản dịch](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Bắt đầu thảo luận](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Câu hỏi thường gặp và xử lý sự cố](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-FAQ) | 🆘 [Trợ giúp và liên hệ](SUPPORT.md) |

Áp dụng [quy tắc ứng xử](CODE_OF_CONDUCT.md). Nói ngắn gọn: hãy tử tế.

# Dành cho nhà phát triển

| 🛠️ [Đóng góp](CONTRIBUTING.md) | 📘 [Hướng dẫn cho nhà phát triển](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Chính sách bảo mật](SECURITY.md) |
| ✍️ [Chính sách ký mã](CODE_SIGNING.md) | ♿ [Trợ năng](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Home) |

# Giấy phép

[MIT](../../../LICENSE) – các bản dịch của README này được cung cấp cho tiện; bản tiếng Anh là bản có giá trị.

Chương trình Python đóng gói còn chứa PySide6 (LGPLv3) và PySide6-Fluent-Widgets (GPLv3), vì vậy được phân phối theo các điều khoản của GPLv3. Mã nguồn trong kho mã này vẫn là MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Đây là bản dịch. Bản tiếng Anh là bản có giá trị.</sub>
