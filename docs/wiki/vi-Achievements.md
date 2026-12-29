# Thành tựu 🏆

> Thành tựu **mặc định tắt**. Mở khóa chúng là quyết định của bạn – nhiều người chơi coi đó là gian lận ngay trong hồ sơ của mình, và một số game có phản ứng với việc này.

## Các chế độ

- **Chỉ thành tựu:** chương trình đi qua các game có thành tựu và mở khóa chúng, không treo thời gian chơi (mỗi game một phiên 5 giây).
- **Xem thành tựu từng game** (0.6.7): bấm chuột phải vào một game › *Thành tựu …* hiện mọi thành tựu kèm tỷ lệ mở khóa. Mở khóa hoặc **khóa lại** từng thành tựu.
- **Mở khóa tự nhiên** (0.6.8): thành tựu phổ biến nhất trước (theo tỷ lệ mở khóa toàn cầu) với quãng nghỉ ngẫu nhiên ở giữa – trông như chơi thật thay vì 50 chiếc cúp trong một giây.

## Cài đặt

| Cài đặt | Ý nghĩa |
|---|---|
| Game cùng lúc (`achievements_max_parallel`) | tách riêng với thời gian chơi, mặc định 1 |
| Tối đa mỗi game (`achievements_max`) | `0` = tất cả |
| Nghỉ giữa các lần (`achievements_delay_seconds`) | số giây giữa hai thành tựu |
| Ngẫu nhiên đến (`achievements_delay_max_seconds`) | khi mở khóa tự nhiên: quãng nghỉ ngẫu nhiên giữa hai giá trị |
| Thứ tự tự nhiên (`achievements_natural`) | thành tựu phổ biến trước |
| Thứ tự (`achievements_order`) | tiến độ, nhiều/ít thành tựu nhất, còn lại nhiều nhất, tên, ngẫu nhiên |

## Nhịp độ mở khóa như khi chơi thật (1.5.4)

Cho chế độ Thành tựu: thứ tự và quãng nghỉ theo một lượt chơi thật thay vì số giây cố định. Mỗi game mở suốt thời gian của nó và giữ chỗ của mình. Dành cho thành tựu chơi đơn trên tài khoản của chính bạn; danh sách loại trừ (game nhiều người chơi và game chống gian lận) vẫn áp dụng.

- **Thứ tự và quãng nghỉ theo tỷ lệ mở khóa toàn cầu:** thành tựu phổ biến trước, và thành tựu tiếp theo càng hiếm thì nghỉ càng lâu. Bạn đặt số giờ mỗi game hoặc số phút trung bình mỗi thành tựu.
- **Hoặc như hồ sơ công khai của một người bạn:** cùng thứ tự và quãng nghỉ như thời điểm mở khóa của người bạn đó, nhanh hơn nếu bạn thích. Thành tựu người bạn không có và game hồ sơ không hiện thì theo tỷ lệ toàn cầu hoặc vẫn khóa – tùy bạn.
- **Mặc định tắt, mọi giá trị đều chỉnh được:** nhóm cài đặt mới *Nhịp độ mở khóa (như khi chơi thật)* có dao động ngẫu nhiên, quãng nghỉ ngắn nhất và dài nhất cùng bản xem trước trực tiếp (`ach_pace_*` trong `config.json`). Danh sách loại trừ vẫn có hiệu lực, lượt chạy bị dừng sẽ tiếp tục sau, và Steam luôn hiện ngày mở khóa thật.

## Nhịp độ mở khóa theo hồ sơ thật (2.5.4)

- **Nhiều hồ sơ:** Có thể dùng tối đa năm hồ sơ công khai làm mẫu. Ứng dụng lấy hồ sơ đầu tiên phù hợp hoặc hồ sơ có nhiều thành tựu nhất. Nó bỏ qua những hồ sơ riêng tư, có quá ít thời điểm mở khóa hoặc nhận phần lớn thành tựu trong cùng một khoảnh khắc.
- **Vừa với thời gian của bạn:** Lấy cả thứ tự lẫn quãng nghỉ hoặc chỉ thứ tự, và kéo dài hay thu ngắn cả mẫu cho vừa số giờ bạn muốn. Thành tựu mà hồ sơ không có có thể chen vào giữa, ở chỗ hợp với tỷ lệ toàn cầu của chúng. Nếu muốn, ban đêm không mở khóa gì cả.
- **Xem trước từng game:** “Mẫu nhịp độ” trong phần thành tựu của một game hiện thứ tự, quãng nghỉ và thời điểm dự kiến trước khi có gì xảy ra. Mỗi game có thể có hồ sơ riêng.
- **Lưu lại rất ít:** Chỉ tên thành tựu và số giây giữa chúng, không tên người, không SteamID, không ngày tháng. Game bị tạm dừng tiếp tục với cùng mẫu đó, kể cả khi ngoại tuyến (30 ngày, chỉnh được, xóa được trên trang bộ nhớ đệm).

## Mất 100%: game đã xong lại có thành tựu mới (3.2.0)

Nhà phát triển thêm thành tựu vào một game bạn đã hoàn thành từ lâu, và game lặng lẽ tụt xuống dưới 100%. Chương trình nhớ các game hoàn hảo của bạn, so chúng với Steam và báo cho bạn khi điều đó xảy ra. Có khóa Web API thì hỏi thẳng Steam; không có thì chỉ đọc tệp của ứng dụng Steam trên PC này, nên một số thay đổi hiện ra muộn.

- **Chương trình canh các game hoàn hảo của bạn:** khi nhà phát triển thêm thành tựu vào một game bạn đã xong từ lâu, hoặc đặt lại vài cái, game đó lặng lẽ tụt xuống dưới 100%. Giờ bạn nhận được thông báo, và một danh sách cho biết đó là game nào, xảy ra khi nào và còn thiếu bao nhiêu thành tựu.
- **Trở lại 100%:** bạn chọn chế độ Thành tựu nhận những game như vậy ngay, chờ vài ngày hay để lại cho bạn. Một nút trong danh sách giao một game hoặc tất cả, sau khi hỏi lại.
- **Đã sửa:** game từng xong một lần thì chế độ Thành tựu không bao giờ nhìn lại nữa, nên các thành tựu thêm sau này bị khóa mãi mãi.
- **Mọi thứ đều chỉnh được:** bao lâu xem một lần, báo những gì và từ bao nhiêu thành tựu mới, game của Gia đình Steam, thông báo trên PC và điện thoại.
- **Android và iPhone:** cùng danh sách với cùng các nút, trên trang Thành tựu và trên trang đầu ngay khi có game chưa xong.

## 100% nhanh nhất, tìm hướng dẫn và thành tựu theo thời gian (1.6.5)

- **Game nào sắp xong?** *100% nhanh nhất …* trong phần tổng quan và trong thống kê xếp hạng các game chưa xong của bạn theo mức độ còn vướng, tính từ tỷ lệ mở khóa toàn cầu của những thành tựu bạn còn thiếu. Công sức là số điểm để so sánh các game, không phải số giờ.
- **Hướng dẫn cho mọi thành tựu:** *Tìm hướng dẫn* mở phần tìm kiếm cho đúng thành tựu này, trên Steam, Google, DuckDuckGo, Bing, YouTube hoặc một địa chỉ của riêng bạn.
- **Thành tựu theo thời gian:** một biểu đồ cột trong thống kê hiện số lần mở khóa theo ngày, tuần, tháng hoặc năm, kèm ngày tốt nhất và chuỗi ngày liên tiếp. Có khóa API thì thời điểm lấy từ Steam, không có thì lấy từ các tệp của Steam trên PC này. Mọi tùy chọn nằm trong cài đặt (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Danh sách

Các tab **Tất cả / Còn lại / Đã xong / Đã kiểm tra / Bỏ qua**. *Đã kiểm tra* là những game không mở khóa được gì (ví dụ thành tựu được máy chủ bảo vệ).

- **Thử lại mục được bảo vệ:** các tab Thành tựu có nút mới *🔁 Thử lại mục được bảo vệ (n)*, giống *Thử lại mục bỏ qua* trong Free Packages. Nó đưa mọi game từ *Đã kiểm tra* về *Còn lại*, và lượt chạy Thành tựu tiếp theo kiểm tra lại với danh sách hiện tại của Steam. Thành tựu mà Steam đánh dấu là được bảo vệ (chỉ máy chủ) vẫn không công cụ nào mở khóa được – thử lại có ích khi game đã được cập nhật hoặc trước đó có gì trục trặc. (0.9.4) Từ 0.9.6, nút *🔁 Thử lại ▾* chỉ hiện trên tab *Đã kiểm tra*, đặt tách riêng và không có con số; menu của nó đưa ra mọi game được bảo vệ, còn một game riêng lẻ thì thử lại bằng chuột phải.
- **Không có giấy phép:** Sau cuối tuần miễn phí, hoàn tiền hoặc mượn game, game vẫn nằm trong danh sách nhưng Steam không khởi chạy nó nữa. Những game như vậy được tính là đã kiểm tra thay vì thất bại ở mọi lượt chạy, và tự quay lại ngay khi bạn sở hữu chúng. (1.7.5)
- **Lượt chạy đi tiếp:** Steam không mở khóa thành tựu của DLC không có trong tài khoản của bạn, vậy mà chương trình vẫn gõ cửa từng cái. Giờ nó hỏi Steam trước, bỏ chúng ra, đánh dấu game là xong khi mọi thứ khác đã hoàn thành và nhường chỗ cho game tiếp theo. Thành tựu mà nhà phát triển đã lưu trữ cũng được bỏ ra. (2.4.5)
- **“DLC còn thiếu”:** Một nút phía trên danh sách thành tựu hiện mọi DLC như vậy kèm game, số thành tựu và giá. DLC miễn phí mở trong Steam bằng một cú bấm; chương trình không bao giờ tự mua hay thêm gì. (2.4.5)
- **Tự quay lại:** Khi DLC đã có trong tài khoản, 10 phút sau khi bạn mở nó trong Steam, hoặc sau 7 ngày, game lại được tính là còn lại. Tất cả đều chỉnh hoặc tắt được. (2.4.5)
- **Không nghỉ sau khi bị từ chối:** Nếu Steam từ chối một thành tựu, chương trình không còn chờ trước thành tựu tiếp theo nữa. (2.4.5)
- **Số dòng:** con số ngoài cùng bên trái cho biết vị trí trong danh sách như đang hiện lúc này. Nó chỉ giúp định hướng khi cuộn và không sắp xếp gì; thứ tự do menu quyết định. Có thể tắt trong cài đặt. (1.7.6)

## Thành tựu được bảo vệ

Một số game giữ thành tựu trên máy chủ của mình. Chương trình đọc lược đồ của Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) và bỏ qua chúng thay vì thử đi thử lại. Game bị Steam từ chối (ví dụ lỗi khởi tạo) được bỏ qua trong lượt chạy hiện tại.

## Biết trước số lượng

Có khóa API, bạn thấy ngay *đã mở khóa / tổng số* cho mọi game, và game đạt 100% được tự bỏ qua. Không có khóa thì chỉ những game Steam đã lưu trong bộ nhớ đệm mới hiện số.

**Hai cách đếm thành tựu** (1.0.9): *Toàn bộ thư viện* đếm mọi thành tựu của mọi game bạn sở hữu. *Như hồ sơ Steam* bỏ ra các game được cửa hàng ghi là "Steam đang tìm hiểu về trò chơi này" – Steam không tính chúng trong phần trưng bày thành tựu và số game hoàn thành của hồ sơ. Bật hoặc tắt từng cách trong Cài đặt, bên cạnh *Mở khóa tự nhiên*. Lần kiểm tra đầu tiên đọc một trang cửa hàng mỗi 2 giây rồi được ghi nhớ (`profile_features_cache.json`). Game không còn trang cửa hàng thì không kiểm tra được và vẫn được tính. Từ 1.1.3, cài đặt cho biết việc kiểm tra đã đến đâu (*đã kiểm tra x trên y game*), và *Kiểm tra lại từ đầu …* xóa hẳn bộ nhớ đệm rồi kiểm tra lại mọi game. Từ 1.1.3, trang cửa hàng của mọi game đều được đọc; "hơn 100 thành tựu" hay thẻ bài không chứng minh được rằng game được tính.

**Toàn bộ danh mục Steam** (1.1.9): khi bật *Lưu toàn bộ danh mục Steam vào bộ nhớ đệm*, ứng dụng không chỉ kiểm tra thư viện của bạn mà cả mọi ứng dụng trên Steam – game của bạn trước, rồi đến phần còn lại. Nhờ vậy game mới đã được biết sẵn khi chúng đến. *Cập nhật danh mục* chỉ hỏi các ứng dụng mới và đã thay đổi (cũng tự làm mỗi ngày một lần), *Dựng lại danh mục …* xóa `steam_catalog.json` và `profile_features_cache.json` rồi làm lại từ số không. Lượt đầy đủ đầu tiên mất khoảng hai ngày ở chế độ nền. Cần khóa Web API và SteamID64 của bạn.

**Mọi thứ trong danh mục** (1.2.0): danh mục còn giữ chi tiết cửa hàng của mọi ứng dụng – loại (game, demo, DLC, mod, phần mềm, nhạc nền …), giá, giảm giá và có thành tựu hay thẻ bài hay không. Số thành tựu và việc kiểm tra hồ sơ Steam chỉ được hỏi cho ứng dụng có thành tựu. *Thống kê danh mục …* hiện các tổng số.

**Việc kiểm tra hồ sơ Steam lại bao trùm toàn bộ danh mục (số đếm trước, 429 thì chậm lại)** (1.2.8): game được cửa hàng ghi *Thành tựu Steam* được kiểm tra ngay cả khi chưa biết số lượng chính xác, và việc kiểm tra nhận cả danh mục ngay khi đã có số đếm thay vì chờ chi tiết cửa hàng.

**Tiềm năng thành tựu** (1.2.0): tab Thành tựu giờ còn cho biết bạn có thể có bao nhiêu thành tựu nếu kích hoạt mọi gói miễn phí và mở khóa mọi thành tựu trong đó (*Tiềm năng …*: thành tựu của bạn, các gói miễn phí bạn chưa có, thành tựu của chúng, tổng cộng, những gì còn lại và các gói miễn phí nhiều thành tựu nhất). Ứng dụng bạn đã có chỉ được tính một lần.

**Bảng: những gì có thể đạt trên toàn Steam** (2.2.1): **Nhìn một cái là thấy hết:** một bảng nhỏ trong tab Thành tựu có ba dòng: *Thư viện*, *Kèm mọi gói miễn phí* và *Mọi game trên Steam*. Mỗi dòng hiện số game, số thành tựu, những gì bạn đã có, và dưới *Steam tính* là phần hiện trên hồ sơ của bạn. Mỗi dòng bao gồm dòng phía trên nó. **Không có con số bịa:** dòng cuối cần danh mục Steam trong bộ nhớ đệm; cho đến lúc đó nó nói thẳng như vậy thay vì hiện số không. Khi còn game chưa kiểm tra, *≥* nghĩa là "ít nhất". Game không còn bán được bỏ ra, và một ghi chú cho biết đó là bao nhiêu thành tựu. **Chỉnh được:** nút *Bảng* gập nó lại, còn các cột, game không còn bán và demo có thể bật tắt trong cài đặt. Trong cửa sổ thấp, danh sách được ưu tiên, nhưng bấm nút thì bảng vẫn hiện.

## Trình sửa thống kê & thành tựu (1.3.7)

Bấm chuột phải vào một game → *Sửa thống kê (đổi giá trị) …* mở mọi chỉ số của game: tên, giá trị hiện tại, mặc định và các giới hạn do game đặt. Chạm vào một dòng, gõ giá trị mới (`1 000`, `1,5` và `1.5` đều được) rồi bấm *Lưu*. Trước khi có gì gửi tới Steam, chương trình kiểm tra quy tắc của game: dưới mức tối thiểu, trên mức tối đa, hoặc thấp hơn trước với chỉ số chỉ được tăng thì bị chặn; bước nhảy lớn hơn mức game cho phép mỗi lần lưu hoặc thay đổi rất lớn thì có cảnh báo. 🔒 đánh dấu chỉ số được bảo vệ (chỉ máy chủ của game được đổi), ⌀ là tỷ lệ trung bình (chỉ đọc).

Trước mỗi lần lưu, các giá trị cũ được đưa vào `stats_backups/<AppID>/` trong thư mục dữ liệu; *Sao lưu …* đưa chúng trở lại. *Đặt lại tất cả …* (bật trong cài đặt trước) đặt lại mọi chỉ số, tùy chọn cả mọi thành tựu – Steam không hoàn tác được việc đó. Mọi tùy chọn nằm trong *Cài đặt → Trình sửa thống kê & thành tựu*; xem [tra cứu cài đặt](vi-Settings-Reference).

## Bộ thành tựu có mục tiêu (2.5.9)

- **Tab “Bộ”:** Bấm chuột phải vào một game → thành tựu → “Bộ”. Mỗi bản cập nhật, DLC hay lớp nhân vật mà Steam liệt kê thành một bộ có dòng riêng với thanh tiến độ, những gì còn phải làm và những gì ngoài tầm với.
- **Mục tiêu cho từng bộ:** 50%, một con số cụ thể hoặc 0 để không đụng đến bộ đó. “Mở khóa đến mục tiêu” mở khóa đúng chừng đó, mặc định là cái phổ biến nhất trước.
- **Lượt chạy tuân theo:** Khi mọi bộ đã đạt mục tiêu, game được đánh dấu là xong và nhường chỗ cho game tiếp theo. Mục tiêu mới mở nó ra lại.
- **Cả khi làm bằng tay:** Thành tựu của DLC còn thiếu và thành tựu đã lưu trữ được đánh dấu 🧩 và được bỏ ra khi bạn tự mở khóa, như lượt chạy vốn đã làm.
- **Kết quả trung thực:** Sau khi lưu, chương trình xem lại và cho biết Steam đã bỏ qua, từ chối hay lấy lại bao nhiêu.
