# Chính sách ký mã

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · **Tiếng Việt** · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Đây là bản dịch. Bản tiếng Anh là bản có giá trị.

**Dịch vụ ký mã miễn phí do [SignPath.io](https://about.signpath.io/) cung cấp, chứng chỉ của [SignPath Foundation](https://signpath.org/).**

**Tình trạng:** đơn đăng ký với SignPath Foundation đang chờ duyệt. Cho đến khi được chấp thuận, các tệp Windows vẫn chưa được ký.

## Những gì được ký

Chỉ các tệp Windows mà GitHub Actions dựng từ chính mã nguồn của kho này: các tệp `.exe` Portable Python, các bản Setup và Combo Setup. Không thứ gì dựng trên máy cá nhân được ký, và dự án này không bao giờ ký tệp do người khác làm.

## Vai trò trong nhóm

- **Người gửi mã và người duyệt:** [Rheinwolf](https://github.com/Rheinwolf) (chủ sở hữu). Thay đổi của bất kỳ ai khác đều được duyệt trước khi gộp vào.
- **Người phê duyệt:** [Rheinwolf](https://github.com/Rheinwolf). Mọi yêu cầu ký đều được phê duyệt thủ công.
- Mọi người có quyền truy cập đều dùng xác thực nhiều yếu tố trên GitHub và SignPath.

## Quyền riêng tư

Chương trình này không truyền bất kỳ thông tin nào tới hệ thống khác trong mạng, trừ khi người dùng hoặc người cài đặt hay vận hành nó yêu cầu cụ thể. Nó nói chuyện với Steam (cửa hàng, cộng đồng, Web API) vì đó là việc của nó, và chỉ khi bạn bật thì mới nói chuyện với IsThereAnyDeal (giá) và GitHub (kiểm tra cập nhật). Không có thu thập dữ liệu từ xa.

## Báo vấn đề

Bạn thấy một tệp đã ký làm điều nó không nên làm? Vui lòng làm theo [chính sách bảo mật](SECURITY.md).
