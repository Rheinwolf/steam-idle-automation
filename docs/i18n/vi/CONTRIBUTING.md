# Đóng góp

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · **Tiếng Việt** · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Đây là bản dịch. Bản tiếng Anh là bản có giá trị.

Cảm ơn bạn đã muốn giúp! Mọi báo lỗi, ý tưởng và bản dịch đều được chào đón.

## Báo lỗi hoặc đề nghị tính năng
1. Điền biểu mẫu: [Báo lỗi](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) hoặc [Đề xuất ý tưởng](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Không có tài khoản GitHub? Hãy viết tới [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Hãy cho chúng tôi biết chương trình nào (Python hay ứng dụng điện thoại), phiên bản và hệ thống của bạn.
3. Nếu được, đính kèm `steam_idle.log` từ `Documents/Steam Idle Automation` – **xóa khóa API, cookie và mật khẩu trước đã.**

Vấn đề bảo mật không bao giờ nằm trong tin nhắn thường hay bài đăng công khai: xem [SECURITY.md](SECURITY.md).

## Thực hiện thay đổi
Trong kho mã này chỉ người bảo trì mới mở được pull request, vì mỗi số pull request là một số phiên bản. Bạn vẫn có thể sửa mã trong bản sao của riêng mình và cho mọi người xem:
1. Fork kho mã và tạo một nhánh từ `main`.
2. Chạy các bài kiểm thử:
   - Python: `python -m unittest discover -s tests` (viết bài kiểm thử mới dưới dạng `unittest.TestCase`).
   - Ứng dụng điện thoại: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Đăng liên kết tới nhánh của bạn: [Bắt đầu thảo luận](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Quy tắc của dự án
- **Ngôn ngữ:** mã, chú thích và tài liệu bằng tiếng Anh. Văn bản dành cho người dùng và tài liệu còn có 40 bản dịch (`docs/i18n/<lang>/`); vui lòng cập nhật chúng hoặc ghi trong bài đăng của bạn rằng chúng vẫn cần cập nhật.
- **Số phiên bản:** mỗi thay đổi trên `main` là một phiên bản, và số của nó là số đếm: thay đổi thứ 306 là 3.0.6, thứ 1648 là 16.4.8. Pull request mang cùng số đó, vì vậy người bảo trì chỉ mở nó khi đến lượt nó.
- **Chỉ tài khoản của chính bạn:** không có tính năng cho tài khoản của người khác, gian lận trong game nhiều người chơi hay vượt qua chống gian lận.
- **Thành tựu mặc định luôn tắt.**
- **Không có bí mật trong kho mã:** đừng bao giờ commit khóa, cookie, mật khẩu hay tệp ký.

## Quy tắc ứng xử
Khi tham gia, bạn đồng ý với [Quy tắc ứng xử](CODE_OF_CONDUCT.md).
