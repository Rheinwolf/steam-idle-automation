# Nhật ký thay đổi – Steam Idle Automation (Ứng dụng máy tính)

> 🌍 [English](../../CHANGELOG-Python.md) · Tiếng Việt

Phiên bản nào không có ở đây thì không chứa thay đổi nào cho chương trình này.

## [4.1.4] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Đã thêm – Demo ở ngoài cửa và có ô chọn riêng
- **Ứng dụng, công cụ và demo tách riêng:** ở mọi nơi trước đây phải chọn chung, giờ mỗi loại có ô riêng. Demo tắt theo mặc định, và một ghi chú nhỏ hiện ra khi có gì đó bật chúng.
- **Kiểm tra thật sự:** dữ liệu của chính Steam cho biết đâu là demo, không phải cái tên. Khi demo tắt, không demo nào nhận giờ chơi, dù được khởi động bằng cách nào. Những mục Steam không phân loại cũng phải chờ, và bạn thấy có bao nhiêu mục.
- **Gói miễn phí:** mỗi gói được kiểm tra có phải demo không trước khi thêm.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Đã sửa – Chương trình không còn bị treo
- **Không còn đứng hình:** từ v4.0.0, nút thắt sống động và việc tải hình ảnh game có thể chờ nhau mãi mãi. Cửa sổ bị treo, bộ xử lý chạy gần 100 %, và ứng dụng điện thoại tưởng PC đang ngoại tuyến. Giờ không bên nào phải chờ bên nào.
- **Đã tắt nút thắt vì chuyện này?** Bạn có thể bật lại.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Đã thêm – Mua thẻ còn thiếu: hoàn thành các bộ đã bắt đầu và xem điều đó mang lại gì cho cấp Steam của bạn
- **Hoàn thành thứ đã bắt đầu trước:** danh sách giờ chỉ hiện những gì huy hiệu kế tiếp của mỗi bộ còn thiếu, nên 22 thẻ mỗi bộ chỉ còn vài thẻ. Cách tính đến cấp huy hiệu đã chọn chỉ cách một lần chạm.
- **Sắp xếp theo ý bạn:** ít thẻ thiếu nhất, rẻ nhất, chơi nhiều nhất hoặc theo tên, giờ có cả trên điện thoại.
- **Nó mang lại gì:** trang cho biết cấp Steam kế tiếp cần bao nhiêu huy hiệu và khoảng bao nhiêu tiền, và tất cả các bộ đang mở cho tổng cộng bao nhiêu XP. Các bộ đã đủ và những thẻ còn có thể rơi miễn phí được tính riêng.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Đã thêm – Nút thắt sống động ở trang tổng quan
- **Nhìn một cái là biết gì đang chạy:** mỗi game đang chạy là một chấm sáng đi dọc theo các sợi thép, cam cho giờ chơi và xanh dương cho thành tựu. Một chấm xanh lá di chuyển khi đang thêm gói miễn phí. Khi có gì đó chạy, chính nút thắt cũng đung đưa trong không gian; khi không có gì, nó đứng yên như thép lạnh và không tốn sức tính toán.
- **Tin mới bằng ánh sáng:** mỗi thành tựu mới gửi một vòng sáng xanh dương chạy qua cả nút thắt, mỗi gói miễn phí mới là một vòng xanh lá.
- **Bạn quyết định:** trong cài đặt, mục “Giao diện”, nút thắt có thể chuyển động, đứng yên hoặc tắt hẳn. Trong cửa sổ nhỏ, nó chuyển vào ô “Đang chạy” nên danh sách không mất dòng nào.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Đã sửa – Mua thẻ còn thiếu: PC đọc giá của mọi bộ thẻ
- **Tất cả, không chỉ mười bộ đầu:** PC giờ đọc dần giá của mọi bộ thẻ phù hợp, dù điện thoại có đang mở hay không. PC hỏi Steam đủ chậm, nên danh sách dài mất vài giờ. Sau khi khởi động lại, PC tiếp tục từ chỗ đã dừng.
- **Giá cũ vẫn hiện, kèm ngày:** trước đây giá biến mất sau sáu giờ và lại thành “chưa rõ giá”. Giỏ hàng vẫn không bao giờ được điền theo giá cũ; PC hỏi lại Steam trước.
- **Bạn thấy đã đến đâu:** PC và điện thoại hiện chẳng hạn “120 trên 507” và cho biết vì sao còn thiếu giá.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Đã sửa – Cửa sổ vẫn trong tầm với khi tắt và bật màn hình
- **Trở về chỗ cũ:** khi màn hình tắt hoặc bật, Windows hất cửa sổ đi khắp nơi. Khoảng ba giây sau khi mọi thứ yên lại, chương trình đặt nó về đúng chỗ cũ, trên cùng màn hình đó.
- **Thanh tiêu đề luôn nằm trên màn hình:** một số trang làm cửa sổ cao hơn cả màn hình, và nó cao lên phía trên cho đến khi không ai với tới thanh tiêu đề nữa. Giờ không trang nào làm được vậy.
- **Giữ F11 chỉ tính một lần:** trước đây nó chuyển tới 31 lần mỗi giây giữa toàn màn hình và cửa sổ, và thanh tác vụ cũng nhấp nháy theo.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Đã thêm – Mười hai điều nhỏ từ cửa sổ cũ đã trở lại
- **Hỏi trước khi xóa:** “Xóa hồ sơ đăng nhập” giờ sẽ hỏi trước. Và khi bạn xóa danh mục Steam, câu hỏi báo trước rằng tải lại mất khoảng nửa giờ.
- **Không còn im lặng:** nếu không lưu được cài đặt, một thông báo sẽ ở lại cho đến khi lưu được, và chương trình thử lại mỗi phút. Nhật ký giờ cho biết khi nào một lượt chạy chuyển sang chờ, và vì sao lúc bắt đầu vẫn còn đợi giá hoặc thời gian phá đảo.
- **Free Packages:** tắt “Dùng tìm kiếm của cửa hàng Steam” trong phần “Loại” thì chỉ danh sách SteamDB bạn đã dán được xử lý. Bên dưới danh sách cho thấy những hàng nào đang ở trên màn hình.
- **Lời giải thích và một phím:** các gợi ý đã trở lại trên nút bắt đầu, ở phần sao lưu, trong tìm kiếm cửa hàng và phía trên biểu tượng khay. Phím Delete đưa một game ra khỏi danh sách chơi, và nhật ký lại ghi nhiều thay đổi hơn.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Đã thêm – Bạn tự chọn số gói ngẫu nhiên được kiểm tra sau khi bị từ chối
- **Số gói ngẫu nhiên để kiểm tra sau khi bị từ chối:** sau khi bị từ chối, 1, 2, 3, 5 hoặc 10 gói ngẫu nhiên sẽ quyết định, hoặc thử bao nhiêu tùy cần cho đến khi một gói được nhận. Mặc định là 2. Mục này nằm trong cài đặt gói miễn phí.
- **Một cài đặt thay cho ba:** “Cho đến khi một gói được nhận” vẫn thử tiếp trong lúc tạm nghỉ, với khoảng cách dài dần từ 1 đến 10 phút và mỗi lần một gói khác. Nó thay cho phép thử cũ trong lúc chờ, khoảng cách của phép thử đó và việc tự bỏ qua sau khi lỗi.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Đã sửa – Một gói bị từ chối không còn chặn tất cả các gói miễn phí khác
- **Hàng đợi lại tiến lên:** khi Steam từ chối một gói, chương trình hỏi lý do thêm lần nữa, rơi vào trang đăng nhập và tưởng đó là giới hạn kích hoạt của Steam. Giờ câu trả lời đầu tiên của Steam được tính. Sau khi bị từ chối, hai gói ngẫu nhiên sẽ quyết định: nếu một gói được thêm, chỉ gói bị từ chối bị loại; nếu không, chương trình tạm nghỉ. Mỗi lần kiểm tra chọn các gói khác.
- **Lời của chính Steam đã trở lại:** gói hiển thị điều Steam thực sự trả lời. Nếu thiếu sản phẩm gốc, gói chuyển ngay sang danh sách đã bỏ qua mà không tạm nghỉ.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Đã sửa – Toàn màn hình có lối ra nhìn thấy được, và khởi động lần hai không mở chương trình thứ hai
- **Cánh cửa có tay nắm:** sau F11, nút phóng to chỉ chuyển qua lại giữa toàn màn hình và cửa sổ phóng to. Giờ thanh tiêu đề hiện “Thoát toàn màn hình”. Esc, nhấp đúp, nút phóng to và kéo thanh tiêu đề cũng đưa ra ngoài, về kích thước trước đó.
- **Một là đủ:** nếu chương trình đang chạy, lần khởi động nữa sẽ đưa cửa sổ của nó lên trước thay vì mở chương trình thứ hai khởi động lại đúng các game đó. Nếu nó đang đóng, chương trình mới sẽ chờ. Nhật ký giờ ghi rõ ai đã khởi động nó và cửa sổ thay đổi thế nào.
- **Không còn co lại:** cửa sổ đóng khi đang phóng to bị mất khoảng 16 pixel sau mỗi lần khởi động. Giờ nó giữ nguyên kích thước.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Thay đổi – Mọi danh sách đều lấp đầy cửa sổ, dù cửa sổ lớn hay nhỏ
- **Không còn đất bỏ hoang:** mọi danh sách lớn giờ kéo dài đến mép dưới, ở Thời gian chơi, Thành tựu, Free Packages và mọi trang khác, với mọi kích thước cửa sổ. Trước đây trang đầy nhất quyết định chiều cao của các trang còn lại, và phần bên dưới bị bỏ trống.
- **Thu phóng nằm trong khung:** lớn hơn hay nhỏ hơn chỉ thay đổi dòng, chữ và hình. Khung danh sách không xê dịch. Các dòng vẫn không bao giờ bị cắt đôi.
- **Bớt ba tùy chọn:** cùng chiều cao, danh sách nào dùng chung và số dòng cố định đã bị bỏ. Giá trị cũ trong cài đặt của bạn không còn tác dụng.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Đã sửa – Cập nhật im lặng giữ lại lối tắt trên màn hình nền, bộ cài đặt thất bại sẽ báo rõ
- **Màn hình nền vẫn giữ nguyên:** khi bộ cài đặt Windows chạy không có cửa sổ, ví dụ từ tập lệnh hoặc trình quản lý gói, bản cập nhật không còn xóa lối tắt trên màn hình nền. Lối tắt bạn đã tự xóa cũng không quay lại. Cập nhật từ bên trong chương trình chưa bao giờ gặp vấn đề này.
- **Thất bại thì báo thất bại:** nếu cài đặt không thành công, bộ cài đặt Windows không có cửa sổ giờ kết thúc bằng mã lỗi thay vì báo thành công. Cửa sổ cài đặt trên Linux cũng vậy.

- **Kiểm thử:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Đã thêm – Xúc xắc phông chữ: cứ vài phút, giờ, ngày, tuần hoặc tháng lại một phông khác
- **Bất ngờ theo lịch:** với “Đổi phông chữ ngẫu nhiên” trong “Phông chữ”, cửa sổ rút một phông chữ mới mỗi 20 phút, mỗi 3 ngày hoặc mỗi tháng một lần, tùy bạn. Lúc đầu tính năng này tắt.
- **Luật do bạn đặt:** chọn phông nào tham gia (đi kèm, yêu thích, có trên PC này hoặc tất cả), loại nào, và đổi toàn bộ, chỉ tiêu đề hay từng phần riêng. Không phông nào xuất hiện hai lần trước khi tất cả đã đến lượt.
- **Luôn có đường về:** “Trả lại phông chữ của tôi” trong thông báo, trong menu khay hoặc Ctrl+Shift+F đưa phông của bạn trở lại ngay. Các nút đó luôn được viết bằng phông thường dùng, kể cả khi xúc xắc ra chữ tượng hình.
- **Không gây vướng:** chỉ những phông viết được ngôn ngữ của bạn mới tham gia, không tải gì từ internet, và việc đổi phông sẽ chờ khi bạn đang gõ, cuộn hoặc trả lời câu hỏi. Việc treo game không bị ảnh hưởng gì.
- **Thử phông bằng câu của bạn:** trong “Phông chữ”, văn bản thử của bạn có thể hiện ở mọi dòng của danh sách (“Cả trong danh sách”), kèm các mẫu có sẵn cho chữ cái và ký tự giống nhau như 0 và O. Hãy gắn sao cho những phông đẹp nhất.
- **Trang riêng:** cuối phần cài đặt giờ có “Phông chữ” và bên dưới là “Ngôn ngữ”. Bạn tải và gỡ ngôn ngữ ngay tại đó, không cần cửa sổ khác, và phương ngữ sẽ có danh sách riêng.

- **Kiểm thử:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Đã thêm – Ngôn ngữ và phông chữ chỉ còn phụ thuộc vào thư mục của chúng
- **Bỏ vào là có:** đặt một tệp ngôn ngữ vào `languages` hoặc một phông chữ vào `fonts`, và bạn chọn được nó sau lần khởi động tiếp theo. Xóa đi thì nó biến mất. Không cần thay đổi gì khác.
- **Thiếu cũng không sao:** tệp hỏng hoặc không có được lặng lẽ bỏ qua, chỉ nhật ký ghi lại. Nếu thiếu ngôn ngữ đã chọn, chương trình dùng tiếng Anh, không có nữa thì dùng ngôn ngữ nào tìm thấy; nếu thiếu phông chữ, nó dùng phông chuẩn. Chương trình vẫn khởi động ngay cả khi cả hai thư mục đều trống.
- **Mỗi tệp tự giới thiệu:** tệp ngôn ngữ cho biết tên, hướng viết và cách viết số của nó. Danh sách chung không còn nữa, nên một tệp không thể làm hỏng các tệp khác.
- **Tệp của bạn vẫn còn:** Setup, bản cập nhật và việc tải về không động đến chúng. Nếu bạn đã sửa một tệp ngôn ngữ của chương trình, bản của bạn được giữ trong thư mục dữ liệu trước khi bản cập nhật thay thế nó.
- **Vào thẳng thư mục:** “Quản lý ngôn ngữ” có nút mới “Mở thư mục”. Các ngôn ngữ giờ xếp theo bảng chữ cái, tiếng Anh đứng đầu.

- **Kiểm thử:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Đã thêm – Tiện ích trình duyệt: giá thị trường trên các trang Steam
- **Đồ của bạn đáng giá bao nhiêu:** khi tìm kiếm trên chợ và trong kho đồ của bạn, một dấu nhỏ trên mỗi vật phẩm cho biết bạn nhận được bao nhiêu sau phí và bạn có mấy món. Các giá trị lấy từ những gì chương trình đã biết, nên một trang đầy vật phẩm cũng không tốn của Steam một lượt hỏi nào. “≈” là giá trị ước chừng từ danh sách toàn bộ chợ.
- **Vật phẩm có trang đang mở:** giá, số bạn nhận sau phí, số lượng bạn có, thay đổi trong 30 ngày và trong một năm, khoảng giá của một năm qua và số lượng bán trong 24 giờ gần nhất.
- **Kho đồ của bạn:** trang kho đồ cho biết bạn có bao nhiêu vật phẩm và chúng mang lại bao nhiêu sau phí.
- **Huy hiệu:** trên trang của một huy hiệu, một cú nhấp sẽ lấy số tiền cần cho các thẻ còn thiếu để lên cấp tiếp theo và cấp cao nhất. Nút tiếp theo mở trang mua của chính Steam với đúng những thẻ đó.
- **Chỉ xem:** tiện ích không bao giờ mua, bán hay xác nhận bất cứ thứ gì, việc đó bạn tự làm trên Steam. Mỗi phần đều tắt được, và bạn chọn dấu hiện số tiền nào và từ số tiền bao nhiêu thì dấu xuất hiện.

- **Kiểm thử:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Đã sửa – Ngôn ngữ ở lại, mod trên ổ đĩa rút ra không bị mất, chương trình khởi động chắc chắn
- **Tệp ngôn ngữ hỏng tự tránh sang bên:** khi đó chương trình lấy tệp tốt kế tiếp thay vì hiện chỗ trống. Một lượt tải thất bại không còn cản các lượt khác, một lỗi được báo một lần chứ không báo đi báo lại, và gỡ ngôn ngữ đang hiện trên màn hình không còn làm sập cửa sổ.
- **“Chương trình cho game của bạn” không bị kẹt:** một chương trình không chịu khởi động không còn làm dừng các chương trình khác, và chương trình đang trong lúc đóng sẽ khởi động lại cho game kế tiếp. Lịch sử đã xóa thì vẫn trống. Trên Linux, lối tắt và script đơn giản cũng khởi động được.
- **Rút ổ đĩa ra không phải là biến mất:** “Mod Workshop” không còn báo mod của bạn đã mất chỉ vì thiếu một ổ đĩa. Một mod không vừa chỗ hoặc không đọc được không còn làm ngừng việc chép những mod còn lại.
- **“Phông chữ” không quên gì cả:** phông có dấu nháy trong tên hoạt động được, phông nằm trên ổ đĩa đã rút vẫn được chọn, và đĩa đầy không còn làm bạn mất danh sách phông đã tải.
- **Tệp đang được dùng thì chỉ là đang được dùng:** nếu “Chồng game đáng xấu hổ”, “Nhật ký chơi”, “Tải xuống của Steam” hoặc lịch sử chơi không đọc được tệp của mình trong chốc lát, chúng không còn đặt một bản sao lưu cũ hơn vào thay. Trên Windows, cửa sổ ít phải chờ hơn khi có gì đó đang được lưu.

- **Kiểm thử:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Đã thêm – Chọn phông chữ của bạn: 60 phông có sẵn, thêm hơn 1.800 phông theo yêu cầu
- **Mỗi phần một phông riêng:** dưới “Diện mạo” → “Phông chữ”, bạn chọn chữ thường, tiêu đề, danh sách và mã được viết bằng phông nào. Cửa sổ đổi ngay, và một cú bấm đưa phông quen thuộc trở lại.
- **Một danh sách kham nổi hàng nghìn phông:** mỗi tên được viết bằng chính phông của nó, kể cả trước khi bạn tải. Tìm và lọc theo loại, nguồn gốc và hệ chữ viết, và thử câu của riêng bạn ở cỡ bất kỳ.
- **Chỉ tải cái bạn thích:** 60 họ phông đi kèm chương trình. Hơn 1.800 phông miễn phí từ Google Fonts có thể tải từng cái bằng “Tải”, luôn được kiểm tra và kèm giấy phép.
- **Bộ sưu tập của riêng bạn:** với “Thư mục riêng”, bạn chỉ cho chương trình các thư mục phông của mình. Chúng chỉ được đọc, không gì trong đó bị đổi hay chép.
- **Không có ô vuông trống:** những gì một phông không viết được, như tiếng Ả Rập, tiếng Hindi hay tiếng Nhật, được viết bằng một phông khác phù hợp. Với 19 hệ chữ viết, các phông Noto nhỏ được kèm theo phòng khi hệ thống của bạn không có.

- **Kiểm thử:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Đã sửa – Ghi chú không bao giờ bị ghi đè, và không trình khởi chạy nào mất game
- **Không ai ghi đè ghi chú của bạn:** trước khi “Ghi chú game” lưu, nó xem trong tệp lúc này có gì. Nếu trong lúc đó một PC khác hoặc điện thoại của bạn đã sửa ghi chú, chương trình nói rõ và chữ của bạn vẫn ở lại trong cửa sổ.
- **Đã đóng nghĩa là đã lưu:** cửa sổ của một ghi chú chỉ đóng khi ghi chú thật sự được cất. Một tệp bận trong chốc lát hay một tài khoản Steam khác không còn làm bạn mất chữ, và nó không bao giờ rơi vào nhầm tài khoản.
- **Lời nhắc đếm đúng:** chế độ ngủ và đồng hồ bị chỉnh không còn làm hỏng thời gian chơi, và ghi chú bạn đã viết lại sẽ được hiện lần nữa.
- **Một tệp hỏng không cản được ai:** nếu một trình khởi chạy có tệp không đọc được, “Game từ cửa hàng khác” vẫn hiện mọi thứ từ các tệp khác của nó và giữ phần còn lại từ lần trước. Trước giờ, mọi game của trình khởi chạy đó có thể biến mất.
- **Chỉ tin mới mới là tin mới:** một trình khởi chạy được đọc lần đầu, một cách so sánh khác hay PC thứ hai dùng chung thư mục không còn mang đến thông báo về những game bạn đã có từ nhiều năm.
- **Đã ẩn thì vẫn ẩn:** một game đã ẩn không còn xuất hiện trong “Game từ cửa hàng khác” khi nó chỉ đến từ thư viện gia đình hoặc khi thư viện của bạn còn đang tải. Số giờ được hiện với một chữ số thập phân, nên nửa giờ không còn là “0 h”.

- **Kiểm thử:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Đã sửa – Steam Cloud thật sự được chép, và số người chơi biết thế nào là bình thường
- **Bản chép thật sự tự đến:** ai mở “Bản lưu trên Steam Cloud” vài ngày một lần thì cứ vô tình đẩy lùi việc chép tự động. Và sau một lỗi, một lần dừng hay khi chương trình kết thúc, giờ nó tiếp tục sau ít giờ hoặc ở lần khởi động sau, chứ không phải vài ngày sau.
- **Một trang hỏng không cản được ai:** nếu Steam không hiện được tệp của một game, mọi game khác vẫn được chép. Và nếu Steam dựng lại trang của mình, chương trình không còn khẳng định là đã có bản chép đầy đủ.
- **Hai tài khoản, hai thư mục:** nếu hai tài khoản trên một PC sở hữu cùng một game, mỗi tài khoản có thư mục riêng. Trước giờ bản lưu của người này có thể đẩy bản lưu của người kia ra khỏi các phiên bản cũ.
- **Tên lạ, thư mục sâu:** tệp có dấu phụ hoặc khoảng trắng trong địa chỉ đều về tới nơi, và những đường dẫn rất dài trên Windows cũng vậy.
- **Không chờ vô tận:** một ổ đĩa mạng không bao giờ trả lời không còn giữ PC bật mãi. Và game bạn mở khi Steam còn đang được hỏi giờ hiện các tệp của nó thay vì một danh sách trống.
- **“Số người chơi” học được cả khi hiếm khi xem:** với mỗi năm ngày hoặc lâu hơn mới xem một lần, con số thường lệ chẳng bao giờ được biết. Game không có câu trả lời không còn cản mọi game khác, và game vừa tỉnh dậy từ con số không đứng ở trên cùng.
- **Tắt nghĩa là tắt:** nếu bạn tắt “Số người chơi” giữa một lần xem, nó dừng ngay. Thư viện lớn không còn làm cửa sổ đứng khi lưu, và không gì bị mất khi bạn thoát.

- **Kiểm thử:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Đã sửa – Tùy chọn khởi chạy giữ nguyên vẹn, mật khẩu vẫn được giấu, và không DLC nào bị bỏ sót
- **Mật khẩu ở lại PC:** “Tùy chọn khởi chạy” giờ cũng giấu chúng khỏi điện thoại khi chúng nằm trong dấu nháy đơn, sau dấu chấm phẩy hoặc bên trong một địa chỉ web.
- **Thêm thì chỉ thêm phần còn thiếu:** một mẫu có `-novid -nojoy` không còn ghi `-novid` hai lần. Các biến như `PROTON_LOG=1` đứng yên ở đầu dòng, nếu không game đã chẳng khởi động được.
- **Không gì bị xóa do nhầm:** nếu bạn sửa nhiều game có tùy chọn khởi chạy khác nhau và bấm OK khi dòng trống, tất cả vẫn như cũ. Bỏ gì đó ra không còn đụng đến những game chưa từng có nó.
- **Sẵn sàng ngay:** tùy chọn khởi chạy cũng mở được trước khi thư viện của bạn tải xong. Những gì bạn đổi trong chính Steam được nhận ra kể cả khi một thay đổi khác còn đang chờ.
- **“DLC cho game của bạn” trên máy chủ:** khi không có cửa sổ, trang này luôn báo là không có kết nối tới Steam. Giờ nó hiện các DLC của bạn ở đó luôn.
- **DLC nào cũng được tính:** game có hơn 500 DLC từng bị cắt cụt, mà Train Simulator có gần 900. Và khi có hàng nghìn đợt giảm giá, cửa sổ không còn đứng hình hàng giây.
- **Không còn báo động giả:** nếu bạn đổi quốc gia của cửa hàng, không phải DLC nào cũng bị báo là giảm giá mới nữa. Tùy chọn bạn đổi trong lúc đang kiểm tra cũng không còn bị bỏ quên.

- **Kiểm thử:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Đã sửa – Việc treo luôn quay lại sau khi tải xuống, và “Dừng tất cả” chạm tới mọi câu hỏi gửi Steam
- **Nhường đường luôn có hồi kết:** nếu một thư mục Steam ngừng trả lời, chẳng hạn ổ đĩa mạng đã bị tắt, việc treo có thể tạm dừng vĩnh viễn. Giờ thời gian dài nhất bạn đặt luôn có hiệu lực.
- **“Tải xuống của Steam” bớt bỏ sót:** một bản cập nhật nhỏ bắt đầu rồi kết thúc giữa hai lần kiểm tra giờ cũng xuất hiện trong danh sách. Game bạn bỏ qua vẫn được tính khi chương trình xem Steam có bận không, và đồng hồ bị vặn lùi không còn làm rối tốc độ.
- **Tùy chọn có tác dụng ngay:** tắt việc theo dõi cũng kết thúc việc nhường đường và không còn giữ PC thức. Thời gian giữ danh sách được áp dụng ngay, và “Kiểm tra ngay” hiện kết quả cả khi việc theo dõi đang tắt.
- **“Dừng tất cả” chạm tới tất cả:** giờ nó cũng dừng các câu hỏi cho “Không còn bán”. Đổi một tùy chọn khác không còn khởi động lại các câu hỏi về cấp độ Steam của bạn. Trong lúc bạn đổi tài khoản hoặc đang ngoại tuyến, cửa hàng được để yên.
- **“Không còn bán” hỏi ít hơn:** nếu cửa hàng bỏ sót một game trong câu trả lời, game đó sớm nhất một giờ sau mới được hỏi lại thay vì cứ 30 giây một lần. Cửa hàng chỉ biết vài game của bạn không còn bị coi là cửa hàng đã đổi.
- **Ghi chú được giữ lại:** nếu một game vắng mặt trong thư viện của bạn một thời gian ngắn, ngày nó biến mất khỏi cửa hàng được giữ 90 ngày.

- **Kiểm thử:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Đã sửa – “Tủ cúp” đầy lên mà không cần chế độ thành tựu, và “Chồng game đáng xấu hổ” biết nhịp độ thật của bạn
- **“Tủ cúp” không còn trống trơn:** trước đây nó chỉ biết những game mà chế độ thành tựu đã đếm. Giờ nó hỏi về mọi game, và những game bạn chơi gần đây được hỏi lại ở mỗi lần kiểm tra.
- **Cái đầu tiên cũng được tính:** thành tựu đầu tiên của một game, cùng mọi thứ trong game bạn vừa bắt đầu, giờ xuất hiện trong mục mới nhất và trong thông báo. Trước đây chỉ những game đã có ít nhất một thành tựu mới được vậy.
- **Ít báo động giả hơn:** chỉ một game mà Steam im lặng không còn khiến hồ sơ của bạn trông như riêng tư. Thư viện trống không còn dọn sạch tủ, và game có năm mươi thành tựu ở mức 0,0% không còn che mất các thành tựu khác của nó.
- **“Dừng tất cả” là dừng hẳn:** đổi một tùy chọn không còn khởi động lại các câu hỏi gửi Steam. Những gì đã đọc trước khi dừng vẫn được báo.
- **“Chồng game đáng xấu hổ” tách riêng từng tài khoản:** nếu bạn đổi SteamID trong lúc danh sách đang được đọc, số giờ của tài khoản này không còn lạc vào ghi chú của tài khoản kia.
- **Nhịp độ đúng hơn:** những gì bạn chơi trên Steam Deck hoặc PC khác giờ cũng được tính cho “Chồng game đáng xấu hổ”. Game mới được đưa vào có thời gian phá đảo ngay, và thời gian bạn gõ vào lúc danh sách đang được đọc không còn bị mất.

- **Kiểm thử:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Đã sửa – “Dọn chỗ trống” và “Nhật ký chơi” nói giống nhau, và không gì biến mất mà không hỏi
- **Số giờ thật giống nhau ở mọi nơi:** “Dọn chỗ trống”, “Nhật ký chơi” và “Hôm nay chơi gì đây?” giờ trừ phần treo theo cùng một cách. Trước đây, game được treo kể từ khi thư viện được tải bị tính quá ít giờ thật, hoặc trông như vừa mới chơi.
- **Chơi trước, treo sau:** Steam chỉ giữ ngày cuối cùng. “Dọn chỗ trống” giờ hỏi nhật ký xem bạn thật sự chơi khi nào, nên game như vậy không còn bị gợi ý là chưa đụng tới.
- **Luôn hỏi trước:** cả hai danh sách game đã cài giờ đều hỏi trước khi gửi bất cứ gì cho Steam, kể cả khi có bản sao lưu. Bản sao lưu bản lưu không đầy đủ không còn được tính là bản sao lưu. Sau đó Steam vẫn tự hỏi thêm.
- **“Dừng tất cả” là dừng hẳn:** trang đang mở trên điện thoại không còn khởi động lại việc đọc ngay lập tức. Danh sách cũ hơn mười phút được đọc lại khi bạn xem nó, và thư viện mà Steam biết dưới hai cái tên chỉ được tính một lần.
- **Nhật ký** tìm thấy tài khoản của bạn dù mãi sau mới biết, bỏ ngay các phiên quá cũ và tự đầy lên ngay khi thư viện được tải xong.
- **Điện thoại:** điện thoại không được phép xem một trang thì giờ cũng không bấm được các nút của trang đó. Điều này áp dụng cho “Dọn chỗ trống”, “Nhật ký chơi”, bản lưu, ảnh chụp màn hình, cấp độ Steam, kiểm tra Steam, giá và danh sách ước.

- **Kiểm thử:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Đã sửa – Bản sao ảnh chụp màn hình an toàn hơn và kiểm tra Steam nhẹ nhàng hơn
- **Không bao giờ thay thế thứ gì:** bản sao được ghi ngay cạnh chỗ của nó, đối chiếu với bản gốc rồi mới được nhận tên. Nếu cùng lúc đó một chương trình khác đặt vào đấy một tệp trùng tên, cả hai đều được giữ.
- **Một ảnh hỏng không cản được gì:** ảnh chụp không đọc được, hoặc game có thư mục từ chối tệp, không còn giữ chân ảnh của các game khác. Ổ đĩa đầy giờ được nêu thẳng là lý do.
- **Thư mục:** “Chép lại những ảnh bị thiếu” trước hết chắc chắn rằng thư mục truy cập được rồi mới quên bất cứ gì. Thư mục nằm trong thư mục của chính Steam cũng được nhận ra khi nó mang tên khác, chẳng hạn qua một liên kết.
- **Kiểm tra Steam hỏi nhẹ nhàng:** giữa hai yêu cầu bất kỳ đều có quãng nghỉ. Nếu Steam bảo là quá nhiều, địa chỉ đó được để yên 15 phút, kể cả khi bạn tự tay bắt đầu kiểm tra.
- **Lần xem thứ hai** chỉ hỏi những gì còn nghi ngờ, không hỏi lại tất cả. Câu hỏi bị dừng giữa chừng không còn được tính là “Steam đã thay đổi gì đó”.
- **“Dừng tất cả”** giữ cho kiểm tra Steam dừng hẳn, kể cả khi ngay sau đó bạn đổi một tùy chọn của nó.

- **Kiểm thử:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Đã sửa – Bản lưu luôn an toàn
- **Kiểm tra rồi mới tính:** mỗi bản sao lưu hoàn tất được đọc lại trước khi giữ. Bản trống hoặc hỏng không còn lọt qua như một bản sao lưu, và các tệp không đọc được đều được nêu tên.
- **Khôi phục là được tất cả hoặc không gì cả:** bản sao lưu được kiểm tra trước, và bản lưu của bạn chỉ bị thay thế khi mọi tệp đã sẵn sàng. Ổ đĩa đầy không còn để lại cho bạn nửa cái bản lưu.
- **Dọn dẹp:** bản sao lưu vừa tạo luôn được giữ, bản không đầy đủ không còn đẩy bản đầy đủ ra ngoài, và hai tài khoản Steam trên cùng một PC không còn đẩy bản của nhau ra.
- **Tắt máy và chuyển chỗ:** PC chỉ ngủ hoặc tắt khi game bạn vừa chơi đã được sao lưu, và trong lúc thư mục sao lưu đang trên đường sang chỗ khác, các bản sao lưu mới sẽ đợi.
- **“Dừng tất cả”** giờ cũng kết thúc bản sao lưu bạn tự tay bắt đầu, sau khi xong game nó đang làm dở. Lần kiểm tra cấp độ Steam đã bị dừng không còn khởi động lại sau nửa phút.
- **Giá mong muốn:** game được tặng miễn phí được báo, mong muốn đặt trước khi có giá đầu tiên giữ nguyên giá trị, và sau khi đổi quốc gia bạn lại được nghe về các ưu đãi. Danh sách ước dài có giá thấp nhất cho mọi game.
- **Cấp độ Steam:** nếu trên trang web của Steam đang đăng nhập một tài khoản khác, thẻ của tài khoản đó không còn bị trộn với cấp độ của bạn.

- **Kiểm thử:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Đã sửa – Đã dừng là dừng
- **Lính canh thẻ:** game bạn dừng bằng tay hoặc bằng “Dừng tất cả” giờ thật sự nghỉ cho đến khi có thêm thẻ. Trước đây lính canh có thể khởi động lại chúng ngay.
- **“Dừng tất cả” và thoát** giờ cũng kết thúc việc kiểm tra 100% đã mất và việc đọc giá đã trả. Lần kiểm tra bị cắt ngang sẽ được bù sau thay vì tính là xong, và thông báo về hạn hoàn tiền không còn bị mất.
- **Đổi tài khoản Steam:** giá đã trả và thẻ chưa rơi của tài khoản này không còn hiện ở tài khoản kia, và trạng thái của bạn với bạn bè được đặt lại trước khi Steam đóng.
- **Bảo vệ hoàn tiền:** nếu lính canh thẻ tiếp tục sau khi đổi tài khoản, nó vẫn để yên những game bạn còn có thể trả lại.
- **Thông báo trung thực:** nếu lính canh thẻ đã bỏ qua một số game, nó không còn nói rằng mọi thẻ đã được gom.

- **Kiểm thử:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Đã sửa – Việc bán không còn bị cắt ngang
- **Bán kho đồ:** trong lúc đồ của bạn đang được rao, PC vẫn bật, các bản cập nhật đợi và khi thoát sẽ hỏi trước. Trước khi bạn đổi tài khoản Steam, việc bán được kết thúc đàng hoàng.
- **Thời gian còn lại của việc bán:** nó đứng yên khi bạn tạm dừng việc bán hoặc phải xác nhận các món rao trước. Trước đây nó cứ tiếp tục đếm lùi.
- **Game đã ẩn không lọt vào thông báo:** tin tức và 100% đã mất không còn nêu tên chúng, và các con số trên nút khớp với danh sách.
- **Thành tựu của bạn bè:** những người bạn ẩn số giờ được đọc lại đầy đủ, nhờ vậy thành tựu mới hiện ra. Câu trả lời trống của Steam không còn được tính là “không có thành tựu”.
- **Tin tức:** một bài cũ có thể đặt lại thành chưa đọc, kể cả khi có hàng nghìn bài.

- **Kiểm thử:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Đã sửa – Nhật ký thay đổi lại hiện đúng nội dung
- **Sau khi chuyển từ bản 5.x cũ:** cửa sổ nhật ký thay đổi hiện nội dung của các phiên bản cũ từng mang cùng số. Giờ chương trình tự nhận ra phần còn sót đó và tải đúng nội dung. Cập nhật tự động cũng không còn bị tắt mãi vì một ghi chú cũ.
- **Dòng “hiện bằng tiếng Anh”** giờ chỉ xuất hiện ở những phiên bản thật sự có phần bằng tiếng Anh.
- **Nút mới “Xóa và tạo lại”** bên dưới danh sách phiên bản: nút này chỉ xóa nội dung nhật ký thay đổi đã lưu rồi tải lại. Cài đặt và thời gian chơi không bị động đến, và khi không có internet thì nội dung cũ vẫn còn.
- **Kiểm thử:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Đã thêm – Tiện ích trình duyệt: giá và giá thấp nhất trên trang cửa hàng
- **Giá và giá thấp nhất:** trên trang cửa hàng của game bạn chưa sở hữu, khung hiện giá hôm nay, giá thấp nhất từng có kèm ngày, và khoảng cách giữa hai giá. Chạm giá thấp nhất thì nó chuyển sang màu xanh lá. Cần khóa IsThereAnyDeal miễn phí của riêng bạn trong cài đặt giá của chương trình.
- **Không có khóa:** ô này hiện giá thấp nhất mà chính chương trình đã thấy, và nó đã canh từ khi nào. Nó không quả quyết rằng đó là mức thấp nhất từ trước đến nay.
- **Chỉnh được:** tắt nó trong chương trình hoặc trong tiện ích, hiện nó cho cả game bạn đã có, và chọn gần giá thấp nhất đến mức nào thì ô chuyển xanh.
- **Tiền tệ:** giá bằng zloty, franc, đô la Canada và nhiều loại khác giờ được nhận đúng là như vậy thay vì bị nhầm thành euro hay đô la Mỹ.
- **Kiểm thử:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Đã sửa – Kế hoạch thời gian chơi không còn bị kẹt
- **Khối có “Như playlist quy định”:** nếu playlist nhắm tới giá mỗi giờ hoặc phá đảo một game, khối đó đợi mãi mãi và không có gì bắt đầu. Giờ nó chạy, và phần cài đặt hiện các tùy chọn phù hợp.
- **Mục tiêu mới tính cho mọi game:** sau khi tăng số giờ, đổi kế hoạch hoặc gieo lại xúc xắc, những game đã qua vẫn cứ “xong”. Giờ chúng chạy tiếp tới mục tiêu mới.
- **Ứng dụng điện thoại cũ và dòng lệnh:** đổi số giờ thì chỉ đổi số giờ. Trước đây nó có thể biến khối thành một loại khác.
- **Không cửa sổ (máy chủ):** kế hoạch gửi từ điện thoại với mục tiêu là giá giờ tải giá ngay lập tức.
- **Máy tính đuổi kịp:** liên kết Steam có dấu “=” bên trong được chấp nhận.

- **Kiểm thử:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Bảo mật – Đã kiểm tra các phát hiện bảo mật và bịt các lỗ hổng
- **Thư mục (Linux):** đường dẫn tương đối trong `XDG_CONFIG_HOME` hoặc `XDG_DATA_HOME` giờ bị bỏ qua, đúng như tiêu chuẩn quy định. Trước đây cài đặt và khóa có thể rơi vào bất cứ thư mục nào mà chương trình được khởi động từ đó.
- **Đường dẫn từ bên ngoài:** các thư mục từ biến hệ thống, thư mục Steam và thư viện Steam giờ đi qua một bước kiểm tra chung chỉ chấp nhận đường dẫn đầy đủ. Dữ liệu của bạn vẫn ở nguyên chỗ cũ.
- **Trình duyệt đăng nhập (Linux, macOS):** trước khi đăng nhập, chỉ trình duyệt đăng nhập còn sót lại của chính chương trình này bị đóng. Trước đây một chương trình khác có đường dẫn tương tự trong lệnh cũng có thể bị vạ lây.
- **AppImage:** dòng lệnh chỉ tự khởi động lại từ một tệp `.AppImage` thật.
- **Plugin Steam Deck:** hai lỗ hổng được báo trong một công cụ dựng đã được bịt. Bản thân plugin không thay đổi.

- **Kiểm thử:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Đã thêm – Danh sách cùng kích thước ở mọi chế độ, và chỉ có dòng nguyên vẹn
- **Một kích thước:** các danh sách của Thời gian chơi, Thành tựu và Free Packages giờ có chiều cao giống hệt nhau, nên không gì nhảy khi bạn chuyển. Nếu muốn, điều này áp dụng cho mọi trang có danh sách lớn.
- **Thu phóng ăn khớp từng nấc:** mỗi bước hiện đúng thêm một dòng hoặc bớt một dòng, và các dòng lấp đầy danh sách. Không còn dòng nào bị cắt đôi ở dưới cùng, dù cửa sổ lớn nhỏ ra sao.
- **Từng dòng một:** việc cuộn luôn dừng ở một dòng nguyên vẹn, giờ cả sau khi kéo thanh cuộn. Cuối danh sách cũng là một dòng nguyên vẹn.
- **Đặt ở một chỗ:** *Cài đặt → Diện mạo → Kích thước danh sách và dòng nguyên vẹn*. Ở đó bạn cũng chọn số dòng cố định cho mọi chế độ, số dòng mỗi bước thu phóng và số dòng mỗi nấc con lăn.
- **Kiểm thử:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Thay đổi – Thợ săn hạng: hạng và số giờ trong một danh sách, thẻ số nằm trên cùng
- **Một danh sách thay vì hai:** các hạng tiếp theo và các mốc tính bằng giờ nằm trong một danh sách, xếp theo giờ. Mỗi dòng hiện hạng và số giờ cạnh nhau. Với mốc như 20.000 giờ, bạn cũng thấy nó dẫn tới hạng nào (≈ = ước tính).
- **Dễ đọc ngang hơn:** cách một dòng lại có một dòng được tô nền, và dòng dưới con trỏ chuột nổi bật lên. *Cài đặt → Thợ săn hạng → Tô nền danh sách hạng và mốc* có các lựa chọn dòng, cột, cả hai hoặc không.
- **Tổng quan trước:** các thẻ có danh hiệu, tổng thời gian chơi, giá trị tài khoản và thành tựu giờ đứng phía trên thợ săn hạng. Có thể tắt đi (*Hiện các thẻ số phía trên thợ săn hạng*).
- **Ước tính tốt hơn:** việc leo nhanh hay chậm không còn làm méo các hạng gần top 100, và mọi dòng đều dùng nhịp độ ghi phía trên danh sách.
- **Kiểm thử:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Đã thêm – Trợ lý thiết lập: từng bước qua những cài đặt quan trọng nhất
- **Ở lần mở đầu tiên**, nó hỏi từng câu một, trong chín bước ngắn: ngôn ngữ, tài khoản Steam, thời gian chơi, diện mạo, điện thoại, AI, hình ảnh và đóng cửa sổ thì làm gì. Những gợi ý tốt đã được chọn sẵn hoặc được đánh dấu “khuyên dùng”.
- **Không gì là bắt buộc:** “Bỏ qua” đóng nó lúc nào cũng được, và mọi thứ đều đổi được về sau trong cài đặt. Ai đã dùng chương trình rồi thì không bị làm phiền. Bạn luôn tìm lại được nó trong cài đặt dưới “Chung”.
- **Tiếng Ả Rập:** các vòng tròn lựa chọn giờ nằm bên phải, và chữ của chúng không còn bị cắt.
- **Kiểm thử:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Thay đổi – Điều khiển từ điện thoại: mọi thứ trên một trang rõ ràng, với một mã QR
- **Ba bước từ trên xuống dưới:** bật lên, chọn nơi bạn muốn dùng điện thoại, ghép đôi. Các điện thoại đã ghép đôi nằm ngay bên dưới. Mọi thứ hiếm khi cần được xếp vào “Nâng cao”.
- **“Chỉ ở nhà” hoặc “Ở nhà và khi ra ngoài”:** Cloudflare không còn là một thế giới thứ hai cạnh Wi-Fi của bạn, nó là phần cộng thêm. Ở nhà mọi thứ vẫn chạy qua Wi-Fi.
- **Một mã QR thay vì hai:** trang luôn hiện mã hợp với lựa chọn của bạn. Với “Ở nhà và khi ra ngoài” bạn quét một lần, sau đó điện thoại tự chuyển giữa Wi-Fi và hộp thư.

## [2.8.8] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Thay đổi – Thợ săn hạng: đếm ngược đơn giản, mốc thứ hai và tổng tính bằng ngày
- **Đếm ngược không còn ô gạch:** thời gian tới mốc tiếp theo giờ được viết như tổng thời gian chơi, thành một dòng đơn giản: 3 ngày · 21 giờ · 47 phút · 49 giây. Cả khu vực gọn hơn.
- **Hai mốc cùng lúc:** cạnh mốc tiếp theo có một đồng hồ đếm ngược thứ hai chạy tới một mốc xa, 100.000 giờ nếu bạn không đổi (*Cài đặt → Thợ săn hạng → Mục tiêu thứ hai bên cạnh, tính bằng giờ*, 0 = tắt). Trong cửa sổ hẹp, hai cái nằm trên dưới nhau.
- **Tổng tính bằng ngày:** dưới tổng thời gian chơi bạn đọc thấy “= tổng cộng 730,4 ngày”. Đó là cùng khoảng thời gian được quy đổi, không phải thứ để cộng thêm. Nếu muốn, nó được tách thành ngày, giờ, phút và giây, hoặc tắt đi (*Đổi tổng thời gian chơi ra ngày ở bên dưới*).
- **Kiểm thử:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Đã thêm – Tiện ích trình duyệt cho thấy ngay trên trang Steam một game ở đây đã đến đâu
- **Một ô ngay trên trang của game:** trong cửa hàng, trong cộng đồng và ở phần thẻ bài, bạn thấy số giờ, mục tiêu, thành tựu và game có đang chạy không. Một cú bấm chạy hoặc dừng nó. Nếu nó nằm trong danh sách miễn phí của bạn, ô này cũng nói ra.
- **Dấu nhỏ trên ảnh:** trong phần tìm kiếm, trong danh sách và trên trang đầu, mọi game trong thư viện của bạn đều mang số giờ của nó. ▶ = đang chạy, ✓ = đã đạt mục tiêu.
- **Biểu tượng trong trình duyệt:** nó cho biết bao nhiêu game đang chạy. Bấm vào để xem chúng, dừng từng cái, và chạy hoặc dừng thời gian chơi.
- **Cách lấy nó:** Cài đặt → Tiện ích trình duyệt → “Thiết lập tiện ích” hiện ba bước. Nó hoạt động trong Chrome, Edge, Brave, Opera, Vivaldi và Firefox. Tiện ích chưa có trong cửa hàng của các trình duyệt, nên bạn tải nó từ một thư mục; sau khi chương trình cập nhật, nó tự làm mới. Firefox quên nó khi đóng.
- **Riêng tư:** nó chỉ nói chuyện với chương trình trên cùng PC, bằng khóa riêng. Nó không thấy mật khẩu hay lần đăng nhập Steam của bạn và không thể mở khóa thành tựu. Nếu muốn, bạn có thể chỉ cho nó xem.
- **Kiểm thử:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Đã sửa – Bộ cài đặt không còn bỏ cuộc vì một chương trình đã kết thúc từ lâu
- **Đồ còn sót không cản được bộ cài đặt:** đôi khi Windows giữ một chương trình đã kết thúc trong danh sách của mình cho đến lần khởi động lại tiếp theo. Bộ cài đặt cố đóng nó, không được, rồi dừng mà chẳng thay đổi gì. Giờ nó nhận ra chương trình đã kết thúc và làm tiếp.
- **Thất bại thì trông như thất bại:** trang cuối giờ hiện dấu chéo, ghi “Thất bại” thay vì “Xong”, nêu lý do và việc cần làm.
- **Tên tệp ngắn hơn:** các tệp tải xuống không còn “Python-Tkinter” trong tên. Chỉ hai tệp cập nhật giữ lại, vì các phiên bản cũ tìm đúng tên đó. Trang phát hành hiển thị chúng không có phần này.
- **Bản cài mới** vào thư mục “Steam Idle Automation”. Bản đã có vẫn ở nguyên chỗ cũ.
- **Kiểm thử:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Đã sửa – Một mục duy nhất trong thanh tác vụ và menu Start của Windows
- **Không còn đồ sót trong cài đặt thanh tác vụ:** các mục như “SteamIdleAutomation.exe.sia-old7” bị xóa. Chúng đến từ các bản cập nhật của cửa sổ cũ. Mục của chương trình khác không bị động tới.
- **Biểu tượng luôn bật:** nếu bạn đã bật nó trong cài đặt thanh tác vụ mà Windows quên mất, chương trình sẽ bật lại. Nếu bạn tắt, nó vẫn tắt. Cài đặt mới: “Giữ biểu tượng luôn bật trong cài đặt thanh tác vụ”.
- **Một lối tắt, tên là “Steam Idle Automation”:** không còn “Python/Tkinter” trong menu Start, trên màn hình nền và dưới “Ứng dụng đã cài đặt”. Các bản đã cài tự đổi tên. Bạn gỡ cài đặt qua “Ứng dụng đã cài đặt”.
- **Kiểm thử:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Đã sửa – Chế độ tự hủy trên Mac
- **Bộ nhớ của Mac đã trở lại:** cảnh báo đỏ và nhật ký giờ cũng hiện bộ nhớ trống, tổng bộ nhớ và mức tải bộ xử lý trên Mac. Trước đây chỉ có một dấu gạch, và giới hạn “Phanh khẩn cấp” chưa bao giờ có tác dụng.
- **Sau khi sập:** ứng dụng giờ cũng nhận ra trên Mac là cả máy tính đã khởi động lại hay chỉ ứng dụng bị sập.
- **Kiểm thử:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Đã thêm – Steam Replay trong phần nhìn lại cả năm
- **Trang thứ sáu, “Steam Replay”:** Phần nhìn lại cả năm giờ còn hiện những gì chính Steam đã đếm: giờ, game, thành tựu, chuỗi ngày liên tiếp, số giờ mỗi tháng và các game chơi nhiều nhất, bên cạnh những gì ứng dụng đã ghi.
- **Không ước lượng gì:** Steam tính từ 1 tháng 1 đến 14 tháng 12 trên mọi thiết bị của bạn, ứng dụng chỉ tính những gì nó chạy trên PC này. Trang nói rõ điều đó. Nếu Steam không đưa ra con số, nó cho bạn biết vì sao, và một nút mở Replay trên trang của chính Steam.
- **Nói thật:** Việc đọc đã được thử với các Replay công khai có thật. Replay riêng tư cần lần đăng nhập Steam hoặc khóa Web API của bạn; đến nay việc đó chỉ được thử với một Steam mô phỏng.
- **Kiểm thử:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Đã sửa – Tiêu đề sai trong phần cài đặt
- **Tên đúng đã trở lại:** “Điện thoại đã ghép đôi” từng bị gọi là “Lịch sử giá”, còn “Đăng nhập Steam bằng điện thoại” bị gọi là “Playlist”, mỗi cái kèm lời giải thích sai. Hai phần của ứng dụng đã dùng cùng một tên nội bộ cho các văn bản khác nhau.
- **Không thể xảy ra lần nữa:** một bài kiểm thử mới tìm ra các tên nội bộ bị dùng hai lần.
- **Chế độ tự hủy:** khi bạn đóng cảnh báo đỏ, khóa khởi động của nó bị vứt ngay lập tức. Trước giờ nó sống cho đến khi cửa sổ mờ hẳn.
- **Kiểm thử:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Đã thêm – Trao đổi thẻ bài thừa với bạn bè
- **“Trao đổi thẻ” trong kho đồ:** Ứng dụng so thẻ dư của bạn với kho đồ công khai của bạn bè và liệt kê các cuộc trao đổi một đổi một, luôn cùng game và cùng loại. Bạn có thể thêm người khác bằng liên kết trao đổi của họ.
- **Nó chỉ xem:** Ứng dụng không bao giờ gửi, chấp nhận hay xác nhận đề nghị nào. Nó hiện đúng danh sách và mở trang trao đổi của Steam trong trình duyệt; bạn tự ghép đề nghị, gửi và xác nhận nó. Một tin nhắn cho cuộc trò chuyện đã sẵn để chép.
- **“Trao đổi thẻ” trong cài đặt:** Mỗi bên được nhận gì, giữ lại bao nhiêu bản, thẻ foil, huy hiệu đã xong, giới hạn giá, game bị bỏ qua và quãng nghỉ giữa hai kho đồ. Trong cửa sổ hẹp, kho đồ giờ hiện một danh sách thay vì các tab bị cắt cụt.
- **Kiểm thử:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Đã sửa – Lỗi sập hiếm gặp khi cửa sổ mở hoặc đóng
- **Bộ nhớ luôn được dọn đúng chỗ:** Từ 2.2.8, chỉ luồng vẽ cửa sổ mới dọn bộ nhớ khi cửa sổ đang mở. Lúc khởi động và lúc đóng, một luồng khác vẫn có thể làm việc đó và tháo tung một cửa sổ không phải của mình. Giờ quy tắc này đúng từ cửa sổ đầu tiên cho đến tận cùng.
- **Vì sao điều này quan trọng với cập nhật:** Trong lúc phiên bản cũ đóng lại, nó bàn giao cho phiên bản mới. Sập đúng lúc đó có thể đã chặn việc bàn giao.
- **Kiểm thử:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Đã thêm – Danh sách theo dõi có báo giá cho chợ Steam
- **“Danh sách theo dõi” trong kho đồ:** Đưa vật phẩm vào đó bằng chuột phải, từ kho đồ của bạn hoặc cả chợ, hoặc bằng liên kết của một trang chợ. Với mỗi thứ, bạn chọn giá mong muốn thấp nhất và cao nhất, mức tăng hay giảm theo phần trăm, khoảng thời gian và khoảng cách kiểm tra riêng.
- **Nó chỉ báo cho bạn:** Phần báo giá không bao giờ mua hay bán gì và hỏi Steam mà không dùng lần đăng nhập của bạn. Nó reo một lần, sẵn sàng lại khi giá đã quay về, và đến cả PC lẫn điện thoại. Trong giờ yên tĩnh, nó chờ đến khi hết giờ.
- **“Báo giá” trong cài đặt:** Nó kiểm tra bao lâu một lần, tính theo giá nào, cần bao nhiêu lần kiểm tra liên tiếp, nhắc lại, giờ yên tĩnh và quãng nghỉ giữa hai câu hỏi. Khi tải nặng, nó tự chậm lại.
- **Kiểm thử:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Bộ thành tựu có mục tiêu
- **Tab “Bộ”:** Bấm chuột phải vào một game → thành tựu → “Bộ”. Mỗi bản cập nhật, DLC hay lớp nhân vật mà Steam liệt kê thành một bộ có dòng riêng với thanh tiến độ, những gì còn phải làm và những gì ngoài tầm với.
- **Mục tiêu cho từng bộ:** 50%, một con số cụ thể hoặc 0 để không đụng đến bộ đó. “Mở khóa đến mục tiêu” mở khóa đúng chừng đó, mặc định là cái phổ biến nhất trước.
- **Lượt chạy tuân theo:** Khi mọi bộ đã đạt mục tiêu, game được đánh dấu là xong và nhường chỗ cho game tiếp theo. Mục tiêu mới mở nó ra lại.
- **Cả khi làm bằng tay:** Thành tựu của DLC còn thiếu và thành tựu đã lưu trữ được đánh dấu 🧩 và được bỏ ra khi bạn tự mở khóa, như lượt chạy vốn đã làm.
- **Kết quả trung thực:** Sau khi lưu, chương trình xem lại và cho biết Steam đã bỏ qua, từ chối hay lấy lại bao nhiêu.
- **Kiểm thử:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Đã thêm – Bản lưu của các game không đến từ Steam, bản lưu trong registry an toàn hơn
- **Game không phải từ Steam:** Tab *Bản lưu* giờ còn tìm thấy bản lưu của các game bạn tự thêm vào Steam và của các game trong thư mục bạn chỉ định. Nó tra chúng trong cơ sở dữ liệu Ludusavi (khoảng 2.700 game không có trên Steam, cộng với những game có cả ở nơi khác).
- **Game riêng:** Với những gì không danh sách nào biết, hãy nhập tên và chọn thư mục hoặc tệp. Sao lưu và khôi phục hoạt động như mọi game khác. Cả ổ đĩa và các thư mục như Documents thì bị từ chối.
- **Bản lưu registry được khôi phục an toàn:** Trước khi khôi phục, các khóa registry hiện tại giờ cũng được sao lưu, và câu hỏi liệt kê các khóa đó. Chỉ những khóa mà cơ sở dữ liệu gán cho game này được ghi; mọi thứ khác trong bản sao lưu đều ở ngoài. Nếu một phần của bản sao lưu bị hỏng, hoàn toàn không gì bị thay đổi.
- **Không còn giá trị nửa vời:** Các game Unity lưu một số con số ở dạng khác thường mà trước đây bản sao lưu cắt mất một nửa. Giờ chúng được giữ nguyên từng byte. Tùy chọn mới: cả khóa cho mọi người dùng, giữ giá trị mới hơn hay khôi phục chính xác, giới hạn dung lượng. Bản lưu registry của game chạy qua Proton trên Linux thì chưa được hỗ trợ.
- **Kiểm thử:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Đã sửa – Cửa sổ đứng hình dù chỉ có nền đang bận
- **Free Packages:** Trang cứ đọc đi đọc lại danh sách gói dài của Steam ngay trong cửa sổ. Giờ việc đó diễn ra ở chế độ nền, và chỉ khi Steam đã đổi danh sách.
- **Kho đồ và thống kê:** Giá sau phí được tính một lần cho mỗi mức giá thay vì một lần cho mỗi dòng. Thống kê được đếm bên cạnh cửa sổ.
- **Không game nào bị mất khi cập nhật:** Nếu Windows hoặc một công cụ dọn dẹp đã làm trống thư mục tạm, từng game có thể không bàn giao được cho phiên bản mới. Giờ thư mục đơn giản là được tạo lại.
- **Nhật ký nêu tên thủ phạm:** Nếu cửa sổ không phản hồi hơn 1,5 giây, nhật ký còn ghi lại phần nào khác của chương trình đang bận.
- **Kiểm thử:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Đã sửa – “19 chưa tải”, dù mọi thứ đã có đủ
- **Đếm cho đúng:** Các gói từ luồng trực tiếp và DLC miễn phí có trong danh sách, nhưng không có trong con số *đã tải*. Vì vậy trang đòi những gói mà không cú bấm nào tải được. Giờ mọi thứ trong danh sách đều được tính, và chỉ thiếu gì đó khi việc tìm thật sự chưa xong.
- ***Tải TẤT CẢ* có trả lời:** Khi đang thêm gói hoặc chương trình đang chờ Steam, bấm vào nó chẳng hiện gì cả. Giờ một thông báo ngắn cho biết kết quả.
- **Kiểm thử:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Mới – Game nào cũng mang theo DLC miễn phí của mình
- **Game trước, DLC ngay sau:** Mỗi khi thêm một game, chương trình hỏi Steam xem DLC nào của nó miễn phí và xếp chúng vào lượt kế tiếp. Vì vậy game gốc đã có sẵn, và chúng không còn gặp “cần game gốc” nữa.
- **Game bạn đã có:** Chúng được đi qua ở chế độ nền, và làm lại sau 14 ngày. Những gì tìm được nằm trong danh sách kèm số thành tựu. Thứ gì tốn tiền thì bị loại.
- **Miễn phí, nhưng chỉ qua Steam:** Một số DLC miễn phí không có gói trên web, nên chỉ chính Steam mới thêm được chúng. Danh sách giữ chúng dưới *Bỏ qua*, bấm chuột phải để mở chúng trong Steam, và nếu bạn yêu cầu thì chương trình tự làm việc đó.
- **Tùy bạn chọn:** Chín tùy chọn trong khung mới *DLC miễn phí cho game của bạn*: game nào, cái gì lên đầu, cái gì được thêm mà không cần *Chạy*, thông báo, và bao lâu xem lại một lần.
- **Kiểm thử:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Đã sửa – Kẹt ở 244 trên 1001: phần còn lại thuộc về một DLC
- **Lượt chạy đi tiếp:** Steam không mở khóa thành tựu của DLC không có trong tài khoản của bạn, vậy mà chương trình vẫn gõ cửa từng cái. Giờ nó hỏi Steam trước, bỏ chúng ra, đánh dấu game là xong khi mọi thứ khác đã hoàn tất và nhường chỗ cho game tiếp theo. Thành tựu nhà phát triển đã lưu trữ cũng được bỏ ra.
- **“DLC còn thiếu”:** Một nút phía trên danh sách thành tựu hiện mọi DLC như vậy kèm game, số thành tựu và giá. DLC miễn phí mở trong Steam bằng một cú nhấp; chương trình không bao giờ tự mua hay tự thêm gì.
- **Tự quay lại:** Khi DLC đã có trong tài khoản, 10 phút sau khi bạn mở nó trong Steam, hoặc sau 7 ngày, game lại được tính là còn lại. Tất cả đều chỉnh được hoặc tắt được.
- **Không nghỉ sau khi bị từ chối:** Nếu Steam từ chối một thành tựu, chương trình không còn đợi trước cái tiếp theo.
- **Kiểm thử:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Đã thêm – Lịch sử giá của toàn bộ chợ
- **“Lịch sử giá của cả chợ” (mặc định tắt):** Tải xem mỗi thứ trong khoảng 460.000 vật phẩm từng có giá bao nhiêu kể từ khi nó tồn tại: vật phẩm của bạn trước, chậm rãi và không dùng lần đăng nhập của bạn. Việc đó mất khoảng sáu đến bảy tuần chạy và chừng nửa gigabyte; chương trình tính cả hai trước khi bắt đầu. Nó chạy tiếp sau mỗi lần khởi động lại, có thể tạm dừng, và chờ khi kho đồ hoặc danh sách chợ của bạn đang tải. Phạm vi, thứ tự, khoảng thời gian, nhịp độ và dung lượng đều là tùy chọn.
- **“Cập nhật bao lâu một lần”:** Vật phẩm của bạn (mỗi ngày) và cả chợ (mỗi 7 ngày, trước là 30) giờ có khoảng thời gian riêng, từ mỗi ngày đến mỗi năm hoặc chỉ bằng tay. Trước khi cả chợ được tải mỗi ngày, chương trình cảnh báo bạn bằng con số: khoảng 14 GB tải xuống mỗi tháng.
- **Tải một lần, tiếp tục miễn phí:** Sau đó, mỗi lần cập nhật danh sách chợ lại thêm giá mới. Phần xem chợ có cột 30 ngày, và biểu đồ mở ra mà không phải hỏi lại Steam.
- **Kiểm thử:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Thay đổi – Mọi cài đặt bộ nhớ đệm ở một chỗ
- **Tất cả dưới Cài đặt → “Bộ nhớ đệm & danh mục Steam”:** Các tùy chọn cho kho đồ, lịch sử, giá chợ, bundle game, ProtonDB, thời gian phá đảo, tỷ lệ thành tựu, gia đình, bảng xếp hạng, ping và ảnh từng rải rác ở các trang và cửa sổ khác. Chúng đã chuyển về đây, xếp theo chủ đề; mọi giá trị của bạn giữ nguyên.
- **Tìm rất nhanh:** Các nút phía trên nhảy tới từng chủ đề. “Tìm cài đặt” cũng tìm ra lịch sử vật phẩm của bạn, và kết quả dẫn thẳng tới chỗ của nó.
- **Lịch sử dễ tải hơn:** Bên cạnh các tùy chọn của nó có nút để mở lịch sử, đọc kho đồ ngay và tải lịch sử giá. Chỗ cũ vẫn giữ một nút dẫn tới cài đặt bộ nhớ đệm.
- **Kiểm thử:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Đã sửa – Đứng hình trong lúc kho đồ đang tải
- **Không còn đứng yên:** Với kho đồ lớn, cửa sổ có thể đứng hàng giây, hết lần này đến lần khác, trong lúc giá hoặc lịch sử giá đang tải. Việc điền danh sách giờ nhanh hơn khoảng 14 lần theo phép đo của chúng tôi với 1.137 dòng, và không có gì được tính khi một trang khác đang mở.
- **Chợ Steam nói rõ vì sao nó đợi:** Nó tạm dừng trong lúc kho đồ của bạn đang hỏi Steam, nhưng chỉ hiện “Đang hỏi Steam những game nào có chợ”. Giờ nó nói rằng nó đang đợi và không có gì bị mất.
- **Đi tiếp ngay sau khi khởi động lại:** Nó tiếp tục ngay ở chỗ đã lưu, không hỏi lại danh sách game.
- **Kiểm thử:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Cài đặt rõ ràng hơn:** Tùy chọn từng tên là “Tự tải lại mọi thứ” giờ gọi là “Tự động cập nhật”, cho chợ Steam và cho các bundle. Cập nhật không xóa gì ở đó. “Vật phẩm của 1 game” với lỗi ngữ pháp trong bản tiếng Anh cũng đã thành lịch sử. Thẻ chợ cũng nói nó đang đọc game nào: nó bắt đầu với chính Steam.
- **Kiểm thử:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Đã thêm – Sổ nhật ký cho kho đồ
- **Mỗi vật phẩm có một lịch sử (mặc định tắt):** Khi đã bật, mỗi lần đọc kho đồ đều ghi lại kèm ngày giờ cái gì mới, mất, nhiều lên, ít đi, đắt hơn hay rẻ hơn. Game mà Steam không đưa ra kho đồ thì không bị tính là mất. Khoảng thời gian trước khi bật thì không bù lại được.
- **“Lịch sử”:** Một phần xem mới liệt kê mọi thay đổi; “Những gì có vào một ngày” cho biết bạn có gì vào một ngày bất kỳ và lúc đó nó đáng giá bao nhiêu. Bấm chuột phải vào một vật phẩm và chọn “Số lượng và giá theo thời gian” để xem biểu đồ, danh sách và xuất CSV.
- **Bạn chọn giữ bao lâu:** 3, 7, 14 hoặc 30 ngày, 3 hoặc 6 tháng, 1 năm, tất cả, hoặc số ngày của riêng bạn; cho mọi vật phẩm hoặc cho một vật phẩm. Chọn thời gian ngắn hơn thì được hỏi trước khi các mục cũ bị xóa. Kho đồ có thể tự được đọc mỗi 24 giờ, để không sót ngày nào.
- **Biểu đồ** giá và giá trị giờ còn có 3, 7 và 14 ngày cùng 6 tháng.

### Đã sửa – Một lỗi sập hiếm gặp
- **Tìm chỗ treo lại có thể gây sập:** Từ v2.3.9, nhật ký ghi lại cửa sổ bị kẹt ở đâu. Việc xem xét đó có thể giữ một phần cửa sổ vẽ dở sống quá lâu, và chương trình có thể sập. Giờ nó chỉ đọc theo.
- **Kiểm thử:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Đã sửa – Cửa sổ phải đợi bộ nhớ đệm
- **Nhật ký thay đổi không còn quãng chờ:** Nó vốn nằm trong bộ nhớ đệm từ đầu, nhưng mở ra lại phải đợi đến khi một phần khác của chương trình lưu xong một danh sách lớn, có thể mất hàng giây ngay sau khi khởi động. Giờ nó được đọc bên cạnh cửa sổ.
- **Việc đọc không còn xếp hàng sau việc lưu:** Điều này đúng với mọi danh sách trong bộ nhớ đệm, như giá, gói và thư viện.
- **Nhật ký nói rõ nó bị kẹt ở đâu:** Nếu cửa sổ không trả lời hơn 1,5 giây, nhật ký ghi lại lúc đó nó đang làm gì.
- **Kiểm thử:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Đã thêm – Kho đồ nhớ hết mọi thứ
- **Nội dung và giá vẫn còn:** Trang Kho đồ mở ra ngay với những gì nó biết lần cuối, kể cả khi ngoại tuyến hoặc chưa đăng nhập. Giá cũ chuyển sang màu xám thay vì biến mất. Không bao giờ có gì được bán theo giá cũ; Steam luôn được hỏi lại trước.
- **“Lịch sử giá”:** Bấm chuột phải vào một vật phẩm để xem biểu đồ với số lượng đã bán, cột xu hướng 30 ngày, và xuất ra CSV. “Giá trị theo thời gian” cho biết kho đồ của bạn đáng giá bao nhiêu qua từng ngày.
- **“Cả chợ” (mặc định tắt):** Đưa khoảng 460.000 vật phẩm kèm giá và số lượt rao bán vào bộ nhớ đệm và cho phép tìm trong đó. Nó hỏi chậm rãi và không dùng lần đăng nhập của bạn, nhớ chỗ đang dừng, và có thể tạm dừng. Mọi giới hạn đều là tùy chọn.
- **Kiểm thử:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Đã sửa – Tìm thấy trong nhật ký của đời thường
- **Tệp đang được dùng không còn bị coi là hỏng:** Khi trình quét vi-rút hoặc chương trình đồng bộ giữ một tệp cài đặt trong chốc lát, chương trình liền quay về bản sao lưu cũ hơn. Giờ nó đợi một chút rồi đọc lại tệp.
- **Game bị Steam từ chối:** Không có giấy phép trong tài khoản của bạn thì chúng thất bại như một lỗi ở mọi lượt chạy. Nếu Steam từ chối một game hai lần dù đang trực tuyến, game đó giờ được bỏ ra một thời gian rồi hỏi lại sau.
- **Kho đồ và chợ:** Nếu Cộng đồng Steam không biết phiên đăng nhập của bạn, trang kho đồ giờ hiện nút đưa bạn tới đó. Chương trình cũng không còn hết lần này đến lần khác đợi tới 20 giây.
- **Trợ giúp sự kiện:** Sau game cuối của hàng đợi khám phá, nó cho Steam một chút thời gian để thêm vật phẩm giảm giá trước khi nghỉ hết ngày.
- **Kiểm thử:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Thay đổi – Chỉ còn một cửa sổ
- **Cửa sổ cổ điển đã ra đi:** Nó được vẽ bằng Tkinter, vốn hay giật. Ai đang dùng nó sẽ có cửa sổ mới (Qt) sau khi cập nhật mà không phải làm gì; cài đặt và game đang chạy vẫn giữ nguyên. Bạn có thể quay lại bằng các phiên bản cũ trong cửa sổ cập nhật, hoặc bằng bản phát hành chia tay.
- **Giờ cũng có trong cửa sổ mới:** Nút lấy khóa IsThereAnyDeal miễn phí, “32/32 đầy” ở phía trên, lời nhắc khi khóa API sai độ dài, thông báo khi lưu thất bại, và nhiều dòng hơn trong nhật ký.
- **Lỗi sập hiếm gặp ngay sau khi khởi động:** Bộ nhớ giờ chỉ được dọn trong luồng vẽ cửa sổ, không bao giờ giữa lúc đang vẽ. Đó là nguyên nhân có khả năng nhất.
- **Kiểm thử:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Đã sửa – Tìm kiếm gói
- **Gói cũ biến mất:** Khi danh mục gói lần đầu tiên đầy đủ, việc tìm kiếm gói có thể vẫn tiếp tục hiện các gói lỗi thời. Giờ chúng biến mất ngay lập tức.
- **Kiểm thử:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Đã sửa
- **Cài đặt trong cửa sổ mới:** các tùy chọn nằm dưới một khối *Nâng cao* đang gập lại biến mất cùng với nó, chẳng hạn bảng bộ nhớ đệm. Giờ chúng lại hiện ra.

- **Kiểm thử:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Đã thêm – Lọc danh sách thời gian chơi
- **Tab phía trên danh sách thời gian chơi:** *Tất cả*, *Còn lại*, *Xong* và *Bỏ qua*, mỗi tab kèm số game của nó, giống hệt Thành tựu và Free Packages. Có trong cả cửa sổ cổ điển lẫn cửa sổ mới.
- **Luôn trực tiếp:** một game đạt mục tiêu tự chuyển từ *Còn lại* sang *Xong*. Thứ tự đã chọn ở yên, và Thời gian chơi cùng Thành tựu mỗi bên nhớ tab riêng của mình.
- **Kiểm thử:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Đã thêm – Đèn PC theo màu của cửa sổ
- **Bàn phím, chuột, quạt và RAM cùng tham gia:** chúng hiện đúng các màu chuyển động như đèn chạy vòng của cửa sổ, cùng nhịp với nó. Một sao chổi chậm lướt từ đèn này sang đèn khác thay vì nhảy cóc.
- **Hai cách, không cần cài gì:** qua OpenRGB nếu bạn đã dùng nó (bật “SDK Server” ở đó), nếu không thì qua Windows Dynamic Lighting, thứ chỉ hoạt động khi cửa sổ nằm phía trước.
- **Ánh đèn cũ quay lại:** khi bạn tắt tính năng, khi chương trình đóng và, sau một lần sập, ở lần khởi động tiếp theo. Các màu không bao giờ được ghi vào bộ nhớ của thiết bị.
- **Mặc định tắt, với nhiều tùy chọn:** hiệu ứng, màu, hướng, tốc độ, độ sáng, một vệt sáng xuyên qua mọi thiết bị hoặc chạy trọn một vòng trên từng cái, chỉ khi có game đang chạy, và một ô đánh dấu cho từng thiết bị. Có trong cả hai cửa sổ.
- Thử nghiệm: chưa thử với thiết bị RGB thật. Dù nó chạy được với bạn hay không, hãy cho chúng tôi biết trong một issue trên GitHub.
- **Kiểm thử:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Cải thiện – Cửa sổ mới chạy mượt
- **Giao diện và trang:** một giao diện mới không còn làm đứng cửa sổ. Những gì bạn thấy đổi ngay, phần còn lại theo sau. Trang và menu mở ra không có hiệu ứng chậm chạp, và các nhóm cài đặt lớn hiện ra từng chút một.
- **Đèn chạy vòng:** một sao chổi chậm giờ lướt đều thay vì nhảy giật cục.
- **Danh sách:** mọi game đang chạy đều màu xanh lá. Bấm vào chỗ trống thì bỏ đánh dấu, và dấu ở yên trên game của nó khi danh sách ngắn đi hay dài ra. Enter mở game được đánh dấu, menu của game nói rõ khi thiếu giấy phép, và việc chép AppID được xác nhận.
- **Kiểm thử:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Cải thiện – Cửa sổ trước, mọi thứ khác sau
- **Cửa sổ không còn treo sau khi khởi động:** trang cài đặt đang ẩn trước đây được dàn bố cục ở mỗi lần khởi động và chặn cửa sổ suốt thời gian đọc thư viện. Giờ việc đó diễn ra khi bạn mở trang. Trong một bài thử với thư viện đọc mất 8 giây, lần treo dài nhất giảm từ 8 giây xuống nửa giây (Linux).
- **Từng cái một:** game đang chạy và tổng quan đi trước. Đăng nhập Steam, danh mục Steam và kiểm tra hồ sơ lần lượt theo sau. Thư viện cũng không còn đợi tới 20 giây cho trình duyệt vô hình gia hạn đăng nhập. Bạn có thể chọn *Mọi thứ cùng lúc* và đặt các quãng nghỉ dưới “Chung” (cửa sổ mới) hoặc “Phần phụ” (cửa sổ cổ điển).
- **Đã sửa – lệnh chạy ngay trước khi cập nhật bị mất:** nếu bạn bấm Chạy rồi chương trình khởi động lại để cập nhật trong lúc thư viện còn đang được đọc, phiên bản mới chẳng hề hay biết. Giờ nó bắt đầu lượt chạy. Sau khi cập nhật, thư viện được đọc một lần thay vì hai.
- **Đã sửa – cửa sổ đã đóng giờ thật sự kết thúc:** trên một PC, chương trình của cửa sổ cổ điển vẫn nằm lại vô hình sau khi đóng và giữ chỗ 2 GB suốt nhiều giờ. Giờ nó kết thúc ngay sau khi lưu, giống cửa sổ mới.
- **Kiểm thử:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Cải thiện – Chỉ một phần tư bộ nhớ
- **Ít RAM hơn nhiều:** với toàn bộ danh mục Steam (317.000 ứng dụng), cửa sổ cần 1.393 MB, giờ là 331 MB (đo trên Linux).
- **Bạn chọn:** dưới “Bộ nhớ đệm & danh mục Steam” có *Tự động*, *Mọi thứ trong RAM* và *Chỉ phần hoạt động* (210 MB trong cùng bài thử). *Tự động* giữ mọi thứ từ 24 GB RAM lắp trong máy trở lên; có thể đặt giới hạn và số ứng dụng được giữ lại. Với *Chỉ phần hoạt động*, tìm kiếm cửa hàng có bộ lọc mất vài giây.
- **Tiến trình game nhẹ hơn:** tiến trình nhỏ của mỗi game không còn tải cài đặt. Với 32 game cùng lúc, điều đó cộng lại thành đáng kể.
- **Kiểm thử:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Đã sửa
- **Cửa sổ mới và chế độ máy chủ:** trả lời “Có” để kết thúc chế độ máy chủ đang chạy chẳng làm gì ngoài việc khẳng định rằng nó đã kết thúc. Giờ nó kết thúc thật.

## [2.0.1] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Đã sửa – Qt
- **Cửa sổ mới (Qt) treo ít hơn hẳn:** việc chạy nền giờ tránh sang một bên trong lúc cửa sổ vẽ.
- **Kiểm thử:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Đã thêm – Nhìn lại cả năm
- **Hồ sơ nhân sự của PC bạn:** nút *Nhìn lại cả năm* trên trang thống kê mở một tập hồ sơ năm trang: Thẻ chấm công, Ca làm, Nhiệm vụ, Khen thưởng, Thư giới thiệu. Mỗi trang có thể lưu thành ảnh.
- **Chỉ những gì có bằng chứng:** nó tính các lượt chạy đã ghi và thời điểm mở khóa từ Steam, không ước lượng gì và nói rõ có dữ liệu từ ngày nào. Lần mở đầu tiên, nó đọc các lượt chạy cũ hơn từ nhật ký của chính chương trình. Khi có nhiều tài khoản Steam, nó bỏ bước đó, vì nhật ký không cho biết lượt chạy là của ai.
- **Sáu tùy chọn:** ví dụ số game trong danh sách, ẩn tên game, hoặc câu chữ nghiêm chỉnh thay cho giọng nháy mắt.
- **Kiểm thử:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Đã sửa – Danh sách bộ nhớ đệm
- Nhấp vào *Tên thẻ nhãn* hoặc *Tên và phiên bản Workshop* trong danh sách bộ nhớ đệm lại cho thấy bộ nhớ đệm đó dùng để làm gì, thay vì chẳng hiện gì.
- **Kiểm thử:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Đã sửa – Cửa sổ ở yên trên màn hình của nó
- **Sau khi cập nhật lúc đang thu nhỏ:** một cửa sổ nhỏ sau đó có thể mở ra trên màn hình chính. Giờ nó được đặt vào đúng chỗ trước khi thu nhỏ.
- **Đã dời hoặc đã ẩn:** cửa sổ phóng to được chuyển sang màn hình khác bằng Win + Shift + phím mũi tên lần sau sẽ mở ở đó, và cửa sổ ẩn cạnh đồng hồ giữ vị trí mới nhất của nó.
- **Kiểm thử:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Đã sửa – Thời gian chơi chỉ được tính một lần
- **Sau khi dừng hoặc tạm dừng:** một lượt chạy không còn bị cộng vào số giờ mà Steam đã cập nhật rồi. Trước đây, những game như vậy bị coi là đã xong và bị bỏ ra ở lần chạy tiếp theo, cho đến khi khởi động lại chương trình.
- **Kiểm thử:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Thay đổi – Cửa sổ mới gọn gàng có thu phóng
- **Mỗi việc có mục menu riêng:** *Thời gian chơi*, *Thành tựu* và *Free Packages* giờ đứng cạnh nhau, xếp dưới *Treo game*, *Game* và *Kết quả*. Menu hiện tên của chúng và số game đang chạy.
- **Chuyển là chuyển:** nhấp vào *Thành tựu* không còn để danh sách thời gian chơi cũ đứng trơ ở đó trong lúc chương trình đang bận. Các ô tìm kiếm lại nằm phía trên đúng cột của mình.
- **Thu phóng:** phóng to hoặc thu nhỏ danh sách bằng các nút cạnh ô tìm kiếm, Ctrl + con lăn chuột hoặc Ctrl + và Ctrl − (70–250%). Cả cửa sổ cũng có thể phóng to (80–200%, sau khi khởi động lại).
- **Cài đặt như trong Windows:** gọn gàng, nằm giữa và xếp thành năm khu vực thay vì kéo giãn khắp màn hình. Cập nhật có trang riêng.
- **Kiểm thử:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Mới – Số thứ tự dòng trong mọi danh sách game
- **Các con số ở tận cùng bên trái:** danh sách *Thời gian chơi* và *Thành tựu* giờ đếm các dòng của mình, như Free Packages đã làm từ trước: những con số đơn giản cho biết bạn đang xem chỗ nào của danh sách khi cuộn. Chúng bắt đầu lại từ 1 sau mỗi lần đổi thứ tự, đổi tab hoặc tìm kiếm.
- **Chỉ để định hướng:** các con số không sắp xếp gì cả; thứ tự vẫn đến từ menu. Nhấp vào “#” không thay đổi gì, và ô tìm kiếm phía trên nó trong Free Packages, vốn chẳng để làm gì, đã biến mất.
- **Có thể tắt đi:** tùy chọn mới trong cài đặt của cả hai cửa sổ, lưu dưới tên `row_numbers` trong `config.json`.
- **Kiểm thử:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

- **Kiểm thử:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Đã sửa – Cửa sổ mới mượt mà và hiện đủ danh sách
- **Bộ lọc lại hiện game của mình:** *Còn lại*, *Xong* và các bộ lọc khác trong Thành tựu cứ trống trơn khi được nhấp. *Free Packages*, trình quản lý lưu trữ và chợ cũng mắc lỗi tương tự. Giờ việc chuyển chỉ mất vài phần trăm giây.
- **Cuộn được làm lại:** một cú lướt duy nhất đi theo con lăn ngay lập tức và không bao giờ lâu hơn khi chương trình đang bận. Touchpad và con lăn quay tự do cũng lướt. Các dòng được vẽ một lần rồi chỉ còn được di chuyển.
- **Ảnh có mặt trước cả bạn:** ảnh đã lưu của cả thư viện được đọc vào bộ nhớ sau khi khởi động. Ảnh còn thiếu được lặng lẽ lấy từ Steam.
- **Thời gian chơi và Thành tựu chuyển ngay tức khắc,** và câu trả lời chậm của Steam sau khi một game thất bại không còn giữ chân cửa sổ.
- **Chỉnh được:** cảm giác lướt, số dòng vẽ sẵn, đọc trước, tải trước và bộ nhớ cho ảnh (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` trong `config.json`).
- **Kiểm thử:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Đã sửa – Cửa sổ nhỏ
- **Cửa sổ mới:** trong cửa sổ hẹp, các hàng nút xuống tiếp hàng thứ hai, bảng bộ lọc gập lại, và tên game vẫn đọc được thay vì co lại còn ba chữ cái.
- **Cửa sổ cổ điển:** dòng trạng thái ở dưới cùng và các nút của phần nhập SteamDB từng bị đẩy ra khỏi khung hình và giờ lại hiện ra. Các hàng nút xuống tiếp hàng thứ hai, và bộ lọc của *Free Packages* gập lại thành một dòng khi cửa sổ thấp (nhấp vào tiêu đề để mở ra).
- **Dòng lệnh và máy chủ:** cài đặt gia đình và mục tiêu vừa đổi cũng được nhận ra trong lúc thư viện đang tải.
- **Kiểm thử:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Thay đổi – Cửa sổ mới (Qt)
- **Mượt mà và hiện đại:** chương trình mở ra với một cửa sổ mới. Danh sách cuộn mượt và dừng ở dòng nguyên vẹn, trông giống nhau trên Windows, macOS và Linux. Mọi trang và mọi tùy chọn đều đã chuyển nhà sang đây.
- **Giao diện và đèn chạy vòng:** giao diện có sẵn hoặc màu của riêng bạn, cùng một vệt sáng màu chạy quanh cửa sổ, các thẻ hoặc bảng. Tất cả đều chỉnh được và tắt được.
- **Không có lớp phủ đồ họa:** cửa sổ vẽ không dùng Direct3D và OpenGL, nên MSI Afterburner và RivaTuner không chen vào.
- **Cửa sổ cổ điển tạm thời ở lại:** *Cửa sổ cổ điển* ở góc dưới bên trái khởi động lại chương trình với nó, *Cửa sổ mới (Qt)* trong cài đặt của nó dẫn về lại. Game đang chạy vẫn chạy tiếp.
- **Nên biết:** tệp tải xuống lớn hơn vì có Qt đi kèm. Ở nơi cửa sổ mới không mở được (chẳng hạn macOS trước 14), cửa sổ cổ điển tự mở.
- **Đã sửa – sau khi tạm dừng:** khi chương trình đã tạm dừng vì bạn đang chơi, một thiết bị khác đang được dùng hoặc lịch bảo vậy, các game tạm dừng lại kết thúc ngay sau khi khởi động lại và rơi khỏi lượt chạy. Giờ chúng chạy tiếp.
- **Kiểm thử:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Đã sửa – Khởi động lại sau khi cập nhật
- **Cửa sổ dùng được ngay:** danh mục cửa hàng và danh sách giá được đọc trong nền. Trước đây chương trình có thể hiện “không phản hồi” khoảng mười giây sau khi khởi động.
- **Game đang chạy không còn bị hiện là đã dừng:** cho đến khi phiên bản mới tiếp quản chúng, ở đó ghi “đang được tiếp quản”. *Chạy* bị khóa suốt thời gian đó, để không game nào chạy hai lần.
- **Đúng màn hình:** cửa sổ phóng to mở trên màn hình trước đó của nó, không phải trên màn hình chính.
- **Kiểm thử:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Đã thêm – Dòng lệnh & chế độ máy chủ
- **Gõ thay vì nhấp:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` và nhiều lệnh khác điều khiển chương trình đang chạy, với `--json` và mã thoát cho các script.
- **Chế độ máy chủ:** `steam-idle serve` chạy không cần cửa sổ nào, với cùng cài đặt, lịch, quãng tạm dừng, điều khiển từ điện thoại và quyền truy cập cho AI. Nó đợi Steam, tạm dừng khi Steam biến mất và dừng lại đàng hoàng.
- **Ảnh Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` có Steam và một cửa sổ trình duyệt để đăng nhập. Bạn tự đăng nhập. Việc đăng nhập và treo trong container chưa được thử với tài khoản thật.
- **Chỉnh được:** nhóm cài đặt mới *Dòng lệnh & chế độ máy chủ* (`cli_*`, `server_*` trong `config.json`). Thành tựu cần `--yes` mỗi lần.
- **Kiểm thử:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Đã sửa – Con lăn chuột cuộn hai cửa sổ cùng lúc
- **Chỉ cửa sổ dưới con trỏ chuột mới cuộn:** khi tab *Cài đặt* đang mở, lăn chuột trong một cửa sổ thứ hai (bản lưu, thành tựu, danh sách, hộp thoại bất kỳ) cũng cuộn luôn trang cài đặt phía sau. Trang cài đặt nghe ngóng mọi sự kiện con lăn của cả chương trình. Giờ nó chỉ cuộn khi chuột nằm trên chính trang đó; ô văn bản hoặc danh sách bên trong trang còn cuộn được thì giữ con lăn cho mình, và danh sách thả xuống hoặc ô số không còn làm trang di chuyển trong lúc giá trị thay đổi.
- **Kiểm thử:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Đã sửa – Cửa sổ đóng băng khi "Tìm bản cập nhật"
- **Không còn đóng băng:** khi Windows không cho chương trình ghi vào thư mục của chính nó (thường là bản cài cho mọi người dùng trong Program Files), *Tìm bản cập nhật* – và lần kiểm tra tự động mỗi 6 giờ – làm đóng băng cả cửa sổ ngay khi tìm thấy phiên bản mới. Các game đang treo vẫn chạy trong nền cho đến khi chương trình bị đóng. Nguyên nhân là bài thử ghi của trình cập nhật tích hợp: Windows trả lời "từ chối truy cập", còn hàm tệp tạm của Python hiểu thành "tên này đã có người dùng" và thử tên tiếp theo – tới khoảng hai tỷ lần. Giờ bài thử ghi một tệp dò đơn giản và trả lời ngay.
- **Quan trọng với 1.3.8–1.4.3:** hãy cài 1.4.4 một lần bằng `…-Windows-Setup.exe` từ trang phát hành; cửa sổ cập nhật của phiên bản cũ sẽ lại đóng băng.
- **Kiểm thử:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Đã thêm – Chương trình nói 17 ngôn ngữ
- **15 ngôn ngữ mới:** tiếng Pháp, Tây Ban Nha, Ý, Bồ Đào Nha (Brazil), Hà Lan, Ba Lan, Nga, Ukraina, Thổ Nhĩ Kỳ, Nhật, Trung (giản thể), Trung (phồn thể), Hàn, Ả Rập và Hindi gia nhập cùng tiếng Anh và tiếng Đức – toàn bộ khoảng 1.530 văn bản của chương trình, với cùng các chỗ giữ chỗ (một bài kiểm thử kiểm tra từng cái).
- **Theo ngôn ngữ hệ thống:** *Cài đặt → Ngôn ngữ* khởi đầu ở *Tự động / Hệ thống* (khuyên dùng). Khi đó chương trình dùng ngôn ngữ hiển thị của Windows (trên macOS/Linux là locale của hệ thống) và quay về tiếng Anh nếu ngôn ngữ đó không nằm trong 17 thứ tiếng. Bạn cũng có thể tự chọn bất kỳ ngôn ngữ nào; `config.json` giữ nó dưới tên `language` (trống = tự động). Thay đổi áp dụng sau khi khởi động lại, và chương trình cũng nói vậy.
- **Con số và văn bản Steam khớp nhau:** các ngôn ngữ viết 1,5 có dấu phẩy thập phân, còn trang Steam và tên thành tựu được yêu cầu bằng ngôn ngữ đã chọn (tiếng Hindi dùng tiếng Anh, vì Steam không có tiếng Hindi).
- Tiếng Ả Rập được hiển thị từ trái sang phải, vì Tkinter không có bố cục từ phải sang trái. Chương trình Flutter vẫn nói tiếng Anh và tiếng Đức.
- **Kiểm thử:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Không có thay đổi riêng – xem [nhật ký thay đổi chung](CHANGELOG.md).
- **Kiểm thử:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Đã thêm – Lưu đệm toàn bộ danh mục Steam, bộ nhớ đệm trong thư mục riêng
- **Toàn bộ danh mục Steam (tùy chọn, mặc định tắt):** *Cài đặt → Lưu đệm toàn bộ danh mục Steam* tải danh sách ứng dụng và số thành tựu của **mọi ứng dụng trên Steam** (khóa Web API + SteamID64) và chạy kiểm tra hồ sơ Steam ("Steam đang tìm hiểu về trò chơi này") cho mọi game có thành tựu – game của chính bạn trước tiên. Nhờ vậy game mới đã được biết sẵn khi nó đến. Lưu lại, xếp từ 0 đến ∞, trong `steam_catalog.json`.
- **Cập nhật hoặc dựng lại:** *Cập nhật danh mục* chỉ hỏi về ứng dụng mới và ứng dụng đã đổi (cũng tự động mỗi ngày một lần); *Dựng lại danh mục …* xóa `steam_catalog.json` và `profile_features_cache.json` sau khi hỏi rồi bắt đầu lại từ số không. Lần kiểm tra hồ sơ đầy đủ đầu tiên mất khoảng hai ngày trong nền (một trang cửa hàng mỗi 2,5 giây), sau đó chỉ thêm game mới.
- **Free Packages** dùng lại số thành tựu của danh mục và không còn hỏi Steam nữa.
- **Thư mục bộ nhớ đệm:** mọi bộ nhớ đệm giờ nằm trong một thư mục riêng, tách khỏi cài đặt và tiến độ – mặc định là `<data folder>\cache`, có thể chọn bất kỳ thư mục nào khác trong cài đặt. Bộ nhớ đệm đã có chuyển tới đó một lần, không gì bị ghi đè hay tải lại; bản cập nhật ứng dụng không bao giờ đụng tới chúng. Cả hai chương trình dùng chung một thư mục (khóa `cache_dir` trong `config.json`).
- **Kiểm thử:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Đã thêm – Bản tải xuống chạy gốc cho Windows ARM64
- **Windows ARM64:** bản tải xuống mới cho laptop ARM (ví dụ Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Cửa sổ chạy bằng mã ARM64 gốc thay vì trong trình giả lập x64 của Windows.
- **Phần Steam vẫn là x64:** Valve chỉ phát hành thư viện Steam (`steam_api64.dll`) cho x64, và chương trình ARM64 không tải được nó. Vì vậy tiến trình nhỏ cho từng game vẫn là x64 và chạy trong trình giả lập của Windows, y như chính Steam trên laptop ARM. Nó đi kèm trong bản tải ARM64 dưới tên `steam_worker_x64.exe`.
- **Cập nhật vẫn là ARM64:** phiên bản ARM64 chỉ cập nhật lên tệp ARM64, phiên bản x64 không bao giờ chọn chúng.
- **Bài kiểm thử:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI dựng cả hai chương trình trên một máy Windows ARM64 thật

## [1.1.7] – 2026-12-20

### Thay đổi – Mọi tệp JSON đều đọc được và được sắp xếp
- **Xếp từ A đến Z, từ 0 đến vô cực:** mọi tệp dữ liệu chương trình ghi (cài đặt, danh sách game đã xong, kiểm tra hồ sơ Steam, bộ nhớ đệm cửa hàng, giá …) giờ liệt kê các mục theo thứ tự đọc: tên theo bảng chữ cái, AppID theo giá trị (9 trước 10 trước 100). Game vừa kiểm tra được xếp vào đúng chỗ của nó thay vì bị gắn vào cuối.
- **Đọc được ở mọi nơi:** mọi tệp JSON giờ dùng bố cục dễ đọc với mỗi mục một dòng, không còn tệp nào là một dòng dài vô tận. Tệp nhật ký giữ nguyên như cũ.
- **Thứ tự có ý nghĩa thì giữ nguyên:** các danh sách mà thứ tự có vai trò (quy tắc bộ sưu tập, thứ tự tìm kiếm, dòng thời gian) vẫn giữ thứ tự đó. Danh sách AppID (danh sách loại trừ, AppID thêm, ngoại lệ tạm dừng) được lưu có sắp xếp.
- **Giống nhau ở cả hai ứng dụng:** Python và Flutter ghi ra đúng cùng một tệp. Tệp đã có được sắp xếp vào lần lưu tiếp theo.
- **Kiểm thử:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` mở rộng

## [1.1.6] – 2026-12-20

### Đã thêm – Mỗi bản phát hành đều có gói
- **Gói cho mọi bản phát hành:** quy trình *Record a deployment* giờ cũng kiểm tra xem phiên bản đã có gói trên ghcr.io chưa. Nếu thiếu, nó dựng gói một lần từ thẻ của phiên bản đó rồi phát hành. Chỉ có 0.0.3 bị thiếu; mọi bản khác đều đã có.
- **Bản triển khai cho mọi bản phát hành:** cả 111 bản phát hành, từ 0.0.3 đến 1.1.4, giờ được ghi lại thành bản triển khai GitHub liên kết tới trang phát hành của chúng.
- **Kiểm thử:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Thay đổi – Tệp .exe cho Windows không còn trông giống phần mềm độc hại đối với Microsoft Defender
- **Bootloader riêng:** máy học của Microsoft Defender gọi bản Portable v1.1.4 là "Trojan" – một báo động giả. Nguyên nhân là bootloader PyInstaller làm sẵn (trình giải nén nhỏ ở đầu tệp .exe), thứ mà hàng nghìn mẫu phần mềm độc hại dùng chung giống nhau từng byte. Mỗi bản phát hành giờ tự biên dịch bootloader riêng từ mã nguồn, và một bước kiểm tra chặn bản phát hành nếu bootloader làm sẵn lại lẻn vào.
- **Chi tiết tệp:** mọi tệp .exe cho Windows giờ nêu nhà phát hành (Rheinwolf), sản phẩm, phiên bản và bản quyền (bấm chuột phải → *Properties* → *Details*).
- **Câu hỏi thường gặp:** phải làm gì khi Defender hoặc một trình quét vi-rút khác báo về chương trình.
- **Kiểm thử:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Đã thêm – Lộ trình đầy đủ, mỗi bản phát hành thành một bản triển khai
- **Lộ trình lại đầy đủ:** lộ trình trong README (tiếng Anh và cả 16 bản dịch) lại liệt kê mọi phiên bản đã phát hành, từ 0.0.2 đến 1.1.4. Một bài kiểm thử mới bảo đảm không phiên bản nào được phát hành mà thiếu dòng của nó trong lộ trình.
- **Bản triển khai:** mỗi bản phát hành hoàn tất giờ được ghi lại thành bản triển khai GitHub (môi trường *release*) liên kết tới trang phát hành của nó – chỉ khi mọi tệp đã tải lên xong. Phiên bản cũ có thể được ghi lại bằng quy trình mới *Record a deployment*.
- **Kiểm thử:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Đã thêm – Kiểm tra hồ sơ Steam: được giải thích trong cài đặt + làm lại từ đầu
- **Cài đặt cho thấy việc kiểm tra:** dưới *Như hồ sơ Steam*, một dòng trực tiếp cho biết nó đã đi tới đâu (ví dụ *đã kiểm tra 1.514 trên 2.600 game – đang chạy, còn nhiều nhất khoảng 45 phút*; khi xong: bao nhiêu được tính, bao nhiêu bị Steam bỏ ra, bao nhiêu không có trang cửa hàng), kèm lời giải thích đơn giản vì sao con số khởi đầu là ước tính rồi chính xác dần từng game một.
- **Kiểm tra lại từ đầu …** (hỏi trước) xóa hoàn toàn `profile_features_cache.json`, cả bản sao lưu của nó, rồi kiểm tra lại mọi game – dành cho khi con số trông sai sai hoặc việc kiểm tra dừng vì lỗi. Việc kiểm tra đang chạy sẽ dừng và không thể ghi tệp cũ trở lại.
- **Đã sửa – Con số hồ sơ Steam quá cao:** các lối tắt "hơn 100 thành tựu" và "Thẻ bài Steam" được coi là "tính vào hồ sơ" – sai với các game cũ hơn ("18+": 5.000 thành tựu, "Deuterium Wars": có thẻ, cả hai đều bị Steam bỏ ra). Giờ trang cửa hàng của mọi game đều được đọc; bộ nhớ đệm cũ quên các câu trả lời "được tính" một lần rồi kiểm tra lại.
- **Kiểm thử:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Đã thêm – Chạy tiếp cạnh đồng hồ + ghi nhớ cửa sổ
- **Nút X làm gì:** *Cài đặt → Phần phụ → Nút X của cửa sổ*: hỏi mỗi lần, chạy tiếp cạnh đồng hồ, hoặc thoát. Câu hỏi có *Nhớ lựa chọn của tôi*.
- **Biểu tượng cạnh đồng hồ (vùng thông báo):** bấm chuột trái = tổng quan nhỏ theo màu của ứng dụng (Thời gian chơi, Thành tựu, Free Packages với trạng thái, thanh tiến độ, con số và thời gian còn lại), nhấp đúp = mở cửa sổ, bấm chuột phải = menu có trạng thái, *Mở cửa sổ*, chạy/dừng Thời gian chơi và Thành tựu và *Thoát*. Chú thích khi rê chuột hiện bản tóm tắt một dòng. Tùy chọn: nút thu nhỏ cũng ẩn vào đó. Nói chuyện trực tiếp với Windows, không cần gói bổ sung.
- **Ghi nhớ cửa sổ:** màn hình, vị trí, kích thước và trạng thái phóng to/toàn màn hình (**F11**) quay lại ở lần khởi động tiếp theo. Nếu màn hình đó không còn, cửa sổ mở trên màn hình chính thay vì ngoài khung hình.
- **Tự khởi động *thu nhỏ*** đi vào cạnh đồng hồ khi biểu tượng đang được dùng.
- **Kiểm thử:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Đã sửa – *Kết nối Claude Desktop* với các phiên bản Claude Desktop mới hơn
- **Lại đúng tệp:** các phiên bản Claude Desktop mới hơn đã chuyển dữ liệu của mình sang `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Nút này vẫn ghi vào thư mục cũ, nơi chỉ còn mẩu giấy "đã chuyển đi", nên Claude chẳng bao giờ thấy chương trình. Giờ nó tìm thấy thư mục mới (trực tiếp hoặc qua mẩu giấy) và ghi vào đó; khi Claude đã chuyển xong, các thư mục cũ được để yên.
- **"Đã kết nối" nói đúng sự thật:** một mục cũ trong thư mục mà Claude không còn đọc nữa không còn được tính là đã kết nối.
- 🔒 Vẫn chỉ các tệp tên `claude_desktop_config.json`, trong một thư mục `Claude` hoặc trong thư mục `claude_<id>` nằm trực tiếp trong `Claude-Data`. Từ mẩu giấy chỉ lấy tên thư mục, không bao giờ lấy đường dẫn.
- **Kiểm thử:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Đã thêm – Trợ lý AI (MCP)
- **Trợ lý AI (MCP):** Chương trình nói **MCP** (Model Context Protocol), tiêu chuẩn mở mà Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio và nhiều ứng dụng khác hiểu được. Một giao diện cho mọi AI – không cái nào cần giao diện riêng.
- *Cài đặt → Trợ lý AI (MCP) → Cho phép trợ lý AI.* Bấm **Kết nối Claude Desktop** – hoặc **Ứng dụng AI khác…**, chọn ứng dụng của bạn và chép đoạn văn bản nó hiện ra.
- **Luôn luôn (chỉ đọc):** trạng thái của cả ba chế độ kèm thời gian còn lại · tìm trong các danh sách lớn (hàng nghìn game) theo tên, trạng thái, tiến độ, giờ hoặc thành tựu còn lại · thống kê của một danh sách · tìm một game ở mọi nơi · nhật ký (đã lọc bí mật) · sự kiện (lượt chạy xong, đạt mục tiêu, gói được thêm) · hướng dẫn này bằng 17 ngôn ngữ.
- **Chỉ khi có *Cho phép điều khiển*:** chạy/dừng Thời gian chơi, Thành tựu và Free Packages · tải lại thư viện · số game cùng lúc · chạy/dừng một game. Riêng thành tựu còn cần bạn nói *có* trong chat: AI phải hỏi trước.
- 🔒 Chỉ lắng nghe trên **127.0.0.1** – không gì trong mạng của bạn hay trên internet chạm tới được. Cần **khóa riêng** (không phải mã điện thoại). 10 khóa sai thì bị khóa một phút. Không bao giờ đưa ra khóa Steam Web API, cookie đăng nhập, mã điện thoại hay bí mật của nó. Các dòng nhật ký được lọc.
- **Kiểm thử:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Đã thêm – Số thành tựu giống hồ sơ Steam
- **Hai con số, mỗi cái bật tắt được riêng:** *Toàn bộ thư viện* cộng mọi thành tựu của mọi game bạn sở hữu (như trước). *Như hồ sơ Steam* bỏ ra những game mà trang cửa hàng ghi "Steam đang tìm hiểu về trò chơi này" – Steam không tính chúng vào số thành tựu và số game hoàn thành của hồ sơ, đó là lý do hồ sơ hiện ít hơn. Cả hai công tắc nằm trong Cài đặt, cạnh *Mở khóa tự nhiên*; *Vì sao có hai con số?* giải thích cặn kẽ.
- **Ứng dụng biết bằng cách nào:** hơn 100 thành tựu hoặc có Thẻ bài Steam thì luôn được tính; nếu không, trang cửa hàng được đọc một lần (một trang mỗi 2 giây, để Steam không bao giờ chặn) và được nhớ trong `profile_features_cache.json` (dùng chung cho cả hai chương trình).
- **Bài kiểm thử:** 9 bài mới (`test_profile_features.py`), tổng cộng 579.

## [1.0.8] – 2026-12-20

### Đã thêm – Mục tiêu kết hợp: game trả phí theo giá, mọi thứ khác theo thời gian chơi
- **Chế độ mục tiêu mới *Kết hợp*:** game có giá được treo cho đến khi đạt mốc giá mỗi giờ (ví dụ 0,00 €/h), còn game miễn phí, giấy phép miễn phí, ứng dụng, công cụ và game không có giá được treo cho đến thời gian chơi mục tiêu cố định – cả hai trong một lượt chạy.
- **Khởi đầu an toàn:** khi giá còn đang tải thì chưa có gì bắt đầu; với thời gian chơi mục tiêu là 0, chỉ game có giá được treo.
- **Đổi mục tiêu giữa lượt chạy:** chuyển giữa thời gian chơi cố định, vô tận, giá mỗi giờ và kết hợp (hoặc đổi số giờ hay mốc €/h) khi Thời gian chơi đang chạy giờ sẽ hỏi trước. Sau khi bạn đồng ý, hàng đợi được dựng lại và các game đang chạy có thời gian còn lại thay đổi sẽ khởi động lại ngay với thời gian còn lại mới – thời gian đã chạy vẫn được tính.
- **Bài kiểm thử:** 6 bài mới (`test_price_target.py`, `test_live_retarget.py`), tổng cộng 570.

## [1.0.7] – 2026-12-20

### Đã thêm – Tổng thời gian còn lại cho cả ba chế độ
- **Một thời điểm hoàn thành cho tất cả:** Dải mới *Tổng thời gian còn lại (mọi chế độ)* ở đầu trang Tổng quan cho bạn biết bao lâu nữa thì Free Packages nhận hết mọi thứ, mọi thành tựu được mở khóa và mọi game đạt số giờ mục tiêu. Các chế độ chạy song song, nên đó không phải tổng của ba khoảng thời gian mà là lúc chế độ chậm nhất xong việc – *nút thắt*, được nêu tên ngay cạnh ngày.
- **Cố ý chạy song song:** game đã nhận về đến theo tốc độ đo được của Free Packages, game có thành tựu được mở khóa trước rồi mới treo, Thành tựu và Thời gian chơi giữ giới hạn riêng và chia nhau 32 chỗ của Steam. Nhịp sinh hoạt hằng ngày của bạn biến thời gian chạy thành một ngày thật. Khi chưa có gì chạy, nó xem trước các bước Free Packages bạn đã đánh dấu. Rê chuột lên để xem cách tính từng bước.
- **Bài kiểm thử:** 13 bài mới (`test_total_eta.py`, các trường hợp dùng chung với chương trình Flutter), tổng cộng 564.

## [1.0.6] – 2026-12-20

### Thay đổi – trang Cài đặt tận dụng bề ngang của màn hình lớn
- **Tới ba cột:** trong cửa sổ rộng (từ khoảng 2100 px, ví dụ màn hình 32" ở chế độ toàn màn hình), tab Cài đặt xếp các nhóm thành ba cột, từ khoảng 1300 px là hai, dưới mức đó là một như trước. Nhóm nào nằm ở cột nào là cố định, nên không gì nhảy lung tung.
- **Hàng xuống dòng thay vì bị cắt:** các hàng nút và ô không còn vừa trong cột hẹp hơn sẽ tiếp tục ở dòng sau, và văn bản gợi ý dài tự xuống dòng theo bề ngang của cột.
- **Bài kiểm thử:** 3 bài mới (`test_settings_layout.py`), tổng cộng 551.

## [1.0.5] – 2026-12-19

### Đã sửa – "phiên đã hết hạn" dù bạn đang đăng nhập
- **Không còn "phiên đã hết hạn" giả:** sau khoảng 30 lượt nhận trong vài phút, Steam trả lời những lượt kế tiếp bằng cách đẩy chúng sang trang đăng nhập – trong khi bản thân lần đăng nhập vẫn ổn (lần kiểm tra nào cũng báo *đã đăng nhập*). Chương trình tưởng đó là phiên đã hết hạn, gia hạn hết lần này đến lần khác và cuối cùng đòi cookie mới. Giờ nó kiểm tra lần đăng nhập: đã đăng nhập mà vẫn bị đẩy sang trang đăng nhập = giới hạn kích hoạt của Steam, nên thời gian nghỉ chờ bình thường bắt đầu và phiên được để yên.

### Thay đổi – Free Packages chỉ nhận gói
- **Không còn chuỗi bước tự động:** *Chạy* trong Free Packages giờ chỉ nhận gói – có thời gian chờ và, nếu bật, vòng lặp vô tận lấy các gói tiếp theo sau thời gian chờ. Các công tắc *Tải lại thư viện*, *Mở khóa thành tựu* và *Treo thời gian chơi* đã biến mất: Thành tựu và Thời gian chơi được chạy trên tab riêng của mình, và Free Packages không còn tiếp quản chúng. Cài đặt cũ được tự động tắt.
- **Kiểm thử:** 7 bài kiểm thử mới (`test_login_redirect_limit.py`, `test_claim_only.py`), tổng cộng 548.

## [1.0.4] – 2026-12-19

### Đã sửa – Mỗi bản phát hành chứa đúng phiên bản của chính nó
- **Bản phát hành dựng đúng commit:** mỗi tác vụ dựng của một bản phát hành giờ lấy ra đúng commit đã khởi động nó. Trước đây một tác vụ lấy bất cứ thứ gì `main` đang trỏ tới lúc nó bắt đầu, nên một pull request được gộp trong lúc dựng có thể rơi vào số phiên bản trước đó, hoặc một phiên bản bị nhảy cóc (v1.0.0 vì thế mà không có bản tải xuống nào).
- **Bài kiểm thử:** 3 bài mới (`test_release_workflow.py`), tổng cộng 541.

## [1.0.3] – 2026-12-19

### Đã sửa – các gói được thêm theo đúng thứ tự danh sách hiển thị
- **Phần trên cùng nhìn thấy được lấy trước:** với *Quét cửa hàng: mới nhất* và danh sách sắp xếp theo thành tựu, bộ nhận lấy những tựa mới nhất (thường chưa biết số thành tựu, nên nằm tít dưới danh sách) trong khi phần trên cùng của danh sách chẳng bao giờ nhúc nhích. Giờ nó lấy các gói đúng theo thứ tự danh sách đang hiện: tựa trên cùng được kiểm tra, được thêm và rời danh sách *Còn lại*, rồi tựa kế tiếp nhích lên.
- **Bài kiểm thử:** 3 bài mới (`test_claim_follows_view.py`), tổng cộng 538.

## [1.0.2] – 2026-12-19

### Đã sửa – Lưu không sợ sập, cả hai chương trình cùng lúc
- **Không còn tệp bị mất hay ghi dở:** mọi tệp dữ liệu (cài đặt, game đã xong, lịch sử gói miễn phí, bộ nhớ đệm, chứng chỉ điều khiển từ điện thoại …) được ghi vào một tệp tạm có tên duy nhất, kiểm tra rồi mới được tráo vào. Sập, mất điện hay đầy ổ đĩa thì vẫn giữ phiên bản trước.
- **Tự động sửa chữa:** phiên bản tốt gần nhất được giữ dưới tên `<file>.bak`. Tệp hỏng được khôi phục từ đó khi khởi động, bản hỏng được giữ dưới tên `<file>.corrupt`, và chương trình báo cho bạn biết.
- **Python và Flutter cùng lúc:** khi lưu, chỉ những cài đặt bạn đã đổi được ghi, còn những gì chương trình kia đã đổi trong lúc đó được giữ (cùng một cài đặt: lần lưu sau thắng); danh sách game đã xong được gộp lại.
- **Lưu thất bại sẽ được báo:** ổ đĩa đầy hoặc thiếu quyền ghi giờ cho ra thông báo rõ ràng thay vì lặng lẽ thất bại.
- **Ẩn thêm bí mật trong nhật ký:** token và mã ghép đôi của điều khiển từ điện thoại cùng khóa IsThereAnyDeal giờ cũng được che.
- **Chỉ phát hành khi kiểm thử xanh:** bản phát hành chỉ được dựng sau khi mọi bài kiểm thử Python và Flutter đã đạt.
- **Tài liệu:** phần mở đầu, biểu ngữ và tiêu đề của README được sửa ở cả 17 ngôn ngữ; trang wiki *Dữ liệu và quyền riêng tư* giải thích việc lưu an toàn.
- **Bài kiểm thử:** 35 bài mới (lưu an toàn, cài đặt tương thích với chương trình Flutter bằng dữ liệu thử dùng chung, văn bản giao diện, AppId của bộ cài đặt), tổng cộng 535.

## [1.0.1] – 2026-12-19

### Thay đổi – Design Alpha: danh sách tệp đã chép thay cho vòng quay
- **Bộ cài đặt Design Alpha – danh sách tệp trực tiếp:** ở trang đang cài đặt, bộ cài đặt Design Alpha giờ hiện từng tệp vừa chép, trong một danh sách tự cuộn theo, kèm bộ đếm (*đã chép 123 tệp*). Sao chổi bay vòng vòng đã biến mất. Bộ cài đặt thường không thay đổi.
- **Bài kiểm thử:** cập nhật các bài về bộ cài đặt, tổng cộng 500.

## [1.0.0] – 2026-12-19

### Đã sửa – Không nhận ra Truy cập sớm, thời gian chờ sai
- **Giờ đã nhận ra Truy cập sớm:** 0.9.8 vẫn ghi "không có SubID miễn phí" cho Idle Medieval Tavern. Lý do: mọi trang cửa hàng Steam đều mang một quy tắc kiểu dáng có nhắc đến khung mua, kể cả khi trang hoàn toàn không có khung mua, và việc kiểm tra đã tưởng đó là khung mua. Giờ chỉ khung mua thật mới được tính, nên danh sách ghi *Truy cập sớm không có lựa chọn mua – không còn bán cho người chơi mới*. Khi `/api/appdetails` không biết gì về một ứng dụng (game đã bị gỡ), chính trang cửa hàng cũng được đọc thay vì "không có trang cửa hàng cho tài khoản của bạn".
- **Playtest kín:** Gridiron, NightSpawn và các trang tương tự chỉ có *Yêu cầu truy cập* – danh sách giờ ghi *playtest kín – chỉ qua "Yêu cầu truy cập" trên trang cửa hàng*.
- **Steam quyết định về giới hạn, không phải bộ đếm của chúng tôi:** bộ đếm riêng (khoảng 30 mỗi 90 phút) chỉ đoán giới hạn của Steam; việc thêm bằng tay và ứng dụng kia có thể làm nó chạy quá (nó hiện 32/30 trong khi thêm bằng tay vẫn được). Khi nó báo "đầy", gói tiếp theo vẫn được thử: nếu Steam chấp nhận, từ đó Steam quyết định cho đến khi chính nó báo giới hạn; chỉ khi đó thời gian nghỉ chờ mới bắt đầu.
- **Bài kiểm thử:** 8 bài mới (`test_store_page_reason_real.py`), tổng cộng 500.

## [0.9.9] – 2026-12-19

### Thay đổi – Bộ cài đặt thông minh hơn, diện mạo mới tùy chọn
- **Chương trình đang chạy được đóng trước:** trước khi cài, bộ cài đặt cho Windows kiểm tra xem chương trình có đang chạy từ thư mục cài đặt của nó không và hỏi có nên đóng không. Trước hết nó đóng nhẹ nhàng (như bấm nút X, để việc treo dừng đàng hoàng), và mạnh tay nếu sau 6 giây chương trình vẫn chạy. Các bản portable ở chỗ khác vẫn chạy tiếp.
- **Lối tắt trên màn hình nền khi cập nhật:** bản cập nhật giờ hiện ô *Giữ lối tắt trên màn hình nền*, được đánh dấu sẵn khi lối tắt đang có trên màn hình nền của bạn. Bỏ đánh dấu thì lối tắt bị xóa. Bộ cài đặt gộp làm điều tương tự cho cả hai chương trình.
- **Design Alpha:** một bộ cài đặt phụ `…-Setup-Design-Alpha.exe` với diện mạo tối mới (ảnh nền, trang chào mừng, hiệu ứng hiện dần, hoạt ảnh khi đang cài). Nó cài đúng cùng một chương trình.
- **Bài kiểm thử:** 5 bài mới về bộ cài đặt (`test_combo_installer.py`), tổng cộng 492; lượt chạy thử trên Windows giờ cũng kiểm tra việc đóng và lối tắt.

## [0.9.8] – 2026-12-19

### Thay đổi – Lý do rõ ràng cho mọi tựa game không có giấy phép miễn phí
- **Lý do rõ ràng thay cho "không có SubID miễn phí":** khi trang cửa hàng không có gì để thêm, danh sách giờ nói vì sao: *tốn tiền (17,49€, -75%)* cho game chỉ đang giảm giá hoặc đang có cuối tuần miễn phí, *Truy cập sớm không có tùy chọn mua – không còn bán cho người chơi mới*, *đã ngừng bán*, *chưa phát hành (sắp ra mắt)*, *chỉ chơi miễn phí qua ứng dụng Steam* hoặc *không có tùy chọn mua trên trang cửa hàng – đã bị gỡ hoặc không bán ở khu vực của bạn*. Các tựa trả phí vào nhóm *tốn tiền* và được kiểm tra lại sau một tuần. Các mục đã bỏ qua trước đó giữ văn bản cũ cho đến khi bạn dùng *Thử lại mục bỏ qua*.
- **Bài kiểm thử:** 10 bài mới (`test_no_free_sub_reason.py`), tổng cộng 487.

## [0.9.7] – 2026-12-19

### Đã sửa – Bộ đếm trong lúc tìm, cửa sổ trên đúng màn hình
- **Bộ đếm trong khi việc tìm chạy:** *Đã tải / Tổng* hiện tổng số của Steam kèm dấu *~* cho đến khi mọi trang được tải (Steam chỉ ước lượng nó), và *còn lại* chỉ đếm những tựa đã tải – cùng con số với tab *Còn lại*, ví dụ *10.530 còn lại · ~13.104 chưa tải*. Trước đây, những tựa chưa tải cũng được đếm là còn lại (23.634 thay vì 10.530). Dòng tiến độ ghi *Đã tải: 11.600 / ~24.704*.
- **Cửa sổ mở trên đúng màn hình:** các cửa sổ phụ (hộp thoại Tải lại, lịch sử, dọn giấy phép …) và hộp thông báo mở ở giữa cửa sổ chương trình, trên cùng màn hình. Trước đây Windows đặt chúng ở góc trên bên trái của màn hình chính – khi chương trình ở toàn màn hình trên màn hình thứ hai, trông như bị sập.
- **Bài kiểm thử:** 8 bài mới (`test_dialog_place_and_counts.py`), tổng cộng 477.

## [0.9.6] – 2026-12-19

### Thay đổi – Thử lại thành tựu được bảo vệ
- **Nút thử lại dời chỗ:** *Thử lại mục được bảo vệ* không còn chen giữa các tab Thành tựu như một tab thừa. Nó chỉ xuất hiện trên tab *Đã kiểm tra – được bảo vệ*, đứng tách ra và không có con số: *🔁 Thử lại ▾* mở menu có *Mọi mục được bảo vệ (n)*. Một mục riêng lẻ trở về *Còn lại* bằng cách bấm chuột phải › *🔁 Thử lại mục được bảo vệ này*.
- **Bài kiểm thử:** 4 bài mới (`test_retry_protected_menu.py`), tổng cộng 469.

## [0.9.5] – 2026-12-19

### Thay đổi – Bộ nhớ đệm của Free Packages đọc được
- **Tệp bộ nhớ đệm dễ đọc:** `free_cache.json` (tìm kiếm Free Packages) và `appdetails_cache.json` (giá, game gốc) giờ được lưu thành danh sách gọn gàng: thụt lề, mỗi mục một dòng, thay vì một dòng dài vô tận. Bạn có thể mở chúng bằng bất kỳ trình soạn thảo văn bản nào và cuộn xuống. Tệp đã có trở nên dễ đọc vào lần lưu tiếp theo (tìm kiếm bất kỳ hoặc *🔄 Tải lại*). Chương trình đọc được cả hai bố cục.
- **Bài kiểm thử:** 3 bài mới (`test_readable_json.py`), tổng cộng 465.

## [0.9.4] – 2026-12-19

### Đã thêm – Thử lại thành tựu được bảo vệ, tải lại Free Packages thật sự, tô nổi dòng
- **Thử lại mục được bảo vệ:** các tab Thành tựu có nút mới *🔁 Thử lại mục được bảo vệ (n)*, giống *Thử lại mục bỏ qua* trong Free Packages. Nó đưa mọi mục từ *Đã kiểm tra – được bảo vệ* về lại *Còn lại*, và lượt chạy Thành tựu tiếp theo kiểm tra lại chúng với danh sách hiện tại của Steam. Thành tựu mà Steam đánh dấu là được bảo vệ (chỉ máy chủ) thì vẫn không công cụ nào mở khóa được – thử lại có ích khi game đã được cập nhật hoặc trước đó có gì trục trặc.
- **🔄 Tải lại thật sự bắt đầu từ số không:** một hộp thoại ngắn hỏi cần xóa gì: bộ nhớ đệm tìm kiếm (danh sách, tổng, số thành tựu), bộ nhớ đệm chi tiết ứng dụng (giá, game gốc), các mục bỏ qua tự động (tốn tiền, thiếu game gốc, không có gói miễn phí …) và, nếu bạn muốn, cả những mục bạn tự bỏ qua. Lựa chọn được ghi nhớ. Những tựa đã thêm luôn được giữ. Các bộ đếm bắt đầu từ 0 và lớn dần lên trong lúc cả Cửa hàng được tìm. Ngược lại, *⚡ Tải TẤT CẢ* giữ mọi thứ và chỉ tiếp tục từ chỗ lần tìm trước đã dừng.
- **Dòng tô sáng biến mất:** bấm vào bất cứ đâu ngoài danh sách (phía trên nó, vào một nút, trong danh sách khác) hoặc vào phần trống của danh sách giờ sẽ bỏ dòng tô sáng. Chọn một mục từ menu chuột phải thì vẫn giữ nó.
- **Lỗi cập nhật lại được hiện ra:** nếu tải bản cập nhật thất bại, cửa sổ giờ hiện thông báo lỗi của Steam Idle Automation thay vì lặng lẽ sập.
- **Bài kiểm thử:** 12 bài mới (`test_retry_protected_reload.py`), tổng cộng 462.

## [0.9.3] – 2026-12-19

### Đã sửa – Free Packages: game gốc miễn phí, game trả phí, nút thử lại
- **Game gốc miễn phí trước:** khi một DLC cần game gốc mà bản thân game đó miễn phí (free to play hoặc quà tặng -100%), chương trình thêm game gốc trước rồi đến DLC, thay vì bỏ qua DLC hẳn. Một số game free-to-play (ví dụ *Simutrans*) chỉ thêm được trong ứng dụng Steam – khi đó DLC ghi rõ như vậy, và bấm chuột phải › *Thêm game gốc trong Steam (ứng dụng)* mở cửa sổ cài đặt của Steam (cứ đóng nó lại, game vẫn ở trong thư viện của bạn).
- **Mục bỏ qua tự quay lại:** DLC đang chờ game gốc trở về *Còn lại* ngay khi bạn có game gốc.
- **Game trả phí không còn bị thử:** phần tìm "miễn phí" của Steam còn liệt kê game đang trong cuối tuần miễn phí hoặc bản dùng thử (ví dụ *Battlefield 6* giá 17,49 €). Giờ chúng được bỏ qua với lý do *Tốn tiền* trước cả khi chương trình tìm giấy phép.
- **Đã sửa nút thử lại:** *Thử lại mục bỏ qua ▾* mở một menu: mọi gói đã bỏ qua (trừ những gói đã sở hữu và bị bỏ qua bằng tay) hoặc một kiểu bỏ qua, mỗi mục kèm số lượng. Trước đây nó chỉ lấy lại các gói "bị từ chối", nên trông như chẳng làm gì. Các mục "Tốn tiền" được kiểm tra lại sau một tuần.
- **Kiểm thử:** 13 bài kiểm thử mới (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Đã sửa – DLC và mod thiếu game gốc
- **Nhận ra game gốc đúng cách:** mod cộng đồng (ví dụ *Turok 2: Rok Match*) giờ cũng được kiểm tra – dữ liệu cửa hàng của Steam không nêu game gốc cho chúng, nên chương trình đọc điều đó từ trang cửa hàng. Khi dịch vụ chi tiết ứng dụng của Steam đang bận (khoảng 200 yêu cầu mỗi 5 phút), trang cửa hàng được hỏi thay, nhờ vậy DLC không còn lọt lưới.
- **Một HTTP 500 trơ trọi không còn là "có thể đang chờ":** Steam từ chối DLC thiếu game gốc bằng một HTTP 500 trống không. Chương trình giờ kiểm tra cửa hàng ngay; nếu thiếu game gốc, gói bị bỏ qua hẳn (*cần game gốc … – Steam đã từ chối yêu cầu nhận*) và không tính vào phỏng đoán thời gian chờ. Nếu Steam gửi câu trả lời riêng, câu đó được hiện nguyên văn.
- **Đã bỏ qua thì vẫn bỏ qua:** các gói được lưu là bỏ qua không còn hiện ở đầu tab *Còn lại* với nhãn *Lỗi* cũ sau khi dùng *Thử lại mọi mục bị từ chối*. Nhận một gói bằng tay cũng dùng cùng các bước kiểm tra.
- **Bài kiểm thử:** 13 bài mới (`test_dlc_base_game.py`), tổng cộng 437.

## [0.9.1] – 2026-12-19

### Đã thêm – Khởi động cùng PC và tiếp tục sau khi khởi động lại
- **Tự khởi động:** *Cài đặt › Khởi động cùng PC* thêm một mục đăng nhập cho phiên bản này (registry *Run* của Windows, thư mục tự khởi động của Linux, LaunchAgent của macOS; không cần quyền quản trị). Tùy chọn: *sau đó treo tiếp* (bật) đợi đến khi Steam chạy cộng thêm một khoảng dự phòng (60 giây, chỉnh được) rồi chạy lại Thời gian chơi và/hoặc Thành tựu nếu chúng đang chạy trước khi khởi động lại; *thu nhỏ* (bật). Nút Dừng xóa ghi chú (`resume.json`, dùng chung cho cả hai phiên bản); đóng cửa sổ thì không, nên mất điện hay khởi động lại vì Windows cập nhật không còn chấm dứt một lượt treo dài.
- **Bài kiểm thử:** 13 bài mới (`test_autostart.py`), tổng cộng 424.

## [0.9.0] – 2026-12-19

### Tài liệu – Wiki đầy đủ
- **12 trang wiki bằng 17 ngôn ngữ:** cài đặt, bắt đầu, thời gian chơi, thành tựu, Free Packages, công cụ bổ sung, điều khiển từ điện thoại, tra cứu cài đặt (mọi cài đặt kèm giá trị mặc định), dữ liệu và quyền riêng tư, câu hỏi thường gặp và xử lý sự cố, hướng dẫn cho nhà phát triển.
- **Luôn cập nhật:** mỗi thay đổi ở một tính năng hoặc cài đặt đều cập nhật wiki trong cùng pull request; một bài kiểm thử mới (`tests/test_wiki.py`) kiểm tra rằng mọi trang có ở mọi ngôn ngữ và các liên kết wiki hoạt động.
- **Bản thân chương trình không có gì thay đổi.**

## [0.8.9] – 2026-12-19

### Đã sửa – Free Packages chạy tiếp sau khi mất internet
- **Không còn lỗi giả:** khi internet rớt, các gói không còn bị đánh dấu là thất bại ("lỗi mạng trang cửa hàng"). Chương trình nhận ra rằng hoàn toàn không liên lạc được với Steam, hiện "📡 Mất internet 0:12:34" và đợi.
- **Tự tiếp tục:** nó kiểm tra mỗi 10–60 giây và tiếp tục với đúng gói đó ngay khi có kết nối trở lại; nhật ký ghi lúc mất và lúc có lại. Mất mạng không còn được tính là Steam từ chối, nên nó không thể giả làm thời gian chờ, cũng không thể tự bỏ qua các gói tốt.
- **Quét cửa hàng:** mất mạng không còn dùng hết số lần thử lại của lượt quét – lượt quét tạm dừng rồi tiếp tục từ chỗ nó đã dừng.
- **Bài kiểm thử:** 10 bài mới (`test_offline_resume.py`), tổng cộng 406.

## [0.8.8] – 2026-12-19

### Tài liệu – Wiki tạm thời được rút lại
- **Đến quá sớm:** wiki từ v0.8.7 tạm thời lại ra ngoài, để v0.8.9 có thể đến trước. Nó trở lại đầy đủ trong v0.9.0.
- **Bản thân chương trình không có gì thay đổi.**

## [0.8.7] – 2026-12-19

### Tài liệu – Wiki đầy đủ
- **12 trang wiki bằng 17 ngôn ngữ:** cài đặt, bắt đầu, thời gian chơi, thành tựu, Free Packages, công cụ bổ sung, điều khiển từ điện thoại, tra cứu cài đặt (mọi cài đặt kèm giá trị mặc định), dữ liệu và quyền riêng tư, câu hỏi thường gặp và xử lý sự cố, hướng dẫn cho nhà phát triển.
- **Luôn cập nhật:** mỗi thay đổi ở một tính năng hoặc cài đặt đều cập nhật wiki trong cùng pull request; một bài kiểm thử mới (`tests/test_wiki.py`) kiểm tra rằng mọi trang có ở mọi ngôn ngữ và các liên kết wiki hoạt động.
- **Bản thân chương trình không có gì thay đổi.**

## [0.8.6] – 2026-12-19

### Tài liệu – Tiêu chuẩn cộng đồng và wiki
- **Tệp cộng đồng:** bộ quy tắc ứng xử mới, hướng dẫn đóng góp, chính sách bảo mật (cách báo riêng một lỗ hổng), tuyên bố về khả năng tiếp cận và trang hỗ trợ – tất cả bằng 17 ngôn ngữ.
- **Mẫu GitHub:** biểu mẫu báo lỗi và đề xuất tính năng, liên kết để báo riêng vấn đề bảo mật và danh sách kiểm tra cho pull request.
- **Wiki:** trang chủ, cài đặt và câu hỏi thường gặp bằng 17 ngôn ngữ; các trang nằm trong `docs/wiki/` và được tự động chép sang wiki GitHub mỗi lần push.
- **Bản thân chương trình không có gì thay đổi.**

## [0.8.5] – 2026-12-19

### Đã thêm – Bảng thống kê
- **Trang Thống kê mới:** số tựa game, đã chơi so với chưa từng mở, tổng thời gian chơi, trung bình và trung vị mỗi game đã chơi, biểu đồ phân bố thời gian chơi và các game bạn chơi nhiều nhất. Thành tựu: đã mở khóa trên tổng số, game hoàn hảo, game đã bắt đầu và mức hoàn thành trung bình.
- **Giá trị tài khoản kiểu SteamDB:** giá trị thư viện của bạn theo giá thường, giá hiện tại và giá thấp nhất từng có (khóa IsThereAnyDeal), giá trị của những game bạn chưa từng chơi, giá mỗi giờ tổng thể, bao nhiêu game đã làm tròn thành 0,00 €/h và hai danh sách: những giờ chơi đắt nhất và các game sắp đạt 0,00 €/h. *Tải giá* lấy giá cửa hàng mà không cần khóa API; giá riêng luôn thắng.
- **Bài kiểm thử:** 6 bài mới (`test_stats_dashboard.py`), tổng cộng 396.

## [0.8.4] – 2026-12-19

### Bảo mật – Cập nhật và điều khiển từ điện thoại an toàn hơn
- **Cập nhật được xác minh:** trình cập nhật tích hợp chỉ tải từ GitHub qua HTTPS, kiểm tra tổng kiểm SHA-256 mà GitHub công bố cho mọi tệp phát hành và từ chối tệp không khớp – trước khi bộ cài đặt khởi động với quyền quản trị. Bản tải xuống giờ vào một thư mục tạm riêng tư mới tinh, và tên tệp không còn trỏ ra ngoài thư mục đó được.
- **Điều khiển từ điện thoại:** các câu trả lời lỗi không còn chứa văn bản lỗi nội bộ (nó có thể để lộ tên thư mục trên PC), và danh sách các lần nhập sai mã có giới hạn, để nhiều địa chỉ dò mã không thể làm đầy bộ nhớ.
- **Đã xem xét kết quả quét mã:** cả 118 phát hiện của tính năng quét mã trên GitHub (CodeQL) đã được xem lại. Chúng là báo động giả: các đường dẫn "không kiểm soát" đến từ cài đặt của chính bạn, biến môi trường, bài kiểm thử và script dựng, và chương trình luôn được khởi động không qua shell. Cái duy nhất đáng gia cố đã được sửa: vị trí AppImage trên Linux chỉ được tin khi nó thật sự trỏ tới một tệp `.AppImage`.
- **Bài kiểm thử:** 6 bài mới cho việc tải bản cập nhật (tổng kiểm sai, máy chủ lạ, chuyển hướng, tên tệp không an toàn).

## [0.8.3] – 2026-12-19

### Đã thêm – Mục tiêu treo "giá mỗi giờ"
- **Mục tiêu mới cho từng game:** thay vì một thời gian chơi mục tiêu cố định, mỗi game có thể chạy cho đến khi giá mỗi giờ của nó đạt một mốc (Cài đặt › Mục tiêu). Mốc mặc định 0,00 €: game chạy cho đến khi giá ÷ số giờ làm tròn thành 0,00 € (dưới 0,005 €), ví dụ 0,49 € → 98 giờ, 1,79 € → 358 giờ. Một giới hạn trên tùy chọn ngăn game đắt tiền đòi hàng nghìn giờ. Game miễn phí và game không có giá được bỏ ra.
- **Bốn nguồn giá:** giá Steam thường (mặc định), giá hiện tại kèm giảm giá, giá Steam thấp nhất từng có (IsThereAnyDeal, cần khóa miễn phí của riêng bạn; không có thì dùng giá thường) hoặc chỉ giá riêng của bạn. Giá cửa hàng không cần khóa API và được lưu đệm một ngày trong `prices_cache.json`.
- **Giá riêng:** bấm chuột phải vào game › *Đặt giá riêng của tôi* hoặc nhập một tệp CSV (`AppID;price` hoặc `name;price`). Giá riêng luôn thắng và được lưu trong `own_prices.json`, dùng chung cho cả hai ứng dụng. Tổng quan hiện mục tiêu riêng của từng game (ví dụ 12,3 / 98).
- **Bài kiểm thử:** 8 bài mới (`test_price_target.py`), tổng cộng 384.

## [0.8.2] – 2026-12-19

### Bảo mật – Chứng chỉ từ các thư viện đã được kiểm chứng
- **Không còn mật mã tự chế:** khóa và chứng chỉ của điều khiển từ điện thoại giờ do gói `cryptography` (OpenSSL) tạo ra thay vì phép toán đường cong của riêng chúng tôi.
- **Với bạn không có gì thay đổi:** cùng các tệp đó, điện thoại đã ghép đôi vẫn hoạt động, dấu vân tay chỉ đổi khi đằng nào cũng đến hạn chứng chỉ mới.
- **Chạy từ mã nguồn:** `start.bat` / `start.sh` tự cài `cryptography` nếu thiếu; không có nó, điều khiển từ điện thoại chạy không mã hóa và ghi điều đó vào nhật ký.
- **Bài kiểm thử:** viết lại các bài về chứng chỉ (kiểm tra bằng OpenSSL), tổng cộng 376.

## [0.8.1] – 2026-12-19

### Thay đổi – Ước tính thời gian thông minh hơn (ETA)
- **Free Packages theo từng chặng:** ước tính giờ chia danh sách còn lại thành số gói dự kiến nhận được và số bỏ qua nhanh (học từ các lượt chạy của bạn) và xuất phát từ giới hạn thật của Steam, khoảng 30 giấy phép mỗi 90 phút (≈ 20 mỗi giờ), thay vì cài đặt bộ đếm của chính ứng dụng. Sau đó nó chuyển sang tốc độ đo được của bạn; những ngày gần đây nặng ký hơn những ngày cũ.
- **Nhịp sinh hoạt hằng ngày:** chương trình học xem nó thật sự chạy vào những giờ nào. Thời điểm hoàn thành giờ là một ngày thật trên lịch thay vì "nếu PC không bao giờ ngủ".
- **Giải thích khi rê chuột:** trỏ vào một thẻ ETA để xem từng chặng: gói còn lại, số dự kiến nhận và bỏ qua, tốc độ đo được, thời gian chạy thuần, nhịp của bạn và một khoảng thực tế (từ – đến).
- **Thời gian chơi & Thành tựu:** trong lúc Free Packages đang chạy, thẻ cũng cho biết mất bao lâu nếu tính cả những game còn đang về. Thành tựu học thời gian khởi động và số giây mỗi thành tựu từ các game đã xong (một mô hình tuyến tính tí hon – đúng một nơ-ron nhân tạo).
- **Tệp học dùng chung:** cả hai chương trình giờ đọc và ghi cùng một `eta_stats.json` (phiên bản 2) và giữ dữ liệu của nhau.
- **Bài kiểm thử:** 5 bài mới, tổng cộng 376.

## [0.8.0] – 2026-12-19

### Đã thêm – Dọn thư viện tùy chọn, dọn giấy phép miễn phí thông minh hơn
- **Dọn bộ sưu tập (tùy chọn):** một nút mới trong Cài đặt lập thêm các bộ sưu tập Steam theo quy tắc bạn đánh dấu: thể loại chính trên cửa hàng, thời gian chơi (chưa từng / dưới 1 giờ / 1–10 giờ / trên 10 giờ), đã cài trên PC này, giấy phép miễn phí / ứng dụng, và 100% thành tựu. Mặc định không có gì xảy ra. Bộ sưu tập và cách sắp xếp của riêng bạn không bao giờ bị đụng tới: ứng dụng chỉ ghi và xóa những bộ sưu tập do chính nó tạo (đánh dấu bằng tiền tố trong tên). Steam phải đóng, mỗi lần ghi đều tạo bản sao lưu trước, và *Khôi phục bản sao lưu* đưa mọi thứ trở lại.
- **Việc dọn giấy phép miễn phí biết một gói là gì:** cột mới *Loại* (game, demo, DLC, phần mềm, khác) và cột *Thành tựu*, đọc từ cửa hàng Steam và lưu đệm 30 ngày, kèm bộ lọc theo loại, ví dụ chỉ *Demo*.
- **Game có thành tựu được bảo vệ:** *Bảo vệ game có thành tựu* được bật mặc định. Các giấy phép như vậy bị làm mờ, không chọn được và không bị xóa theo, nên game miễn phí có thành tựu ở lại còn bản demo thì có thể ra đi.
- **Kiểm thử:** 12 bài kiểm thử mới (`test_collections_tidy.py, test_license_cleanup.py`), tổng cộng 371.

## [0.7.9] – 2026-12-19

### Đã sửa – Số giờ của game đang chạy hiện quá cao
- **Số giờ của game đang chạy:** trong lúc một game đang treo, tổng quan cộng toàn bộ thời gian chạy lên trên con số của Steam. Nhưng thư viện được làm mới vài phút một lần, và con số của Steam đã chứa một phần lượt chạy – nên lượt chạy bị tính hai lần. Một game hiện chẳng hạn 30,8 / 26 h trong khi thật ra chỉ có 25,9 h, trông như thể việc dừng ở mục tiêu không hoạt động. Bản thân việc dừng luôn đúng (mỗi game chỉ chạy đến mục tiêu + 6 phút). Giờ danh sách hiện *số giờ lúc bắt đầu + thời gian đã chạy* (con số của Steam chỉ thắng khi nó cao hơn).
- **Bài kiểm thử:** 3 bài mới (`test_live_hours.py`), tổng cộng 348.

## [0.7.8] – 2026-12-19

### Đã thêm – Trình quản lý bản lưu
- **Bản lưu:** một nút mới trong Cài đặt liệt kê mọi game có bản lưu Steam Cloud trên PC này (tệp, kích thước, lần thay đổi cuối). Sao lưu các game đã chọn hoặc tất cả thành tệp ZIP vào một thư mục sao lưu tùy bạn, giữ N bản mới nhất cho mỗi game và khôi phục bất kỳ bản nào. Để mang bản lưu sang PC khác, hãy chép thư mục sao lưu, chọn nó ở bên đó rồi khôi phục. Cả hai ứng dụng dùng cùng định dạng ZIP.
- **Khôi phục an toàn:** trước mỗi lần khôi phục, các tệp hiện tại được sao lưu trước (những bản an toàn này không bao giờ bị dọn), tệp không có trong bản sao lưu được để yên, đường dẫn không an toàn trong ZIP bị từ chối, và ứng dụng cảnh báo khi Steam vẫn đang chạy.
- **Đã sửa:** nút *Mở* cạnh thư mục dữ liệu hiện chữ của nút dung lượng đĩa kể từ v0.7.6.
- **Bài kiểm thử:** 12 bài mới (`test_savegames.py`), tổng cộng 345.

## [0.7.7] – 2026-12-19

### Bảo mật – Điều khiển từ điện thoại được mã hóa
- **HTTPS với chứng chỉ của chính PC:** điều khiển từ điện thoại giờ chạy có mã hóa (TLS). Chương trình tự tạo chứng chỉ riêng ở lần khởi động đầu tiên; cả hai chương trình dùng chung nó (`remote_tls_cert.pem` cạnh `config.json`).
- **Ghim chứng chỉ:** mã QR mang theo dấu vân tay của chứng chỉ. Ứng dụng điện thoại chỉ chấp nhận đúng chứng chỉ đó, nên không ai trong cùng Wi-Fi có thể nghe lén hay giả làm PC của bạn. *Cài đặt → Điều khiển từ điện thoại* hiện dấu vân tay.
- **Chứng chỉ mới – bạn chọn:** *không bao giờ*, *mỗi lần khởi động chương trình* (mặc định) hoặc *mỗi X ngày/tuần*. Điện thoại đã ghép đôi tự nhận chứng chỉ mới, được bảo đảm bằng một bí mật từ mã QR – không cần quét lại.
- **Trình duyệt:** bản điều khiển trên web hiện cảnh báo một lần cho mỗi chứng chỉ (tự tạo, không do cơ quan chứng thực cấp); đó là điều bình thường. Có thể tắt mã hóa.
- **Bài kiểm thử:** 11 bài mới, tổng cộng 344.

## [0.7.6] – 2026-12-19

### Đã thêm – Dung lượng đĩa và game đã cài
- **Dung lượng đĩa & game đã cài:** một nút mới trong Cài đặt mở cửa sổ có mọi thư mục thư viện Steam (dung lượng trống và thanh mức đầy), mọi game đã cài xếp theo kích thước kèm ngày chơi cuối, một nút *Mở thư mục* và một nút *Gỡ trong Steam* (việc gỡ do Steam làm).
- **Đồ còn sót:** bộ nhớ đệm shader và tệp Workshop của các game không còn cài, cùng các bản tải dở bị bỏ rơi và thư mục tạm, kèm kích thước của chúng. Đồ sót được chọn chỉ vào thùng rác (Recycle Bin của Windows, Trash của macOS, thùng rác của Linux) – không bao giờ bị xóa vĩnh viễn, và không bao giờ là một thư mục game.
- **Bài kiểm thử:** 7 bài mới (`test_storage.py`), tổng cộng 333.

## [0.7.5] – 2026-12-19

### Đã thêm – Danh sách ước và báo giảm giá
- **Danh sách ước:** nút mới *Danh sách ước …* trên tab Free Packages hiện danh sách ước Steam của bạn với giá hôm nay, mức giảm và lúc mỗi đợt giảm giá kết thúc – giảm nhiều nhất trước. Nhấp đúp để mở trang cửa hàng.
- **Báo giảm giá:** đặt mức giảm tối thiểu (mặc định 50%) và/hoặc giới hạn giá cùng tần suất kiểm tra (giờ, 0 = tắt). Ưu đãi mới được ghi vào nhật ký một lần cho mỗi mức giá; khi đợt giảm giá kết thúc, game được quên đi, nên đợt sau lại được báo (`wishlist_alerts.json`). Hoạt động không cần đăng nhập Free Packages – danh sách ước phải công khai, hoặc phải nhập khóa Web API.
- **Bài kiểm thử:** 8 bài mới (`test_wishlist.py`), tổng cộng 326.

## [0.7.4] – 2026-12-19

### Đã thêm – Đổi nhiều key Steam cùng lúc
- **Đổi key:** nút mới *Đổi key …* trên tab Free Packages mở một cửa sổ. Dán bất kỳ văn bản nào (một email, một trang bundle, một danh sách) – ứng dụng tìm mọi key Steam trong đó và đổi chúng vào tài khoản của bạn lần lượt từng cái, cách nhau vài giây, bằng phiên đăng nhập của Free Packages.
- Mỗi key hiện kết quả của nó (đã đổi, đã sở hữu, không hợp lệ, đã dùng, thiếu game gốc, bị khóa khu vực …). Khi chạm giới hạn mỗi giờ của Steam, ứng dụng dừng lại và phần còn lại giữ trạng thái *đang đợi*. Tệp lịch sử `keys_redeemed.json` chỉ giữ key ở dạng rút gọn (`ABCDE-*****-*****`).
- **Bài kiểm thử:** 8 bài mới (`test_key_redeem.py`), tổng cộng 318.

## [0.7.3] – 2026-12-19

### Đã thêm – steamclient64.dll của chính Steam
- **Thư viện của chính Steam:** ngoài `steam_api64.dll` của một game, ứng dụng giờ có thể nói chuyện với Steam qua `steamclient64.dll` của chính ứng dụng Steam (như Steam Achievement Manager vẫn làm). Nó luôn khớp với phiên bản Steam của bạn và hoàn toàn không cần cài game nào.
- *Tự động* (mặc định) vẫn dùng `steam_api64.dll` của một game và chỉ chuyển sang thư viện của chính Steam khi không tìm thấy cái nào. *Luôn dùng của chính Steam* (Cài đặt) thì lần nào cũng dùng nó.
- **Bài kiểm thử:** 8 bài mới (`test_steamclient.py`), tổng cộng 310.

## [0.7.2] – 2026-12-19

### Đã thêm – Tạm dừng khi bạn tự chơi
- **Tạm dừng khi bạn tự chơi:** cứ 10 giây ứng dụng xem những ứng dụng Steam nào đang chạy (registry của Windows, registry.vdf trên Linux). Khi có một game đang chạy mà ứng dụng này không khởi động, Thời gian chơi, Thành tựu và việc gom thẻ tạm dừng – game của chúng dừng lại, và những game bị cắt ngang trở về đầu hàng đợi với thời gian đã chạy.
- Khi game của bạn đã đóng khoảng 20 giây, mọi thứ tự chạy tiếp. Các công cụ luôn chạy (Wallpaper Engine, SteamVR, gói redistributable, runtime của Linux) không được tính; thêm AppID khác dưới *Không tính là đang chơi*. Mặc định bật, có thể tắt trong Cài đặt.
- **Bài kiểm thử:** 8 bài mới (`test_play_detect.py`), tổng cộng 302.

## [0.7.1] – 2026-12-19

### Đã thêm – Gom thẻ bài
- **Gom thẻ bài:** nút mới *Thẻ bài* trong phần Thời gian chơi đọc trang huy hiệu của bạn trên steamcommunity.com (bằng phiên đăng nhập từ tab Free Packages) và liệt kê mọi game còn thẻ chưa rơi, ít thẻ nhất trước.
- *Bắt đầu gom* treo tới N game trong số này cùng lúc (mặc định 4), xem lại trang huy hiệu vài phút một lần (mặc định 20), dừng những game đã hết thẻ rơi và chạy các game tiếp theo cho đến khi không còn thẻ nào. Game bị loại trừ được bỏ ra; việc gom chia sẻ giới hạn 32 game của Steam với các chế độ khác.
- **Bài kiểm thử:** 10 bài mới (`test_card_farming.py`), tổng cộng 294.

## [0.7.0] – 2026-12-19

### Đã thêm – Dọn giấy phép miễn phí
- **Dọn giấy phép miễn phí:** nút mới *Dọn giấy phép miễn phí …* trong tab Free Packages liệt kê các giấy phép miễn phí trong tài khoản Steam của bạn mà Steam cho phép xóa – đúng danh sách như Steam › Tài khoản › Giấy phép – kèm tìm kiếm và bộ lọc *chỉ những cái ứng dụng này đã nhận*.
- Chọn dòng, xác nhận, và chúng được xóa từng cái một với quãng nghỉ ngắn. Không có gì tự bị xóa. Gói đã xóa không bị lượt chạy Free Packages hay lính canh nhận lại; lấy lại một gói chỉ được khi nó vẫn còn miễn phí.
- **Bài kiểm thử:** 6 bài mới (`test_license_cleanup.py`), tổng cộng 289.

## [0.6.9] – 2026-12-19

### Đã thêm – Lính canh cho quà tặng có thời hạn
- **Lính canh:** một hàng mới trong tab Free Packages cứ vài giờ lại hỏi Cửa hàng Steam (bao nhiêu giờ do bạn chọn, 0 = tắt) xem game trả phí nào đang giảm 100% – nhận là giữ luôn – và tự nhận những cái mới, chừng nào ứng dụng còn mở. Các tựa vốn chơi miễn phí được bỏ ra.
- Nó tôn trọng giới hạn kích hoạt của bạn, bỏ qua những gì bạn đã sở hữu, đã nhận hoặc đã bỏ qua, và chỉ báo phát hiện khi việc tự nhận đang tắt hoặc bạn chưa đăng nhập. *Kiểm tra ngay* chạy nó tức thì; hàng này hiện lần kiểm tra kế tiếp và lần gần nhất. Mặc định tắt; cả hai ứng dụng dùng chung tệp free_watch.json.
- **Bài kiểm thử:** 7 bài mới (`test_free_watch.py`), tổng cộng 283.

## [0.6.8] – 2026-12-19

### Đã thêm – Mở khóa thành tựu một cách tự nhiên
- **Mở khóa tự nhiên:** một công tắc mới trong cài đặt mở khóa các thành tựu phổ biến nhất trước – xếp theo số người chơi trên toàn thế giới đã có chúng – để hồ sơ của bạn đầy lên như của một người chơi thật thay vì theo thứ tự nội bộ của game.
- **Quãng nghỉ ngẫu nhiên:** cạnh *Cách nhau* giờ có thêm ô *đến*. Khi nó lớn hơn giá trị này, mỗi quãng nghỉ giữa hai thành tựu có độ dài ngẫu nhiên trong khoảng đó (ví dụ 5–30 phút). Bản xem trước và hộp xác nhận cũng nói rõ như vậy. Cả hai mặc định tắt; cách làm cũ giữ nguyên.
- **Bài kiểm thử:** 4 bài mới (`test_natural_unlock.py`), tổng cộng 276.

## [0.6.7] – 2026-12-19

### Đã thêm – Xem thành tựu của từng game (mở khóa hoặc khóa từng thành tựu)
- **Bấm chuột phải vào game → Xem thành tựu:** một cửa sổ liệt kê mọi thành tựu của game đó với trạng thái, mô tả, ngày bạn mở khóa và số người chơi trên toàn thế giới đã có. Kèm tìm kiếm và bộ lọc *Tất cả / Đã mở khóa / Đang khóa*. Văn bản hiện theo ngôn ngữ của ứng dụng Steam của bạn.
- **Mở khóa hoặc khóa lại đúng những gì bạn chọn** – có xác nhận, lưu trên Steam ngay lập tức. Khóa lại (như Steam Achievement Manager) cũng xóa luôn ngày mở khóa. Thành tựu được bảo vệ 🔒 (chỉ máy chủ của game mới đổi được) bị bỏ ra. Các lượt chạy tự động vẫn không bao giờ tự ý đụng tới thành tựu.
- **Cách hoạt động:** tiến trình phụ có hai chế độ mới, `--list-achievements` và `--unlock` / `--lock` kèm tên thành tựu; Steam hiện game là đang chạy trong vài giây khi nó đọc hoặc lưu.
- **Bài kiểm thử:** 8 bài mới (`test_achievement_view.py`), tổng cộng 272.

## [0.6.6] – 2026-12-19

### Đã thêm – Free Packages: chỉ quà tặng, demo tắt là tắt thật
- **Chỉ quà tặng (−100%):** một bộ lọc mới bỏ ra những game lúc nào cũng miễn phí (free to play) và chỉ giữ quà tặng có thời hạn – những thứ nhận một lần là của bạn mãi mãi. Ứng dụng hỏi Cửa hàng Steam ngay trước khi nhận (câu trả lời được lưu đệm một tuần trong `appdetails_cache.json`).
- **Demo tắt là tắt thật:** khi *Demo* bị tắt, những bản demo lọt qua tìm kiếm của Steam giờ được nhận ra nhờ chi tiết cửa hàng và cũng bị bỏ ra. Cả hai bộ lọc chỉ ẩn gói và không bao giờ được lưu là bỏ qua, nên tắt chúng đi thì mọi thứ trở lại.
- **Bài kiểm thử:** 5 bài mới (`test_cost_filter.py`), tổng cộng 264.

## [0.6.4] – 2026-12-19

### Bảo mật – Cookie đăng nhập Steam trong Windows Credential Manager
- **Không còn cookie ở dạng văn bản trần:** trên Windows, hai cookie Steam cho Free Packages (`sessionid`, `steamLoginSecure`) giờ nằm trong Windows Credential Manager (*Control Panel › Credential Manager › Windows Credentials*, mục `SteamIdleAutomation/FreePackagesCookies`), được mã hóa bằng đăng nhập Windows của bạn. `config.json` chỉ giữ các ô trống, nên thư mục dữ liệu được sao chép hay đồng bộ không còn mang theo phiên đăng nhập Steam của bạn.
- **Tự động chuyển:** cookie mà phiên bản cũ để lại trong `config.json` được chuyển sang đó ở lần khởi động tiếp theo và xóa khỏi tệp. Cả hai chương trình dùng chung mục này, nên đăng nhập một lần là đủ. Tắt *Lưu cookie* sẽ xóa nó. macOS và Linux tạm thời giữ cách làm cũ.
- **Bài kiểm thử:** 7 bài mới (`test_credstore.py`), tổng cộng 259.

## [0.6.3] – 2026-12-19

### Đã thêm – Thành tựu được bảo vệ và bảo vệ hoàn tiền
- **Thành tựu được bảo vệ sẽ bị bỏ qua:** một số thành tựu chỉ máy chủ của chính game mới trao được (Steam Achievement Manager gọi chúng là *protected*). Ứng dụng đọc chúng từ bộ nhớ đệm cục bộ của Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), không còn cố mở khóa chúng và tính một game là xong khi chỉ còn lại những thành tựu được bảo vệ. Danh sách hiện chúng là `🔒 n`.
- **Bảo vệ hoàn tiền:** Steam hoàn tiền một game trong vòng 14 ngày sau khi mua với chưa đến 2 giờ chơi. Game mà ứng dụng thấy lần đầu giờ được để yên cho đến khi qua 14 ngày hoặc đạt 2 giờ, nên việc treo không bao giờ ngốn mất cơ hội hoàn tiền của bạn. Ứng dụng nhớ lần đầu nó thấy từng game (`first_seen.json`, dùng chung cho cả hai chương trình); ở lần khởi động đầu tiên, mọi game đều được tính là cũ, nên không gì bị giữ lại. Giấy phép miễn phí không tính, và chạy một game bằng tay vẫn được. Cài đặt: *Bảo vệ hoàn tiền* (bật), số ngày và số giờ chỉnh được.
- **Bài kiểm thử:** 8 bài mới (`test_refund_protected.py`), tổng cộng 252.

## [0.6.2] – 2026-12-19

### Đã thêm – Free Packages: kiểm tra trước khi nhận
- **Game đã sở hữu lấy thẳng từ tài khoản Steam của bạn:** một yêu cầu gửi Steam (`/dynamicstore/userdata`) liệt kê mọi ứng dụng và gói bạn sở hữu, cộng danh sách ước và danh sách phớt lờ. Gói bạn đã có thậm chí không còn được thử. Cài đặt: *Đã sở hữu theo tài khoản Steam* (bật).
- **Kiểm tra trước:** trước khi nhận, ứng dụng hỏi Cửa hàng Steam xem gói có phải là DLC hay nhạc nền mà bạn không sở hữu game gốc, hoặc không có trang cửa hàng cho tài khoản của bạn (khóa khu vực, đã gỡ). Những gói đó bị bỏ qua ngay và được lưu kèm lý do, nên không tốn lần nào trong ~30 lần kích hoạt mỗi 90 phút. Câu trả lời được lưu đệm một tuần (`appdetails_cache.json`). Cài đặt: *Kiểm tra trước* (bật).
- **Bộ lọc mới:** *Bỏ qua game đã phớt lờ* (bật) và *Chỉ danh sách ước* (tắt). Chúng chỉ ẩn gói và không được lưu là bỏ qua, nên tắt chúng đi thì mọi thứ trở lại.
- **Bài kiểm thử:** 9 bài mới (`test_store_userdata.py`), tổng cộng 244.

## [0.6.1] – 2026-12-19

### Đã thêm – Bản portable cho Linux và macOS
- **AppImage cho Linux:** mỗi bản phát hành giờ có `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` và `…-linux-arm64-Portable.AppImage` – một tệp, `chmod +x`, nhấp đúp. Không có gì được cài; `.tar.gz` và `.deb` vẫn như trước.
- **ZIP portable cho macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` chứa cùng `SteamIdleAutomation.app` ký ad-hoc như trong `.dmg`, kèm một ghi chú ngắn *First Launch*. Giải nén, để ở đâu tùy thích, khởi động (lần đầu: bấm chuột phải → *Open*).
- **Thư mục dữ liệu cạnh AppImage:** AppImage chạy từ một thư mục tạm thay đổi ở mỗi lần khởi động. Chương trình giờ dùng thư mục chứa tệp `.AppImage` làm thư mục của chính nó, nên *Thư mục dữ liệu → Cạnh chương trình* và một `libsteam_api.so` đặt bên cạnh đều hoạt động.
- **Được kiểm tra trong mọi pull request:** một bước kiểm tra mới dựng và chạy thử nhanh AppImage (x86_64 + ARM64) và ZIP cho macOS. 4 bài kiểm thử mới (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Đã sửa – Free Packages: giới hạn thật của Steam và thông báo lỗi rõ ràng
- **Không còn vòng lặp đăng nhập lại:** HTTP 403 từ Steam giờ có nghĩa là *gói này bị chặn cho tài khoản của bạn* (khóa khu vực hoặc đã ngừng), không phải *đã đăng xuất*. Trước đây chỉ một gói như vậy (ví dụ SubID 105502) đã khiến ứng dụng gia hạn đăng nhập hàng nghìn lần. Một phanh khẩn cấp cũng dừng chuỗi bước sau 3 lần gia hạn phiên trong vòng 10 phút.
- **Giới hạn thật của Steam:** khoảng 30 giấy phép miễn phí mỗi 90 phút, không phải 50 mỗi giờ. Ứng dụng tự đếm số lần kích hoạt của mình (dùng chung cho cả hai chương trình) và tự tạm dừng trước khi Steam từ chối. Cài đặt: *Giới hạn Steam: số lần kích hoạt tối đa* và *mỗi (phút)*, 0 = tắt, chỉnh tự do. Bản cài mới bắt đầu với 30 / 90; bản đã cài giữ 50 / 60 cho đến khi bạn đổi.
- **Cả 84 mã kết quả của Steam:** mỗi câu trả lời trước hết được phân loại theo con số của nó (đã sở hữu, giới hạn, thiếu game gốc, không có sẵn, tạm thời, tài khoản), và cột ghi chú hiện thông báo của Steam bằng ngôn ngữ của ứng dụng – nguyên văn khi Steam gửi một trang lỗi. Gói cần game gốc hoặc bị khóa khu vực được bỏ qua ngay thay vì thử lại.
- **Nhật ký nhỏ hơn:** quá 10 MB, tệp nhật ký được đổi tên thành `.1` (giữ nhiều nhất 3 tệp cũ).
- **Giới hạn nhật ký theo ý bạn (tab Nhật ký):** chia nhật ký ở kích thước bất kỳ hoặc không bao giờ, giữ số phần cũ tùy ý (0 = tất cả, phần cũ nhất đi trước). Một gợi ý giải thích rằng nếu không chia thì không có gì tự động bị xóa và chỉ "Xóa tệp" mới giải phóng chỗ. "Xóa tệp" giờ cũng xóa các phần cũ; mức nhật ký đã chuyển từ Cài đặt sang tab Nhật ký.
- **Bài kiểm thử:** 21 bài mới (`test_claim_limits.py`), tổng cộng 231.

## [0.5.9] – 2026-12-18

### Đã thêm – ô tìm kiếm trong mọi cột
- **Tìm theo từng cột:** mỗi bảng giờ có một hàng ô tìm kiếm ngay ở tiêu đề cột – gõ vào *Tên*, *AppID*, *Thời gian chơi*, *Trạng thái* … và chỉ các dòng khớp ở lại. Nhiều ô phối hợp được với nhau.
- **Ngôn ngữ tìm kiếm tí hon:** văn bản thường (không phân biệt hoa thường và thứ tự từ), `!demo` ẩn các dòng khớp, `>20`, `<5`, `>=`, `<=`, `=` và `5..10` so sánh con số đầu tiên trong ô (giờ, %, thành tựu), `a | b` tìm một trong hai. *Esc* xóa trắng một ô; ô đang dùng được tô nổi.
- **Ở đâu:** bảng thư viện (⏱ Thời gian chơi / 🏆 Thành tựu) và bảng 🎁 Free Packages. Game đang chạy vẫn cập nhật khi có bộ lọc; cột *#* giữ vị trí trong danh sách đầy đủ.
- **Bài kiểm thử:** 10 bài mới (`test_column_filter.py`), tổng cộng 209.

## [0.5.8] – 2026-12-18

### Đã thêm – Bộ cài đặt gộp cho Windows
- **Một bộ cài đặt cho cả hai chương trình:** `SteamIdleAutomation-v…-Combo-Setup.exe` mới cài Python/Tkinter và Flutter/Dart trong một lần. Mỗi chương trình vẫn có tên, thư mục, mục menu Start, trình gỡ cài đặt và kiểm tra cập nhật riêng – bộ cài đặt gộp chỉ chạy hai bộ cài đặt thường lần lượt, trong im lặng.
- **Cũng là trình cập nhật:** khởi động lại lần nữa, nó cập nhật các chương trình đã cài, trong thư mục có sẵn và cho cùng (những) người dùng đó. Trang *Sẵn sàng* cho biết điều gì sẽ diễn ra, ví dụ *cập nhật 0.5.7 → 0.5.8* hoặc *cài mới*.
- **Chọn:** cả hai đều được đánh dấu; bỏ dấu cái bạn không muốn. Biểu tượng trên màn hình nền và *Khởi động sau khi cài* là tùy chọn.
- **Bộ cài đặt nào cũng là trình cập nhật:** bộ cài đặt Python/Tkinter và Flutter/Dart giờ nhận ra bản đã cài và chỉ hỏi những gì cần – không lặp lại các trang giấy phép, thư mục, menu Start hay tác vụ. Chúng giữ thư mục, lối tắt và kiểu cài đặt, đóng chương trình đang chạy và hiện *Cập nhật 0.5.7 → 0.5.8* trước khi cập nhật tại chỗ. Cài đặt và tiến độ được giữ.
- **Được kiểm tra trong mọi pull request:** một bài thử trên Windows dựng bộ cài đặt gộp với các bộ cài đặt thế thân, chạy hai lần (cài, cập nhật) và kiểm tra xem có hai chương trình riêng trong hai thư mục không.

## [0.5.7] – 2026-12-18

### Đã thêm – Điều khiển từ điện thoại
- **Điều khiển bằng điện thoại:** *Cài đặt → Điều khiển từ điện thoại*. Bật lên, quét mã QR, và trình duyệt của điện thoại hiện tổng quan: tiến độ, thời gian còn lại, game đang chạy và nút chạy/dừng cho ⏱ Thời gian chơi, 🏆 Thành tựu và 🎁 Free Packages.
- **Như một ứng dụng trên màn hình chính:** iPhone *Chia sẻ → Thêm vào MH chính*, Android *Cài đặt ứng dụng*. Diện mạo Steam tối, tiếng Anh và tiếng Đức.
- **Danh sách và từng game:** Thời gian chơi, Thành tựu và Free Packages có tìm kiếm và bộ lọc; chạy hoặc dừng một game bằng một cú chạm; đổi số game chạy song song; đọc nhật ký.
- **Thông báo:** lượt chạy đã bắt đầu, đã xong hoặc đã dừng, game đã đạt mục tiêu, đã thêm gói.
- **An toàn:** mặc định tắt. Mỗi yêu cầu cần mã ghép đôi 8 ký tự; 10 mã sai khóa địa chỉ đó một phút; *Mã mới* ngắt mọi điện thoại. Thành tựu chỉ bắt đầu sau khi xác nhận trên điện thoại. Khi ra ngoài: Tailscale.
- **Một điều khiển cho cả hai chương trình:** Python/Tkinter và Flutter/Dart phục vụ cùng một trang và cùng một API.
- **Sẵn sàng cho một ứng dụng gốc:** API có tài liệu, có phiên bản (`docs/REMOTE_API.md`) với danh sách khả năng, luồng sự kiện cho thông báo đẩy và định dạng QR mà một ứng dụng đọc được.
- **Bài kiểm thử:** 13 bài mới (`test_remote_server.py`), tổng cộng 191.

## [0.5.6] – 2026-12-18

### Đã sửa – Một danh sách theo thứ tự chạy, và tab trạng thái cho Thành tựu
- **Không còn game ẩn mình lúc khởi động:** với thời gian chơi mục tiêu, chỉ số giờ thật của Steam quyết định cái gì đã xong. Game được ghi trong `done.json` từ lượt chạy trước hiện là còn lại nhưng bị lặng lẽ bỏ qua lúc bắt đầu (ví dụ 30 game ở mức 25.x trên 26 h).
- **Một danh sách, làm từ trên xuống dưới:** trong ⏱ Thời gian chơi, game đang chạy, đang đợi và còn lại nằm chung một danh sách theo thứ tự đã chọn. Game đang chạy không còn nhảy vào một khối trên cùng; nó đứng đúng chỗ mà số giờ đặt nó và leo lên trực tiếp.
- **Tab Thành tựu:** *Tất cả / Còn lại / Xong / Đã kiểm tra – được bảo vệ / Bỏ qua* phía trên bảng, giống các tab của Free Packages. Chúng thay cho cửa sổ *Hiện danh sách* riêng.
- **Free Packages:** liên kết *Bỏ qua* mở tab *Bỏ qua* thay vì một cửa sổ riêng; *Thử lại mục bị từ chối* nằm cạnh các tab.
- **Bài kiểm thử:** tổng cộng 178.

## [0.5.5] – 2026-12-18

### Đã thêm & đã sửa – Thứ tự cho Thời gian chơi và việc dừng đáng tin ở mục tiêu
- **Thứ tự cho ⏱ Thời gian chơi:** ô *Thứ tự* mới phía trên bảng: *ít thời gian còn lại nhất trước* (mặc định – game gần mục tiêu nhất chạy trước), *nhiều thời gian còn lại nhất trước*, *tên A → Z / Z → A* và *ngẫu nhiên* (kèm *Xáo lại*). Nó sắp xếp bảng và hàng đợi chạy theo cùng một cách và được lưu là `playtime_order`.
- **Game đang đợi hiện theo thứ tự chạy thật:** bảng từng liệt kê chúng theo tên, nên các game tiếp theo trông như ngẫu nhiên. Game sẽ chạy kế tiếp giờ luôn ở trên cùng.
- **Game mới giữ thứ tự:** game được tìm thấy khi tự động làm mới sẽ chen vào thứ tự đã chọn thay vì bị thêm vào cuối.
- **Không bao giờ vượt mục tiêu:** game đang đợi nhận thời gian chơi mới ở mỗi lần làm mới, nên game đã được chơi thêm ở nơi khác không bị chạy lại với thời gian còn lại cũ, quá dài. Game đã đạt mục tiêu bị loại ra và không bao giờ được chạy.
- **Bài kiểm thử:** 12 bài mới (`test_playtime_order.py`), tổng cộng 175.

## [0.5.4] – 2026-12-18

### Đã sửa – cả thư viện lại được tìm thấy (hơn 1.500 tựa thay vì ~600)
- **Định dạng bộ nhớ đệm Steam mới:** các bản Steam gần đây không còn giữ danh sách ứng dụng cục bộ trong một tệp (`appcache/appinfo.vdf`) mà trong 256 tệp nhỏ (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Ứng dụng không biết định dạng này, không tìm thấy tựa cục bộ nào và chỉ hiện những gì Steam Web API trả về (khoảng 600 game đã sở hữu và đã chơi). Giấy phép miễn phí, game chơi miễn phí chưa chơi, công cụ và phần mềm từ ứng dụng Steam trên máy đã trở lại.
- Các bản Steam cũ hơn với một tệp duy nhất vẫn hoạt động.
- **Bài kiểm thử:** 2 bài mới, tổng cộng 163.

## [0.5.3] – 2026-12-18

### Đã thêm – chương trình riêng với tên riêng, nhật ký thay đổi và kiểm tra cập nhật riêng
- **Tên rõ ràng ở mọi nơi:** tiêu đề cửa sổ, *Apps & Features* của Windows, menu Start và lối tắt trên màn hình nền giờ ghi *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Lối tắt cũ tên *(Python)* được thay khi cập nhật.
- **Nhật ký thay đổi riêng:** chính là tệp này. Chương trình Flutter/Dart có tệp của mình (`CHANGELOG-Flutter.md`).
- **Kiểm tra cập nhật:** khi khởi động, ứng dụng tìm bản phát hành mới hơn và chỉ hiện các thay đổi của chương trình này. *Cập nhật ngay* tải và chạy bộ cài đặt của chính nó; bản portable mở trang tải xuống. Cài đặt: *Kiểm tra phiên bản mới hơn khi khởi động* và *Tìm bản cập nhật ngay*.
- **Tên tệp mới:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Bài kiểm thử:** 7 bài mới (`test_updater.py`), tổng cộng 161.

## [0.5.2] – 2026-12-16

### Đã sửa – gói Windows sạch sẽ, số thành tựu thật và số phiên bản đúng
- **Python và Flutter không còn ghi đè lên nhau:** cả hai bộ cài đặt Windows dùng cùng AppId, thư mục và tên lối tắt, nên cài cái này thì thay mất cái kia và lối tắt có thể mở nhầm ứng dụng. Bản Python giờ có AppId, thư mục và lối tắt riêng *Steam Idle Automation (Python)*; bản Flutter được cài dưới tên *Steam Idle Automation (Flutter)* và xóa đồ sót cũ của Python khỏi thư mục của nó.
- **Tên tệp rõ ràng:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` và `…-Python-Portable.exe`.
- **Số thành tựu được tải cho cả thư viện:** ứng dụng Flutter hỏi Steam mỗi game một lần (khoảng 1.800 yêu cầu cùng lúc); Steam hãm phần lớn trong số đó, và những game ấy cứ ở trạng thái *còn lại (?)*. Giờ nó hỏi 100 game mỗi yêu cầu như ứng dụng Python, thử lại các yêu cầu bị hãm với quãng chờ tăng dần, và game không có thành tựu (máy chủ chuyên dụng, công cụ) được nhận ra đúng như vậy.
- **Phiên bản đúng ở mọi nơi:** tiêu đề cửa sổ và thanh bên hiện cố định *v2.2* / *v2.3*; giờ phiên bản đến từ một hằng số duy nhất.
- **Bài kiểm thử:** 2 bài Flutter mới (`ach_counts_test.dart`), tổng cộng 43.

## [0.5.0] – 2026-12-15

### Đã thêm – Ứng dụng Python: thứ tự danh sách, tab trạng thái và ô nhấp được cho Free Packages
- **Thứ tự danh sách** với cùng 8 lựa chọn như ứng dụng Flutter: thành tựu (nhiều/ít nhất trước), tên A–Z / Z–A, AppID (mới/cũ nhất trước), trạng thái và ngẫu nhiên. Nó chỉ sắp xếp lại những gì đã tải – không quét lại cửa hàng.
- **Tab trạng thái** phía trên bảng Free Packages: *Tất cả*, *Còn lại*, *Đã thêm* và *Bỏ qua*, mỗi tab kèm số lượng của nó.
- **Ô nhấp được:** *Kết quả khớp* hiện tất cả, *Đã thêm* nhảy tới những mục đã thêm, *Thời gian còn lại* tới những mục còn lại.
- **Thứ tự quét cửa hàng riêng** (mức liên quan, mới nhất, đánh giá tốt nhất) được lưu là `free_store_sort_by`. Cài đặt cũ tự chuyển sang, nên cả hai ứng dụng giờ đọc `free_sort_by` theo cùng một cách (thứ tự danh sách).
- **Khi lưu, cài đặt của ứng dụng kia được giữ:** ứng dụng Python không còn đánh rơi các khóa mà chỉ ứng dụng Flutter biết khi nó lưu `config.json`.
- **Bài kiểm thử:** 8 bài mới (`test_free_view.py`), tổng cộng 154 bài Python.

## [0.4.1] – 2026-12-14

### Đã sửa
- **Nút đóng của cửa sổ phóng to bấm xuyên qua trên Windows 10/11 với HiDPI & nhiều màn hình (`src/steam_idle/app.py`):**
  - Đã bật **Per-Monitor V2 DPI Awareness** gốc của Windows (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` có phương án dự phòng) trước khi tạo `tk.Tk()`, đồng thời co giãn kích thước cửa sổ & chiều cao dòng của bảng gọn gàng qua `get_ui_scale()`. Điều này loại bỏ sai lệch vị trí bấm của Windows 10/11 khi các màn hình có DPI khác nhau, lúc mà bấm nút **X** ở góc trên bên phải của cửa sổ phóng to có thể xuyên qua và đóng luôn cửa sổ phóng to phía sau (ví dụ trình duyệt), đồng thời giúp giao diện sắc nét trên màn hình 4K/HiDPI.
  - Đã thêm chốt chặn gọi lặp (`_closing`) và `root.destroy()` trễ 50 ms trong `on_close()`, để Windows luôn hoàn tất chuỗi sự kiện `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` trên cửa sổ của chúng tôi trước khi gỡ nó khỏi màn hình.

## [0.4.0] – 2026-12-14

### Đã thêm & cải thiện
- **Đẩy trực tiếp theo thời gian thực từ Free Packages → Thời gian chơi & Thành tựu (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Mọi gói được luồng **🎁 Free Packages** nhận thành công — dù từ chuỗi bước theo lô liên tục, từ lần thăm dò mở sớm trong thời gian chờ, hay từ việc nhận một gói bằng chuột phải — giờ được đẩy **ngay lập tức theo thời gian thực (0 ms)** thẳng vào `self.games` và cả hai bảng tổng quan **⏱ Thời gian chơi** và **🏆 Thành tựu**, các bộ đếm và ETA (kể cả khi Thời gian chơi/Thành tựu đang nghỉ, không cần đợi tải lại bằng tay hay bộ nhớ đệm Web API của Steam).
  - Các bộ lập lịch **⏱ Thời gian chơi** và **🏆 Thành tựu** đang chạy nhận game vừa có thẳng vào hàng đợi trực tiếp của mình (tôn trọng thứ tự Thành tựu đang chọn); bộ lập lịch đang nghỉ ở **⏸ Chờ sẵn** tự thức dậy sau một khoảng trễ ngắn 2,5 giây cho giấy phép ổn định, để ứng dụng Steam trên máy đã ghi nhận giấy phép mới trước `SteamAPI_Init`.
  - `_merge_live_library()` giữ các game vừa được đẩy vào theo thời gian thực qua những câu trả lời chậm chân của Steam Web API, nên game mới nhận không bao giờ chớp tắt, và các lượt nhập chỉ có SubID tự động hẹn một lần đối chiếu thư viện trong nền.

## [0.3.9] – 2026-12-14

### Đã thêm & cải thiện
- **Thanh tiêu đề tối trên Windows 10/11, vẫn tối khi mất tiêu điểm (`src/steam_idle/app.py`):**
  - Đã áp dụng các thuộc tính DWM gốc của Windows (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) cho cửa sổ chính và mọi hộp thoại (`tk.Toplevel`), xóa bỏ thanh trên cùng trắng chói khi cửa sổ mất tiêu điểm.
- **Lựa chọn trong danh sách thả xuống sạch sẽ, không còn vệt xanh dính lại (`src/steam_idle/app.py`):**
  - Đã chỉnh `selectbackground` / `selectforeground` của `TCombobox` cho khớp với giao diện ô tối và tự động bỏ chọn văn bản sau `<<ComboboxSelected>>` ở mọi danh sách thả xuống (thứ tự Thành tựu, sắp xếp Free Packages, Cài đặt, mức gỡ lỗi, v.v.).
- **Chạy & nhận từng mục bằng chuột phải ở cả 3 chế độ (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Thời gian chơi:** Bấm chuột phải vào game bất kỳ → **▶ Treo game này ngay** (bắt đầu một lượt chạy chỉ cho game đó, hoặc đưa nó lên tận đầu hàng đợi thời gian chơi đang chạy qua `enqueue_games(..., front=True)`).
  - **🏆 Thành tựu:** Bấm chuột phải vào game bất kỳ → **🏆 Mở khóa thành tựu của game này ngay** (bắt đầu tức thì hoặc đưa lên đầu hàng đợi thành tựu đang chạy).
  - **🎁 Free Packages:** Bấm chuột phải vào gói bất kỳ → **➕ Nhận gói này ngay** (tra SubID nếu cần, nhận thẳng trong nền, cập nhật bảng trực tiếp & `claimed_free.json`, và đánh thức Thời gian chơi/Thành tựu đang chạy).

## [0.3.8] – 2026-12-14

### Đã thêm – Bản phát hành đa nền tảng ổn định đầu tiên (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Hỗ trợ đầy đủ macOS Apple Silicon (ARM64) & Linux (x86_64 + ARM64):**
  - **Tìm Steamworks trên mọi nền tảng (`src/steam_idle/steamworks.py`):** Tự động tìm và xác thực các thư viện Steamworks gốc khớp với hệ điều hành & kiến trúc CPU của máy — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (đi sâu gọn gàng vào các cây `.app` & Unity `.bundle`), và **Linux** ELF64 (`x86_64` & `aarch64`) `libsteam_api.so`.
  - **Thư mục Steam, cấu hình & dọn dẹp trên mọi nền tảng (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Tự nhận ra Steam trên **macOS** (`~/Library/Application Support/Steam`) và **Linux** (bản gốc `~/.steam/steam`, `~/.local/share/Steam`, cùng các bản cài **Flatpak** và **Snap**).
    - Đường dẫn cấu hình gốc của hệ điều hành (`~/Library/Application Support/Steam Idle Automation` trên macOS, `$XDG_CONFIG_HOME/steam-idle-automation` trên Linux, macOS `.app` có tính đến bundle `app_dir()`).
    - Nhận ra ứng dụng Steam trên mọi nền tảng (`pgrep`) và **Khởi động lại Steam** nhẹ nhàng trên macOS (`Steam.app`) và Linux (bản gốc & Flatpak).
    - Mở rộng việc tìm Mini-Browser Chromium/Chrome/Edge/Brave/Vivaldi trên macOS & Linux và dọn hồ sơ cũ an toàn theo POSIX.
  - **Trau chuốt giao diện Tkinter trên macOS & Linux (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Chuột phải gốc của macOS (`<Button-2>` và `Ctrl+Click`), cuộn trackpad mượt trên macOS & cuộn con lăn `<Button-4>`/`<Button-5>` của Linux X11 ở mọi nơi, phông chữ hợp với hệ điều hành, biểu tượng cửa sổ PNG (`root.iconphoto`), thông báo `dll_missing` trung lập về nền tảng, và trình khởi chạy từ mã nguồn `start.sh` chạy được ngay.
- **Đóng gói đa nền tảng tự động & CI trên 4 hệ điều hành (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Trình tạo biểu tượng chỉ dùng thư viện chuẩn, tạo ra `assets/icon.ico`, `assets/icon.png` (256×256) và `assets/icon.icns` của Apple (16–512 px).
  - Mỗi bản phát hành giờ dựng, chạy thử nhanh và phát hành **8 tệp** trên 4 máy chạy GitHub Actions gốc (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` & `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (gói `.app` ký ad-hoc + liên kết tới `Applications` + ghi chú cho lần khởi động đầu)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (portable + `install.sh` / `uninstall.sh` / `.desktop`) & `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (portable + `install.sh` / `uninstall.sh` / `.desktop`) & `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP mã nguồn & gói GHCR:** `steam-idle-automation-0.3.8.zip` & `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Đã sửa
- **Bảng Thành tựu & hàng đợi chạy giờ khớp 1:1 (không nhảy khi bấm Chạy) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Trước đây, những game đã nằm trong `achievements_done.json` nhưng vẫn còn thành tựu do máy chủ bảo vệ / thuộc DLC (ví dụ `244 / 1001`) vẫn hiện là **`○ open`** ở đầu bảng **🏆 Thành tựu** trước khi bấm Chạy — rồi bị bỏ qua khi bấm Chạy, khiến cả danh sách nhảy sang một nhóm game hoàn toàn khác và nhảy ngược lại khi Dừng.
  - Các tựa đã xử lý đó giờ có trạng thái rõ ràng riêng **`✔ checked (protected)`** (`ROW_CHECKED`) ngay dưới các tựa thật sự còn lại, nên những dòng còn lại hiện trước khi Chạy khớp 1:1 với `select_achievement_games()` (đúng thứ tự đã chọn) và không bao giờ nhảy khi chạy hoặc dừng, còn thẻ số **Xong** khớp đúng số còn lại.
- **Menu chuột phải trong bảng tổng quan (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Bấm chuột phải vào game **`✔ checked (protected)`** / **`✔ done`** bất kỳ trong **🏆 Thành tựu** sẽ có **↻ Kiểm tra lại thành tựu** (xóa nó khỏi `achievements_done.json` và đưa thẳng vào hàng đợi nếu Thành tựu đang chạy), cùng với **🌐 Mở trang cửa hàng Steam** và **📋 Chép AppID**.

## [0.3.6] – 2026-12-14

### Đã thêm
- **Thứ tự mở khóa & hiển thị Thành tựu đặt được (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Danh sách thả xuống **Thứ tự** mới ngay phía trên bảng **🏆 Thành tựu** (và đồng bộ trong **Cài đặt → Phần phụ**), lưu là `achievements_order` trong `config.json`, hỗ trợ **7 kiểu sắp xếp**:
    - **📈 Tiến độ (gần 100% nhất)** *(mặc định)*
    - **🏆 Nhiều thành tựu nhất trước (cao → thấp)** — từ game có tổng số cúp cao nhất xuống ít nhất
    - **🏆 Ít thành tựu nhất trước (thấp → cao)**
    - **🎯 Nhiều thành tựu còn lại nhất trước**
    - **🔤 Tên (A → Z)** và **🔤 Tên (Z → A)**
    - **🎲 Ngẫu nhiên** — ổn định qua các lần làm mới, có nút **🔀 Xáo lại** riêng tạo thứ tự ngẫu nhiên mới khi bấm
  - **Sắp xếp lại hàng đợi trực tiếp & đồng bộ chính xác với bảng:** Đổi thứ tự (hoặc bấm **🔀 Xáo lại**) cập nhật ngay bảng tổng quan, hộp thoại xem trước hàng đợi và mọi hàng đợi Thành tựu **đang chạy** (`Scheduler.reorder_pending`) mà không làm gián đoạn game đang chạy; game mới nhận/mới tìm thấy tự chen vào thứ tự đã chọn, và các dòng đang đợi hiện đúng theo thứ tự thực hiện.

## [0.3.5] – 2026-12-14

### Đã sửa
- **Lần thăm dò ngẫu nhiên và thăm dò thời gian chờ thất bại trở về hạng cũ ngay (không còn dòng xanh lá kẹt lại) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Trước đây, các lần thăm dò ngẫu nhiên trong `run_deep_sanity_probe()` phát ra `CLAIM_CLAIMING` (ghim gói ở đầu danh sách **🎁 Free Packages** bằng màu xanh lá) và không bao giờ đặt lại khi thăm dò thất bại, khiến các gói bị từ chối chất đống vĩnh viễn ở đầu danh sách qua các chu kỳ chờ.
  - Các lần thăm dò ngẫu nhiên thất bại (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) và các lần thăm dò thời gian chờ thất bại trong nền từ sâu trong danh mục giờ phát ra ngay `"waiting"`, đưa từng gói bị từ chối trở về đúng hạng ban đầu của nó (`○ Waiting`) mà không ghim lên đầu.
  - Đã loại bỏ tình huống tranh chấp giữa tiến trình phụ và giao diện trong `_upsert_free_row(..., update_state=False)`, để một lần vẽ `CLAIM_CLAIMING` đang xếp hàng không bao giờ ghi đè được trạng thái mà tiến trình phụ đã đặt lại thành `"waiting"`, và xóa mọi trạng thái `CLAIM_CHECKING` / `CLAIM_CLAIMING` còn vương lại khi chạy lại sau thời gian chờ hoặc khi dừng chuỗi bước.
- **Màu trạng thái rõ ràng hơn trong bảng Free Packages (`src/steam_idle/app.py`):**
  - **Hổ phách ấm (`#f0b429`)** giờ dùng cho các yêu cầu đang gửi đi (`⏳ Checking…` / `▶ Adding…`), còn **xanh lá (`#a4d007`)** chỉ dành riêng cho gói **thật sự đã được thêm** (`✔ Added`) — nhờ vậy các lần thăm dò dở dang không còn trông như gói đã thêm.

## [0.3.4] – 2026-12-14

### Cải thiện
- **Thăm dò ngẫu nhiên khắp danh mục để đối phó với cụm từ 3 gói miễn phí bị chặn trở lên (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Trước khi bước vào thời gian chờ 50/giờ sau 3 lần Steam từ chối liên tiếp (`HTTP 500`), trình nhận giờ thử tới **2 gói ngẫu nhiên mới** lấy từ **toàn bộ** danh mục còn lại (mỗi lần chọn một gói ngẫu nhiên mới tinh, không bao giờ lặp lại mục đã thử).
  - Nếu một gói ngẫu nhiên thành công (`CLAIM_OK`), thì đã chứng minh 100% rằng Steam **không** trong thời gian chờ: cả 3 lần thất bại liên tiếp lập tức được cộng vào giới hạn tự bỏ qua 3× của chúng và việc nhận tiếp tục mà không có thời gian chờ giả — kể cả khi 3, 10 hay nhiều gói bị khóa khu vực / giới hạn độ tuổi nằm sát nhau ở tận đầu danh mục (và kể cả khi lần thăm dò ngẫu nhiên số 1 xui xẻo trúng thêm một mục bị chặn!).
  - Các lần tự thăm dò thời gian chờ cũng lấy mẫu ngẫu nhiên khắp danh mục đang đợi, để không cụm nào ở phía đầu có thể cản việc phát hiện sớm lúc hết thời gian chờ.
- **Tóm tắt cài đặt trong `debug_log.py` gọn hơn:** Đã tinh chỉnh biểu thức chính quy che `sessionid=` / `steamLoginSecure=`, để các chỗ giữ chỗ đã được làm sạch như `free_sessionid=<set len=24>` không bị viết lại hai lần mà mọi giá trị đăng nhập thật vẫn được che.

## [0.3.3] – 2026-12-14

### Đã thêm
- **Menu chuột phải để bỏ qua bằng tay trong Free Packages (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Bấm chuột phải vào dòng bất kỳ trong **🎁 Free Packages** sẽ chọn nó ngay và mở menu tối theo phong cách Steam với **⏭ Bỏ qua gói** (hoặc **↻ Hủy bỏ qua** nếu đã bỏ qua), **🌐 Mở trang cửa hàng Steam** và **📋 Chép AppID / SubID**.
  - **Có tác dụng ngay cả khi đang trong thời gian chờ:** Một lớp phủ trực tiếp an toàn giữa các luồng đồng bộ việc bỏ qua bằng tay thẳng vào chuỗi bước Free Packages / vòng thăm dò đang chạy, nên gói bị kẹt được bỏ qua ngay ở lần thăm dò tiếp theo mà không cần dừng hay chạy lại.
  - **Nhóm riêng „👤 Bỏ qua bằng tay“ (`SKIP_CAT_MANUAL`):** Được lưu trong `claimed_free.json`, hiện chính xác là *Bỏ qua – Bỏ qua bằng tay* trong bảng chính (cả sau khi khởi động lại), và được liệt kê dưới nhóm & bộ lọc có màu riêng trong hộp thoại chi tiết nhấp được **`X skipped ↗`** (kèm **↻ Thử lại mục đã chọn** bằng một cú nhấp).

## [0.3.2] – 2026-12-14

### Cải thiện
- **Thanh cuộn luôn hiện, to hơn, tương phản cao cho danh mục khổng lồ (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Kích thước tay nắm tối thiểu 10% (`MIN_THUMB_FRACTION = 0.10`):** Ngay cả với 25.000 đến hơn 100.000 dòng trong **🎁 Free Packages**, tay nắm kéo của thanh cuộn vẫn đủ to (cao ~35–45 px) thay vì co lại thành một lát mỏng 1–2 px phải soi kính hiển vi, trong khi vẫn ánh xạ tuyến tính cả danh sách từ dòng số 1 đến dòng cuối cùng.
  - **Kiểu dáng cố định, rộng hơn (~19 px), tương phản cao:** Tay nắm xanh thép (`#5a84ab` với 3 đường gân, sáng lên thành `#7cc7f4` / `#66c0f4` khi rê chuột/kéo) trên rãnh tối `#12161d` — không bao giờ chìm vào nền hay tự ẩn.
  - **Bố cục không bị cắt ở mọi nơi:** Thanh cuộn dọc được xếp trước (`side="right"`) trong `VirtualTable`, Cài đặt, hộp thoại bỏ qua, các hộp thoại hàng đợi, và thanh cuộn tự ẩn của `ScrolledText` trong tab Nhật ký được thay bằng cùng `ttk.Scrollbar` cố định đó.

## [0.3.1] – 2026-12-14

### Đã thêm
- **Tự bỏ qua gói miễn phí không nhận được / bị khóa khu vực sau 3 lần từ chối đã xác nhận (`src/steam_idle/freepackages.py`):**
  - Nếu một gói miễn phí riêng lẻ thất bại với lỗi Steam (ví dụ `HTTP 500` do giới hạn khu vực, giới hạn độ tuổi hoặc giấy phép hỏng) **3 lần** (đặt được qua `Auto-skip after failures`, `0 = off` trong **Cài đặt → Free Packages**), nó được tự động bỏ qua và lưu vào `claimed_free.json`, để không còn chắn đầu hàng đợi.
  - **An toàn 100% với thời gian chờ:** Số lần từ chối **chỉ** được cộng khi một lần nhận sau đó trong cùng lượt chạy thành công (`CLAIM_OK`), tức là chứng minh Steam không trong thời gian chờ 50/giờ — các gói tốt cùng bị từ chối trong một thời gian chờ thật không bao giờ bị bỏ qua oan. Các lần thử lại sau một lần thất bại được xen kẽ an toàn với những gói hoạt động tốt, và các lần thăm dò xoay vòng qua các mục từng thất bại, để không gói hỏng nào cản được việc phát hiện sớm lúc hết thời gian chờ.
- **Hộp thoại chi tiết „Bỏ qua ↗“ nhấp được dưới „Đã thêm“ (`src/steam_idle/app.py`):**
  - Nhấp vào **`X skipped ↗`** ngay dưới thẻ **Đã thêm** trong **🎁 Free Packages** mở một bản tổng quan tìm kiếm được, lọc được theo nhóm, liệt kê **mọi** gói đã bỏ qua kèm AppID/SubID, nhóm (**✖ Bị từ chối (3×)**, **🔒 Cần game gốc**, **– Không có SubID miễn phí**, **● Đã có sẵn**), lý do chính xác và thời điểm.
  - Bao gồm **nhấp đúp / `Enter`** để mở trang cửa hàng Steam của gói, cùng các nút một cú nhấp **↻ Thử lại mục đã chọn** và **↻ Thử lại mọi mục bị từ chối**.

## [0.3.0] – 2026-12-14

### Đã thêm
- **Nhật ký gỡ lỗi liên tục, đặt được (`src/steam_idle/debug_log.py`):**
  - **Ba mức nhật ký** chọn được trong **Cài đặt → Phần phụ** và ngay trên thanh công cụ của tab **📜 Nhật ký** (có tác dụng ngay và được giữ trong `config.json`):
    - **Tắt (`off`):** Không ghi gì xuống đĩa cả (không tạo tệp nhật ký nào).
    - **Chỉ điều quan trọng (`important`, mặc định):** Ghi lại lúc bắt đầu/kết thúc phiên, thay đổi cài đặt/nơi lưu, các lần tải thư viện, chạy/dừng/chờ sẵn/tóm tắt, cảnh báo, lỗi và các ngoại lệ không được bắt.
    - **Tất cả (`all`):** Dấu vết chẩn đoán đầy đủ qua mọi hệ thống con (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` HTTP cửa hàng/thử lại/429/SubID/nhận/thăm dò thời gian chờ, `cleanup`, móc ngoại lệ `crash`/`tk`).
  - **Một tệp liên tục duy nhất, ngắt phiên bằng dòng trống:** Mọi nhật ký được nối liên tục vào `steam_idle.log` (không bao giờ bị ghi đè khi khởi động lại); mỗi lần khởi động mới chèn **3 dòng trống** và một biểu ngữ phiên rõ ràng (phiên bản, PID, hệ điều hành, Python, mức, thư mục dữ liệu).
  - **Tự động che bí mật:** Khóa Steam Web API, `sessionid`, `steamLoginSecure` và token Steam thô luôn được tẩy (`<REDACTED>`) trước khi ghi xuống đĩa hoặc hiện trong giao diện.
  - **Thanh công cụ tab 📜 Nhật ký được nâng cấp:** Bộ chuyển mức trực tiếp, ô tùy chọn **Hiện chi tiết gỡ lỗi ở đây** (để xem dấu vết `[DEBUG/...]` ngay trong cửa sổ), hiển thị trực tiếp đường dẫn & kích thước tệp, cùng các nút một cú nhấp **📄 Mở tệp nhật ký**, **📂 Mở thư mục**, **🧹 Xóa cửa sổ** và **🗑 Xóa tệp**.

## [0.2.9] – 2026-12-14

### Đã sửa
- **Lấy cookie khi đăng nhập bằng Mini-Browser trên Windows 11 với Microsoft Edge (`src/steam_idle/steam_login.py`):**
  - Trên Windows 11, bộ khởi chạy lại của lớp tương thích trong Edge sinh ra một tiến trình con (`--edge-skip-compat-layer-relaunch`) và kết thúc PID khởi chạy ban đầu sau ~0,3 giây, khiến `capture_steam_login()` báo "đã hủy" trong khi cửa sổ đăng nhập vẫn mở, và không bao giờ lấy được cookie sau khi đăng nhập.
  - Giờ truyền thêm `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` và `--no-service-autorun`, theo dõi Mini-Browser còn sống hay không qua CDP (`/json/list` & WebSocket) thay vì tin vào PID khởi chạy, đóng phiên bản cô lập nhẹ nhàng qua CDP `Browser.close` (không để lại tiến trình mồ côi nào và ghi cookie sạch sẽ), xóa mọi khóa `steam_login_profile` cũ trước khi khởi chạy, và mở trang chủ Cửa hàng Steam thông thường thay vì `/account/licenses/` trước khi tự đóng.

## [0.2.8] – 2026-12-14

### Đã thêm
- **Đăng nhập bằng Mini-Browser Steam tích hợp & tự gia hạn phiên mỗi 24 giờ (`src/steam_idle/steam_login.py`):**
  - **Nút `🌐 Steam Login` một cú nhấp** ngay trong **🎁 Free Packages** và dưới **Cài đặt → Free Packages** – không còn phải tự tay đào `sessionid` và `steamLoginSecure` trong DevTools của trình duyệt (F12)!
  - Mở một cửa sổ Mini-Browser gọn gàng không viền (dùng Microsoft Edge có sẵn trong Windows, hoặc Chrome/Brave) thẳng tới trang chính thức `store.steampowered.com/login/` của Valve với một hồ sơ cô lập (`Documents\Steam Idle Automation\steam_login_profile`). Dùng được với mật khẩu, Steam Guard và mã QR của Steam Mobile; tự động lấy & xác minh cả hai cookie qua CDP chỉ trên localhost rồi tự đóng Mini-Browser.
  - **Tự động gia hạn cookie 24 giờ qua đêm:** Khi bạn đánh dấu ô *"Remember me"* của Steam một lần trong Mini-Browser, chuỗi bước Free Packages tự lặng lẽ gia hạn các token `steamLoginSecure` 24 giờ đã hết hạn trong nền (`--headless=new`) và chạy 24/7 không gián đoạn. Có thêm nút **✖ Xóa hồ sơ đăng nhập** trong Cài đặt để đăng xuất sạch sẽ bất cứ lúc nào.

## [0.2.7] – 2026-12-14

### Đã thêm
- **Tô nổi cả dòng khi chọn & nhấp đúp để mở Cửa hàng Steam ở mọi bảng tổng quan (`VirtualTable`):**
  - Nhấp vào dòng bất kỳ trong **🎁 Free Packages**, **⏱ Thời gian chơi** hoặc **🏆 Thành tựu** sẽ tô nổi cả dòng từ trái sang phải (`#2e5c8a`) và giữ lựa chọn dính chặt vào đúng game đó, kể cả khi cuộn hay sắp xếp lại trực tiếp.
  - Nhấp đúp vào một dòng (hoặc bấm `Enter`) mở trang Cửa hàng Steam của game hoặc gói ngay trong trình duyệt của bạn (`store.steampowered.com/app/<appid>/` hoặc `/sub/<subid>/`).

### Đã sửa
- **Lỗi sập `UnicodeEncodeError: 'charmap'` của tiến trình phụ trong `.exe` đóng gói (`entry.py` & `worker.py`):** Đã buộc dùng UTF-8 với `errors="replace"` cho `stdout`/`stderr`, thêm bộ đệm UTF-8 dự phòng trong `say()`, và bảo vệ lúc khởi động `--worker`, để tên thành tựu có chữ không phải Latin / emoji không bao giờ còn bật ra cửa sổ ngoại lệ của PyInstaller.
- **Phủ trọn 100% danh mục Free Packages (`29,082 / 29,082` thay vì `20,704 / 29,082`):** Việc lật trang toàn danh mục cho các lượt quét theo mức liên quan / nhiều thành tựu nhất đã chuyển sang thứ tự `Released_DESC` cố định của Valve (loại bỏ ~15–35% mục trùng giữa các trang do chỉ mục mức liên quan của Steam cứ xê dịch) và tự nâng cấp các mục bộ nhớ đệm cũ chưa đầy đủ, trong khi giữ mọi số thành tựu đã lưu đệm.
- **Phiên Steam hết hạn qua đêm không còn chặn cửa sổ & tự làm mới `sessionid`:** Trước khi dừng vì `CLAIM_AUTH_ERROR`, `claim_free_license` giờ kiểm tra lại `verify_session()` một lần để làm mới cookie `sessionid` đã xoay vòng hoặc loại trừ trục trặc thoáng qua; nếu cookie thật sự hết hạn qua đêm (giới hạn ~24 giờ của Steam), Free Packages hiện cảnh báo ngay trong trạng thái/huy hiệu thay vì đóng băng giao diện bằng một cửa sổ bật lên, còn Thời gian chơi & Thành tựu vẫn chạy.

## [0.2.6] – 2026-12-14

### Đã sửa
- **Trình quét Free Packages không còn dừng sau vài nghìn mục (`src/steam_idle/freepackages.py`):**
  - **Kiên nhẫn tự tiếp tục sau `HTTP 429` với đếm ngược trực tiếp:** Tìm kiếm cửa hàng của Valve hãm các yêu cầu dồn dập sau ~20–30 trang trong 1–3 phút (trước đây vượt quá mức chờ tối đa 30 giây và làm lượt quét bị hủy). Trình quét giờ lưu bộ nhớ đệm ngay, giảm nhịp lật trang một cách thích ứng (nền `0.4 s`, nhẹ nhàng chậm lại sau các lần 429), tự đợi hết giới hạn của Valve (`15 s → 30 s → 60 s …`) với đếm ngược trực tiếp trong trạng thái, rồi tiếp tục êm ru cho đến khi hoàn tất 100% (hoặc bạn bấm Tạm dừng).
  - **Hồi phục sau trục trặc mạng thoáng qua, `IncompleteRead` & trang trống giữa danh mục:** Giờ bắt được `http.client.HTTPException` (ví dụ `IncompleteRead`), tự thử lại các câu trả lời `5xx` / quá thời gian / JSON bị cụt, thử lại các trang trống nhận được giữa danh mục thay vì sớm đánh dấu nhầm lượt quét là đã xong, và bắt mọi ngoại lệ quét bất ngờ trong tiến trình phụ của giao diện, để lượt quét không bao giờ lặng lẽ chấm dứt.

## [0.2.5] – 2026-12-14

### Đã thêm
- **Tự làm mới khi bắt đầu & khi đang chạy + chế độ chờ sẵn / canh chừng game mới:**
  - **Thư viện mới tinh khi bắt đầu:** Bấm **▶ Chạy** trong **⏱ Thời gian chơi** hoặc **🏆 Thành tựu** giờ luôn lấy thư viện Steam mới nhất của bạn trước (gồm cả tiến độ thành tựu mới nhất cho Thành tựu), nên game vừa thêm được nhận ra ngay.
  - **Tự làm mới định kỳ trực tiếp (`auto_refresh_minutes`, mặc định `3 min`, `0 = off`):** Khi Thời gian chơi hoặc Thành tựu đang hoạt động hay đang chờ sẵn, thư viện tự làm mới trong nền (gộp phần chênh lệch an toàn, để tiến độ không bao giờ bị đếm đôi hay nhấp nháy đi lùi) và đưa ngay game mới tìm thấy vào hàng đợi của các bộ lập lịch đang chạy.
  - **Free Packages đánh thức tức thì:** Khi **🎁 Free Packages** nhận game mới, một lần làm mới nền có gộp nhịp tự đánh thức **🏆 Thành tựu** và **⏱ Thời gian chơi**, để game mới được mở khóa và treo liền mạch.
  - **Chế độ chờ sẵn / tạm dừng (`watch_for_new_games`, mặc định bật):** Khi Thời gian chơi hoặc Thành tựu làm xong mọi game còn lại (hoặc bắt đầu khi không còn game nào), nó vẫn trực chiến ở **⏸ Chờ sẵn** (nhãn hổ phách ở đầu trang + đếm ngược trực tiếp tới lần kiểm tra sau) đợi game mới cho đến khi bạn tự bấm **■ Dừng**. **Tải lại** giờ cũng hoạt động trực tiếp khi đang chạy và khi chờ sẵn.

## [0.2.4] – 2026-12-14

### Đã thêm
- **Bảng toàn danh mục được ảo hóa (`src/steam_idle/virtual_table.py`) – cuộn được TẤT CẢ gói ở 60 FPS:**
  - **🎁 Free Packages:** Đã bỏ hoàn toàn giới hạn hiển thị 450 dòng cũ (các giới hạn `active`/`pending`/`done`). Từng gói đã tải và đã nhập (từ 10.000 đến hơn 66.000 mục) giờ nằm trong danh sách cuộn được – xếp theo đang làm → mọi mục còn lại/đang chờ → mọi mục đã thêm/bỏ qua → mọi mục đã có sẵn – với cột thứ hạng **`#`** mới và chỉ báo trực tiếp phần đang xem (`Rows 1–18 of 66,122`).
  - **⏱ Thời gian chơi & 🏆 Thành tựu:** Bảng tổng quan thư viện giờ cũng chạy trên `VirtualTable`, giữ cho thư viện hơn 10.000 tựa mượt mà không giật.
  - **Tra cứu quyền sở hữu nhanh nhờ lưu đệm:** Đã lưu đệm việc tra quyền sở hữu từ `packageinfo.vdf` của Steam trên máy (hiệu lực 30 giây, bị hủy khi tải lại thư viện), để dòng chảy thời gian thực của hơn 66.000 gói không bao giờ làm nghẽn luồng giao diện.

## [0.2.3] – 2026-12-14

### Đã thêm
- **ETA thích ứng ở cả 3 chế độ (`src/steam_idle/eta.py` + `eta_stats.json` lưu lâu dài):**
  - **⏱ Thời gian chơi:** Hiện thời lượng còn lại và ngày/giờ dự kiến hoàn thành (`Today HH:MM`, `Tomorrow HH:MM`, thứ trong tuần hoặc ngày) cả trước khi chạy lẫn trực tiếp trong lúc chạy, có tính tới 32 chỗ dùng chung và phần hao phí đã hiệu chỉnh của tiến trình phụ (hoặc `∞` ở chế độ vô tận).
  - **🏆 Thành tựu:** Dùng số thành tựu còn lại đã biết của mỗi game + quãng nghỉ đã đặt + phần hao phí học được của ứng dụng Steam cho mỗi game, và hiện thời lượng ước tính, thời điểm hoàn thành, số game mỗi giờ và mức chính xác (`rough` → `learning` → `precise`).
  - **🎁 Free Packages:** Thẻ số riêng **Còn lại (tất cả)** với ước tính ước chừng ngay lúc bắt đầu, bảo vệ khỏi đợt dồn dập trong 90 giây đầu của khung 50/giờ, và nhịp độ hội tụ theo Bayes thực nghiệm qua nhiều giờ & nhiều ngày chạy, lưu trong `Documents\Steam Idle Automation\eta_stats.json` (nhờ vậy sau hơn 2 ngày chạy, ETA phản ánh đúng nhịp dài hạn của bạn qua các lần khởi động lại), cùng một **ETA quét** trực tiếp trong lúc `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Đã thêm
- **32 chỗ Steam dùng chung (`SteamSlotPool`) & chạy / dừng hoàn toàn độc lập:**
  - **⏱ Thời gian chơi**, **🏆 Thành tựu** và **🎁 Free Packages** giờ có thể chạy và dừng hoàn toàn độc lập – dừng một cái không còn dừng những cái khác, và Thời gian chơi + Thành tựu có thể chạy đồng thời trong khi chia nhau giới hạn cứng 32 tiến trình của Valve mà không đụng AppID.
  - **Cảnh báo 32 chỗ** trực tiếp ở cả Cài đặt lẫn nhãn đầu trang bất cứ khi nào tổng phân bổ chạm `32 / 32` (ví dụ `31 Playtime + 1 Achievements`), nhắc rằng mọi game thật mở thêm trên Steam sẽ không được ghi thời gian chơi.
- **Không giới hạn số giờ mỗi lượt (`hours_per_game = 0`) & chế độ vô tận:**
  - Đặt **Số giờ tối đa mỗi lượt** thành `0` sẽ tắt giới hạn mỗi lượt, nên chỉ còn **Thời gian chơi mục tiêu** có hiệu lực (mỗi game chạy thẳng tới mục tiêu + 6 phút).
  - Đặt cả **Số giờ tối đa mỗi lượt** lẫn **Thời gian chơi mục tiêu** thành `0` sẽ bật treo vô tận (`∞`) cho đến khi Dừng, kèm cảnh báo rõ ràng trong Cài đặt rằng game sẽ không tự luân phiên.
- **Tải TẤT CẢ Free Packages theo thời gian thực + bộ nhớ đệm lâu dài trên đĩa (`Documents\Steam Idle Automation\free_cache.json`):**
  - Truyền về **mọi** gói miễn phí khớp (không giới hạn 250 mục!) theo từng trang 100 mục, lấy thành tựu trực tiếp, sắp xếp lại giảm dần ngay trong bảng khi các tựa nhiều thành tựu hơn đến, nạp tức thì từ bộ nhớ đệm khi khởi động lại/đổi bộ lọc, và hỗ trợ tạm dừng/tiếp tục (`⚡ Load ALL` / `🔄 Rescan`).
  - Việc nhận giờ chạy liên tục (`free_batch_size = 0` mặc định) thẳng từ danh mục được sắp xếp trực tiếp trong khi các trang mới đổ về, thay `Batch x/50` bằng một thanh tiến độ tổng cho mọi gói khớp.

### Đã đổi
- **Đã bỏ ô "Unlock achievements" cũ khỏi Cài đặt → Phần phụ:** Treo thời gian chơi và mở khóa thành tựu giờ tách biệt 100% nhờ các phần xem riêng trong Tổng quan.

## [0.2.1] – 2026-12-13

### Đã thêm
- **Tự thăm dò thời gian chờ (`free_cooldown_probe_enabled`, mặc định mỗi 60 giây):**
  - Đặt được dưới **Cài đặt → 🎁 Free Packages – Chuỗi bước tự động & Thời gian chờ**: thử gói bị từ chối đầu tiên mỗi N giây (mặc định 60 giây) trong thời gian chờ cuốn chiếu 50/giờ của Valve. Nếu có chỗ trống sớm hơn (ví dụ sau khi thêm gói từ trước trong trình duyệt hoặc SteamDB), việc nhận tiếp tục ngay thay vì đợi đủ 61 phút.
- **Chạy lại từ đầu sau thời gian chờ mà không mất gì (`probe_cooldown_ready` & `rejected_items`):**
  - Mọi gói bị từ chối trong hoặc ngay trước thời gian chờ (dù là giới hạn tốc độ rõ ràng hay các lần từ chối HTTP 500 liên tiếp) được giữ lại và thử lại từ vị trí 0 theo thứ tự thành tựu giảm dần khi thời gian chờ kết thúc – không game nào bị bỏ lại phía sau.

### Đã đổi
- **🎁 Free Packages chuyển vào Tổng quan thành phần xem thứ 3 (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Điều hướng cấp trên gọn hơn (`Overview`, `Settings`, `Log`) và một phần tổng quan + tìm kiếm/lọc Free Packages thanh mảnh, chừa chỗ tối đa cho bảng trực tiếp 6 cột.
- **Cài đặt phiên web & chuỗi bước tự động chuyển vào Cài đặt:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, việc lưu cookie, giới hạn lô/thời gian chờ/quãng nghỉ, khoảng cách tự thăm dò và các bước của chuỗi giờ nằm gọn gàng dưới **Cài đặt**, tới được bằng một cú nhấp qua **⚙ Phiên & chuỗi bước**.

## [0.2.0] – 2026-12-13

### Đã thêm
- **Tổng quan trực tiếp chi tiết trên tab 🎁 Free Packages:**
  - Bảng tổng quan đầy đủ 6 cột có mã màu (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`) cập nhật trực tiếp tại chỗ (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`) với thanh tiến độ của lô và biểu ngữ đếm ngược thời gian chờ nổi bật.
- **Sắp xếp 🏆 nhiều thành tựu nhất trước (`achievements_desc`, mặc định cho các bộ chọn sẵn về thành tựu):**
  - Lấy tổng số thành tựu chính xác của các gói miễn phí chưa sở hữu trong ~2 giây (`IPlayerService/GetTopAchievementsForGames/v1` theo lô 100 khi có khóa API, hoặc song song qua `GetGlobalAchievementPercentagesForApp/v2` công khai khi không có khóa) và xếp các ứng viên giảm dần nghiêm ngặt, để game có nhiều thành tựu nhất được nhận trước.
- **Nút ✔ Thử phiên & tự xác minh khi khởi động (`verify_session`):** Xác nhận cookie `sessionid` + `steamLoginSecure` của bạn với `store.steampowered.com/account/licenses/`, hiện tên tài khoản đang đăng nhập và tự làm mới `g_sessionID`.

### Đã sửa
- **Xử lý phiên bằng CookieJar (sửa vòng lặp chuyển hướng 302 khiến mọi trang cửa hàng bị bỏ qua):** `SteamWebSession` giờ dùng một `http.cookiejar.CookieJar` thật, nên các chuyển hướng `Set-Cookie` của Steam thành công gọn gàng và mỗi trang cửa hàng Free-to-Play khi đã đăng nhập tra ra đúng `AddFreeLicense(subid)` của nó.
- **Nhận ra chính xác thời gian chờ 50/giờ của Steam:** Nhận biết HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, thông báo giới hạn tốc độ bằng tiếng Anh & tiếng Đức, và 3 lần từ chối liên tiếp (ví dụ HTTP 500) là thời gian chờ – và không bao giờ chôn vĩnh viễn các mục bị giới hạn hoặc bị lỗi trong `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Đã thêm
- **Tab 🎁 Free Packages & chuỗi bước tự động (chạy liên tục trong nền – không bao giờ ngủ gật như một tab trình duyệt):**
  - **Tìm kiếm & lọc gói miễn phí chi tiết trong Cửa hàng Steam:**
    - Bộ chọn sẵn một cú nhấp: **📦 TẤT CẢ gói** (~66k+), **🎮 Tất cả trừ demo** (~29k+), **🏆 Không demo + Thành tựu** (~10k+) và **🎯 Game + Thành tựu** (~7.6k+).
    - Ô đánh dấu loại chi tiết (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), bộ lọc tính năng (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), tìm theo từ khóa tùy chọn, sắp xếp (`Relevance`, `Newest first`, `Best rated`), và bảng xem trước trực tiếp.
  - **Nhập từ SteamDB / SubID:** Dán SubID hoặc script từ `https://steamdb.info/freepackages/` – trích SubID gọn gàng và bỏ qua ngay các gói đã sở hữu qua `appcache/packageinfo.vdf` (<10 ms).
  - **Trình nhận `AddFreeLicense` biết tôn trọng giới hạn:** Tôn trọng giới hạn 50 gói miễn phí/giờ của Valve với cỡ lô đặt được (mặc định 45), thời gian chờ (mặc định 61 phút), quãng nghỉ giữa các yêu cầu, xử lý HTTP 429 và lưu lâu dài trong `claimed_free.json`.
  - **Chuỗi bước tự động từ đầu đến cuối:** Nối liền mạch **1. Thêm Free Packages → 2. Tải lại thư viện → 3. Mở khóa thành tựu → 4. Treo thời gian chơi** với tùy chọn **Lặp liên tục**, đợi hết thời gian chờ hằng giờ trong nền rồi tự lấy lô tiếp theo.
  - **Xử lý phiên web Steam ưu tiên quyền riêng tư:** `sessionid` và `steamLoginSecure` mặc định chỉ ở trong RAM (không bao giờ ghi vào nhật ký, không bao giờ ghi vào `config.json` trừ khi người dùng chủ động bật *Lưu cookie*).

## [0.1.8] – 2026-12-13

### Đã thêm
- **Tự dọn đồ còn sót của Steam (`cleanup_steam_leftovers`, mặc định bật):**
  - Sau khi tiến trình phụ xong một game **chưa cài** (không có `appmanifest_<appid>.acf` trong thư viện Steam nào), ứng dụng tự dọn thư mục khung trống `steamapps/shadercache/<appid>` (0 tệp) và khóa registry mồ côi `HKCU\Software\Valve\Steam\Apps\<appid>` do Steam tạo ra – game thật sự đã cài và bộ nhớ đệm không trống không bao giờ bị đụng tới.
- **Các nút bảo trì Steam một cú nhấp dưới Cài đặt:**
  - **🧹 Dọn đồ còn sót của Steam ngay** dọn mọi thư mục bộ nhớ đệm shader trống và khóa registry mồ côi tích tụ từ trước ở tất cả thư viện Steam.
  - **🔄 Khởi động lại Steam** khởi động lại ứng dụng Steam nhẹ nhàng (`steam.exe -shutdown` → mở lại mà không đăng xuất) để xóa ngay tật hiển thị "đã cài" nằm trong bộ nhớ của Steam.
- Mẹo rõ ràng trong giao diện (trên trang tổng quan, trong Cài đặt và trong nhật ký sau một lượt chạy) giải thích rằng game chưa cài tạm thời hiện là "đã cài" trong Steam chiếm 0 byte trên đĩa và trở lại bình thường ngay khi khởi động lại Steam.

### Đã đổi
- Các tiến trình phụ không còn đặt `SteamOverlayGameId`, nên trình vẽ lớp phủ trong game của Steam không móc vào tiến trình nền không cửa sổ một cách vô ích.

## [0.1.7] – 2026-12-13

### Đã thêm
- **Khóa API & SteamID64 là tùy chọn (chạy ngay không cần thiết lập):**
  - Khi chưa nhập khóa Steam Web API, ứng dụng tự nhận ra tài khoản Steam đang hoạt động từ `config/loginusers.vdf` (có `userdata/` dự phòng), tải cả thư viện thẳng từ bộ nhớ đệm của ứng dụng Steam trên máy, và đọc số thành tựu lưu đệm cục bộ từ `appcache/stats/*.bin` bằng bộ đọc nhảy nhanh (<1 giây cho hàng trăm game).
  - Khi đã đặt khóa API, nó vẫn hoạt động ở **chế độ kết hợp** (Steam Web API + bộ nhớ đệm trên máy) để có đủ thời gian chơi trên đám mây từ mọi thiết bị và số thành tựu đầy đủ 100% ngay từ đầu.
- Chỉ báo trực tiếp **Chế độ đang dùng** và hộp thoại so sánh **ℹ️ Ưu & nhược điểm** dưới **Cài đặt → Tài khoản Steam (tùy chọn)**, cùng một bảng so sánh chi tiết trong `README.md`.

### Đã đổi
- Lần khởi động đầu không còn ép mở tab Cài đặt khi chưa đặt khóa API – thư viện tải ngay từ ứng dụng Steam trên máy.

## [0.1.6] – 2026-12-13

### Đã thêm
- Cài đặt riêng **Game cùng lúc (1–32)** cho chế độ Thành tựu (`achievements_max_parallel`, mặc định: **1**), hoàn toàn độc lập với giới hạn game song song của việc treo thời gian chơi.
- Bản xem trước nhịp độ trực tiếp, hộp xác nhận và thẻ **Đang chạy** (`0 / 1` ở phần Thành tựu so với `0 / 30` ở phần Thời gian chơi) giờ phản ánh giới hạn song song riêng của Thành tựu.

## [0.1.5] – 2026-12-13

### Đã sửa
- Bấm **Chạy** khi đang ở phần tổng quan **🏆 Thành tựu** giờ chạy thẳng chế độ Thành tựu (thay vì chuyển về Thời gian chơi), và nhãn nút tự thích ứng (**▶ Chạy (Thời gian chơi)** / **▶ Chạy (Thành tựu)**).
- Đã thêm bản xem trước trực tiếp bằng văn bản thường dưới **Cài đặt → Nhịp độ thành tựu**, để `Max. per game (0 = all)` và `Delay (sec.)` khác nhau thế nào là rõ ngay từ cái nhìn đầu tiên.
- Treo thời gian chơi khi bật thành tựu giờ không còn hỏi thống kê ở những game không còn thành tựu, và thành tựu do máy chủ bảo vệ không còn giữ game ở trạng thái chưa xong mãi mãi.

## [0.1.4] – 2026-12-13

### Đã thêm
- **Tổng quan Thành tựu** đầy đủ bên cạnh tổng quan thời gian chơi, chuyển trực tiếp trên tab Tổng quan (**⏱ Thời gian chơi** | **🏆 Thành tựu**):
  - Hiện mọi tựa trong thư viện của bạn – game đang chạy trước, rồi đến game còn thành tựu (gần 100% nhất trước), game đã xong (100%), game không có thành tựu, game bị loại trừ và game bị lọc ra – với `unlocked / total`, thanh tiến độ từng game và trạng thái.
  - Thanh tiến độ thành tựu tổng trên mọi game được tính có thành tựu, hiện cả số game đã xong lẫn tổng số thành tựu `unlocked / total`.
  - Tự động tải trong nền số thành tựu của cả thư viện qua API theo lô của Steam (`IPlayerService/GetTopAchievementsForGames/v1/`), cùng cập nhật bảng và tiến độ trực tiếp khi từng thành tựu được mở khóa.
- **Hiện danh sách** giờ thích ứng với chế độ tổng quan đang mở (hiện hàng đợi thời gian chơi hoặc các game còn thành tựu kèm số còn lại).

### Đã đổi
- **🏆 Chỉ thành tựu** tự bỏ qua những game đã đạt 100% thành tựu (và game có 0 thành tựu) mà không khởi động tiến trình phụ vô ích, ưu tiên game gần 100% nhất và chuyển tổng quan sang **🏆 Thành tựu**.

## [0.1.3] – 2026-12-13

### Đã thêm
- Cài đặt nhịp độ thành tựu (cho cả **Chỉ thành tựu** lẫn treo thời gian chơi):
  - **Tối đa mỗi game** (`--achievements-max`, `0 = all`): giới hạn số thành tựu được mở khóa cho mỗi game trong một lượt chạy. Game còn thành tựu đang khóa không bị đánh dấu là xong trong `achievements_done.json`, nên lượt sau tiếp tục gọn gàng.
  - **Cách nhau (giây)** (`--achievements-delay`, `0 = instant`): đợi số giây đã đặt giữa hai thành tựu được mở khóa, gọi `StoreStats()` sau từng lần mở khóa để Steam ghi các mốc thời gian khác nhau, còn nút Dừng vẫn phản ứng ngay.
- **Thư mục dữ liệu** dùng chung chọn được trong Cài đặt (mặc định: `Documents\Steam Idle Automation` – dùng chung cho bản cài đặt, bản portable `.exe` và khi chạy từ mã nguồn), chuyển được giữa **Documents (dùng chung)**, **Cạnh chương trình (portable)**, **AppData** và **Thư mục tự chọn…** với các nút **Chọn…** và **Mở**. Các tệp `config.json` / `done.json` / `achievements_done.json` đã có được tự nhập ở lần khởi động đầu mà không xóa bản gốc.

### Đã đổi
- Tab Cài đặt giờ cuộn được, nên Lưu và Đặt lại vẫn với tới được trên màn hình nhỏ hoặc khi Windows phóng to DPI cao.

## [0.1.2] – 2026-12-13

### Đã sửa
- Thành tựu giờ hoạt động với các bản `steam_api64.dll` của SDK 1.35–1.49 không xuất `SteamAPI_SteamUserStats_v011` hay `SteamUserStats()`: lớp bọc giờ lấy `ISteamUserStats` qua `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` với đúng phiên bản ABI nhận ra từ các hàm xuất của DLL (ngăn lệch vtable).
- `load_stats()` giờ đợi đến khi trạng thái thành tựu của người dùng thật sự được nhận từ Steam (không chỉ số lượng trong lược đồ), thử lại `StoreStats()` một lần sau khi xử lý callback nếu cần, và bỏ qua các DLL cổ lỗ trước 1.24 không có hàm xuất thành tựu dạng phẳng khi tự tìm DLL.

## [0.1.1] – 2026-12-13

### Đã sửa
- Quy trình phát hành cho Windows giờ chạy các bài chạy thử nhanh của tệp thực thi qua `python packaging/build.py --smoke-test` (`subprocess.run`) thay vì PowerShell, bảo đảm `.exe` portable và `.exe` cài đặt được tải lên GitHub Releases một cách đáng tin.

## [0.1.0] – 2026-12-13

### Đã thêm
- Bộ đọc thư viện của ứng dụng Steam trên máy (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` và `userdata/<id>/config/localconfig.vdf`): tìm giấy phép miễn phí, game chơi ít hoặc chưa chơi, và ứng dụng/công cụ đã sở hữu mà Steam Web API bỏ sót, kèm thời gian chơi thật trên máy và cờ thành tựu của chúng.
- Tệp thực thi Windows dùng được ngay – không cần cài Python:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): một tệp `.exe` độc lập duy nhất, lưu cài đặt, tiến độ và nhật ký ngay bên cạnh nó.
  - **Bộ cài đặt** (`SteamIdleAutomation-v0.1.0-setup.exe`): bộ cài đặt Inno Setup với mục menu Start, lối tắt tùy chọn trên màn hình nền, trình gỡ cài đặt và nơi lưu dữ liệu người dùng gọn gàng trong `%APPDATA%\Steam Idle Automation`.
- Tự tìm `steam_api64.dll` từ các game Steam đã cài của bạn (ưu tiên DLL 64-bit hiện đại có hỗ trợ thành tựu; DLL đặt tay cạnh chương trình vẫn được ưu tiên hơn).
- Biểu tượng ứng dụng (`assets/icon.ico`), script dựng trên máy (`packaging/build.py`) và tự động dựng bản phát hành Windows trong GitHub Actions.

### Đã đổi
- Tệp thực thi đóng gói chạy tiến trình phụ trong nền qua `--worker` thay vì `python -m steam_idle.worker`.
- Phần tóm tắt thư viện trong nhật ký giờ đếm mọi ứng dụng và công cụ tìm thấy trên máy, không chỉ những cái đã cài.

## [0.0.9] – 2026-12-13

### Đã thêm
- Thêm nguồn: giấy phép miễn phí (`include_free_sub`), các tựa Valve chưa xét duyệt, mọi ứng dụng/công cụ/phần mềm đã cài trong bất kỳ thư mục thư viện Steam nào, và AppID của riêng bạn.
- Bộ lọc trên tổng quan: Game, Miễn phí, Ứng dụng & công cụ, AppID của tôi, cùng tìm theo tên. Chỉ những tựa qua được bộ lọc mới được treo.
- Nút 🔄 Tải lại; thư viện tự tải khi cửa sổ mở ra.

### Đã đổi
- Tổng quan luôn hiện cả thư viện: loại, số giờ (đã chơi / mục tiêu), tiến độ tính bằng phần trăm và trạng thái (đang chạy, đang chờ, còn lại, xong, bị loại trừ, bị lọc ra) cho mọi tựa. Các tựa đang chạy được liệt kê trước.
- Thanh tiến độ tổng giờ bao gồm cả thư viện (các tựa bị loại trừ và bị lọc ra không tính).

### Đã sửa
- Một thông báo lỗi khi tải thư viện có thể làm sập cửa sổ thay vì được hiện ra.

## [0.0.8] – 2026-12-13

### Đã thêm
- Nút “🏆 Chỉ thành tựu”: mở khóa mọi thành tựu của mọi game có thành tựu, không treo thời gian chơi. Mỗi game chỉ mở vài giây, cùng lúc tối đa số đã đặt. Danh sách loại trừ vẫn áp dụng; game không có thành tựu bị bỏ qua.
- Tệp tiến độ riêng `achievements_done.json`; danh sách đã xong hiện các thành tựu đã mở khóa của từng game, và nhật ký hiện tổng số của lượt chạy.
- Tùy chọn của tiến trình phụ `--achievements-only`.

## [0.0.7] – 2026-12-13

### Đã đổi
- “Bỏ qua game trên mức” giờ là **thời gian chơi mục tiêu**: mỗi game chỉ chạy cho đến khi vừa qua mục tiêu (thêm 6 phút dự phòng), ví dụ đã chơi 12,5 giờ và mục tiêu 13 giờ → chạy 0,6 giờ. “Số giờ mỗi game” giờ là giới hạn trên cho một lượt chạy.
- Hàng đợi bắt đầu với những game gần mục tiêu nhất. Danh sách cho biết mỗi game sẽ chạy bao lâu, và ước tính thời gian còn lại dùng thời gian chạy riêng của từng game.
- Game bị giới hạn trên cắt ngang không bị đánh dấu là xong, nên lượt chạy sau tiếp tục nó.

## [0.0.6] – 2026-12-13

### Đã thêm
- Tổng quan trực tiếp: bảng các game đang chạy với trạng thái, thời gian đã chạy, thời gian còn lại và thanh tiến độ; thẻ cho số đang chạy, đang chờ, đã xong và tổng thời gian còn lại; thanh tiến độ tổng; các danh sách “Tiếp theo” và “Đã xong trong lượt này”.
- Giao diện tối hiện đại với các tab (Tổng quan, Cài đặt, Nhật ký).

### Đã đổi
- Cài đặt được chia nhóm và giải thích; ô AppID thử được ghi rõ là chỉ dành cho nút Thử, và tổng quan nói rằng nút Chạy tự tải cả thư viện.

## [0.0.5] – 2026-12-13

### Đã thêm
- Giao diện đồ họa (`start.bat`): các ô cho khóa API (ẩn), SteamID64, số giờ mỗi game, số game cùng lúc, giới hạn thời gian chơi, danh sách loại trừ, thành tựu và ngôn ngữ; các nút Thử, Hiện danh sách, Chạy, Dừng và Đặt lại danh sách đã xong; nhật ký trực tiếp và dòng trạng thái.
- Tải thư viện qua `IPlayerService/GetOwnedGames`, gồm cả game chơi miễn phí đã chơi, với thông báo rõ ràng khi khóa sai hoặc hồ sơ riêng tư.
- Hàng đợi với tới 32 game song song, bỏ qua game đã xong, bị loại trừ và đã chơi lâu; tiến độ lưu trong `done.json`, cài đặt trong `config.json`.
- Tổng thời lượng ước tính trong danh sách.
- Đóng gọn gàng mọi game khi bấm Dừng và khi cửa sổ được đóng.
- Các tệp nhật ký `steam_idle.log` (giao diện) và `test_worker.log` (script thử).

## [0.0.4] – 2026-12-13

### Đã thêm
- Tiến trình phụ chạy nền `steam_idle.worker`: đăng ký với Steam dưới AppID của một game qua `steam_api64.dll` (ctypes), chạy trong thời gian đã đặt và kết thúc gọn gàng.
- Hỗ trợ nhiều phiên bản SDK khác nhau (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 và hàm truy cập đời cũ; `RequestCurrentStats` tùy chọn).
- Tùy chọn mở khóa mọi thành tựu (`--achievements`, mặc định tắt).
- Dừng qua tệp dừng, bộ canh chừng tiến trình mẹ hoặc Ctrl+C.
- `test_worker.bat`: thử bằng cách nhấp đúp với AppID 480 (Spacewar) trong 2 phút.
- Kiểm thử tự động với thư viện Steam giả và một quy trình kiểm thử.

## [0.0.3] – 2026-12-13

### Đã sửa
- Quy trình phát hành giờ lấy mã nguồn bằng git thuần, vì `actions/checkout` không hỗ trợ kho mã SHA-256.

## [0.0.2] – 2026-12-13

### Đã thêm
- Khung dự án: README, giấy phép MIT, `.gitignore`, nhật ký thay đổi.
- Quy trình phát hành và đóng gói tự động (GitHub Actions).
- Hướng dẫn cài đặt và lộ trình.
- Bản dịch README và nhật ký thay đổi sang 16 ngôn ngữ (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Đã thêm
- Commit đầu tiên: kho mã với README của nó.
