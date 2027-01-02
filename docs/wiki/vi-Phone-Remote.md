# Điều khiển từ điện thoại 📱

Điều khiển chương trình PC từ điện thoại của bạn – không đám mây, không tài khoản. Điện thoại nói chuyện thẳng với PC của bạn.

## Hai cách

| | Trang trong trình duyệt | Ứng dụng điện thoại |
|---|---|---|
| Cài đặt | không cần gì – mở trang, *Thêm vào màn hình chính* | `.apk` cho Android / `.ipa` cho iPhone từ bản phát hành |
| Nhiều PC | không | có |
| Thông báo ở chế độ nền | hạn chế | có |

## Bật lên (PC)

*Cài đặt → Điều khiển từ điện thoại* (2.8.9)

**1. Bật lên**

Xem và điều khiển chương trình này từ điện thoại. Ba bước là xong.

**2. Bạn muốn dùng điện thoại ở đâu?**

- **Chỉ ở nhà:** Điện thoại và PC ở cùng một mạng Wi-Fi. Không cần thiết lập gì khác.
- **Ở nhà và khi ra ngoài:** Ở nhà, mọi thứ vẫn chạy qua Wi-Fi của bạn. Khi ra ngoài, có thêm hộp thư Cloudflare miễn phí của riêng bạn. Bạn chỉ ghép đôi điện thoại một lần, và nó tự chuyển giữa hai cách.

## Ghép đôi (điện thoại)

### Chỉ ở nhà

1. Điện thoại phải ở cùng mạng Wi-Fi với PC này.
2. Mở ứng dụng điện thoại, chạm “Thêm PC” và quét mã QR này. Không có ứng dụng: quét nó bằng máy ảnh và mở liên kết trong trình duyệt.
3. Nếu Windows hỏi về tường lửa, bấm “Cho phép truy cập”.
Bạn chỉ làm việc này một lần cho mỗi điện thoại.

### Ở nhà và khi ra ngoài

1. Mở ứng dụng điện thoại. Bạn đang ở đâu cũng không quan trọng, dữ liệu di động và VPN đều được.
2. Chạm “Thêm PC” và quét mã QR này.
Mỗi điện thoại một lần là đủ. Sau đó nó tự chuyển: ở nhà là Wi-Fi của bạn, khi ra ngoài là hộp thư của bạn.
Đừng cho ai khác xem mã này, vì nó cho một điện thoại vào.

## Cài ứng dụng

- **Android:** tải `SteamIdleAutomation-vX.Y.Z-Android.apk`, mở nó, cho phép *Cài đặt ứng dụng không xác định* một lần. Các bản cập nhật cài đè lên phiên bản cũ.
- **iPhone:** tải `…-iOS-unsigned.ipa`, cài bằng [Sideloadly](https://sideloadly.io/) và Apple ID miễn phí của bạn. Apple cho những ứng dụng như vậy chạy 7 ngày; Sideloadly gia hạn chúng chừng nào nó còn chạy trên PC.

## Bạn làm được gì

Tổng quan với tiến độ và thời gian còn lại; chạy/dừng Thời gian chơi, Thành tựu và Free Packages; danh sách có tìm kiếm; chạy từng game; đổi số game cùng lúc; đọc nhật ký; nhận thông báo (đạt mục tiêu, đã thêm gói, lượt chạy đã xong). Thành tựu chỉ chạy sau khi xác nhận trên điện thoại.

**Báo động mất kết nối:** nếu không liên lạc được với một PC trong 30 phút (15–240, đặt riêng cho từng PC), điện thoại báo cho bạn một lần, và báo lần nữa khi nó trở lại.

## Bảo mật

- **Mặc định tắt.**
- Mọi yêu cầu đều cần mã ghép đôi; 10 mã sai sẽ khóa địa chỉ đó một phút. *Mã mới* ngắt kết nối mọi điện thoại.
- **Mã hóa (0.7.7):** HTTPS với một chứng chỉ do chính PC tạo ra. Mã QR mang theo vân tay của nó, nên ứng dụng chỉ chấp nhận *đúng* PC của bạn (pinning) – không ai trong cùng Wi-Fi nghe lén được. Từ 0.8.2, chứng chỉ được tạo bằng thư viện `cryptography`/OpenSSL đã được kiểm chứng.
- **Chứng chỉ mới:** không bao giờ / mỗi lần khởi động (mặc định) / mỗi X ngày hoặc tuần. Các điện thoại đã ghép đôi tự nhận nó.
- Trình duyệt cảnh báo một lần cho mỗi chứng chỉ (tự tạo) – đó là điều dự kiến.

## Vẫn được ghép đôi (1.2.2)

- Mã ghép đôi, mật khẩu ghép đôi, khóa Steam API, khóa IsThereAnyDeal và khóa AI được cất **ở dạng mã hóa** trong `config.json` (Windows DPAPI – chỉ tài khoản Windows của bạn trên PC này mở được chúng). Các giá trị dạng thường của phiên bản cũ được mã hóa ở lần khởi động đầu tiên. Sau khi khởi động lại ứng dụng hoặc PC, điện thoại đơn giản là kết nối lại.
- Ứng dụng điện thoại giữ các cặp ghép đôi trong kho lưu trữ an toàn của điện thoại (Keystore / Keychain).
- **Địa chỉ IP mới?** Ứng dụng hỏi mạng nhà về PC của nó (bằng một ID tạo từ mật khẩu ghép đôi) và tự nhận địa chỉ mới. iPhone: ứng dụng sideload có thể không được phép gửi lượt tìm này – hãy gõ địa chỉ mới một lần.

## Mã dùng một lần (1.2.2)

- Ứng dụng không còn gửi mã cố định mà gửi một **mã dùng một lần 8 chữ số** (TOTP, RFC 6238, HMAC-SHA256), đổi mỗi 30 giây và được tạo từ mật khẩu ghép đôi. Mã ai đó bắt được thì nửa phút sau là vô giá trị.
- Một lần ghép đôi mới nhận một **mật khẩu 128 ký tự** ngẫu nhiên. *🔑 Mật khẩu cho mã dùng một lần …* tạo mật khẩu mới hoặc nhận mật khẩu của bạn (16–128 ký tự nhìn thấy được). Đổi nó sẽ ngắt kết nối mọi điện thoại – hãy quét lại mã QR.
- Đồng hồ của điện thoại và PC có thể lệch nhau chút ít; ứng dụng tự sửa điều đó. Trang trong trình duyệt vẫn dùng mã ghép đôi.

## Cài đặt ứng dụng (1.2.2)

Biểu tượng bánh răng trong ứng dụng: **Màn hình bắt đầu** – tự động (vào thẳng PC khi chỉ hiện một cái), luôn là tổng quan, PC mở gần nhất, hoặc một PC cố định. **PC được hiện** – ẩn những PC bạn không dùng; chúng vẫn được ghép đôi.

## Ứng dụng điện thoại: vào thẳng PC chính (2.2.4)

- **Có thể tắt trang tổng quan:** Khi tắt, ứng dụng luôn mở với PC chính của bạn và mũi tên ở góc trên bên trái biến mất. Các PC khác và “Thêm PC” khi đó nằm trong tab Cài đặt. Bạn tìm thấy nó ở đầu phần cài đặt ứng dụng, dưới *Màn hình bắt đầu*, và PC chính cũng được chọn ở đó.
- **Đường đi được hiện ra:** Dưới tên của PC, giờ bạn thấy điện thoại đang kết nối thế nào: mạng nhà, Tailscale hay Cloudflare.

## Ứng dụng điện thoại: ping và nhật ký thay đổi (2.2.6)

- **Nút ping:** Trên trang tổng quan, bên dưới các thẻ. Bấm, chờ, và số mili giây cho cả chuyến từ điện thoại đến PC rồi quay về hiện ra, kèm con đường nó đã đi. Chạm vào thẻ để xem các lần đo gần đây, cái gì được đo và các tùy chọn.
- **Nhật ký thay đổi trong ứng dụng:** Chạm vào phiên bản ứng dụng trong cài đặt: mọi phiên bản, mới nhất trước, bằng ngôn ngữ của bạn, có tìm kiếm và dấu cho phiên bản trên điện thoại và trên PC. Một bản sao ở lại trên điện thoại, nên đọc được cả khi không có internet.

## Ứng dụng điện thoại: lịch sử ping (2.3.3)

- **Mọi lần ping đều được giữ:** PC ghi từng lần đo vào cơ sở dữ liệu bộ nhớ đệm, và điện thoại tải lịch sử từ đó, cho một ngày, một tuần hoặc tất cả. Điện thoại mới hoặc ứng dụng cài lại thấy ngay các lần đo cũ. Trên PC, bạn có thể tắt việc này hoặc đặt giữ ping bao lâu.
- **Hai chiều:** Từ điện thoại đến PC do điện thoại đo, từ PC đến điện thoại do PC đo. Cả hai đều là đi và về, vì đo một chiều sẽ cần hai đồng hồ khớp nhau đến từng mili giây.

## Ứng dụng điện thoại: nhật ký như một terminal thu nhỏ (2.4.8)

- **Tải như trong phim hacker:** Mở *Nhật ký* và nhật ký thật của PC lao qua từng dòng một. Mỗi dòng trạng thái đều được đo thật: đường tới PC, việc mã hóa, PC trả lời nhanh đến đâu, và bao nhiêu dòng đã có, bằng con số và phần trăm.
- **Luôn trực tiếp:** Dòng mới tự hiện ở dưới cùng. Cuộn lên để đọc yên tĩnh, và một cú chạm đưa bạn về dòng mới nhất. Có thể chép cả nhật ký. Sau khi chương trình khởi động lại, PC cũng cho xem những dòng cuối từ trước đó.
- **Không còn “trống” do nhầm:** Trang ghi “Nhật ký trống” ngay cả khi vẫn đang tải hoặc PC không trả lời. Giờ nó nói chuyện gì đang diễn ra và vì sao. Trên iPhone, nền cũng lại phủ hết chiều rộng.
- **Cái gì cũng chỉnh được:** Tốc độ (hoặc không trình diễn gì), một lần mỗi lượt xem hay lần nào cũng vậy, xanh lá, hổ phách, trắng hoặc màu của ứng dụng, số dòng, cỡ chữ và ngắt dòng.

### Nhật ký trên điện thoại chạy trực tiếp và dài tùy ý bạn (2.7.4)

- **Theo thời gian thực:** một dòng mới có mặt trên điện thoại ngay lúc PC ghi nó, cả khi ra ngoài qua hộp thư Cloudflare của bạn. Trước giờ, từng gói dòng đến mỗi vài giây.
- **Bao nhiêu dòng tùy thích:** chọn 100, 200, 500, 1000, 2000, 5000 hoặc tất cả trong tệp nhật ký, ngay ở đầu trang nhật ký. Mọi thứ lao qua, và ngay cả một tệp khổng lồ cũng nhanh chóng có trên màn hình.
- **Toàn bộ tệp nhật ký:** điện thoại giờ cho xem những gì PC ghi vào tệp nhật ký, không chỉ các dòng trong cửa sổ chương trình. Bạn có thể chuyển lại, và có thể chọn trực tiếp, mỗi 3, 5 hoặc 15 giây, hoặc chỉ bằng tay.
- **Cần gì:** PC và ứng dụng điện thoại từ phiên bản này trở đi. Với PC cũ hơn, trang tìm dòng mới mỗi 3 giây.

### Nhật ký không còn đứt giữa chừng khi tải (2.8.3)

- **Mọi thứ thật sự đến nơi:** với “Tất cả”, nhật ký có thể dừng sau vài nghìn dòng, vì chỉ một câu trả lời bị lạc đã chấm dứt cả lượt tải. Trên dữ liệu di động, qua VPN hoặc hộp thư Cloudflare của bạn, chuyện đó dễ xảy ra. Giờ ứng dụng tự hỏi lại và tiếp tục từ đúng dòng đó, không thiếu gì và không gì lặp hai lần.
- **Nó thích ứng với đường truyền:** các mẩu lớn dần khi kết nối nhanh và nhỏ lại khi kết nối kém. Nếu mất kết nối lâu hơn, mọi thứ đã tải vẫn còn, và nhật ký tự tiếp tục ngay khi có mạng trở lại, hoặc bằng “Tải tiếp”. Chỉ ứng dụng điện thoại cần mới cho việc này.

## Bảo PC của bạn phải làm gì: lệnh thoại trong ứng dụng điện thoại (3.1.1)

- **Nói hoặc gõ:** một nút micro trên trang tổng quan mở trang này. “Chạy Portal 2”, “Dừng tất cả” và “12 game cùng lúc” đều hoạt động, và PC tìm ra game kể cả khi tên chỉ được nghe hiểu một nửa.
- **Hiện trước, chạy sau:** bạn thấy điện thoại nghe được gì và PC sẽ làm gì, và chỉ khi bạn chạm thì nó mới chạy. Nếu thích, nó chạy sau 3 giây hoặc chỉ hỏi khi không chắc. Mở khóa thành tựu thì luôn cần một cú chạm riêng.
- **Không dịch vụ mới, không tốn tiền:** phần nhận dạng giọng nói của điện thoại lắng nghe, PC của bạn hiểu câu nói, bằng 36 ngôn ngữ. Ứng dụng Android không được truy cập micro; iPhone hỏi một lần.
- **iPhone: cả với Siri và Phím tắt:** “Command for GAMING-PC” hỏi câu lệnh, nhắc lại điều nó đã hiểu rồi làm theo.

## Ứng dụng Android: dựng lại từ đầu theo phong cách Pixel (2.5.0)

- **Vật liệu xây dựng của chính Google:** Ứng dụng Android giờ dùng thiết kế mới nhất của Google, Material 3 Expressive: màu từ hình nền của bạn, những con số to, sóng tiến độ chuyển động và ảnh bìa game thật. Nó trông và chuyển động như các ứng dụng của điện thoại Pixel.
- **Mọi thứ đều có mặt trở lại:** Mọi trang, thông báo và cài đặt đều đi theo, cộng thêm tổng số giờ trực tiếp với hai chữ số thập phân và một ô cài đặt nhanh. Dung lượng tải giảm từ 58 MB xuống dưới 4 MB.
- **Ghép đôi thêm một lần:** Cài nó đè lên ứng dụng cũ và quét lại mã QR của PC. Ứng dụng nhắc bạn. Trên PC không có gì thay đổi. Android 17 còn hỏi xem ứng dụng có được nói chuyện với các thiết bị trong mạng nhà của bạn không.
- **Hai ứng dụng thật sự:** Cả hai ứng dụng điện thoại giờ được viết bằng ngôn ngữ của chính điện thoại đó, phần mã Flutter dùng chung đã ra đi. Vì vậy tệp iPhone thêm dành cho iOS cũ hơn 17 kết thúc ở v2.4.9.

## Nhìn lại cả năm giờ có cả trên điện thoại (2.7.7)

- **Hồ sơ nhân sự của PC bạn, để vuốt qua:** trang bìa, thẻ chấm công, ca làm, nhiệm vụ, khen thưởng và thư giới thiệu, với cùng những con số như trong chương trình PC. Con dấu cũng đóng xuống ở đây, và bạn cảm nhận được nó.
- **Có Steam Replay:** những con số của chính Steam đứng cạnh con số của PC bạn. PC hỏi Steam, nên lần đăng nhập của bạn ở lại trên PC.
- **Tìm ở đâu:** trên trang “Thư viện” quanh năm, và quanh Năm mới thì ngay trên trang đầu của ứng dụng điện thoại. Bạn cũng có thể nhìn lại những năm trước.
- **Lựa chọn của bạn trên PC có hiệu lực ở đây:** tên đã ẩn, bức thư nghiêm túc và trang Steam Replay được mang theo. PC và ứng dụng điện thoại cần phiên bản này hoặc mới hơn.

## Bảng thông tin sau khi mất internet (2.5.1)

- **Bảng thông tin trên điện thoại:** Lần tới khi bạn mở ứng dụng điện thoại, một tấm bảng phủ lên nó một lần: PC vắng mặt bao lâu, cái gì vẫn chạy và cái gì đã đến nơi. Một thông báo cho bạn biết khi PC trở lại và việc so sánh kết thúc ra sao.

### Đánh dấu xong các lần mất internet, tra lại sau, và xem mọi địa chỉ IP (2.8.5)

- **Đánh dấu xong là biến mất:** ghi chú về một lần mất mạng có nút “Đánh dấu đã đọc”. Sau đó nó biến khỏi trang tổng quan, trên PC và trên mọi điện thoại. Trước đây nó nằm lại cả ngày.
- **Lịch sử các lần mất mạng:** PC ghi lại internet mất lúc nào, trong bao lâu, và sau đó mọi thứ có đến được Steam không. PC và điện thoại cho xem dưới “Internet và địa chỉ IP”, kèm số lần, tổng thời gian và lần dài nhất. Giữ bao lâu, lần mất mạng ngắn có tính không và có ghi hay không là do bạn (*Cài đặt → Bộ nhớ đệm*).
- **Thiết bị nào có IP nào:** cùng trang đó liệt kê địa chỉ của PC và các điện thoại của bạn: mạng nhà, mạng di động, VPN, và địa chỉ mà internet nhìn thấy kèm quốc gia. Một cú chạm chép một địa chỉ. Địa chỉ trên internet lấy từ Cloudflare; bạn có thể tắt việc đó.
- **Cloudflare vẫn là Cloudflare:** ứng dụng điện thoại đôi khi ghi “mạng nhà” dù đang kết nối qua Cloudflare. Nó đã coi “chưa biết” là “ở nhà”. Giờ nó hiện con đường mà câu trả lời gần nhất thật sự đã đi, và không hiện gì chừng nào chưa có câu trả lời nào.

### Dây bẫy: thiếu bao nhiêu, vì sao, và sửa thế nào (2.8.6)

- **Không còn “có gì đó không ổn”:** dây bẫy nêu tên mọi game bị ảnh hưởng, kèm số giờ trong chương trình, số giờ ở Steam, độ lệch giữa hai bên và từ khi nào Steam không còn đếm. Bên dưới là nguyên nhân có khả năng nhất, ví dụ một lần mất internet kèm giờ giấc, trên PC và trên điện thoại.
- **Sửa bằng một cú chạm:** “Khởi động lại game” kết thúc game, chạy lại nó và bù thời gian còn thiếu. Với “Tự sửa”, chương trình tự làm việc đó, nhiều nhất hai lần mỗi game; sau đó nó nói còn cách nào khác. Cả hai đều tắt được, và trang cho biết cái gì đã được sửa và Steam có đếm lại không.
- **Báo động sớm hơn:** một bản cập nhật chương trình không còn làm việc chờ bắt đầu lại từ đầu. Với game đã kết thúc, thiếu 30 phút là đủ để báo động thay vì ba giờ. Cả hai ngưỡng đều nằm trong cài đặt.

## Ứng dụng Android tự cập nhật (2.5.2)

- **Tự cập nhật (Android):** Ứng dụng tìm phiên bản mới trên GitHub, tải về và cài đặt. Cho phép nó cài ứng dụng một lần; từ Android 12 trở lên nó không hỏi nữa. Điện thoại cũ hơn hiện câu hỏi của Android mỗi lần. Nút để làm ngay nằm trên đầu phần “Có gì mới”.
- **Theo ý bạn:** Tự cài, tải rồi hỏi, chỉ báo hoặc tắt. Dưới “Nâng cao”: bao lâu nó xem một lần, chỉ khi có Wi-Fi, khi nào được cài, chỉ khi đang sạc.
- **Kiểm tra trước khi cài:** Ứng dụng so mã kiểm tra của tệp với của GitHub và chữ ký của tệp với chữ ký của chính nó. Tệp nào không khớp thì bị xóa.
- **iPhone:** Apple không cho một ứng dụng được cài từ máy tính tự thay thế chính mình. Ứng dụng báo khi có phiên bản mới và dẫn tới tệp.

## Ứng dụng Android: về phiên bản cũ hơn, và một cái tên mới (2.7.5)

- **Về phiên bản cũ hơn:** mở một phiên bản cũ trong nhật ký thay đổi của ứng dụng Android và chạm “Hạ cấp xuống …”. Một cảnh báo nói điều gì có thể trục trặc và bạn mất gì. “Tiếp tục” bị khóa 10 giây. Ứng dụng kiểm tra tệp từ GitHub trước khi dùng nó.
- **Từ v2.7.5 trở đi, mọi thứ vẫn còn:** các phiên bản này thay thế nhau theo cả hai chiều, giữ nguyên các PC đã ghép đôi, cài đặt và thông báo của bạn. Ứng dụng ghi lại cài đặt của bạn trước và điền lại những gì phiên bản cũ đã bỏ khi bạn quay lại.
- **Cũ hơn v2.7.5:** Android chỉ cho phép sau khi gỡ cài đặt, và việc đó xóa các PC đã ghép đôi, cài đặt và thông báo trên điện thoại. Ứng dụng đặt tệp đã kiểm tra vào “Downloads” và cho xem ba bước còn lại. Trên PC không có gì thay đổi.
- **Cập nhật tự động sau đó:** mặc định, ứng dụng chỉ báo cho bạn về phiên bản mới, để nó không tự leo lên lại. Bạn chọn việc này dưới *Cài đặt ứng dụng → Cập nhật ứng dụng → Nâng cao*.
- **Tên mới:** ứng dụng điện thoại giờ tên là *SIA: Remote Control* trên Android và iPhone, viết ngắn dưới biểu tượng là *SIA Remote*. SIA là viết tắt của Steam Idle Automation. Các PC đã ghép đôi của bạn vẫn còn. Trên iPhone không có đường quay lại, vì Apple không cho phép.

## Android: một widget cho màn hình chính (3.1.0)

- **PC của bạn trên màn hình chính:** widget hiện tiến độ, thời gian còn lại và các game đang chạy kèm ảnh bìa, được đổ màu dần khi đến gần mục tiêu. Nó thích ứng với kích thước của mình, từ một dải hẹp đến cả một danh sách. Chạm vào để mở trang phù hợp hoặc game đó, một nút hỏi lại, một nút khác chạy hoặc dừng. Widget chỉ có thể dừng thành tựu, vì ứng dụng luôn hỏi trước khi mở khóa cái nào.
- **Mỗi widget có cài đặt riêng:** PC nào, thời gian chơi, thành tựu, Free Packages hay tất cả trong một cái nhìn, sáng hay tối, độ trong suốt, cỡ chữ, số lượng và thứ tự game và nhiều nữa. Thêm nó trong cài đặt ứng dụng hoặc bằng cách nhấn giữ một chỗ trống trên màn hình chính; từ Android 12 trở lên, nhấn giữ widget để đổi nó.
- **Nhẹ cho pin, cả khi xa nhà:** nó hỏi mỗi 30 phút (chỉnh được, hoặc chỉ khi chạm), tạm nghỉ khi pin yếu và cũng hoạt động qua hộp thư Cloudflare của bạn. Khi ứng dụng hoặc “Báo ngay” đang bật, nó chỉ nghe ké. Nếu không liên lạc được với PC, những con số cuối cùng vẫn còn kèm giờ của chúng. Trong demo, nó chỉ hiện chiếc PC bịa ra.
- **Android: có thể tắt “Hiện ảnh bìa game”:** khi đó cả ứng dụng lẫn widget đều không tải ảnh từ Steam. Chính sách quyền riêng tư đã hứa công tắc này từ trước, nhưng đến giờ chỉ ứng dụng iPhone có nó.

## iPhone: widget đuổi kịp Android (3.1.3)

- **Bản lớn, thời gian còn lại và nút bấm:** widget giờ có cả cỡ lớn, và cỡ cực lớn trên iPad, với danh sách các game đang chạy có ảnh bìa được đổ màu dần. Nó hiện thời gian còn lại. Một nút hỏi lại, một nút khác chạy hoặc dừng, cả hai đều không cần mở ứng dụng. Ở đó thành tựu chỉ có thể được dừng, vì ứng dụng luôn hỏi trước khi mở khóa cái nào.
- **Mỗi widget có cài đặt riêng:** nhấn giữ nó và chọn “Sửa widget”. PC nào, phần nào hay tất cả trong một cái nhìn, sáng hay tối, màu, cỡ chữ, số lượng và thứ tự game, bao lâu nó hỏi một lần và nhiều nữa.
- **Nó tự hỏi PC:** mỗi 30 phút trừ khi bạn chọn khác, cả qua hộp thư Cloudflare của bạn. Ở Chế độ nguồn điện thấp, nó tạm nghỉ. Nếu không liên lạc được với PC, những con số cuối cùng vẫn còn kèm giờ của chúng.
- **Widget trống sẽ nói vì sao:** một cú chạm dẫn tới trang mới trong ứng dụng với lý do, hướng dẫn và bản xem trước. Tệp iPhone giờ nêu tên ngăn kéo mà ứng dụng và widget dùng chung, để AltStore và SideStore thiết lập được nó. Với Sideloadly và Apple ID miễn phí, widget có lẽ vẫn sẽ trống.

## Cài đặt trên điện thoại theo thứ tự mới, ở đâu cũng giống nhau ngay từ đầu (3.1.5)

- **Mọi cài đặt PC ở một chỗ:** ở tận dưới cùng trang của PC trong ứng dụng điện thoại giờ có mục “Mọi cài đặt PC”. Nó cũng chứa trang giao diện của PC, và nhiều nút cũng hoạt động từ đó, ví dụ kiểm tra lại hoặc gửi thông báo thử. Những gì chỉ làm được trên PC, như nhập khóa, đăng nhập và xóa, được liệt kê đích danh ở đó thay vì đơn giản là thiếu.
- **Cùng cài đặt ở mọi nơi, bật ngay từ đầu:** ngay phía trên, bạn chọn có chia sẻ không và chia sẻ gì. PC và các điện thoại của nó giờ tự thống nhất với nhau. Điện thoại nói điều đó một lần, và một cú chạm hoàn tác rồi đưa cài đặt riêng của nó trở lại. Ai từng nói không thì được để yên.
- **Công tắc mới trên PC:** “Cho điện thoại tham gia đồng bộ” trong cài đặt điều khiển từ điện thoại, bật ngay từ đầu. Điện thoại không được đổi cài đặt thì bị bỏ ra ngoài.
- **Vẫn không bao giờ chia sẻ:** giao diện, màu và mọi thứ bí mật. Những gì khiến điện thoại có thể tự khóa mình ở ngoài vẫn chỉ đổi được trên PC.

## Ứng dụng Android và iPhone ngang hàng nhau (3.1.4)

- **Android, không cần mở ứng dụng:** tiến độ trực tiếp có thể giới hạn ở thời gian chơi, thành tựu hoặc gói miễn phí, dừng tất cả bằng một nút và hiện đếm ngược tới game kế tiếp sẽ xong. Nhấn giữ biểu tượng ứng dụng để có trạng thái, thời gian chơi, gói miễn phí và dừng.
- **Android, trong ứng dụng:** chạy và dừng một game ngay từ danh sách, chia sẻ trang cửa hàng của nó, lọc thành tựu của nó và xem bạn đã mở chúng khi nào. Cài đặt mới: bao lâu các con số làm mới một lần, hỏi trước khi dừng, rung, và che bản xem trước trong trình chuyển ứng dụng (Android 13 trở lên).
- **iPhone:** danh sách tự tải tiếp khi bạn đến cuối. Nếu iOS chặn máy ảnh hoặc thông báo, ứng dụng giờ nói rõ và dẫn tới đúng cài đặt thay vì hiện một khung đen hoặc chẳng hiện gì.
- **Cùng nhịp:** những cài đặt này giờ đi qua lại giữa Android và iPhone, kể cả việc bảng xếp hạng tính những giờ nào. Màu và giao diện vẫn riêng trên từng thiết bị. Những gì chỉ một hệ thống cho phép thì ở lại đó, ví dụ tự cập nhật trên Android.

## Một nút Lưu thay vì đổi mọi thứ ngay lập tức (3.1.6)

- **Nút Lưu:** những cài đặt dựng lại danh sách đang chạy (phút mỗi game, mục tiêu, thứ tự, loại trừ và nhiều nữa) giờ chờ đến khi bạn bấm “Lưu”. Việc lưu dừng mọi game đang chạy và chạy lại với cài đặt mới. Thời gian chúng đã chạy vẫn được tính.
- **Android và iPhone:** cùng những cài đặt đó có cùng nút đó. Nhiều thay đổi được gửi tới PC cùng một lần.

## So sánh thành tựu (3.2.6)

- **Cả trên Android và iPhone:** “So sánh thành tựu” trên trang thống kê của ứng dụng và trên trang của mỗi game: bảng xếp hạng, một người bạn và mọi thành tựu của một game kèm ngày. Trên PC, bạn quyết định điện thoại nào được xem (`remote_friend_achievements`): như với số giờ, tất cả, những cái có “Điều khiển”, chỉ điện thoại quản trị hoặc không cái nào. Trên đường đi nó được mã hóa, và điện thoại không lưu gì trong số đó.

## Toàn bộ ứng dụng điện thoại theo thời gian thực (3.7.1)

- **Chuyện gì xảy ra trên PC, điện thoại thấy ngay:** mọi trang hiển thị nội dung từ PC của bạn đều tự cập nhật, tối đa mỗi giây một lần. Điều này áp dụng cho trang tổng quan, các danh sách, thống kê, lượt tải xuống và mọi trang khác. Trước đây mỗi trang cứ vài giây lại hỏi một lần.
- **Chỉ gửi phần thay đổi:** PC chờ đến khi có gì đó khác đi rồi chỉ gửi đúng phần đó. Khi không có gì xảy ra thì gần như không gửi gì.
- **Ra ngoài cũng miễn phí:** qua hộp thư Cloudflare của bạn, ứng dụng giờ giữ một đường dây mở trong lúc bạn đang xem. Cloudflare tính hai mươi tin nhắn trên đó là một yêu cầu. PC cũng tự đếm: sau nhiều giờ trong một ngày, nó gửi thưa hơn, cứ 5 giây rồi 30 giây một lần, để hạn mức miễn phí đủ dùng.
- **Thiết lập hộp thư thêm một lần:** đường dây mở cần phiên bản mới của hộp thư. PC sẽ nhắc bạn, chỉ mất vài cú nhấp và không phải ghép nối lại điện thoại nào. Cho đến lúc đó, khi ra ngoài ứng dụng vẫn hỏi vài giây một lần như trước.
- **Android và iPhone:** cả hai ứng dụng đều làm được. Trong phần cài đặt của ứng dụng, “Cập nhật theo thời gian thực” có các lựa chọn “Luôn luôn”, “Chỉ khi kết nối trực tiếp” và “Tắt”. Tính năng này chưa được thử trên iPhone thật.

## Tối chơi game cùng bạn bè trên Steam (3.6.7)

- **Trên Android và iPhone:** cùng những nhóm, bộ lọc và bốc thăm đó, có cả trong bản demo. Bạn quyết định trên PC điện thoại nào được xem (`remote_night`): như với số giờ, tất cả, máy có quyền “Điều khiển”, chỉ điện thoại quản trị hoặc không máy nào. Tên được truyền mã hóa, và điện thoại không lưu lại gì.
- Khi đó tên bạn bè và những game họ có đi từ PC này tới điện thoại, luôn qua đường truyền mã hóa. Steam vốn đã hiện cả hai cho mọi người, và điện thoại không lưu lại gì.

## So sánh thời gian chơi với bạn bè, cả trên điện thoại (3.2.1)

- **Android và iPhone:** phần so sánh với bạn bè Steam giờ mở được từ trang thống kê của ứng dụng: hạng của bạn, ai ở ngay trên và dưới bạn, tất cả mọi người theo thứ tự, và mỗi game bên cạnh người bạn chơi nó nhiều nhất. Mọi giờ hoặc hai tuần gần nhất, có tìm kiếm.
- **Một người bạn:** chạm vào một cái tên để thấy mọi game cả hai cùng có đặt cạnh nhau, tất cả hoặc chỉ những game mà một trong hai đang dẫn trước. “Đọc lại” hỏi Steam lần nữa, thông qua PC.
- **Tên nằm trong tay bạn:** chúng chỉ đến các điện thoại đã ghép đôi và chỉ qua đường truyền đã mã hóa, và điện thoại không lưu gì trong số đó. Điện thoại nào được thấy chúng thì đặt trên PC: tất cả, những cái có quyền “Điều khiển”, chỉ điện thoại quản trị hoặc không cái nào (`remote_friends`).

## Cả hai thời gian trên điện thoại: cho trò chơi hiện có, và gồm mọi gói miễn phí (3.7.2)

- **Nửa chặng đường, nhưng nói thật:** khi Free Packages đang chạy, trang thời gian chơi trên điện thoại hiển thị hai thời gian, mỗi cái kèm phần trăm riêng, giống nhau trên Android và iPhone: đến khi các trò chơi hiện có xong, và đến khi mọi thứ Free Packages còn mang về cũng xong. Bên dưới ghi còn bao nhiêu gói sẽ đến và khi nào tất cả dự kiến hoàn thành. Trang trên trình duyệt cũng hiển thị điều này.
- **Một ước tính cho tất cả:** ứng dụng máy tính, điện thoại và trang trên trình duyệt nay tính bằng cùng các con số. Trước đây điện thoại không biết rằng Free Packages liên tục thêm trò chơi, hay thành tựu chiếm chỗ của thời gian chơi.

## Đăng nhập Steam bằng điện thoại hoạt động trở lại, có báo trước khi hết hạn (3.7.3)

- **Steam muốn tận mắt nhìn thấy:** ứng dụng Steam không còn chấp nhận liên kết đăng nhập do ứng dụng khác mở, nó nhất định đòi quét mã. Vì vậy PC nay hiện mã QR lớn trước mọi thứ, và ứng dụng điện thoại dẫn đến trình quét của Steam, giống nhau trên Android và iPhone. Nếu ứng dụng Steam nằm trên thiết bị thứ hai, điện thoại cũng có thể tự hiện mã.
- **Báo trước khi đèn tắt:** nếu đăng nhập không thể tự gia hạn nữa, chẳng hạn sau khi cài Windows mới, PC và điện thoại sẽ nói ngay khi nó còn hiệu lực, kèm số giờ còn lại. Trước đây nó cứ thế dừng lại sau một ngày. Cả hai đều tắt được.

## Thời gian chơi được ghép từ các khối, trên trang riêng của nó (3.1.7)

- **Khối thay cho một danh sách cài đặt dài:** cái gì chạy, trong bao lâu và theo thứ tự nào giờ được đặt ngay trên trang Thời gian chơi. Một kế hoạch gồm các khối chạy lần lượt, ví dụ: trước hết game trả phí lên đến 36 đến 384 giờ, rồi mọi game miễn phí lên đến 10 giờ. Bạn có thể giữ nhiều kế hoạch và chuyển qua lại giữa chúng.
- **Android và iPhone:** cùng những khối đó mở được từ trang Thời gian chơi của ứng dụng.

## Lính canh thẻ (3.3.1)

- **Cả trên Android và iPhone:** trang thẻ bài cho biết PC xem lần cuối khi nào, khi nào xem lại và vì sao nó đang chờ. Mọi cài đặt cũng có ở đó.

## Canh và lưu các mod Workshop của bạn (3.5.9)

- **Trên Android và iPhone:** cùng danh sách đó có tìm kiếm và bộ lọc, có cả trong bản demo. Từ đó bạn có thể bắt đầu một lần xem mới hoặc một lần chép; các tệp luôn ở lại trên PC, và thư mục không bao giờ được gửi đi.
- Điện thoại thấy các mod với tình trạng và kích thước, không bao giờ thấy thư mục của PC này. Bản sao luôn nằm trên PC. Game đã ẩn vẫn ẩn.

## Chương trình bắt đầu và kết thúc cùng game của bạn (3.5.8)

- **Trên Android và iPhone:** bạn thấy chương trình nào đang mở và vừa xảy ra chuyện gì, có cả trong bản demo, và bật tắt được từng cái. Điện thoại không thể thêm hay mở chương trình, và không bao giờ thấy tệp hay thư mục.
- Điện thoại thấy tên các chương trình, chúng có đang mở không và chuyện gì xảy ra gần nhất, không bao giờ thấy tệp hay thư mục. Điện thoại được phép điều khiển có thể bật hoặc tắt một chương trình. Chúng không thể thêm cũng không thể chạy chương trình nào.

## Game của bạn từ cửa hàng khác, so với Steam (3.5.6)

- **Trên Android và iPhone:** cùng danh sách đó có tìm kiếm và bộ lọc, có cả trong bản demo. Thư mục không bao giờ được gửi đi, game bị ẩn không xuất hiện, và bạn quyết định điện thoại nào được xem.
- Điện thoại nhận tên, cửa hàng, game có được cài hay không, số giờ của bạn và sự trùng khớp với Steam. Nó không bao giờ nhận thư mục. Game đã ẩn thì ở ngoài.

## Ghi chú, điểm và trạng thái của riêng bạn cho mọi game (3.5.5)

- **Trên Android và iPhone:** đọc, viết, chấm điểm và ghim ngay trên ghế sofa, có cả trong bản demo. Nếu trong lúc đó ghi chú đã bị đổi trên PC thì không gì bị ghi đè; bạn được báo thay vào đó. Điện thoại không giữ bản sao, và bạn quyết định điện thoại nào được xem ghi chú.
- Điện thoại nhận mọi thứ bạn viết, điểm, trạng thái và số giờ của bạn, luôn được mã hóa. Nó không giữ lại gì cả. Điện thoại được phép điều khiển thì cũng viết được. Game đã ẩn không được gửi.

## Xem bản lưu trong Steam Cloud và chép chúng về PC (3.5.3)

- **Trên Android và iPhone:** cùng danh sách đó có tìm kiếm và bộ lọc, có cả trong bản demo, và một nút bảo PC chép một game hoặc tất cả. Bản sao luôn nằm trên PC, và điện thoại không thấy tên tệp nào.
- Điện thoại thấy các game kèm số lượng và dung lượng tệp, không bao giờ thấy tên hay nội dung tệp. Bản sao luôn về PC. Game đã ẩn thì không gửi.

## Ngay lúc này có bao nhiêu người đang chơi game của bạn (3.5.2)

- **Trên Android và iPhone:** cùng danh sách đó có tìm kiếm và bộ lọc, có cả trong bản demo. Game bị ẩn không xuất hiện.
- Điện thoại nhận tên các game của bạn, bao nhiêu người đang chơi chúng và số giờ của bạn. Game đã ẩn không được gửi.

## Xem, đổi và lấy lại tùy chọn khởi chạy của mọi game (3.5.0)

- **Trên Android và iPhone chỉ để đọc:** một tùy chọn khởi chạy có thể mở bất kỳ chương trình nào, nên không điện thoại nào đổi được. Mật khẩu và khóa trong đó được bôi đen trước khi PC gửi đi.
- Chỉ để đọc: tùy chọn khởi chạy có thể mở bất kỳ chương trình nào, nên chỉ được sửa trên PC. Mật khẩu và khóa trong đó bị bôi đen, game đã ẩn không được gửi.

## Xem game của bạn còn thiếu DLC nào và chúng giá bao nhiêu (3.4.9)

- **Cả trên Android và iPhone:** trang “DLC cho game của bạn” trong thư viện hiện cùng các danh sách đó. Điện thoại không lưu gì trong số đó.
- Điện thoại nhận tên và giá các DLC còn thiếu, và số DLC bạn có của mỗi game. Game đã ẩn thì không gửi.

## Xem game nào của bạn không còn mua được nữa (3.4.7)

- **Cả trên Android và iPhone:** trang “Không còn bán” trong thư viện hiện cùng danh sách đó. Điện thoại không lưu gì trong số đó.
- Điện thoại nhận tên các game này, thời điểm chúng biến mất và số giờ của bạn trong đó, nếu muốn thì cả game trong danh sách ước. Game đã ẩn không được gửi.

## Nhìn một cái biết hết lượt tải của Steam (3.4.6)

- **Cả trên Android và iPhone:** trang “Tải xuống của Steam” trong thư viện hiện y như vậy. Điện thoại được phép điều khiển có thể cho việc treo nhường đường hoặc chạy tiếp. Điện thoại không lưu gì trong số đó.
- Điện thoại nhận tên và dung lượng những gì Steam đang tải và đã tải, tốc độ, và việc treo có nhường đường không. Không có thư mục. Điện thoại được phép điều khiển có thể cho việc treo nhường đường hoặc chạy tiếp.

## Xử lý chồng game đáng xấu hổ của bạn (3.4.4)

- **Cả trên Android và iPhone:** trang “Chồng game đáng xấu hổ” trong thư viện hiện cùng các danh sách đó. Điện thoại được phép điều khiển còn đặt được trạng thái của game. Điện thoại không lưu gì trong số đó.
- Điện thoại nhận tên các game của bạn với tình trạng, số giờ tự chơi, thời gian phá đảo và lần cuối bạn thật sự chơi. Nó cũng có thể đặt tình trạng của game.

## Tủ cúp với những thành tựu hiếm nhất của bạn (3.4.3)

- **Cả trên Android và iPhone:** trang “Tủ cúp” trong thư viện hiện cùng các danh sách và công tắc đó. Điện thoại không lưu gì trong số đó.
- Điện thoại nhận tên các thành tựu hiếm nhất của bạn cùng game của chúng, số điểm và các tổng. Game đã ẩn thì ở ngoài.

## Nhật ký những gì bạn thật sự đã chơi (3.4.1)

- **Cả trên Android và iPhone:** trang “Nhật ký chơi” trong thư viện hiện cùng các danh sách đó. Điện thoại không giữ gì trong số đó và không xóa được gì.
- Điện thoại nhận được bạn chơi game nào lúc nào và bao lâu, cùng giờ thật của thư viện. Không gì có thể bị sửa hay xóa từ điện thoại.

## Game nào có thể ra đi khi ổ đĩa đầy (3.4.0)

- **Cả trên Android và iPhone:** trang “Dọn chỗ trống” trong thư viện hiện mọi ổ đĩa và cùng danh sách đó. Điện thoại được phép điều khiển PC có thể bảo vệ một game. Không gì có thể bị gỡ từ điện thoại.
- Điện thoại nhận tên ngắn của mỗi ổ đĩa, dung lượng trống, cùng tên, kích thước, số giờ tự chơi, lần chơi cuối và tuổi của bản sao lưu bản lưu của mỗi game. Không có thư mục. Không thể gỡ gì từ điện thoại.

## Ảnh chụp màn hình tự được chép vào thư mục của riêng bạn (3.3.8)

- **Cả trên Android và iPhone:** trang “Ảnh chụp màn hình” trong thư viện cho biết mỗi game có bao nhiêu ảnh và bao nhiêu ảnh đã có bản sao. Điện thoại được phép điều khiển PC có thể cho chép ảnh mới. Ảnh xem trước nhỏ trên điện thoại tắt cho đến khi bạn cho phép trên PC, vì ảnh chụp màn hình có thể lộ cuộc trò chuyện hoặc tên người.
- Chỉ tên game, số lượng, ngày và kích thước tới các điện thoại đó. Điện thoại được phép điều khiển cũng có thể cho chép ảnh mới.
- Tắt cho đến khi bạn bật, vì ảnh chụp màn hình có thể lộ chat hoặc tên. Chỉ hình xem trước nhỏ của Steam được gửi, rộng khoảng 200 pixel, qua đường truyền mã hóa, và chỉ khi bạn mở một game trong ứng dụng. Điện thoại không lưu lại.

## Kiểm tra Steam nhận ra khi Steam thay đổi gì đó (3.3.7)

- **Cả trên Android và iPhone:** trang “Kiểm tra Steam” trong thư viện hiện mọi dòng, dòng nào cần xem thì đứng trước. Điện thoại được phép điều khiển PC có thể bắt đầu một lần kiểm tra. Trên PC, bạn chọn điện thoại nào được xem.
- Trang này chỉ cho biết câu trả lời nào đúng như mong đợi, không bao giờ cho biết trong đó viết gì.

## Cấp độ Steam của bạn và cách lên cấp rẻ nhất (3.3.5)

- **Cả trên Android và iPhone:** trang “Cấp độ Steam” trong thư viện hiện cấp độ, mục tiêu và danh sách. Điện thoại được phép điều khiển PC có thể bảo nó hỏi lại Steam và tìm bộ rẻ hơn. Trên PC, bạn chọn điện thoại nào được xem.
- Cấp độ, XP và các huy hiệu của con đường rẻ nhất tới các điện thoại đó. Điện thoại được phép điều khiển cũng có thể cho PC hỏi lại Steam.

## Bản lưu tự được sao lưu (3.3.4)

- **Cả trên Android và iPhone:** trang “Bản lưu” trong thư viện cho biết game nào có bản sao lưu, từ khi nào và lớn cỡ nào. Điện thoại được phép điều khiển PC có thể bắt đầu sao lưu ở đó. Không tệp nào từng đi tới điện thoại, và bản sao lưu chỉ được đưa trở lại trên PC.
- Chỉ tên game cùng ngày và kích thước của bản sao lưu tới các điện thoại đó, không bao giờ có tệp. Điện thoại được phép điều khiển cũng có thể bắt đầu sao lưu.

## Giá mong muốn cho danh sách ước của bạn (3.3.3)

- **Cả trên Android và iPhone:** trang “Danh sách ước và báo giảm giá” trong thư viện hiện giá, giá thấp nhất và khi nào ưu đãi kết thúc, có tìm kiếm và bộ lọc. Điện thoại được phép điều khiển PC có thể đặt giá mong muốn ở đó. Trên PC, bạn chọn điện thoại nào được xem danh sách, và điện thoại không giữ lại gì.
- Khi đó danh sách, giá của nó và mong muốn của bạn đi từ PC này tới các điện thoại đó, chỉ qua đường truyền mã hóa. Để đổi một mong muốn cần điện thoại được phép điều khiển.

## Mua thẻ còn thiếu (3.2.7)

- **Cả trên Android và iPhone:** “Mua thẻ còn thiếu” trong thống kê và trên trang thẻ bài. PC làm phép tính, điện thoại mở trang của Steam trong trình duyệt của nó, nơi bạn phải đã đăng nhập.
- Trên Steam, hãy kiểm tra giá và bấm nút ở đó. Steam đặt lệnh mua và cần đủ tiền trong Ví Steam. Thẻ đã mua không thể bán hay trao đổi trong một tuần. Lệnh mua còn đang mở không được tính ở đây.
- **Tất cả, không chỉ mười bộ đầu:** PC giờ đọc dần giá của mọi bộ thẻ phù hợp, dù điện thoại có đang mở hay không. PC hỏi Steam đủ chậm, nên danh sách dài mất vài giờ. Sau khi khởi động lại, PC tiếp tục từ chỗ đã dừng. (3.9.8)
- **Giá cũ vẫn hiện, kèm ngày:** trước đây giá biến mất sau sáu giờ và lại thành “chưa rõ giá”. Giỏ hàng vẫn không bao giờ được điền theo giá cũ; PC hỏi lại Steam trước. (3.9.8)
- **Bạn thấy đã đến đâu:** PC và điện thoại hiện chẳng hạn “120 trên 507” và cho biết vì sao còn thiếu giá. (3.9.8)
- **Hoàn thành thứ đã bắt đầu trước:** danh sách giờ chỉ hiện những gì huy hiệu kế tiếp của mỗi bộ còn thiếu, nên 22 thẻ mỗi bộ chỉ còn vài thẻ. Cách tính đến cấp huy hiệu đã chọn chỉ cách một lần chạm. (4.0.1)
- **Sắp xếp theo ý bạn:** ít thẻ thiếu nhất, rẻ nhất, chơi nhiều nhất hoặc theo tên, giờ có cả trên điện thoại. (4.0.1)
- **Nó mang lại gì:** trang cho biết cấp Steam kế tiếp cần bao nhiêu huy hiệu và khoảng bao nhiêu tiền, và tất cả các bộ đang mở cho tổng cộng bao nhiêu XP. Các bộ đã đủ và những thẻ còn có thể rơi miễn phí được tính riêng. (4.0.1)

## Vô hình với bạn bè (3.2.9)

- **Cả trên Android và iPhone:** các trang thời gian chơi và thành tựu cho biết bạn có đang ẩn không, và “Hiện tôi ngay” hoặc “Ẩn tôi lại” đổi điều đó cho lượt chạy này. Mọi cài đặt cũng có trên điện thoại.
- Trong lúc treo game, Steam hiện bạn là ngoại tuyến với bạn bè. Sau đó trạng thái cũ quay lại. Việc này không thay đổi gì trên hồ sơ của bạn: số giờ và các game chơi gần đây vẫn hiện ở đó, đúng như cài đặt quyền riêng tư cho phép.

## Giá đã trả (3.3.0)

- **Cả trên Android và iPhone:** trang “Giá đã trả” trong thư viện cho xem tổng tiền, các lần mua và thời hạn, có tìm kiếm và bộ lọc. Chỉ điện thoại quản trị thấy nó trừ khi bạn chọn khác trên PC, và điện thoại không giữ gì.
- Khi đó những gì bạn đã mua và giá của chúng đi từ PC này tới các điện thoại ấy, chỉ qua đường truyền mã hóa. Không đọc hay gửi dữ liệu thanh toán.

## Bán cả kho đồ theo tốc độ của riêng bạn (3.2.5)

- **Android và iPhone:** khi PC đang bán, trang chủ hiện y như vậy với tạm dừng, dừng và tốc độ. Điện thoại không bao giờ bắt đầu một lần bán và không bao giờ xác nhận.
- **Để Steam Guard theo kịp:** nếu muốn, hãy nghỉ lâu hơn sau một số vật phẩm, chờ khi còn quá nhiều tin bán chưa được xác nhận, và chọn thứ tự (như trong danh sách, đắt nhất hoặc rẻ nhất trước, từng game một). Việc xác nhận vẫn là của bạn, trong ứng dụng Steam.

## Ẩn từng game trong mọi danh sách (3.2.2)

- **Android và iPhone:** chạm vào một game, rồi “Ẩn game”. Trang *Danh sách* cho biết bao nhiêu game đang ẩn và đưa một hoặc tất cả trở lại.
- **Nó vẫn chạy tiếp:** game đã ẩn vẫn được treo và vẫn tính vào các tổng số. Đó là điểm khác với danh sách loại trừ, thứ dừng một game nhưng vẫn hiện nó.

## Ứng dụng Android: thử mà không cần PC (2.9.0)

- **Demo:** *Dùng thử bản demo* trên trang đầu còn trống (hoặc ở cuối phần cài đặt ứng dụng) mở một chiếc PC bịa với những game bịa. Mọi trang đều mở và dùng được, không gì được gửi đi. Ứng dụng iPhone đã có cái này từ lâu.
- **Ứng dụng làm gì, gói trong một chỗ:** Ở cuối phần cài đặt ứng dụng, giờ bạn tìm thấy ứng dụng để làm gì, quy định của Steam nói gì về nó, chính sách quyền riêng tư và mã nguồn.
- **Sẵn sàng cho Google Play:** Mỗi bản phát hành giờ cũng chứa tệp dành cho cửa hàng (`Google-Play.aab`). Ứng dụng bên trong không có phần tự cập nhật riêng, vì ở đó Google Play lo việc này. Ứng dụng từ GitHub vẫn tự cập nhật như trước.
- **Trong demo bạn chỉ thấy demo:** khi nó đang mở, các thông báo, thông báo thường trực, ô cài đặt nhanh và widget chỉ nói về chiếc PC bịa ra. PC thật của bạn vẫn treo game tiếp, nhưng điện thoại không báo về nó. Khi bạn rời demo, mọi thứ tự trở lại, và thời gian ở trong demo không bị tính là mất kết nối. Nếu bạn để demo mở rồi cất điện thoại đi, PC của bạn sẽ báo lại sau khoảng một giờ. (2.9.9)
- **Android: “Tiến độ trực tiếp” tắt ngay:** trước đây tiến độ trên thanh trạng thái còn nằm lại tới bốn phút sau khi bạn tắt nó, vì điện thoại vẫn chờ PC trả lời. Giờ nó biến mất tức thì và không quay lại, kể cả sau khi tắt rồi bật thông báo. Thông báo nhỏ im lặng thuộc về “Báo ngay”; Android bắt buộc phải có nó khi đường truyền đang mở. (2.9.9)

## Quản lý điện thoại: mỗi điện thoại một khóa và quyền riêng (2.5.7)

- **Từng điện thoại một:** *Cài đặt → Điều khiển từ điện thoại* liệt kê mọi điện thoại đã ghép đôi kèm tên, thiết bị, lần cuối được thấy và qua đường nào. Mỗi cái có thể đổi tên và đăng xuất riêng, những cái khác vẫn được ghép đôi.
- **Quyền:** Chỉ xem, Điều khiển hoặc Quản trị cho từng điện thoại. Chỉ điện thoại quản trị mới được quản lý những cái khác. PC kiểm tra quyền ở từng yêu cầu một; ứng dụng chỉ ẩn đi những gì không được phép.
- **Đã đăng xuất nghĩa là ra ngoài, cả khi đi đường:** Mỗi điện thoại giờ có khóa riêng tới PC và tới hộp thư Cloudflare. Trước giờ, một mã mới không đóng hộp thư với các điện thoại cũ. PC nhờ bạn thiết lập lại một hộp thư cũ thêm một lần; các điện thoại không nhận ra gì cả.
- **Không phải ghép đôi lại:** Các điện thoại đã ghép đôi vẫn tiếp tục như trước và tự lấy khóa của mình bằng ứng dụng mới. Điện thoại nào bị đăng xuất thì báo một cách tử tế và đề nghị ghép đôi lại.
- **Cả khi không có cửa sổ:** `steam-idle phones` làm y như vậy trên dòng lệnh, và một điện thoại quản trị làm được trong ứng dụng điện thoại.

## Cài đặt của chương trình trên điện thoại (2.9.8)

- **Gần như mọi công tắc, con số và lựa chọn của chương trình PC giờ đều có trên điện thoại:** dưới *Cài đặt → Cài đặt chương trình*, với cùng các trang như trong cửa sổ. Những gì bạn đổi có hiệu lực trên PC ngay lập tức, ở nhà và khi ra ngoài.
- **Tìm thay vì cuộn:** một ô tìm kiếm đi qua mọi trang. Mỗi cài đặt cho biết nó làm gì và mức nào được khuyên dùng, và một cú chạm đưa mức khuyên dùng trở lại.
- **Bạn quyết định ai được phép:** điện thoại có quyền “Chỉ xem” thì chỉ nhìn. Có thể tắt *Điện thoại có quyền “Điều khiển” được đổi cài đặt của chương trình*. Các trang về truy cập, đăng nhập và dịch vụ khác luôn cần điện thoại quản trị.
- **Vẫn chỉ có trên PC:** bảng, đăng nhập, nút, giao diện và vài thứ có thể khóa bạn ở ngoài. Mật khẩu và khóa không bao giờ được truyền đi, điện thoại chỉ thấy có lưu cái nào hay không. Từng bước sẽ có thêm.

## Tên của thiết bị này (2.7.3)

- **Không còn “iPhone” vô danh:** PC giờ tự hiện đúng kiểu máy, ví dụ “iPhone 17 Pro”. Các điện thoại đã ghép đôi báo điều đó vào lần tới chúng liên lạc với PC, không ai phải ghép đôi lại.
- **Tên trong cài đặt iPhone:** Apple giấu nó với các ứng dụng. Ứng dụng Phím tắt thì được đọc và chuyển nó sang: *Cài đặt → Tên của thiết bị này* trong ứng dụng điện thoại cho xem bốn bước. Với một tự động hóa, nó tự luôn cập nhật.
- **Hoặc một cái tên của riêng bạn:** cũng ở đó, bạn có thể gõ một cái tên, hoặc luôn hiện kiểu máy. Tên được đặt trên PC đứng trước.

### Điện thoại Android hiện kiểu máy (2.8.7)

- **“Galaxy S24 Ultra” thay vì “SM-S928B”:** trong danh sách điện thoại, một điện thoại Android giờ tự hiện dưới tên kiểu máy mà nó được bán. Ứng dụng mang theo hơn 12.000 điện thoại và máy tính bảng từ danh sách thiết bị công khai của Google, không gì được tra cứu trực tuyến.
- **Bạn quyết định:** *Cài đặt ứng dụng → Tên của thiết bị này* cho chọn kiểu máy (khuyên dùng), tên trong cài đặt Android hoặc một cái tên của riêng bạn. Tên được đặt trên PC đứng trước.
- **Hãng đứng trước, nếu bạn thích:** một công tắc mới biến “Pixel 8” thành “Google Pixel 8” và “iPhone 17 Pro” thành “Apple iPhone 17 Pro”. Nó có trên Android và trên iPhone, và ban đầu tắt.
- **Không phải ghép đôi lại:** các điện thoại đã ghép đôi báo điều đó vào lần tới chúng liên lạc với PC. Từ giờ chúng cũng báo tên mới hoặc phiên bản Android mới.
- **iPhone: công tắc hãng sản xuất dễ thấy:** “Hiện hãng sản xuất trước kiểu máy” giờ nằm ngay trong *Cài đặt ứng dụng*, không chỉ ẩn sau “Tên của thiết bị này”. Khi điện thoại dùng tên riêng của nó, công tắc cho biết rằng hiện nó không thay đổi gì. Android cũng nói như vậy. (2.9.3)

## Nhắn tin giữa PC và điện thoại, mã hóa đầu cuối (2.5.8)

- **Viết cho nhau:** Trang mới *Nhắn tin* gửi tin nhắn từ PC tới điện thoại và ngược lại. Với nhiều điện thoại, có trò chuyện riêng và nhóm, cả từ điện thoại tới điện thoại. Ở nhà qua Wi-Fi, khi ra ngoài qua hộp thư Cloudflare của chính bạn.
- **Mã hóa đầu cuối:** Thiết bị gửi niêm phong mọi tin nhắn, và chỉ thiết bị nhận mới mở được. Cả Cloudflare lẫn, giữa hai điện thoại, chiếc PC ở giữa đều không đọc được. Khóa cũ được vứt bỏ thường xuyên, và điện thoại đã bị đăng xuất không nhận tin nhắn mới.
- **Tối mật:** Che tin nhắn cho đến khi ai đó chạm vào, cho chúng tự hủy sau khi đọc, đối chiếu một mã an toàn 60 chữ số, hoặc hủy sạch mọi thứ bằng một nút.
- **Bạn quyết định:** Thông báo tiết lộ điều gì, người khác có thấy bạn đã đọc gì chưa, tin nhắn ở lại bao lâu và khóa được đổi thường xuyên đến đâu. Trong ứng dụng, “Những gì được bảo vệ” nói cái gì an toàn và cái gì không.

**Những gì được bảo vệ**

- Mỗi tin nhắn được niêm phong trên thiết bị gửi và chỉ mở được trên thiết bị nhận (HPKE với X25519 và AES-256, ký bằng Ed25519). Cloudflare không đọc được, và giữa hai điện thoại thì PC ở giữa cũng không.
- PC thấy ai nhắn cho ai, khi nào và khoảng bao nhiêu. Cloudflare chỉ thấy có gì đó đi ngang qua.
- Khóa của thư được thay thường xuyên rồi vứt đi. Thứ ai đó ghi lại hôm nay thì vài tuần sau không mở được nữa, kể cả khi trộm được thiết bị.
- Không được bảo vệ: thiết bị đang mở khóa hoặc nhiễm mã độc, ảnh chụp màn hình, người nhìn trộm qua vai bạn. Trước khi bạn đối chiếu mã an toàn, khóa đầu tiên được tin tưởng tạm. Máy tính lượng tử tương lai có thể mở các thư đã bị ghi lại.
- Khi dùng cùng cài đặt trên mọi thiết bị, các thiết bị tham gia báo cài đặt cho nhau, được niêm phong như mọi tin nhắn. Không thiết bị nào tham gia nếu chưa đồng ý ngay trên chính nó. Ai tham gia cũng có thể đổi cài đặt cho các thiết bị khác, ví dụ khi nào xóa tin nhắn cũ.
- Chưa có chuyên gia bên ngoài nào kiểm tra trình nhắn tin này. Mã phóng tên lửa thật thì vui lòng tiếp tục dùng điện thoại đỏ.

**Nhắn tin: cùng cài đặt trên mọi thiết bị (2.9.5)**

- **Một công tắc, và mọi thiết bị thống nhất:** bật “Cùng cài đặt trên mọi thiết bị” trong cài đặt nhắn tin. Đổi gì đó trên một thiết bị, ví dụ tin nhắn ở lại bao lâu, thì nó đổi trên PC và trên mọi điện thoại tham gia, trò chuyện riêng lẫn nhóm.
- **Hỏi một lần, rồi không bao giờ nữa:** mỗi thiết bị khác hiện câu hỏi một lần, và ở đó không gì thay đổi trước khi bạn nói có. Sau đó nó tự chạy, cả khi ra ngoài. Thiết bị nào đang tắt sẽ bắt kịp vào lần tới nó có mạng.
- **Cả nhóm nữa:** bạn có thể đổi tên nhóm và đổi thành viên từ mọi thiết bị tham gia, không chỉ từ thiết bị đã lập nhóm.
- **Bạn quyết định chia sẻ gì:** dưới “Thiết bị này chia sẻ gì với các thiết bị khác”, mỗi thiết bị có thể giữ riêng từng cài đặt, hoặc rời đi bất cứ lúc nào. Cài đặt được truyền đi niêm phong như mọi tin nhắn. Mọi thiết bị đều cần phiên bản này.

**Cùng cài đặt trên mọi thiết bị, không chỉ trong phần nhắn tin (2.9.7)**

- **Một thay đổi, có hiệu lực ở mọi nơi:** “Cùng cài đặt trên mọi thiết bị” giờ có trang riêng trong cài đặt của PC và của điện thoại. Ngoài phần nhắn tin, nó còn gồm những gì bạn được báo, nhật ký, ping, nhật ký thay đổi, cập nhật, đường tới PC và nhiều nữa. PC tham gia với những cài đặt mà nó có chung với điện thoại.
- **Những gì ở lại trên từng thiết bị:** giao diện, màu, cỡ chữ, đăng nhập, khóa và thư mục không bao giờ được chia sẻ. Dưới “Chia sẻ từ các cài đặt khác”, mỗi thiết bị cũng có thể bỏ ra cả một chủ đề.
- **Đã bật sẵn rồi?** Khi đó mỗi thiết bị hỏi thêm một lần xem các cài đặt khác có được tham gia không. Cho đến khi bạn nói có, chỉ phần nhắn tin được chia sẻ. Mọi thiết bị đều cần phiên bản này.

## Ứng dụng iPhone với Liquid Glass (1.4.2)

- Từ 1.4.2, ứng dụng iPhone là ứng dụng gốc (SwiftUI). Trên **iOS 26** nó được vẽ bằng *Liquid Glass* của Apple; trên iOS 17–18 bằng kính mờ. Cài `…-iOS-unsigned.ipa` bằng Sideloadly như trước – các PC đã ghép đôi của bạn vẫn còn.
- **Cài đặt → Giao diện** chọn diện mạo (tự động, Liquid Glass, kính mờ, thẻ đặc), kính trong hoặc thường, màu nhấn, nền (cực quang, chuyển màu, ảnh bìa game, trơn), tối/sáng và rung. **Nâng cao** mở ra độ bo góc, khoảng cách, hiệu ứng biến hình, thanh tab và thanh trạng thái (iOS 26), ảnh bìa, vòng hoặc thanh, khoảng cách làm mới, độ dài nhật ký, *hỏi trước khi dừng*. Giá trị khuyên dùng được đánh dấu.
- Biểu tượng ứng dụng theo màn hình chính: sáng, tối, phủ màu, và trên iOS 26 là kính trong hoặc kính phủ màu. iPhone cũ hơn iOS 17 có thể dùng bản Flutter cổ điển (`…-iOS-Flutter-classic.ipa` trong ZIP All-Files của v2.4.9, bản cuối cùng).

## Ứng dụng iPhone với mọi chi tiết và giao diện mới (2.0.5)

- **Thẻ nào cũng mở được:** thời gian chơi, thành tựu, Free Packages, thư viện, tổng số giờ, dây bẫy và sự kiện Steam giờ mỗi thứ có trang riêng. Mỗi game cũng vậy, kèm giá, thời gian phá đảo, ProtonDB và các thành tựu của nó. Những thành tựu bí mật được che cho đến khi bạn chạm vào. Ứng dụng Android có các trang y như vậy.
- **Diện mạo mới cho iOS 27:** ảnh bìa được đổ màu từ dưới lên cho đến khi đạt mục tiêu, những con số to nói ngay chuyện gì đang diễn ra, còn thẻ và nút là Liquid Glass. iPhone cũ hơn từ iOS 17 có kính mờ.
- **Cả bên ngoài ứng dụng:** Live Activity trên màn hình khóa và trong Dynamic Island, tiện ích widget, công tắc trong Trung tâm điều khiển, Siri và Phím tắt, và rung. Mọi thứ đều tắt hoặc chỉnh được trong cài đặt.
- **Nói thật:** khi cài bằng Sideloadly, các widget có lẽ sẽ chỉ hiện một lời nhắc thay vì con số, vì tệp chưa ký thiếu sự cho phép của Apple cho một thư mục dùng chung. Đến giờ các phần phụ này mới chỉ chạy trong trình giả lập của Apple, chưa chạy trên iPhone thật.

## Ứng dụng iPhone: tên, bản demo và AltStore (2.0.6)

- **Tên mới trên iPhone:** ứng dụng giờ tên là *Idle Remote*. Nó không phải sản phẩm chính thức của Valve. Chương trình PC và ứng dụng Android giữ tên cũ, và các PC đã ghép đôi của bạn vẫn còn.
- **Thử mà không cần PC:** *Dùng thử bản demo* trên màn hình đầu hoặc dưới *Giới thiệu* mở mọi trang với một PC bịa và những game bịa. Một dải chữ nói rõ điều đó, không gì được gửi tới Steam, và một giây tính như một phút.
- **TestFlight và AltStore PAL đã được chuẩn bị, nhưng chưa mở.** Chúng cần tài khoản Apple trả phí và Apple kiểm tra từng phiên bản. Cho đến lúc đó, hãy cài bằng Sideloadly như trước. AltStore PAL chỉ có ở EU, Nhật Bản và Brazil.

## Thông báo – thẳng từ ứng dụng điện thoại (2.3.7)

- **Android: ngay lập tức, không cần ứng dụng thứ hai:** Ứng dụng điện thoại giữ một đường dây riêng tới PC, ở nhà thì trực tiếp, khi ra ngoài thì qua hộp thư của chính bạn. Android hiện một thông báo nhỏ im lặng cho việc này, bạn có thể ẩn nó. Bạn chọn những gì được báo.
- **iPhone: đã chuẩn bị, chưa xong:** Thông báo đẩy thật sự cần tài khoản nhà phát triển Apple trả phí và một khóa trong hộp thư Cloudflare của riêng bạn. Cho đến lúc đó, iOS quyết định khi nào ứng dụng được ngó một cái, nên thông báo có thể đến muộn.
- **Nút thử:** Trên PC và trong ứng dụng điện thoại. Ứng dụng ntfy vẫn là một cách khác, nhưng không còn cần nữa.
- **Nếu bạn dùng hộp thư:** Hãy thiết lập nó thêm một lần trên PC, khi đó thông báo cũng đến ngay khi ra ngoài. Các điện thoại vẫn được ghép đôi.

**Ứng dụng điện thoại báo khi có phiên bản mới (4.0.2)**

- **Điện thoại báo cho bạn khi có phiên bản mới:** thông báo nêu số phiên bản và cho biết trong một dòng có gì mới, bằng ngôn ngữ của ứng dụng. Chạm vào để mở nhật ký thay đổi.
- **Không có đợt thông báo dồn dập mới:** phiên bản đầu tiên được báo ngay, mọi phiên bản ra trong sáu giờ tiếp theo sẽ đến chung trong một thông báo. Cũng có thể chọn mỗi ngày một lần, từng phiên bản riêng hoặc không báo.
- **Android và iPhone:** cả hai ứng dụng đều làm được. Khi không có thông báo đẩy của Apple, iOS quyết định khi nào iPhone được kiểm tra, nên ở đó thông báo có thể đến muộn vài giờ. Ứng dụng ghi rõ điều này cạnh công tắc.
- **PC của bạn tìm ra phiên bản:** ứng dụng máy tính báo cho điện thoại ngay khi các tệp đã sẵn sàng, kể cả khi nó vừa tự cập nhật. Muốn vậy, việc tìm bản cập nhật ở đó phải được bật.

**Thông báo: một cái thay vì 29, và cài đặt gọn hơn (2.9.6)**

- **Một thông báo thay vì 29:** gói miễn phí mới và game đã xong được gom lại và đến cùng nhau, ví dụ “29 gói miễn phí mới đã có đây 💸”, với những tên đầu tiên bên dưới. Những gói mà chương trình tự thêm ngay khi chúng xuất hiện giờ cũng được đếm.
- **Trước là gì, sau là khi nào:** trang thông báo của ứng dụng điện thoại giờ hỏi theo thứ tự này: bạn muốn nghe về cái gì và khi nào: ngay khi mọi thứ lắng xuống, theo khoảng cách cố định, mỗi ngày một lần hoặc ngay lập tức. Phần “khi nào” có hiệu lực cho mọi điện thoại của PC này và đổi được trên điện thoại lẫn trên PC.
- **Cho hội mê spam:** mỗi gói một thông báo riêng vẫn còn đó, dưới tên “Ngay lập tức, từng cái một (nhiều thông báo)”. Chỉ là nó không còn là mặc định nữa.
- **ntfy lùi về phía sau:** ứng dụng thêm này được gấp gọn và giải thích rõ hơn. Trên Android không ai cần nó, ứng dụng điện thoại tự báo. Nó chỉ có ích trên iPhone nếu thông báo phải đến ngay.

## Đẩy tới điện thoại (1.8.8)

Tới được điện thoại cả khi ứng dụng điện thoại đã đóng hoặc bạn không ở nhà. Ứng dụng miễn phí ntfy hiện các thông báo. Chúng đi qua máy chủ của ntfy, nơi có thể đọc chúng và thấy địa chỉ internet của PC này.

1. Cài ứng dụng miễn phí ntfy trên điện thoại (App Store hoặc Google Play).
2. Chạm + ở đó và nhập tên kênh bên dưới.
3. Gửi thử một thông báo.

- **Cách hoạt động:** Apple không cho phép thông báo đẩy với ứng dụng cài bằng Sideloadly, nên ứng dụng miễn phí *ntfy* (iPhone và Android) nhận thông báo. Bật nó lên, nhập kênh riêng vào ntfy một lần, gửi thử.
- **Báo động khi PC im lặng:** nếu PC bị treo hoặc mất điện hay mất internet, điện thoại đổ chuông sau 30 phút (chỉnh được). Báo động nằm sẵn trên máy chủ, và PC cứ đẩy lùi nó chừng nào còn sống.
- **Cả từ điện thoại:** các ứng dụng điện thoại có mục mới để bật thông báo đẩy, xem và chép kênh, và gửi thử.
- **Bạn quyết định:** mặc định tắt, vì thông báo đi qua máy chủ ntfy. Những gì được báo, giờ yên tĩnh, gom lại, mức quan trọng, giới hạn mỗi ngày, máy chủ riêng và nhiều thứ khác đều đặt được, cả trong chế độ máy chủ không có cửa sổ.
- ntfy.sh cho phép một số lượng thông báo giới hạn mỗi địa chỉ internet mỗi ngày. Sau VPN, bạn chia phần đó với người lạ. Với tài khoản ntfy miễn phí và token của nó, bạn có hạn mức riêng.

## Báo cáo chào buổi sáng (1.9.6)

Một thông báo ngắn mỗi sáng: thêm được bao nhiêu giờ từ báo cáo trước, game miễn phí mới, thành tựu và lỗi. Những gì tới điện thoại qua máy chủ thông báo đẩy của bên khác chỉ chứa con số, trừ khi bạn cho phép tên game.

- **Mỗi sáng trên điện thoại của bạn:** bao nhiêu giờ đã vào từ báo cáo trước và cho những game nào, game miễn phí mới, thành tựu, lỗi và cái gì đang chạy ngay lúc này. Báo cáo đến trong ứng dụng điện thoại, và cả qua ntfy nếu đã bật thông báo đẩy.
- **Không gì bị đếm hai lần:** chương trình nhớ một bức chụp thư viện của bạn và so sánh nó vào sáng hôm sau. Dừng, tạm dừng và cập nhật ở giữa không làm thay đổi gì.
- **Ít thứ rời khỏi nhà bạn:** những gì đi qua máy chủ ntfy chỉ chứa con số. Tên game chỉ đến đó nếu chính bạn bật việc này.
- **Bạn quyết định:** giờ và ngày, trong đó có gì, bao nhiêu tên, nó được đến muộn bao lâu khi PC đã tắt, không gửi gì khi không có gì xảy ra. Một nút cho xem báo cáo bất cứ lúc nào.

## Đăng nhập Steam bằng điện thoại (2.0.3)

Khi Free Packages cần đăng nhập lại, một lần chạm trong ứng dụng điện thoại sẽ bắt đầu. PC hiện mã QR, bạn quét bằng ứng dụng Steam chính thức và phê duyệt ở đó. Không mật khẩu nào đi qua chương trình này. Cần điều khiển từ điện thoại có mã hóa.

- **Bắt đầu trên điện thoại, quét ở PC:** khi đăng nhập Steam đã hết hạn, ứng dụng điện thoại cho biết PC nào đang hỏi. Một lần chạm và PC đó hiện mã QR, bạn quét và phê duyệt trong ứng dụng Steam chính thức, rồi Free Packages tiếp tục từ chỗ đã dừng.
- **Mật khẩu của bạn ở lại với Steam:** nó không bao giờ đi qua chương trình này. Liên kết chỉ đi qua kết nối đã mã hóa tới điện thoại của bạn, không bao giờ qua ntfy và không bao giờ vào nhật ký. Chỉ chấp thuận khi chính bạn vừa chạm.
- **Tự gia hạn:** PC giữ lần đăng nhập đã chấp thuận, mã hóa bằng AES-256, và gia hạn nó không cần trình duyệt. Bạn có thể tắt việc đó, và cũng đặt được thông báo tới điện thoại, thời gian chờ và tên mà Steam hiện ra.
- **Nói thật:** việc hỏi Steam lấy liên kết đã được thử thật. Mọi thứ sau khi chấp thuận đến giờ mới chỉ được thử với một Steam mô phỏng.

## Steam Deck (1.9.2)

Một plugin cho [Decky Loader](https://decky.xyz/) hiện trạng thái treo game trong Game Mode. Deck chỉ nhìn và ra lệnh; bản thân việc treo vẫn diễn ra trên PC.

1. **Lấy Decky:** cài Decky Loader trong Desktop Mode, nếu bạn chưa có.
2. **Tải plugin:** vẫn trong Desktop Mode, tải `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` từ bản phát hành. Đừng giải nén nó.
3. **Cài đặt:** trở lại Game Mode, bấm nút **…** → Decky (biểu tượng phích cắm) → bánh răng. Bật *Developer mode* dưới *General*, rồi chọn *Developer → Install Plugin from ZIP File → Browse*.
4. **Ghép đôi:** bật điều khiển từ điện thoại trên PC. Trong plugin, chọn *Tìm trong mạng nhà* hoặc gõ địa chỉ, đối chiếu vân tay với cái trên PC và gõ mã 8 ký tự.

- **Hiện:** thời gian chơi, thành tựu và Free Packages kèm tiến độ và thời gian còn lại, các game đang chạy, và vì sao có gì đó tạm dừng. Một chấm trên biểu tượng cho biết ngay: xanh lá = đang chạy, vàng = đang chờ, xám = tắt, đỏ = không liên lạc được với PC.
- **Thông báo:** đạt mục tiêu, tất cả đã xong, đã thêm gói, đã dừng; thêm nữa dưới *Cài đặt*, các tùy chọn khác dưới *Nâng cao*.
- **Bảo mật:** cùng mã hóa, cùng cách kiểm tra chứng chỉ và cùng mã dùng một lần như ứng dụng điện thoại. Việc ghép đôi được lưu trên Deck trong một tệp chỉ người dùng của Deck đọc được; bản thân tệp không được mã hóa. *Mã mới* hoặc một mật khẩu mới trên PC khóa một chiếc Deck bị mất ở ngoài.
- **Cập nhật:** Decky không tự cập nhật plugin từ tệp ZIP. Hãy cài ZIP mới theo cách y như vậy; việc ghép đôi của bạn vẫn còn.
- **Nói thật:** đến giờ chưa được thử trên Steam Deck thật. Vị trí chọn bằng tay cầm, bàn phím trên màn hình và chế độ ngủ là những chỗ dễ có bất ngờ nhất.

## Khi ra ngoài

### Điều khiển từ điện thoại khi ra ngoài (không cần VPN) (2.1.6)

Liên lạc với PC này từ bất cứ đâu. Điện thoại và PC gặp nhau ở một hộp thư trong tài khoản Cloudflare miễn phí của riêng bạn. Cloudflare chỉ chuyển những lá thư đã niêm phong: chúng được mã hóa, và chỉ PC này cùng các điện thoại đã ghép đôi của bạn có khóa.

1. Tạo tài khoản miễn phí ở Cloudflare (hoặc dùng tài khoản bạn đã có).
2. Mở trang token. Mọi thứ đã được điền sẵn: "Continue to summary", rồi "Create Token", và chép nó.
3. Dán nó vào đây rồi thiết lập. Chương trình dùng token một lần và không giữ lại.
4. Rồi ghép đôi điện thoại của bạn bằng mã QR. Một lần là đủ, cho ở nhà và khi ra ngoài.

- **Liên lạc với PC từ bất cứ đâu:** điện thoại và PC gặp nhau ở một hộp thư nhỏ trong tài khoản Cloudflare miễn phí của riêng bạn. Thiết lập nó một lần bằng vài cú bấm trong Cài đặt, nhóm Điều khiển từ điện thoại. Các ứng dụng điện thoại tự học đường đi vào lần tới bạn mở chúng ở nhà, không cần mã QR mới. Ở nhà, chúng vẫn nói chuyện thẳng với PC.
- **Không ai đọc ké:** mọi tin được niêm phong bằng AES-256 trước khi rời PC hoặc điện thoại. Cloudflare chỉ chuyển những phong bì đóng kín. Không cổng nào được mở trong router của bạn, và bạn quyết định khi ra ngoài điện thoại được điều khiển, đăng nhập Steam và xem nhật ký, hay chỉ được nhìn.
- **Đã thử trên iPhone thật:** đường qua Cloudflare hoạt động trên dữ liệu di động, kể cả khi PC và điện thoại mỗi cái ở trong VPN riêng (Proton VPN). VPN cứ để bật, trên cả hai thiết bị.
- **Một thẻ thay vì hai:** Wi-Fi ở nhà và Cloudflare khi ra ngoài giờ đứng cạnh nhau, với lời giải thích đơn giản hơn. Khi hộp thư đã được thiết lập, các bước thiết lập của nó biến mất.
- **Địa chỉ ở yên:** địa chỉ trong mã QR được ghi nhớ. Địa chỉ khác chỉ được dùng sau khi bạn xác nhận. Các điện thoại đã ghép đôi không bị ảnh hưởng.
- **Đang dùng đường nào?** Thẻ cho biết điện thoại của bạn ngay lúc này đang kết nối qua Wi-Fi, Tailscale hay Cloudflare, hoặc lần cuối nó có mặt là khi nào. Trong cả ba cửa sổ PC.
- Bình thường bạn cứ để nguyên chỗ này. Địa chỉ khác chỉ cần cho Tailscale hoặc một mạng thứ hai, và chương trình hỏi trước khi nó đổi. Cloudflare không có trong danh sách này vì điện thoại tự tìm ra đường đó. (2.2.3)

### Ghép đôi điện thoại từ bất cứ đâu (2.7.2)

- **Không cần mạng nhà:** *Cài đặt → Điều khiển từ điện thoại → Ở nhà và khi ra ngoài* hiện một mã QR. Quét nó bằng ứng dụng điện thoại, qua dữ liệu di động, trong Wi-Fi khác hoặc khi đang bật VPN. Trước giờ điện thoại phải ở cùng Wi-Fi một lần.
- **Một lời mời, không phải chìa khóa vạn năng:** mã QR cho đúng một điện thoại vào, trong 10 phút, và không làm được gì khác. Cả hai con số đều đặt được. Mã ghép đôi dùng chung không nằm trong đó. Điện thoại nhận ngay khóa riêng, nên bạn có thể cấp quyền và đăng xuất nó như mọi cái khác.
- **VPN được gọi đúng tên:** khi PC không trả lời và một VPN đang bật, ứng dụng điện thoại giờ nói rõ điều đó và cho bạn biết cách khắc phục, thay vì chỉ “không liên lạc được”.
- **Cần gì:** hộp thư trong tài khoản Cloudflare của riêng bạn. PC cho bạn biết nếu hộp thư của bạn quá cũ và phải được thiết lập thêm một lần.

### Một điện thoại có thể đưa điện thoại khác vào (2.8.8)

- **Không ai phải ở bên PC:** một điện thoại quản trị hiện mã QR dưới *Quản lý điện thoại → Ghép đôi điện thoại khác*. Điện thoại kia quét nó, hoặc bạn gửi nó dưới dạng liên kết. Hoạt động từ bất cứ đâu, qua hộp thư Cloudflare của chính bạn.
- **Bạn quyết định điện thoại mới được làm gì:** chỉ xem hay điều khiển, mã QR có hiệu lực bao lâu và cho bao nhiêu điện thoại vào. Nó không bao giờ tạo ra quản trị viên; việc đó bạn làm sau trong danh sách. Nếu điện thoại mời bị mất quyền quản trị, mã QR của nó vô hiệu ngay.
- **Cần gì:** phiên bản này trên PC và trên điện thoại quản trị, cùng hộp thư. Điện thoại mới cần phiên bản 2.7.2 trở lên.

### Danh sách điện thoại: bản cập nhật bảo mật Android đã bao nhiêu tuổi? (2.9.4)

- **Tuổi thật của một điện thoại Android:** máy Pixel lúc nào cũng chỉ ghi “Android 17”, kể cả sau những bản cập nhật lớn. Danh sách điện thoại đã ghép đôi trên PC giờ còn hiện ngày của bản cập nhật bảo mật. Ứng dụng điện thoại chỉ gửi nó tới PC của bạn, và gửi lại sau mỗi lần cập nhật.
- **Điện thoại chậm chân lộ diện:** nếu bản cập nhật đã hơn 90 ngày, một dấu ⚠ hiện bên cạnh. Bạn có thể đặt số ngày (“Đánh dấu bản cập nhật bảo mật cũ hơn số ngày này”) hoặc tắt ngày đi (“Hiện ngày của bản cập nhật bảo mật cho điện thoại Android”), cả hai dưới *Điều khiển từ điện thoại → Nâng cao*. Ứng dụng trên điện thoại cũng cần phiên bản này.

### Cách khác: Tailscale (VPN)

Cài [Tailscale](https://tailscale.com/) trên PC và điện thoại rồi dùng địa chỉ có ghi *Tailscale* (100.x.x.x). Đừng mở cổng nào trong router của bạn.

**Proton VPN và đồng bọn không giúp được ở đây:** chúng dẫn điện thoại của bạn ra internet, không dẫn tới thiết bị của chính bạn, và Android chỉ chạy mỗi lúc một VPN. Tailscale (miễn phí cho cá nhân) nối các thiết bị của chính bạn trực tiếp và có mã hóa.

Nhà phát triển: API được mô tả trong [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Một bữa tiệc nhỏ khi tổng thời gian chơi của bạn đạt một mốc, trên PC và trên điện thoại (3.0.7)

- **20.000 giờ chỉ xảy ra một lần:** khi tổng thời gian chơi của bạn đạt một mốc, PC và ứng dụng điện thoại sẽ báo. Mỗi mốc được ăn mừng đúng một lần, kể cả sau khi khởi động lại. Nếu bạn đã vượt mốc trong 7 ngày trước bản cập nhật này, bữa tiệc sẽ được tổ chức bù.
- **Nó không cản đường bạn:** một ghi chú nhỏ với nút “Hiện ảnh”, chỉ vậy thôi. Nó chờ khi chính bạn đang chơi, và ban đêm thì chờ đến sáng.
- **Một tấm ảnh để chia sẻ:** số giờ của bạn, số ngày liền không nghỉ, ngày tháng và số game, khổ ngang, vuông hoặc dọc. Trên PC, bạn lưu hoặc chép nó, trên điện thoại thì chia sẻ. Nó ở lại trên thiết bị của bạn cho đến khi bạn làm vậy. Mọi mốc đã đạt được giữ dưới *Các mốc đã đạt*.
