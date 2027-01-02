# Bắt đầu

## Lần chạy đầu tiên trong 4 bước

1. **Khởi động Steam** và đăng nhập.
2. **Khởi động Steam Idle Automation.** Tài khoản của bạn được tự động tìm thấy (`loginusers.vdf`) và thư viện được tải từ bộ nhớ đệm trên máy của Steam – không cần khóa API.
3. **Thử:** bấm **Thử (2 phút)**. Trong danh sách bạn bè Steam giờ phải thấy bạn "đang chơi Spacewar" (AppID 480, game thử nghiệm miễn phí của Valve). Nếu có, mọi thứ đều hoạt động.
4. **Chạy:** chọn ⏱ **Thời gian chơi** hoặc 🏆 **Thành tựu** và bấm **▶ Chạy**.

Bạn có thể đóng cửa sổ bất cứ lúc nào. Các game đang chạy dừng lại gọn gàng, và lần chạy sau tiếp tục từ chỗ bạn dừng.

## Trợ lý thiết lập: từng bước qua những cài đặt quan trọng nhất (2.9.1)

- **Ở lần mở đầu tiên**, nó hỏi từng câu một, trong chín bước ngắn: ngôn ngữ, tài khoản Steam, thời gian chơi, diện mạo, điện thoại, AI, hình ảnh và đóng cửa sổ thì làm gì. Những gợi ý tốt đã được chọn sẵn hoặc được đánh dấu “khuyên dùng”.
- **Không gì là bắt buộc:** “Bỏ qua” đóng nó lúc nào cũng được, và mọi thứ đều đổi được về sau trong cài đặt. Ai đã dùng chương trình rồi thì không bị làm phiền. Bạn luôn tìm lại được nó trong cài đặt dưới “Chung”.

## Các tab

| Tab | Có gì ở đó |
|---|---|
| 📊 Tổng quan | danh sách cho Thời gian chơi và Thành tựu, tiến độ, thời gian còn lại, chạy/dừng |
| 🎁 Free Packages | tìm và nhận gói miễn phí, danh sách ước, key |
| ⚙ Cài đặt | mọi thứ chỉnh được, cùng các công cụ (bản lưu, dung lượng ổ đĩa, bộ sưu tập …) |
| 📜 Nhật ký | chương trình đang làm gì ngay lúc này, tệp nhật ký, giới hạn nhật ký |

## Có hay không có khóa API?

| | không có khóa (trên máy) | có khóa *(khuyên dùng)* |
|---|---|---|
| Thiết lập | không cần | khóa miễn phí, 1 phút |
| Hồ sơ riêng tư | hoạt động | *Chi tiết trò chơi* phải để công khai |
| Thời gian chơi | những gì đã đồng bộ trên PC này | thời gian chơi chính xác từ đám mây của mọi PC |
| Số thành tựu | chỉ game mà Steam đã lưu đệm | mọi game, ngay lập tức |
| Treo game / mở khóa | giống hệt | giống hệt |

**Lấy khóa:** mở <https://steamcommunity.com/dev/apikey>, đăng nhập, gõ `localhost` làm tên miền, tích vào ô, bấm **Register**. Chép khóa 32 ký tự vào *Cài đặt → Khóa API*, bấm **Lưu**. SteamID64 17 chữ số của bạn được tự điền.

> 🔐 Hãy coi khóa như mật khẩu: đừng bao giờ đăng nó trong chat hay ảnh chụp màn hình.

## Những cài đặt đầu tiên nên có

- **Thời gian chơi mục tiêu:** mỗi game nên đạt bao nhiêu giờ (ví dụ 26). Game đã vượt mức đó được bỏ qua.
- **Game cùng lúc:** tối đa 30 (Steam cho phép 32 mỗi tài khoản; chương trình chừa 2 chỗ cho bạn).
- **Danh sách loại trừ:** hãy để yên các game có chống gian lận trong đó.

Chi tiết cho từng ô: [Tra cứu cài đặt](vi-Settings-Reference).

## Nút thắt sống động ở trang tổng quan (4.0.0)

- **Nhìn một cái là biết gì đang chạy:** mỗi game đang chạy là một chấm sáng đi dọc theo các sợi thép, cam cho giờ chơi và xanh dương cho thành tựu. Một chấm xanh lá di chuyển khi đang thêm gói miễn phí. Khi có gì đó chạy, chính nút thắt cũng đung đưa trong không gian; khi không có gì, nó đứng yên như thép lạnh và không tốn sức tính toán.
- **Tin mới bằng ánh sáng:** mỗi thành tựu mới gửi một vòng sáng xanh dương chạy qua cả nút thắt, mỗi gói miễn phí mới là một vòng xanh lá.
- **Bạn quyết định:** trong cài đặt, mục “Giao diện”, nút thắt có thể chuyển động, đứng yên hoặc tắt hẳn. Trong cửa sổ nhỏ, nó chuyển vào ô “Đang chạy” nên danh sách không mất dòng nào.

## Cửa sổ mới chạy mượt (2.0.7)

- **Giao diện và trang:** một giao diện mới không còn làm đứng cửa sổ. Những gì bạn thấy đổi ngay, phần còn lại theo sau. Trang và menu mở ra không có hiệu ứng chậm chạp, và các nhóm cài đặt lớn hiện ra từng chút một.
- **Đèn chạy vòng:** một sao chổi chậm giờ lướt đều thay vì nhảy giật cục.
- **Danh sách:** mọi game đang chạy đều màu xanh lá. Bấm vào chỗ trống thì bỏ đánh dấu, và dấu ở yên trên game của nó khi danh sách ngắn đi hay dài ra. Enter mở game được đánh dấu, menu của game nói rõ khi thiếu giấy phép, và việc chép AppID được xác nhận.
