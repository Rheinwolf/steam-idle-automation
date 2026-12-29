# Thời gian chơi ⏱

## Thời gian chơi được ghép từ các khối, trên trang riêng của nó (3.1.7)

Kế hoạch gồm các khối chạy lần lượt. Mỗi khối cho biết game nào, bao lâu và theo thứ tự nào.

- **Game nào?** Mọi game / Game trả phí / Game miễn phí
- **Bao lâu?** Cố định: đến khi mỗi game có … giờ / Ngẫu nhiên: mỗi game số giờ riêng từ … đến … / Mỗi game … giờ, dù đã có bao nhiêu / Đến khi giá mỗi giờ đủ thấp / Giá mỗi giờ, game không có giá thì cố định / Lâu bằng thời gian cần để phá đảo game / Chỉ vài phút, để không game nào còn “chưa từng chơi” / Đến khi tôi dừng
- **Rồi sao nữa?** Khối tiếp theo chỉ chạy khi tất cả đã xong / Khối tiếp theo dùng ngay chỗ trống

- **Khối thay cho một danh sách cài đặt dài:** cái gì chạy, trong bao lâu và theo thứ tự nào giờ được đặt ngay trên trang Thời gian chơi. Một kế hoạch gồm các khối chạy lần lượt, ví dụ: trước hết game trả phí lên đến 36 đến 384 giờ, rồi mọi game miễn phí lên đến 10 giờ. Bạn có thể giữ nhiều kế hoạch và chuyển qua lại giữa chúng.
- **Số giờ ngẫu nhiên trông như thật:** mỗi game có mục tiêu riêng giữa hai con số bạn chọn, từ 1 phút đến 1 triệu giờ. Một mạng nơ-ron nhỏ đã học từ thời gian chơi thật tung xúc xắc: phần lớn game ở gần mức thấp, vài game trở thành game ruột. Nó cũng biết thời gian chơi thông thường của 4.623 game. Mọi thứ nằm trong chương trình, không hỏi gì trên internet.
- **Thứ tự mới:** tiến độ nhiều nhất trước, tính theo phần trăm của mục tiêu.
- **Cài đặt của bạn tự chuyển theo:** lần khởi động đầu tiên biến chúng thành một kế hoạch làm đúng như trước. Tệp cũ ở lại bên cạnh với tên `config.before-plans.json`. Mỗi tài khoản Steam có xúc xắc riêng.
- **Android và iPhone:** cùng những khối đó mở được từ trang Thời gian chơi của ứng dụng.

## Ẩn từng game trong mọi danh sách (3.2.2)

- **Khuất mắt:** bấm chuột phải vào một game và chọn “Ẩn game”. Nó biến khỏi các danh sách, và trong vài giây một cú bấm đưa nó trở lại. Một dòng dưới danh sách cho biết bao nhiêu game đang ẩn và mở một trang nơi bạn ẩn hoặc hiện nhiều game cùng lúc.
- **Nó vẫn chạy tiếp:** game đã ẩn vẫn được treo và vẫn tính vào các tổng số. Đó là điểm khác với danh sách loại trừ, thứ dừng một game nhưng vẫn hiện nó.
- **Tùy bạn chọn:** chỉ ẩn ở một số nơi (thời gian chơi và thành tựu; thống kê, báo cáo và công cụ; bản lưu, ảnh chụp màn hình và Workshop; điện thoại, giọng nói và AI), hiện game đã ẩn khi nó đang chạy, để yên hoàn toàn các game đã ẩn, hoặc loại chúng khỏi các tổng số. Mỗi tài khoản Steam có những game ẩn riêng.
- **Android và iPhone:** chạm vào một game, rồi “Ẩn game”. Trang *Danh sách* cho biết bao nhiêu game đang ẩn và đưa một hoặc tất cả trở lại.

## Cách hoạt động

Với mỗi game, chương trình chạy một tiến trình phụ nhỏ vô hình. Tiến trình này nói với Steam "tôi là game 12345" qua chính thư viện của Steam – Steam hiện game là *đang chạy* và đếm thời gian chơi. Game thật không bao giờ được khởi động, không gì được tải về, game thậm chí không cần được cài.

Như chiếc áo khoác vắt trên ghế ở quán cà phê: chỗ ngồi được tính là có người, dù chẳng ai đang ăn.

## Những game nào chạy?

Hàng đợi chứa toàn bộ thư viện của bạn – game đã mua, giấy phép miễn phí, ứng dụng/công cụ đã cài và các AppID bạn tự thêm – **trừ đi**:

- game đã đạt **thời gian chơi mục tiêu**,
- game trong **danh sách loại trừ** (mặc định là game có chống gian lận/nhiều người chơi),
- game còn có thể **hoàn tiền** (bảo vệ hoàn tiền, xem bên dưới),
- game bạn đã bỏ qua bằng chuột phải.

- **Tab phía trên danh sách thời gian chơi:** *Tất cả*, *Còn lại*, *Xong* và *Bỏ qua*, mỗi tab kèm số game của nó, giống hệt Thành tựu và Free Packages.
- **Luôn trực tiếp:** một game đạt mục tiêu tự chuyển từ *Còn lại* sang *Xong*. Thứ tự đã chọn ở yên, và Thời gian chơi cùng Thành tựu mỗi bên nhớ tab riêng của mình.

## Mục tiêu và giới hạn

| Cài đặt | Ý nghĩa |
|---|---|
| Thời gian chơi mục tiêu (`skip_above_hours`) | mỗi game chạy đến khi có bằng ấy giờ (cộng ~6 phút an toàn), rồi dừng. `0` = không có mục tiêu |
| Số giờ mỗi game (`hours_per_game`) | giới hạn trên cho một lượt chạy, `0` = không giới hạn |
| Game cùng lúc (`max_parallel`) | 1–32, mặc định 30 |
| Thứ tự (`playtime_order`) | còn ít giờ nhất trước (mặc định), còn nhiều nhất, tên A–Z / Z–A, ngẫu nhiên |
| Kiểu mục tiêu (`target_mode`) | `hours` = một mục tiêu cố định, `price` = từng game cho đến khi **giá mỗi giờ** của nó đạt một mức (từ 0.8.3) |

**Giá mỗi giờ (0.8.3):** một game giá 0,49 € chạy cho đến khi 0,49 € ÷ số giờ được làm tròn thành 0,00 € → 98 h. Một giới hạn trên (`price_max_hours`) giữ cho game đắt tiền khỏi cần hàng nghìn giờ. Nguồn giá: giá Steam thường, giá hiện tại, giá thấp nhất từ trước đến nay (IsThereAnyDeal, khóa miễn phí của riêng bạn) hoặc giá của chính bạn (bấm chuột phải › *Đặt giá riêng của tôi*, hoặc nhập từ CSV).

**Kết hợp (1.0.8):** `target_mode` = `combo` treo các game có giá cho đến khi đạt mức giá mỗi giờ, và mọi thứ không có giá (game miễn phí, ứng dụng, công cụ) cho đến thời gian chơi mục tiêu cố định. Với thời gian chơi mục tiêu 0, chỉ các game có giá mới chạy.

**Treo lâu bằng thời gian người ta cần để phá đảo game (1.6.4, `target_mode` = `beat`):** Mỗi game chạy đến khi có đủ thời gian người ta cần để hoàn thành nó: cốt truyện, cốt truyện kèm phần phụ hoặc 100%. Tỷ lệ phần trăm, số giờ cộng thêm và giới hạn dưới, giới hạn trên dùng để tinh chỉnh. Thời gian lấy từ IGDB, cơ sở dữ liệu game của Twitch, bằng khóa miễn phí của riêng bạn, hoặc từ chính bạn: bấm chuột phải vào một game hoặc nhập một tệp CSV. Thời gian bạn đặt luôn được ưu tiên. HowLongToBeat không cho chương trình đọc thời gian của họ, nên menu chuột phải chỉ mở trang tìm kiếm của họ trong trình duyệt.

**Đổi ngay khi đang chạy (1.0.8):** cả bốn kiểu mục tiêu (thời gian chơi cố định, vô tận với cả hai giá trị là 0, giá mỗi giờ, kết hợp) đều đổi được trong khi Thời gian chơi đang chạy; chương trình hỏi trước rồi chỉ khởi động lại những game đang chạy có thời gian còn lại thay đổi.

## Dùng chung chỗ (thời gian chơi + thành tựu) (1.6.6)

Thời gian chơi lấp kín mọi chỗ. Khi có game với thành tựu mới đang chờ, vừa đủ số game thời gian chơi cần thiết tạm dừng, thành tựu được mở khóa, rồi chỗ được trả lại. Cả hai chế độ phải đang chạy.

- **Mặc định tắt, mọi thứ chỉnh được:** số chỗ, game nào nhường chỗ (mặc định là game xa mục tiêu nhất), từ bao nhiêu game đang chờ, bảo vệ game sắp xong, chỗ được trả lại sớm đến đâu và một giới hạn riêng cho các lượt mở khóa chậm. Nhiều game thành tựu cùng lúc thì mượn bấy nhiêu chỗ. Game tạm dừng được chạy tiếp trước (`slot_share*` trong `config.json`).
- Nếu chính game đang chờ cũng đang được treo, nó dùng chỗ của riêng mình.
- Cả 32 chỗ đã kín: game bạn tự mở sẽ không ghi thời gian chơi. Hãy giảm con số hoặc bật tạm dừng khi bạn chơi.

### Đúng game phải nhường chỗ cho Thành tựu (2.2.7)

- **Game sắp xong không còn phải chờ:** khi Thời gian chơi cho Thành tựu mượn chỗ, giờ luôn là game xa mục tiêu nhất phải tạm dừng. Sau một lần khởi động lại, ví dụ để cập nhật, có thể một game chỉ còn vài phút phải chờ trong khi game còn nhiều giờ vẫn chạy. Giờ hai game đổi chỗ cho nhau, và game tạm dừng được chạy tiếp trước ngay khi có chỗ trống. Game bạn tự chạy bằng tay thì giữ chỗ của nó.
- **Mặc định cho mọi người:** *Xa mục tiêu nhất* là mặc định cho game nhường chỗ, cả với những lần cài mới. Nếu bạn đã chọn game khác hoặc thứ tự khác trong cài đặt, điều đó giữ nguyên và không gì bị tráo.

## Playlist và chỉ game trả phí (2.0.8)

Playlist chứa tối đa 32 game yêu thích. Một nút chạy tất cả, và chúng chạy đến khi bạn dừng. Steam không tính quá 32 game cùng lúc.

- **Playlist:** cho tối đa 32 game ưa thích vào một danh sách có tên, bấm một nút, và chúng chạy đến khi bạn dừng. Bao nhiêu danh sách tùy thích; bấm chuột phải vào một game để thêm nó vào một danh sách.
- **Chỉ game trả phí:** khi đó Thời gian chơi chỉ lấy những game có giá, trên Steam hoặc do bạn nhập. Game miễn phí, tựa game không có giá và game mượn từ gia đình ở ngoài.
- **Tùy bạn chọn:** thay vì chạy đến khi bạn dừng, một danh sách cũng có thể đi đến một số giờ cho mỗi game. Thứ tự, số game cùng lúc và danh sách loại trừ đặt được cho từng danh sách. Bạn có thể chuyển qua lại khi game đang chạy.
- **Chạy gì:** *Toàn bộ thư viện* / *Chỉ game trả phí* / *Playlist* → *Sửa playlist …* → *Chạy cái này ngay*
- **Bao lâu:**
  - đến khi bạn dừng
  - đến khi mỗi game có X h
  - X h mỗi game, rồi dừng
  - mục tiêu trong cài đặt
- **Chạy cả game trong danh sách loại trừ:** Cẩn thận: danh sách đó chứa game trực tuyến có chống gian lận, như Counter-Strike 2. Chúng ở ngoài trừ khi bạn muốn khác.

## Game miễn phí và game trả phí được treo lần lượt, và bạn chọn danh sách đầu tiên (3.0.3)

- **Hai bảng, cái này trên cái kia:** dưới “Chạy gì” giờ có “Game miễn phí trước, rồi game trả phí” và “Game trả phí trước, rồi game miễn phí”. Mỗi loại có bảng riêng, không bao giờ bị trộn. Bảng dưới chỉ bắt đầu khi bảng trên đã xong hết. Thứ tự bạn chọn, ví dụ gần mục tiêu nhất trước, có hiệu lực bên trong từng bảng.
- **Chỉ một loại:** “Chỉ game miễn phí” là mới, bên cạnh “Chỉ game trả phí”.
- **Chơi mỗi game vài phút:** không game nào còn “chưa từng chơi”. Mỗi game chạy đến khi có 5 phút, rồi game kế tiếp bắt đầu. Bạn tự đặt số phút (1 đến 600) dưới Cài đặt → Thời gian chơi, và nó hoạt động riêng cho game miễn phí hay trả phí, hoặc loại này xong đến loại kia.
- **Danh sách bạn muốn, ngay lập tức:** Cài đặt → Chung → “Danh sách đầu tiên của trang” quyết định tab nào được chọn khi bạn chuyển sang Thời gian chơi, Thành tựu hoặc Free Packages. Ban đầu là “Tất cả”, chọn “Còn lại” là bạn không bao giờ phải bấm sang nữa. Mỗi trang có thể khác nhau, và ứng dụng điện thoại làm theo.
- **Quy tắc của riêng bạn:** chọn game không có giá và game mượn từ gia đình thuộc về đâu, và bảng dưới có được dùng những chỗ bảng trên để trống không. Đường kẻ giữa hai bảng kéo được.

## Hôm nay chơi gì đây? (2.8.0)

Xúc xắc chọn thứ gì đó từ thư viện của chính bạn, để bạn chơi một lần cho biết thay vì chỉ treo. Bạn quyết định cái gì được phép trúng.

- **Xúc xắc quyết định:** nút mới trên trang Thời gian chơi rút ngẫu nhiên một đến sáu game và cho xem ảnh, số giờ của bạn, thời gian phá đảo và đánh giá. Từ đó bạn chơi hoặc cài đặt, mở trang cửa hàng, treo game hoặc cho nó vào playlist. “Không bao giờ nữa” loại hẳn một game.
- **Chỉ chơi thật mới tính:** thời gian chương trình này treo được trừ đi. Nên một game có 100 giờ treo mà bạn chưa từng nhìn thấy vẫn được tính là “chưa chơi thật sự”.
- **Bạn gian lận xúc xắc:** game mới, game chơi dở hoặc game bị lãng quên, chơi một mình hay chơi chung, thể loại, thời gian phá đảo, đánh giá, đã cài hay chưa. Dưới “Nâng cao” có phần cái gì ra thường xuyên hơn, một gợi ý bao lâu không lặp lại, và điều kiện riêng như trong quy tắc bộ sưu tập.
- **Nên biết:** thời gian phá đảo cần khóa IGDB miễn phí của riêng bạn. Game thiếu chi tiết chỉ tham gia khi bạn yêu cầu. Chỉ những lượt treo do chương trình này ghi lại mới trừ được, không phải của công cụ khác.

## Chế độ tự hủy (2.6.6)

- **Cả thư viện cùng một lúc, thật đấy:** *Thời gian chơi → Chạy gì → Chế độ tự hủy*, hoặc nút đỏ trên trang đầu của ứng dụng điện thoại. Một cảnh báo đỏ rực cho biết với bạn thì đó là bao nhiêu game, và “Chạy” bị khóa ít nhất 120 giây, trên PC lẫn trên điện thoại. PC tự đo thời gian.
- **Một nhật ký sống sót qua cú sập:** Mỗi dòng được ghi thẳng xuống ổ đĩa: từng game bắt đầu, cộng thêm bộ nhớ, bộ xử lý và số handle mỗi giây. Sau khi sập, chương trình cho biết PC của bạn trụ được bao lâu, bao nhiêu game đang chạy và game nào là game cuối cùng.
- **Lưới an toàn:** Trước khi bắt đầu, chương trình chép cài đặt, danh sách và cơ sở dữ liệu. “Dừng tất cả” luôn hoạt động, cả từ điện thoại. Chế độ này không bao giờ tự bắt đầu hay tự tiếp tục sau khi sập, khởi động lại hoặc cập nhật, và nó không mở khóa thành tựu nào.
- Đây không phải mô phỏng. Thời gian chơi của bạn có thể được lưu, nhưng PC có thể treo cứng hoặc sập với màn hình xanh. Hãy lưu mọi thứ và đóng mọi chương trình khác TRƯỚC KHI bạn bắt đầu. Ai cũng biết Steam đếm 32 game cùng lúc. Nó có đếm nhiều hơn không thì chưa được chứng minh. Những game bạn đã loại trừ, đã mượn hoặc còn hoàn tiền được thì ở ngoài.

### Chế độ tự hủy: chạy thật game đã cài, và không điện thoại nào được bật nó (3.0.2)

- **Giờ có cả chạy thật:** dưới “Kiểu tự hủy”, bạn chọn cái gì được chạy: “Treo toàn bộ thư viện” (như trước), “Chạy thật mọi game đã cài” hoặc “Cả hai: game đã cài chạy thật, còn lại treo”. Game thật mở ra với cửa sổ, đồ họa và âm thanh. Việc dừng sẽ đóng chúng, cần thì dùng vũ lực: tiến độ chưa lưu là mất.
- **Không điện thoại nào được bật nó, kể cả điện thoại quản trị:** mặc định là vậy. Thay cho cảnh báo đỏ, điện thoại hiện một trang màu xanh lá: “Phù, may cho bạn! Bạn không thể bật chế độ này từ xa. PC của bạn sống tiếp.” Chỉ PC mới cho phép được, bằng “Điện thoại được phép bật chế độ này”. Việc dừng thì luôn hoạt động.
- **Nếu bạn cho phép, cả hai cùng cảnh báo:** cảnh báo đỏ trên điện thoại vẫn như cũ. PC cũng hiện nó, kèm tên của điện thoại, đồng hồ đếm ngược và nút “Gỡ bom”.
- "Thật" nghĩa là: Steam khởi động game như khi bạn bấm Chơi. Chương trình, công cụ và game còn cần cập nhật thì đứng ngoài, cùng với mọi thứ bị các lớp bảo vệ giữ lại. Game chạy qua trình khởi chạy khác có thể bạn phải tự đóng.

## Bạn tự mở game thứ 33 (1.9.9)

- **Bạn tự mở game thứ 33:** Steam đếm tối đa 32 game cùng lúc. Nếu việc treo đang dùng hết và bạn mở thêm một game, giờ một thông báo Windows, ứng dụng điện thoại và nhật ký cho bạn biết, vì chính game của bạn có thể không được tính thời gian chơi.
- **Nhường chỗ (tùy chọn):** nếu bạn thích, game đang treo xa mục tiêu nhất sẽ bước sang một bên. Nó giữ số giờ của mình và chạy tiếp ngay khi bạn đóng game. Game nào phải đi, từ bao nhiêu game, nhanh đến đâu và báo cho bạn thường xuyên thế nào: tất cả đều chỉnh được.
- Steam tính tối đa 32 game cùng lúc, nên game của bạn có thể không được tính giờ. Windows có thể giữ thông báo lại khi có game chạy toàn màn hình; khi đó bạn sẽ thấy chúng trong trung tâm thông báo.
- “Tạm dừng khi tôi tự chơi game” đang bật: đằng nào mọi game treo cũng tạm dừng.

### Vẫn là 32 game khi bạn tự mở một game (2.1.7)

- **Tự có chỗ:** nếu bạn mở một game khi cả 32 chỗ đều đã có người, game đang treo xa mục tiêu nhất giờ tự bước sang một bên, thường trong vòng vài giây. Game của bạn cùng các game đang treo lại thành 32, và danh sách hiện điều đó. Khi bạn đóng game, game treo kia tiếp tục với số giờ của nó. Nếu “Tạm dừng khi tôi đang chơi” đang bật, mọi game treo đều tạm dừng như trước.
- **Cài đặt của bạn được chuyển theo:** trước giờ chương trình chỉ báo cho bạn, trừ khi bạn đã đổi điều đó. Ở lần khởi động đầu tiên, mọi bản cài được chuyển sang kiểu nhường chỗ, một lần duy nhất. Nếu bạn chỉ thích được báo, hãy chọn *Chỉ báo cho tôi* trong cài đặt; lựa chọn đó sẽ được giữ.
- **Không còn 33 sau khi cập nhật:** sau khi khởi động lại để cập nhật, Thời gian chơi đã giao chỗ của một game thành tựu vẫn còn chạy cho game khác, nên có lúc 33 game cùng chạy. Giờ những game chạy tiếp qua lần cập nhật giữ chỗ của mình.

## Game từ Gia đình Steam (1.6.9)

- **Biết game là của ai:** game mà Gia đình Steam cho bạn mượn giờ hiện trong thư viện kèm chủ của nó. Một bảng cho biết ai sở hữu, chia sẻ và mượn bao nhiêu, và gia đình không chơi được game nào của bạn, vì sao.
- **Treo game mượn mặc định tắt:** một game mượn đang chạy chiếm một bản trong gia đình. Khi đã bật, chương trình để yên những game mà người khác đã chơi trong 14 ngày qua, trừ khi còn một bản trống. Số ngày, số bản, số game cùng lúc và thành viên cần bỏ ra đều chỉnh được, và thành tựu có công tắc riêng (`family_*` trong `config.json`).
- **Hành vi đã đổi:** game mượn mà bạn đã cài từng lẳng lặng chạy theo. Giờ chúng chờ đến khi bạn cho phép. Tự chạy từng game bằng tay thì luôn được.
- **Chỉ đọc:** chương trình không mời ai, không xóa ai và không phê duyệt gì. Nó cần lần đăng nhập Steam, và Steam không nói ai đang chơi ngay lúc này. Đến giờ mới chỉ được thử với những câu trả lời giả lập, chưa thử với một gia đình thật.
- Thành tựu và thời gian chơi tính cho tài khoản của bạn, không phải của chủ sở hữu. Đừng đụng tới game nhiều người chơi có chống gian lận: bị cấm vì gian lận thì chủ sở hữu cũng dính.
- Số bản có tính: nếu gia đình có nhiều bản hơn số người vừa chơi gần đây, sẽ có một bản rảnh và game được chạy.

## Trong khi nó chạy

- Danh sách hiện mọi game kèm *số giờ hiện tại / mục tiêu*, thời gian còn lại và trạng thái (đang chạy, đang chờ, xong).
- **Tự làm mới** (mặc định mỗi 3 phút) tải lại thư viện, nên các game mới nhận tự động tham gia.
- **Chờ sẵn:** khi mọi thứ đã xong, lượt chạy chờ game mới thay vì kết thúc (`watch_for_new_games`).
- **Tạm dừng khi bạn chơi** (0.7.2): nếu chính bạn mở một game thật, việc treo tạm dừng và tiếp tục sau đó.
- **Chơi trên thiết bị khác** (1.5.2): Việc treo tạm dừng khi một game chạy trên Steam Deck, laptop hoặc PC thứ hai của bạn và tiếp tục hai phút sau khi bạn đóng nó. Game do chính chương trình này treo không bao giờ bị tính, dù Steam cũng hiện chúng là “đang chơi”.
- **Bấm chuột phải** vào một game: chỉ chạy game này, bỏ qua, mở trang cửa hàng, chép AppID, đặt giá riêng.

## Dây bẫy: canh thời gian chơi (1.9.4)

- **Tự nhận ra:** cứ 10 phút, chương trình hỏi Steam số giờ của chính nó. Nó lên tiếng khi suốt hai giờ không có gì được cộng thêm dù game đang chạy, khi từng game bị bỏ sót, hoặc khi chương trình và Steam chênh nhau hơn 3 giờ. Thông báo đi vào nhật ký, PC và điện thoại, và sau đó có tin báo yên.
- **Hầu như không có báo động giả:** Steam thường báo muộn. Vì vậy chỉ thời gian chạy thật mới tính, một lần báo động cần vài lần kiểm tra liên tiếp, một lần tạm dừng, một chiếc PC đang ngủ hoặc câu trả lời bị thiếu từ Steam khiến việc chờ bắt đầu lại, và chương trình học xem Steam thường muộn bao lâu.
- **Tùy bạn chọn:** mọi ngưỡng nằm trong cài đặt dưới “Dây bẫy”. Cần có khóa Steam Web API; game mượn từ gia đình thì không kiểm tra được.

### Dây bẫy: thiếu bao nhiêu, vì sao, và sửa thế nào (2.8.6)

- **Không còn “có gì đó không ổn”:** dây bẫy nêu tên mọi game bị ảnh hưởng, kèm số giờ trong chương trình, số giờ ở Steam, độ lệch giữa hai bên và từ khi nào Steam không còn đếm. Bên dưới là nguyên nhân có khả năng nhất, ví dụ một lần mất internet kèm giờ giấc, trên PC và trên điện thoại.
- **Sửa bằng một cú chạm:** “Khởi động lại game” kết thúc game, chạy lại nó và bù thời gian còn thiếu. Với “Tự sửa”, chương trình tự làm việc đó, nhiều nhất hai lần mỗi game; sau đó nó nói còn cách nào khác. Cả hai đều tắt được, và trang cho biết cái gì đã được sửa và Steam có đếm lại không.
- **Báo động sớm hơn:** một bản cập nhật chương trình không còn làm việc chờ bắt đầu lại từ đầu. Với game đã kết thúc, thiếu 30 phút là đủ để báo động thay vì ba giờ. Cả hai ngưỡng đều nằm trong cài đặt.

## Mất internet: cứ chạy tiếp, đối chiếu sau (2.5.1)

- **Giữ bình tĩnh:** Khi internet bị ngắt, chương trình nhận ra điều đó thay vì than vãn. Game và thành tựu vẫn chạy, chỉ Free Packages chờ. Mỗi phút một lần (chỉnh được, 1–60), nó xem internet đã trở lại chưa.
- **Danh sách đối chiếu sau đó:** Khi PC có mạng trở lại, chương trình so với Steam xem thời gian chơi và thành tựu đã đến nơi chưa, và bù những gì còn thiếu. Nó đo thay vì hứa: Valve có ghi rằng thành tựu được gửi sau, nhưng không nói gì về thời gian chơi.
- **Bảng thông tin trên điện thoại:** Lần tới khi bạn mở ứng dụng điện thoại, một tấm bảng phủ lên nó một lần: PC vắng mặt bao lâu, cái gì vẫn chạy và cái gì đã đến nơi. Một thông báo cho bạn biết khi PC trở lại và việc so sánh kết thúc ra sao.
- **Hết báo động giả:** Trong lúc mất mạng, chương trình tưởng kết nối thử của chính nó là một game bạn đã mở (“Spacewar”) và mỗi phút lại khởi động lại một game khác.

### Đánh dấu xong các lần mất internet, tra lại sau, và xem mọi địa chỉ IP (2.8.5)

- **Đánh dấu xong là biến mất:** ghi chú về một lần mất mạng có nút “Đánh dấu đã đọc”. Sau đó nó biến khỏi trang tổng quan, trên PC và trên mọi điện thoại. Trước đây nó nằm lại cả ngày.
- **Lịch sử các lần mất mạng:** PC ghi lại internet mất lúc nào, trong bao lâu, và sau đó mọi thứ có đến được Steam không. PC và điện thoại cho xem dưới “Internet và địa chỉ IP”, kèm số lần, tổng thời gian và lần dài nhất. Giữ bao lâu, lần mất mạng ngắn có tính không và có ghi hay không là do bạn (*Cài đặt → Bộ nhớ đệm*).
- **Thiết bị nào có IP nào:** cùng trang đó liệt kê địa chỉ của PC và các điện thoại của bạn: mạng nhà, mạng di động, VPN, và địa chỉ mà internet nhìn thấy kèm quốc gia. Một cú chạm chép một địa chỉ. Địa chỉ trên internet lấy từ Cloudflare; bạn có thể tắt việc đó.

## Bảo vệ

- **Bảo vệ hoàn tiền** (0.6.3): game mua chưa đến 14 ngày **và** chơi chưa đến 2 giờ được để yên, nên việc treo không bao giờ làm bạn mất quyền hoàn tiền.
- **Danh sách loại trừ:** game có chống gian lận không bao giờ được chạy.
- Steam cho phép 32 game cùng lúc mỗi tài khoản; chương trình không bao giờ vượt quá mức đó.

## Giấc ngủ của PC (2.7.9)

PC không tự ngủ khi có gì đó đang chạy. Khi mọi thứ đã xong, nó có thể đi ngủ nếu bạn muốn.

- **Không còn ngủ gật:** chừng nào thời gian chơi, thành tựu, gói miễn phí hoặc thẻ bài còn chạy, PC không tự ngủ. Màn hình vẫn được tắt, và ngay khi công việc kết thúc, PC lại được ngủ như thường. Khi chạy bằng pin, việc này tắt.
- **Bán hàng cũng tính (3.2.8):** trong lúc kho đồ của bạn đang được đăng lên chợ, PC cũng không ngủ hay tự tắt.
- **Rồi tắt đèn, nếu bạn muốn:** khi mọi thứ đã xong, PC có thể ngủ, ngủ đông hoặc tắt máy. Mặc định tắt (*Cài đặt → Giấc ngủ của PC*), và sau một lần nó tự tắt lại trừ khi bạn muốn lần nào cũng vậy.
- **Không gì bị mất:** trước hết trong 10 phút không ai được chạm vào chuột và bàn phím, rồi một cửa sổ nằm trước mọi thứ đếm ngược từ 2 phút: hủy, để sau hoặc ngay bây giờ. Không chương trình nào bị ép đóng; nếu có gì chưa lưu, Windows sẽ hỏi và PC vẫn bật.
- **Biết điều:** nó chờ khi bạn đang chơi, khi một chương trình khác giữ PC thức (phim, tải về) và, nếu bạn thích, trong những giờ nhất định. Lượt chạy do chính bạn dừng không tính là đã xong. “Dừng tất cả” trên điện thoại cũng hủy nó.
- **Nên biết:** gập nắp máy hoặc tự chọn chế độ ngủ thì luôn hoạt động. Trên Linux, tắt máy chỉ hoạt động trên GNOME và KDE, vì các môi trường khác không hỏi những chương trình đang mở trước; macOS không có ngủ đông.

## Vô hình với bạn bè (3.2.9)

- Trong lúc treo game, Steam hiện bạn là ngoại tuyến với bạn bè. Sau đó trạng thái cũ quay lại. Việc này không thay đổi gì trên hồ sơ của bạn: số giờ và các game chơi gần đây vẫn hiện ở đó, đúng như cài đặt quyền riêng tư cho phép.
- **Ẩn trước khi game đầu tiên chạy:** trạng thái của bạn đổi trước, game theo sau. Sau game cuối cùng, trạng thái cũ của bạn trở lại, kể cả khi chương trình bị sập hoặc bị đóng giữa chừng.
- **Tắt cho đến khi bạn bật:** *Cài đặt → Vô hình với bạn bè*. Bạn chọn vô hình hoặc ngoại tuyến, trạng thái sau đó, cho những chế độ nào và trong khoảng giờ nào. Trạng thái do chính bạn đổi thì được giữ.
- “Như trước” chỉ hoạt động nếu Steam cho chương trình biết trạng thái của bạn. Nếu không, không có gì bị ẩn và nhật ký sẽ nói rõ. Trạng thái cố định thì luôn hoạt động.
- **Cả trên Android và iPhone:** các trang thời gian chơi và thành tựu cho biết bạn có đang ẩn không, và “Hiện tôi ngay” hoặc “Ẩn tôi lại” đổi điều đó cho lượt chạy này. Mọi cài đặt cũng có trên điện thoại.
- Nếu không, game đầu tiên chờ tối đa 12 giây và vẫn chạy dù Steam không chịu hợp tác. (*Chỉ chạy game khi tôi đã được ẩn*)

## Giá đã trả (3.3.0)

- Đọc lịch sử mua hàng của chính bạn từ Steam, để giá mỗi giờ tính theo số tiền bạn thật sự đã trả. Cần đăng nhập web (sessionid và steamLoginSecure). Chương trình chỉ đọc: nó không bao giờ mua hay trả lại gì, và danh sách ở lại trên PC này.
- **Giá mỗi giờ cuối cùng cũng tính bằng tiền của bạn:** chọn “Số tiền tôi thật sự đã trả (lịch sử mua hàng)” làm nguồn giá, và mục tiêu cùng thống kê dùng số tiền bạn đã trả trong đợt giảm giá thay vì giá gốc. Nếu chương trình không nhận ra một cái tên, bạn chỉ cho nó một lần đó là game nào.
- Steam chỉ hiện tổng của giỏ hàng. Chương trình chia nó ra và đánh dấu các giá này là ước tính (≈).
- **Hoàn tiền trong tầm mắt:** Steam nhận lại game trong vòng 14 ngày và khi chơi chưa đến 2 giờ. Danh sách hiện ngày cuối cùng, và chương trình báo cho bạn trước khi hết hạn hoặc khi một game như vậy đã rẻ đi nhiều. Quyết định và bấm trong Steam là việc của bạn.
- **Cả trên Android và iPhone:** trang “Giá đã trả” trong thư viện cho xem tổng tiền, các lần mua và thời hạn, có tìm kiếm và bộ lọc. Chỉ điện thoại quản trị thấy nó trừ khi bạn chọn khác trên PC, và điện thoại không giữ gì.

## Treo game tốn bao nhiêu tiền điện (3.0.9)

- **Một con số rõ ràng thay cho cảm giác:** trang thống kê trên PC và trang *Thời gian chơi* trên điện thoại cho biết việc treo tốn bao nhiêu hôm nay, trong 7 ngày, tháng này, năm nay và tổng cộng. Số giờ đã ghi từ trước cũng được tính. Nhiều game cùng lúc vẫn chỉ là một PC, nên điện của nó chỉ tính một lần.
- **Một ước tính, và được ghi rõ là ước tính:** chương trình không đo được mức tiêu thụ điện. Nó bắt đầu với những giá trị thường gặp (60 W, 0,373 € mỗi kWh) và nói rõ điều đó cho đến khi bạn nhập giá trị của mình. Nếu bạn đổi một giá trị, quá khứ được tính lại.
- **Nếu PC đằng nào cũng bật:** khi đó chỉ vài watt thêm cho việc treo được tính, luôn luôn hoặc vào những giờ và ngày bạn chọn. Có thể đặt giá thứ hai cho điện ban đêm, và có 30 loại tiền tệ.

## Một nút dừng tất cả (1.9.7)

- **Dừng tất cả:** kết thúc mọi việc đang chạy bằng một cú bấm: game, thành tựu, Free Packages, thẻ bài, tìm kiếm và tải về. Chương trình vẫn mở, và các lượt tự chạy nghỉ cho đến khi chính bạn chạy gì đó.
- **Dừng tất cả và thoát:** kết thúc mọi thứ gọn gàng, lưu lại rồi đóng hẳn chương trình, cùng mọi thứ ở chế độ nền. Khác với nút X, nó không bao giờ chỉ dời xuống cạnh đồng hồ.
- **Tùy bạn chọn:** cái gì bị dừng, có hỏi trước không, các lượt tự chạy nghỉ bao lâu và game có bao nhiêu thời gian để đóng. Cả hai nút cũng nằm trong menu của biểu tượng cạnh đồng hồ.

## 🏆 Thợ săn hạng (1.9.5)

- **Tổng thời gian chơi với đếm ngược trực tiếp:** trang thống kê cộng số giờ của toàn bộ thư viện, không cần mạng, và đếm ngược từng giây tới mốc kế tiếp: 10.000, 20.000, 50.000 … hoặc cứ 2.000 giờ một mốc, tùy bạn. Bộ đếm chỉ chuyển động khi game đang chạy.
- **Nhịp độ thật của bạn:** chương trình đo xem mỗi ngày thật sự gom được bao nhiêu giờ thay vì giả định 32 game chạy suốt ngày đêm. Nếu thời gian chơi mục tiêu của bạn đạt trước mốc kế tiếp, nó nói rõ. Kèm theo là một danh hiệu, từ “Lính mới” đến “Chúa tể của những chiếc đồng hồ”.
- **Hạng của bạn trên Steam Ladder (2.1.2):** với khóa Steam Ladder của riêng bạn, bạn còn thấy hạng của mình trên thế giới, trong khu vực và trong nước, cùng người bạn sẽ vượt tiếp theo và khi nào. Không có khóa thì mọi thứ khác vẫn hoạt động y như vậy. Khóa lấy từ tài khoản của bạn trên steamladder.com, được lưu ở dạng mã hóa và không đi đâu khác. Chương trình tự hỏi mỗi 10 phút (chỉnh được, 3.0.0), nhiều hơn thì chỉ bằng nút, và có liên kết tới steamladder.com cạnh các con số.
- **Thợ săn hạng: từng hạng tiếp theo, cả khi còn xa dưới top 100 (2.9.2):** Tiến bộ mỗi ngày: chương trình ghi nhớ hạng của bạn trên Steam Ladder ở mỗi lần xem. Bên cạnh quốc gia, khu vực và thế giới, bạn thấy mình đã lên bao nhiêu hạng so với ngày hôm trước (hoặc một tuần, một tháng, lần xem đầu tiên). Các hạng tiếp theo: một bảng cho thấy những hạng ngay trên bạn, chúng tốn bao nhiêu giờ và khoảng khi nào bạn tới nơi. Bước nhảy, số dòng và mốc so sánh đều đặt được, chi tiết đến từng hạng một. Con số thay vì tên: Steam Ladder chỉ cho chương trình biết tên của 100 người đứng đầu. Số giờ của các hạng bên dưới lúc đầu là ước tính, và sau khoảng một ngày sẽ theo đà leo thật của bạn. Để hạng của bạn thật sự nhúc nhích, chương trình nhờ Steam Ladder đọc lại hồ sơ của bạn trước một lần xem, nhiều nhất mỗi 4 giờ; việc này tắt được.
- **Một bữa tiệc nhỏ khi tổng thời gian chơi của bạn đạt một mốc, trên PC và trên điện thoại (3.0.7):** 20.000 giờ chỉ xảy ra một lần: khi tổng thời gian chơi của bạn đạt một mốc, PC và ứng dụng điện thoại sẽ báo. Mỗi mốc được ăn mừng đúng một lần, kể cả sau khi khởi động lại. Nếu bạn đã vượt mốc trong 7 ngày trước bản cập nhật này, bữa tiệc sẽ được tổ chức bù. Nó không cản đường bạn: một ghi chú nhỏ với nút “Hiện ảnh”, chỉ vậy thôi. Nó chờ khi chính bạn đang chơi, và ban đêm thì chờ đến sáng. Một tấm ảnh để chia sẻ: số giờ của bạn, số ngày liền không nghỉ, ngày tháng và số game, khổ ngang, vuông hoặc dọc. Trên PC, bạn lưu hoặc chép nó, trên điện thoại thì chia sẻ. Nó ở lại trên thiết bị của bạn cho đến khi bạn làm vậy. Mọi mốc đã đạt được giữ dưới Các mốc đã đạt. Mốc của bạn: 20.000 giờ chỉ là khởi đầu. Dưới Cài đặt → Thợ săn hạng → Ăn mừng khi đạt mốc, bạn nhập bao nhiêu mốc tùy thích, đặt tên cũng được, hoặc ăn mừng các mốc của bộ đếm ngược. Pháo giấy, giờ yên tĩnh, màu sắc và nội dung trên ảnh cũng đặt được.
- **Hỏi lại Steam Ladder bằng một lần chạm, trên điện thoại và trên PC (3.0.0):** Nút ngay cạnh các con số: “Hỏi lại Steam Ladder” nằm trên điện thoại dưới Tổng giờ và trong cửa sổ PC bên dưới các hạng của bạn. Điện thoại chuyển yêu cầu cho PC, còn khóa ở lại đó. Quốc gia, khu vực và thế giới cùng lúc: cứ 10 phút PC tải cả ba. Bạn chuyển qua lại giữa chúng ở phần các hạng tiếp theo mà không cần hỏi thêm lần nào. Số giờ mới vào giờ cố định: lúc 0, 4, 8, 12, 16 và 20 giờ, chương trình nhờ Steam Ladder đọc lại hồ sơ của bạn. Nếu bị từ chối, nó thử lại mỗi phút. Lần đầu tiên chờ đến mốc giờ gần nhất trong số đó. Cả hai khoảng thời gian đều đặt được. Giới hạn luôn trong tầm mắt: ở dưới cùng bạn thấy chương trình đã dùng bao nhiêu trong 1.000 yêu cầu mỗi giờ, và từ lúc nào Steam Ladder đọc được số giờ mới. Chương trình tự đếm yêu cầu của mình, vì Steam Ladder không nói. Sau “quá nhiều yêu cầu”, nó nghỉ một giờ.
- **Máy tính đuổi kịp cho bảng xếp hạng thời gian chơi của một game (3.0.8):** Khi nào bạn vượt ai: nhập số giờ của người chơi khác, nhiều người cùng lúc cũng được. Chương trình cho biết mất bao lâu và ngày nào bạn vượt lên: nếu họ dừng lại, nếu họ chơi tiếp như trước, và nếu họ cho chạy 24/7. Số giờ của bạn đã có sẵn. Dán liên kết thay vì gõ: dán liên kết tới một hồ sơ Steam công khai, PC sẽ lấy số giờ và nhịp độ hai tuần vừa qua từ chính Steam. Với số giờ gõ tay, chương trình tính ra nhịp độ ngay khi bạn gõ lại chúng một ngày sau đó. Nó cũng dám nói “không bao giờ”: một game chỉ tính nhiều nhất 24 giờ mỗi ngày, nên không ai đuổi kịp được người cho nó chạy suốt ngày đêm. Chương trình cũng cảnh báo khi thời gian chơi mục tiêu của bạn sẽ dừng game trước lúc đó. Tìm ở đâu: bấm chuột phải vào một game trong danh sách thời gian chơi → “Đuổi kịp trên bảng xếp hạng …”, hoặc nút “Máy tính đuổi kịp” ở trang thống kê. Điện thoại hiện kết quả trên trang của game. Chương trình không đọc bảng xếp hạng từng game trên steamladder.com; có một liên kết để mở chúng.
- **Thợ săn hạng: hạng và giờ trong một danh sách, và các thẻ số ở trên cùng (3.0.1):** Một danh sách thay vì hai: các hạng tiếp theo và các mốc giờ đứng trong một danh sách, sắp xếp theo giờ. Mỗi dòng hiện hạng và số giờ cạnh nhau. Với một mốc như 20.000 h, bạn còn thấy nó dẫn tới hạng nào (≈ = ước tính). Dễ dò theo hàng ngang hơn: cứ cách một dòng thì tô nền, và dòng dưới con trỏ chuột nổi bật lên. Cài đặt → Thợ săn hạng → Tô nền danh sách hạng và mốc cho chọn dòng, cột, cả hai hoặc không gì cả. Tổng quan trước: các thẻ với số tựa game, tổng thời gian chơi, giá trị tài khoản và thành tựu giờ đứng phía trên thợ săn hạng. Có thể tắt (Hiện các thẻ số phía trên thợ săn hạng). Ước tính tốt hơn: một đợt leo nhanh hay chậm không còn làm méo những hạng gần top 100, và mọi dòng đều dùng nhịp độ ghi phía trên danh sách.

### Chỉ so sánh game trả phí, số giờ trực tiếp trên iPhone (2.4.9)

- **Hai tổng số, cái này dưới cái kia:** Thợ săn hạng giờ hiện một bảng với toàn bộ thư viện của bạn và với riêng game trả phí: số giờ, số game, cái gì đang chạy, nhịp độ và mốc kế tiếp. Cả hai đều đếm từng giây.
- **Một công tắc cho tất cả:** Dòng đầu, đếm ngược và bảng các mốc chuyển qua lại giữa *Tất cả* và *Chỉ game trả phí*. Game không còn bán có được tính là trả phí không là do bạn.
- **(2.7.3) Cách nhìn mới về tổng số: “Steam tính”.** Nó bỏ ra những game mà Steam vẫn đang tìm hiểu, trên PC và trong các ứng dụng điện thoại, với đếm ngược và các mốc riêng. Chạm vào một dòng trên điện thoại để chuyển.
- **(2.7.6) Tổng thời gian chơi với tối đa 20 chữ số thập phân:** từ chữ số thứ tư trở đi, nó được chia thành giờ, phút, giây, mili giây và cứ thế xuống đến atto giây. Nó đếm trực tiếp, trên PC và trong các ứng dụng điện thoại.
- **Thành thật về trò đùa này:** Steam chỉ đếm phút, chương trình đếm tiếp từ đó. Đồng hồ của nó dừng ở nano giây. Ba bậc bên dưới thuần túy là trình diễn, và cài đặt nói rõ như vậy.
- **(2.8.4) Đếm ngược không cần ô:** thời gian tới mốc kế tiếp giờ được viết như tổng thời gian chơi, thành một dòng giản dị: 3 ngày · 21 h · 47 min · 49 s. Cả khu vực gọn hơn.
- **(2.8.4) Hai mốc cùng lúc:** bên cạnh mốc kế tiếp, một đếm ngược thứ hai chạy tới một mốc xa, 100.000 giờ trừ khi bạn đổi (*Cài đặt → Thợ săn hạng → Mục tiêu thứ hai bên cạnh, tính bằng giờ*, 0 = tắt). Trong cửa sổ hẹp, hai cái đứng dưới nhau.
- **(2.8.4) Tổng số tính bằng ngày:** dưới tổng thời gian chơi, bạn đọc được “= tổng cộng 730,4 ngày”. Đó là cùng một khoảng thời gian được đổi ra, không phải cộng thêm. Nếu bạn thích, nó được chia thành ngày, giờ, phút và giây, hoặc được tắt đi (*Đổi tổng thời gian chơi ra ngày ở bên dưới*).
- **Ứng dụng iPhone:** Tổng số giờ hiện hai chữ số thập phân và đếm trực tiếp, với cùng công tắc cho game trả phí.

## Thời gian dự kiến (ETA)

Chương trình học xem nó thật sự làm nhanh đến đâu và PC của bạn thường bật khi nào. Thời điểm xong là một ngày giờ thật. Đưa chuột lên thẻ ETA để xem nó được tính thế nào.

**Tổng thời gian còn lại (mọi chế độ)** (1.0.7): dải ở đầu trang Tổng quan gộp Free Packages, Thành tựu và Thời gian chơi. Chúng chạy song song, nên tổng là lúc chế độ chậm nhất – *nút thắt* – xong việc, không phải phép cộng. Game đã nhận được mở khóa trước rồi mới treo; Thành tựu và Thời gian chơi dùng chung 32 chỗ của Steam. Khi không có gì chạy, nó cho xem trước các bước Free Packages mà bạn đã tích.
