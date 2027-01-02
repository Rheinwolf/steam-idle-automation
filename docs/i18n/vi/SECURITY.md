# Chính sách bảo mật

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · **Tiếng Việt** · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Đây là bản dịch. Bản tiếng Anh là bản có giá trị.

## Phiên bản được hỗ trợ
Chỉ **bản phát hành mới nhất** nhận bản vá bảo mật. Vui lòng cập nhật trước khi báo – chương trình trên PC và ứng dụng điện thoại tự kiểm tra bản cập nhật.

| Phiên bản | Được hỗ trợ |
|---|---|
| Bản phát hành 3.x mới nhất | ✅ |
| Các bản phát hành cũ hơn | ❌ |

## Báo lỗ hổng
**Vui lòng đừng mở issue công khai cho vấn đề bảo mật.**

1. Vào [thẻ Security](https://github.com/Rheinwolf/steam-idle-automation/security) và bấm **Report a vulnerability** (báo cáo riêng, chỉ người bảo trì thấy).
2. Mô tả cái gì bị ảnh hưởng (chương trình, phiên bản, hệ thống), cách tái hiện và kẻ tấn công có thể làm được gì.
3. Đừng bao giờ kèm khóa API thật, cookie Steam hay mật khẩu của bạn.

## Chuyện gì xảy ra tiếp theo
- Bạn nhận câu trả lời đầu tiên trong vòng **7 ngày**.
- Vấn đề đã xác nhận được sửa trong bản phát hành mới sớm nhất có thể; vấn đề nghiêm trọng làm trước.
- Bạn được ghi tên trong nhật ký thay đổi nếu muốn.
- Vui lòng cho chúng tôi một khoảng thời gian hợp lý để sửa trước khi bạn nói về nó công khai.

## Những phần đặc biệt nhạy cảm
- **Cookie đăng nhập Steam** cho Free Packages (lưu trong Windows Credential Manager).
- **Khóa Steam Web API** trong `config.json`.
- **Điều khiển từ điện thoại:** máy chủ web trên máy, mã ghép đôi, chứng chỉ TLS và việc ghim chứng chỉ.
- **Các tiến trình worker** tải `steam_api64.dll` / `steamclient64.dll`.
- **Kiểm tra cập nhật và các bộ cài.**

## Ngoài phạm vi
- Vấn đề đòi hỏi kẻ tấn công đã kiểm soát PC hoặc tài khoản Windows của bạn.
- Quy định hoặc giới hạn của chính Steam (ví dụ giới hạn giấy phép miễn phí).
- Lỗi trong Steam, Windows hoặc phần mềm khác không do chúng tôi cung cấp.
