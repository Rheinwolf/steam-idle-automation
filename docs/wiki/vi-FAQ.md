# Câu hỏi thường gặp và xử lý sự cố

## Câu hỏi

**Tôi có thể bị cấm không?**
Có, điều đó có thể xảy ra. Mục 4 của [Thỏa thuận người đăng ký Steam](https://store.steampowered.com/subscriber_agreement/) cấm chương trình tự động và nêu giờ chơi giả làm ví dụ. Vì vậy Valve có thể hạn chế hoặc đóng tài khoản, kể cả không báo trước. Từng game cũng có thể có quy định riêng. Do đó chỉ dùng chương trình với tài khoản **của chính bạn** và **không bao giờ dùng với game có bảo vệ chống gian lận**: ở đó có thể bị cấm. Việc mở khóa thành tựu được tắt sẵn.

**Có phải cài game không?**
Không. Chỉ *một* game đã cài là có ích, vì `steam_api64.dll` của nó được mượn – và từ 0.7.3 thì cả điều đó cũng không cần nữa (`steamclient64.dll` của chính Steam).

**Trong lúc đó tôi có chơi bình thường được không?**
Có. Từ 0.7.2, việc treo tạm dừng khi bạn tự chơi. Steam có thể hiện game đang treo là "đang chơi" với bạn bè. Từ 1.5.2, nó cũng tạm dừng khi bạn chơi trên thiết bị khác, ví dụ Steam Deck.

**Tôi có dùng được nhiều tài khoản Steam không?**
Có, từ 1.5.9: *Cài đặt → Tài khoản Steam* chuyển giữa các tài khoản Steam đã nhớ, không cần mật khẩu. Mỗi lúc chỉ một tài khoản đăng nhập, nên mỗi lúc chỉ một tài khoản treo game.

**Vì sao là 30 game mà không nhiều hơn?**
Steam cho phép 32 game cùng lúc mỗi tài khoản. 30 là để chừa chỗ cho bạn.

**PC có phải bật suốt không?**
Có, thời gian chơi chỉ được tính khi chương trình đang chạy. Dừng rồi chạy tiếp lúc nào cũng được – tiến độ được lưu.

**Chương trình Flutter cho PC đã kết thúc**
Phiên bản cuối của nó là v2.2.8 và vẫn có trên [một trang riêng](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Bản đã cài vẫn hoạt động nhưng không còn được cập nhật. Cài đặt và tiến độ là dùng chung: hãy cài chương trình từ bản phát hành này và tiếp tục. Các ứng dụng điện thoại vẫn còn và đi kèm mỗi bản phát hành.

**Chương trình biến đi đâu khi tôi đóng nó?**
Với *Nút X của cửa sổ: Chạy tiếp cạnh đồng hồ*, nó vẫn treo game và nằm dưới dạng một biểu tượng nhỏ ở khu vực thông báo góc dưới bên phải thanh tác vụ (có thể ở sau mũi tên ^). Bấm vào để xem tổng quan, dùng menu để mở lại cửa sổ hoặc *Thoát*. Đổi việc này dưới *Cài đặt → Phần phụ*.

**Tôi tìm thấy một lỗi / một vấn đề bảo mật.**
Lỗi: hãy viết cho chúng tôi, xem [Trợ giúp và liên hệ](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/vi/SUPPORT.md). Vấn đề bảo mật: báo riêng, xem [chính sách bảo mật](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/vi/SECURITY.md).

**Tôi có thể hỏi Claude, ChatGPT hay AI khác về tiến độ không?**
Có: *Cài đặt → Trợ lý AI (MCP)*, xem [Trợ lý AI](vi-AI-Assistants).

**Chương trình nói những ngôn ngữ nào?**
Chương trình Python nói 17 ngôn ngữ: Anh, Đức, Pháp, Tây Ban Nha, Ý, Bồ Đào Nha (Brazil), Hà Lan, Ba Lan, Nga, Ukraina, Thổ Nhĩ Kỳ, Nhật, Trung (giản thể và phồn thể), Hàn, Ả Rập và Hindi (1.4.0). Với *Cài đặt → Ngôn ngữ: Tự động / Hệ thống*, nó theo ngôn ngữ hiển thị của Windows và dùng tiếng Anh nếu thiếu ngôn ngữ đó. Thay đổi có hiệu lực sau khi khởi động lại. **Đổi ý lúc nào cũng được:** dưới “Cài đặt → Ngôn ngữ → Quản lý ngôn ngữ”, bạn tải thêm ngôn ngữ bằng một cú bấm hoặc gỡ những cái không cần, không cần Setup mới và không cần quản trị viên. Ngôn ngữ đã chọn mà còn thiếu thì tự được tải; việc đó có thể tắt. (3.6.0) **35 ngôn ngữ thay vì 17:** chương trình giờ còn nói Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Các ứng dụng cho Android và iPhone và tiện ích trình duyệt cũng vậy, và mỗi ngôn ngữ có README riêng. (3.6.3) **Bỏ vào là có:** đặt một tệp ngôn ngữ vào `languages` hoặc một phông chữ vào `fonts`, và bạn chọn được nó sau lần khởi động tiếp theo. Xóa đi thì nó biến mất. Không cần thay đổi gì khác. (3.6.5)

## Sự cố

| Sự cố | Cách giải quyết |
|---|---|
| Có hai Hoạt động trực tiếp trên iPhone và một cái đứng yên | Mở ứng dụng một lần, cái cũ sẽ biến mất. (3.9.9) |
| Mua thẻ còn thiếu: chưa rõ giá | PC giờ đọc dần giá của mọi bộ thẻ phù hợp, dù điện thoại có đang mở hay không. PC hỏi Steam đủ chậm, nên danh sách dài mất vài giờ. Sau khi khởi động lại, PC tiếp tục từ chỗ đã dừng. (3.9.8) |
| Không di chuyển được cửa sổ sau khi bật màn hình | Nó tự trở lại sau khoảng ba giây. Nếu không: Esc, rồi Windows + mũi tên trái. (3.9.4) |
| Cửa sổ che kín cả màn hình | **Thoát toàn màn hình** – Quay lại cửa sổ: nút này, F11, Esc, nhấp đúp vào thanh tiêu đề hoặc kéo thanh tiêu đề. (3.7.7) |
| Bài thử không hiện gì trong Steam | Steam có đang chạy và đã đăng nhập không? Cùng người dùng Windows chứ? Hãy xem tab 📜 Nhật ký. |
| "Khởi tạo Steam thất bại" (mã thoát 3) | Steam không chạy, hoặc game này từ chối (một số game). Nó được bỏ qua. |
| "Vấn đề DLL" (mã thoát 2) | Không tìm thấy `steamclient64.dll` của Steam → kiểm tra thư mục Steam trong Cài đặt, hoặc chuyển `steam_library` sang `game` và cài một game Steam nhỏ bất kỳ. |
| Chỉ ~600 game thay vì tất cả | Cập nhật lên 0.5.4+ (các phần appinfo mới của Steam). Thêm khóa API để chính xác hoàn toàn. |
| Thời gian chơi trông quá cao | Chỉ là lỗi hiển thị – đã sửa trong 0.7.9. Con số của chính Steam là đúng. |
| Free Packages: "rate limited" | Giới hạn của Steam (≈30 mỗi 90 phút). Chương trình tự chờ. |
| Free Packages: HTTP 403 | Gói bị chặn với tài khoản/khu vực của bạn; nó được bỏ qua. Nếu *tất cả* đều thất bại: đăng nhập lại. |
| Cửa sổ đăng nhập đóng lại ngay | Edge/Chrome đang cập nhật; thử lại, hoặc dùng trình duyệt khác. |
| Cửa sổ bị treo khi *Tìm bản cập nhật* (Python, 1.2.5–1.4.3) | Đã sửa trong 1.4.4. Cài 1.4.4 một lần bằng Windows Setup từ trang phát hành (không qua cửa sổ cập nhật). |
| Việc kiểm tra hồ sơ Steam cứ làm lại từ thư viện của tôi hết lần này đến lần khác | Đã sửa trong 1.4.6: câu trả lời còn mới ít nhất 7 ngày. *Giao diện & Cài đặt → Bộ nhớ đệm & danh mục Steam* ③ hiện cả hai giai đoạn. |
| Số thành tựu quá cao trong lượt chạy (Python, đến 2.1.7) | Đã sửa trong 2.1.8. Con số sai chỉ là hiển thị, không có gì bị mở khóa thêm. |
| Bộ nhớ đệm "Chi tiết ứng dụng" chỉ có vài chục mục | Bình thường: nó chỉ đầy lên khi cần lúc nhận gói miễn phí, cho những ứng dụng mà danh mục Steam không trả lời được. |
| Điện thoại không kết nối được | Cùng Wi-Fi? Tường lửa đã cho phép? Đã bật điều khiển từ điện thoại? Đúng địa chỉ (không phải 127.0.0.1)? Khi ra ngoài: *Khi ra ngoài: qua Cloudflare (không cần VPN)* / Tailscale. |
| Trình duyệt cảnh báo về chứng chỉ | Đúng như dự kiến (chứng chỉ tự tạo). Bấm tiếp tục một lần. |
| Defender / SmartScreen / phần mềm diệt virus cảnh báo ("Trojan", "Wacatac") | Báo động giả: chương trình không được ký mã và được đóng gói bằng PyInstaller. Chỉ tải từ trang Releases chính thức và so SHA-256 hiện ở đó. Rồi *Cho phép* nó trong Bảo mật Windows và báo tại [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: "ứng dụng bị hỏng" | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Nhật ký

Tab 📜 Nhật ký → *Mở tệp nhật ký*. Đặt mức thành *Tất cả* (`debug_log_level: all`) để thấy từng bước. Bí mật được tự động che, nên bạn có thể gửi kèm các đoạn nhật ký, xem [Trợ giúp và liên hệ](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/vi/SUPPORT.md).
