# Công cụ thêm

Ngoài việc treo game, chương trình còn mang theo một hộp công cụ nhỏ. Phần lớn nằm trong **⚙ Cài đặt** hoặc trên tab **🎁 Free Packages**.

## 🃏 Thẻ bài (0.7.1)
Treo các game còn thẻ rơi và kiểm tra trang huy hiệu của bạn mỗi 20 phút (`cards_check_minutes`). Mặc định 4 game cùng lúc (`cards_parallel`). Cần lần đăng nhập của Free Packages.

1.6.1: **Gom thẻ theo thứ tự của bạn:** bảy cách sắp xếp (ít thẻ rơi nhất, chơi ít nhất, ngẫu nhiên …) và một giai đoạn khởi động tùy chọn, trước hết chạy nhiều game song song cho đến khi thẻ của chúng có thể rơi.

### Mọi thẻ còn lại trong một đợt quét, kèm thông báo khi có thẻ mới (3.0.4)

- **Từng game một:** nút “Thẻ bài” bên cạnh danh sách thời gian chơi đi qua mọi game còn thẻ. Game dưới 3 giờ khởi động chung với nhau trước, sau đó mỗi game chạy một mình đến thẻ cuối cùng, được đóng lại, và game tiếp theo bắt đầu. Khi chạy nhiều game cùng lúc, Steam hầu như không cho thẻ nào.
- **Bạn thấy khi có thẻ:** mỗi game hiện còn bao nhiêu thẻ và khoảng khi nào thẻ tiếp theo đến. Một danh sách giữ lại những gì đã đến, kèm tên và giờ, và điện thoại của bạn nhận thông báo: cho mỗi thẻ, cho mỗi game đã xong, chỉ khi kết thúc, hoặc không bao giờ. Ứng dụng điện thoại có một trang cho việc này, từ đó cũng chạy và dừng được đợt quét.
- **Thời gian chơi và thành tựu chờ trong lúc đó** rồi tự chạy tiếp, nên chúng không gom được giờ nào trong khoảng ấy. Nếu bạn không muốn vậy, hãy tắt “Trong lúc đó tạm dừng Thời gian chơi và Thành tựu”; khi đó thẻ đến chậm hơn.
- **Các con số của riêng bạn vẫn còn:** nếu trước đây bạn đã đổi số game hoặc giai đoạn khởi động, “Số của riêng tôi” được chọn. Mọi người khác nhận “Một đợt quét (khuyên dùng)” thay cho bốn game cùng lúc.

### Lính canh thẻ (3.3.1)

- Game mới thường mang theo thẻ bài, và chẳng ai gom chúng cho đến khi có người bấm chạy. Lính canh thẻ đọc trang huy hiệu của bạn vài giờ một lần và tự bắt đầu gom. Nó cần đăng nhập web (sessionid và steamLoginSecure). Nếu bạn dừng bằng tay, các game đó được để yên cho đến khi có thêm thẻ.
- **Tắt cho đến khi bạn muốn:** chọn nó xem bao lâu một lần, nó tự gom hay chỉ báo cho bạn, tính mọi thẻ còn lại hay chỉ thẻ mới, phải có bao nhiêu thẻ đang chờ và thời gian chơi đang chạy có được ưu tiên không.
- Thẻ cần hơn hai giờ chơi, mà vậy là mất quyền hoàn tiền. Khi bật bảo vệ hoàn tiền, lính canh sẽ chờ; còn chạy bằng tay thì luôn lấy mọi game.
- **Cả trên Android và iPhone:** trang thẻ bài cho biết PC xem lần cuối khi nào, khi nào xem lại và vì sao nó đang chờ. Mọi cài đặt cũng có ở đó.

## 🛒 Kho đồ & chợ (1.6.1)
- **Kho đồ & chợ** (bên cạnh thẻ bài): mọi vật phẩm Steam của bạn kèm lượt rao bán rẻ nhất, số tiền bạn nhận sau phí của Steam, giá trị bằng đá quý và bán hay đổi ra đá quý thì lợi hơn. Phần huy hiệu cho biết thiếu thẻ nào và chúng giá bao nhiêu. Các tin bán của bạn được so với lượt rao bán rẻ nhất.
- **Thẻ còn thiếu ở bot trao đổi:** danh sách huy hiệu cho biết bot của SteamCardExchange đang có sẵn những thẻ còn thiếu nào. Mở một bộ ra là mỗi thẻ còn thiếu hiện số lượng trong kho và giá tính bằng credit. Nó chỉ được hiện và gắn liên kết, ứng dụng không bao giờ gửi đề nghị trao đổi. Một yêu cầu là đủ cho mọi game và được giữ 6 giờ. Nó chỉ chạy khi bạn yêu cầu, không đăng nhập và không kèm dữ liệu tài khoản. Bộ lọc, giới hạn và việc tự tra cứu đều chỉnh được (`market_trade_*`). (1.9.1)
- **Chỉ bán sau khi bạn đồng ý:** việc bán tắt cho đến khi bạn cho phép. Khi đó bạn thấy đúng danh sách kèm giá và xác nhận nó, rồi Steam hỏi thêm một lần nữa trong ứng dụng điện thoại của chính Steam. Mỗi vật phẩm giữ lại một bản và mọi thẻ foil đều được giữ, vật phẩm đắt chỉ được rao từng cái một, có giới hạn mỗi ngày, và lần bán nào bị mất câu trả lời thì không bao giờ được lặp lại.
- **Chỉnh được:** quy tắc giá, giá thấp nhất, quãng nghỉ, giới hạn và nhiều thứ khác (`market_*`, `cards_order`, `cards_warmup_*` trong `config.json`). Đã thử với dữ liệu mẫu, chưa thử với một lần bán thật trên Steam.

### Thêm nữa cho thẻ và chợ (1.8.9)
- **Lệnh mua cao nhất:** kho đồ cho biết ngay lúc này có người chịu trả bao nhiêu cho một vật phẩm. *Bán cho lệnh mua* bán ngay với giá đó, nhưng chỉ từ một tỷ lệ của lượt rao bán rẻ nhất do bạn đặt (mặc định 70%).
- **Giá mới cho các tin bán của bạn:** chương trình tính giá mới theo quy tắc giá của bạn và đặt giá cũ và mới cạnh nhau. Chỉ những gì bạn xác nhận mới bị đổi. Bạn đặt giá được phép giảm bao xa, từ bao nhiêu ngày và từ mức chênh lệch nào thì mới đụng đến.
- **Gói thẻ:** một tab mới cho biết bạn tạo được gói cho những game nào, tốn bao nhiêu đá quý và có đáng không. Tạo và mở gói ngay tại đó, sau khi xem trước và bạn đồng ý. Vì cả hai việc đều không hoàn tác được, cả hai đều tắt cho đến khi bạn cho phép.
- **Chỉ mới thử với dữ liệu mẫu:** chưa thứ gì trong số này được thử trên một tài khoản Steam thật. Hãy bắt đầu với một vật phẩm rẻ.
- **“Chưa đăng nhập” dù bạn đã đăng nhập:** Steam cấp một lần đăng nhập riêng cho các trang cộng đồng của mình. Giờ chương trình tự lấy nó qua cửa sổ đăng nhập; trước đây nó gửi lần đăng nhập của cửa hàng, thứ mà Steam từ chối ở đó. Việc gom thẻ và việc đếm vật phẩm miễn phí trong đợt giảm giá ở trợ giúp sự kiện cũng mắc cùng nguyên nhân. Nếu chương trình chưa có cửa sổ đăng nhập nào được lưu, hãy đăng nhập thêm một lần.

### Kho đồ thành một trang riêng (1.9.3)
- **Mọi thứ trong một danh sách:** trang mới *Kho đồ* trong cửa sổ chính hiện mọi kho đồ Steam của bạn cùng nhau: thẻ, hình nền, biểu tượng cảm xúc, gói thẻ và vật phẩm của các game. Mỗi thứ kèm giá trị sau phí của Steam, ở dạng danh sách hoặc cộng gộp theo game, với bộ lọc theo game, loại, trạng thái và giá.
- **Dọn sạch tất cả:** *Bán tất cả đang hiện* rao bán mọi thứ bộ lọc của bạn để lại. Trước đó bạn thấy từng vật phẩm, số lượng và số tiền bạn nhận sau phí; bạn chưa đồng ý thì không gì được bán. Tùy tài khoản, Steam sau đó muốn từng tin bán được xác nhận trong ứng dụng điện thoại của mình. Chương trình nhắc bạn điều đó, nhưng không làm thay bạn được.
- **Đồ yêu thích được an toàn:** *Bảo vệ / bỏ bảo vệ* giữ cho một vật phẩm không bị bán, đổi ra đá quý hay mở ra. *Không bao giờ bán vật phẩm của game này* loại cả một game. Vật phẩm trên mức giá do bạn đặt (mặc định 2) chỉ được rao từng cái một.
- **Quy tắc riêng:** giá thấp nhất, số bản giữ lại, loại, giới hạn mỗi ngày, quãng nghỉ, cột và nhấp đúp được đặt ngay trên trang. Cửa sổ chợ giữ các quy tắc riêng, cẩn thận hơn của nó. Danh sách có thể lưu thành tệp CSV.
- **Chỉ mới thử với dữ liệu mẫu:** chưa thứ gì trong số này được thử trên một tài khoản Steam thật. Hãy bắt đầu với một vật phẩm rẻ.

### Lịch sử giá của cả chợ (2.4.4)
- **“Lịch sử giá của cả chợ” (mặc định tắt):** Tải xem mỗi thứ trong khoảng 460.000 vật phẩm từng có giá bao nhiêu kể từ khi nó tồn tại: vật phẩm của bạn trước, chậm rãi và không dùng lần đăng nhập của bạn. Việc đó mất khoảng sáu đến bảy tuần chạy và chừng nửa gigabyte; chương trình tính cả hai trước khi bắt đầu. Nó chạy tiếp sau mỗi lần khởi động lại, có thể tạm dừng, và chờ khi kho đồ hoặc danh sách chợ của bạn đang tải. Phạm vi, thứ tự, khoảng thời gian, nhịp độ và dung lượng đều là tùy chọn.
- **“Cập nhật bao lâu một lần”:** Vật phẩm của bạn (mỗi ngày) và cả chợ (mỗi 7 ngày, trước là 30) giờ có khoảng thời gian riêng, từ mỗi ngày đến mỗi năm hoặc chỉ bằng tay. Trước khi cả chợ được tải mỗi ngày, chương trình cảnh báo bạn bằng con số: khoảng 14 GB tải xuống mỗi tháng.
- **Tải một lần, tiếp tục miễn phí:** Sau đó, mỗi lần cập nhật danh sách chợ lại thêm giá mới. Phần xem chợ có cột 30 ngày, và biểu đồ mở ra mà không phải hỏi lại Steam.

### Trao đổi thẻ bài dư với bạn bè (2.6.5)
- **“Trao đổi thẻ” trong kho đồ:** Ứng dụng so thẻ dư của bạn với kho đồ công khai của bạn bè và liệt kê các cuộc trao đổi một đổi một, luôn cùng game và cùng loại. Bạn có thể thêm người khác bằng liên kết trao đổi của họ.
- **Nó chỉ xem:** Ứng dụng không bao giờ gửi, chấp nhận hay xác nhận đề nghị nào. Nó hiện đúng danh sách và mở trang trao đổi của Steam trong trình duyệt; bạn tự ghép đề nghị, gửi và xác nhận nó. Một tin nhắn cho cuộc trò chuyện đã sẵn để chép.
- **“Trao đổi thẻ” trong cài đặt:** Mỗi bên được nhận gì, giữ lại bao nhiêu bản, thẻ foil, huy hiệu đã xong, giới hạn giá, game bị bỏ qua và quãng nghỉ giữa hai kho đồ. Trong cửa sổ hẹp, kho đồ giờ hiện một danh sách thay vì các tab bị cắt cụt.

### Danh sách theo dõi có báo giá cho chợ Steam (2.6.1)
- **“Danh sách theo dõi” trong kho đồ:** Đưa vật phẩm vào đó bằng chuột phải, từ kho đồ của bạn hoặc cả chợ, hoặc bằng liên kết của một trang chợ. Với mỗi thứ, bạn chọn giá mong muốn thấp nhất và cao nhất, mức tăng hay giảm theo phần trăm, khoảng thời gian và khoảng cách kiểm tra riêng.
- **Nó chỉ báo cho bạn:** Phần báo giá không bao giờ mua hay bán gì và hỏi Steam mà không dùng lần đăng nhập của bạn. Nó reo một lần, sẵn sàng lại khi giá đã quay về, và đến cả PC lẫn điện thoại. Trong giờ yên tĩnh, nó chờ đến khi hết giờ.
- **“Báo giá” trong cài đặt:** Nó kiểm tra bao lâu một lần, tính theo giá nào, cần bao nhiêu lần kiểm tra liên tiếp, nhắc lại, giờ yên tĩnh và quãng nghỉ giữa hai câu hỏi. Khi tải nặng, nó tự chậm lại.

### Kho đồ nhớ mọi thứ (2.3.8)
- **Nội dung và giá vẫn còn:** Trang Kho đồ mở ra ngay với những gì nó biết lần cuối, kể cả khi ngoại tuyến hoặc chưa đăng nhập. Giá cũ chuyển sang màu xám thay vì biến mất. Không bao giờ có gì được bán theo giá cũ; Steam luôn được hỏi lại trước.
- **“Lịch sử giá”:** Bấm chuột phải vào một vật phẩm để xem biểu đồ với số lượng đã bán, cột xu hướng 30 ngày, và xuất ra CSV. “Giá trị theo thời gian” cho biết kho đồ của bạn đáng giá bao nhiêu qua từng ngày.
- **“Cả chợ” (mặc định tắt):** Đưa khoảng 460.000 vật phẩm kèm giá và số lượt rao bán vào bộ nhớ đệm và cho phép tìm trong đó. Nó hỏi chậm rãi và không dùng lần đăng nhập của bạn, nhớ chỗ đang dừng, và có thể tạm dừng. Mọi giới hạn đều là tùy chọn.

### Sổ ghi chép cho kho đồ (2.4.0)
- **Mỗi vật phẩm có một lịch sử (mặc định tắt):** Khi đã bật, mỗi lần đọc kho đồ đều ghi lại kèm ngày giờ cái gì mới, mất, nhiều lên, ít đi, đắt hơn hay rẻ hơn. Game mà Steam không đưa ra kho đồ thì không bị tính là mất. Khoảng thời gian trước khi bật thì không bù lại được.
- **“Lịch sử”:** Một phần xem mới liệt kê mọi thay đổi; “Những gì có vào một ngày” cho biết bạn có gì vào một ngày bất kỳ và lúc đó nó đáng giá bao nhiêu. Bấm chuột phải vào một vật phẩm và chọn “Số lượng và giá theo thời gian” để xem biểu đồ, danh sách và xuất CSV.
- **Bạn chọn giữ bao lâu:** 3, 7, 14 hoặc 30 ngày, 3 hoặc 6 tháng, 1 năm, tất cả, hoặc số ngày của riêng bạn; cho mọi vật phẩm hoặc cho một vật phẩm. Chọn thời gian ngắn hơn thì được hỏi trước khi các mục cũ bị xóa. Kho đồ có thể tự được đọc mỗi 24 giờ, để không sót ngày nào.
- **Biểu đồ** giá và giá trị giờ còn có 3, 7 và 14 ngày cùng 6 tháng.

### Bán cả kho đồ theo tốc độ của riêng bạn (3.2.5)

- **Bạn đặt tốc độ:** trước khi bắt đầu bán, phần xem trước hỏi bao lâu thì rao một vật phẩm: mỗi 5, 10, 15, 30 hoặc 60 giây, hoặc con số bất kỳ từ 2 giây đến 1 giờ (mặc định 10). Nó cho biết ngay tất cả mất bao lâu và khi nào xong.
- **Để Steam Guard theo kịp:** nếu muốn, hãy nghỉ lâu hơn sau một số vật phẩm, chờ khi còn quá nhiều tin bán chưa được xác nhận, và chọn thứ tự (như trong danh sách, đắt nhất hoặc rẻ nhất trước, từng game một). Việc xác nhận vẫn là của bạn, trong ứng dụng Steam.
- **Tạm dừng bất cứ lúc nào:** một thanh cho biết đang rao cái gì, khi nào đến vật phẩm tiếp theo và còn bao lâu nữa. Bạn có thể tạm dừng, chạy tiếp, dừng hẳn hoặc đổi tốc độ giữa chừng. Những gì đã rao thì vẫn được rao.
- **Android và iPhone:** khi PC đang bán, trang chủ hiện y như vậy với tạm dừng, dừng và tốc độ. Điện thoại không bao giờ bắt đầu một lần bán và không bao giờ xác nhận.

## 🧩 Mua thẻ còn thiếu (3.2.7)
Tính xem mỗi loại thẻ bạn còn cần bao nhiêu để đạt cấp huy hiệu đã chọn, rồi mở trang Steam với số lượng điền sẵn. Bạn tự bấm nút ở đó; chương trình không bao giờ mua gì.

- **Đúng số lượng của từng thẻ:** cho huy hiệu cấp 5 bạn cần năm bản mỗi thẻ. Có 5 trên 10 thẻ thì bạn nhận năm bản của mỗi thẻ còn thiếu và bốn bản của mỗi thẻ đã có. Các bản dư và những cấp huy hiệu của bạn đã đạt được trừ ra.
- **Một bộ hay nhiều bộ cùng lúc:** chọn bộ bằng tay hoặc lấy gợi ý, ví dụ chỉ những bộ bạn đã bắt đầu, chỉ game có số giờ nhất định, chỉ chừng này bộ, hoặc chỉ đến một mức tiền. Bộ có một thẻ rất đắt có thể được bỏ ra.
- Trên Steam, hãy kiểm tra giá và bấm nút ở đó. Steam đặt lệnh mua và cần đủ tiền trong Ví Steam. Thẻ đã mua không thể bán hay trao đổi trong một tuần. Lệnh mua còn đang mở không được tính ở đây.
- **Tìm nó ở đâu:** nút “Mua thẻ còn thiếu” trong kho đồ, trong các công cụ miễn phí và trong cửa sổ *Kho đồ, huy hiệu và chợ*. “Vào giỏ trên Steam” mở trang của Steam với mọi thứ đã điền sẵn; nếu không vừa một trang, các trang lần lượt nối tiếp nhau.
- **Cả trên Android và iPhone:** “Mua thẻ còn thiếu” trong thống kê và trên trang thẻ bài. PC làm phép tính, điện thoại mở trang của Steam trong trình duyệt của nó, nơi bạn phải đã đăng nhập.
- **Tất cả, không chỉ mười bộ đầu:** PC giờ đọc dần giá của mọi bộ thẻ phù hợp, dù điện thoại có đang mở hay không. PC hỏi Steam đủ chậm, nên danh sách dài mất vài giờ. Sau khi khởi động lại, PC tiếp tục từ chỗ đã dừng. (3.9.8)
- **Giá cũ vẫn hiện, kèm ngày:** trước đây giá biến mất sau sáu giờ và lại thành “chưa rõ giá”. Giỏ hàng vẫn không bao giờ được điền theo giá cũ; PC hỏi lại Steam trước. (3.9.8)
- **Bạn thấy đã đến đâu:** PC và điện thoại hiện chẳng hạn “120 trên 507” và cho biết vì sao còn thiếu giá. (3.9.8)
- **Hoàn thành thứ đã bắt đầu trước:** danh sách giờ chỉ hiện những gì huy hiệu kế tiếp của mỗi bộ còn thiếu, nên 22 thẻ mỗi bộ chỉ còn vài thẻ. Cách tính đến cấp huy hiệu đã chọn chỉ cách một lần chạm. (4.0.1)
- **Sắp xếp theo ý bạn:** ít thẻ thiếu nhất, rẻ nhất, chơi nhiều nhất hoặc theo tên, giờ có cả trên điện thoại. (4.0.1)
- **Nó mang lại gì:** trang cho biết cấp Steam kế tiếp cần bao nhiêu huy hiệu và khoảng bao nhiêu tiền, và tất cả các bộ đang mở cho tổng cộng bao nhiêu XP. Các bộ đã đủ và những thẻ còn có thể rơi miễn phí được tính riêng. (4.0.1)

## 🏅 Cấp độ Steam của bạn và cách lên cấp rẻ nhất (3.3.5)

- **Bạn đang ở đâu:** cửa sổ “Cấp độ Steam” trên tab Free Packages hiện cấp độ, XP của bạn và còn thiếu bao nhiêu. Nó cũng cho biết XP của bạn từ đâu mà có và cấp cao hơn mang lại gì: thêm chỗ trong danh sách bạn bè, một ô trưng bày mới mỗi mười cấp và gói thẻ thường xuyên hơn.
- **Cách lên cấp rẻ nhất:** chọn cấp tiếp theo, mốc chục tiếp theo hoặc một cấp của riêng bạn. Chương trình chọn những huy hiệu có thẻ còn thiếu rẻ nhất, đặt lên trước những cái bạn làm được miễn phí bằng thẻ đã có, và cộng tổng giá.
- **Quy tắc của bạn:** giới hạn giá cho một cấp huy hiệu và cho tất cả cộng lại, huy hiệu được lên cao đến đâu, có hay không có thẻ foil. Game còn rơi thẻ cho bạn thì được bỏ ra, trừ khi bạn muốn tính cả chúng.
- **Không gì tự được mua:** trang của chính Steam mở ra với các thẻ còn thiếu, và bạn bấm nút ở đó. Trước lần mua tiếp theo, bộ đó được đọc lại, nên không gì bị mua hai lần.
- **Cả trên Android và iPhone:** trang “Cấp độ Steam” trong thư viện hiện cấp độ, mục tiêu và danh sách. Điện thoại được phép điều khiển PC có thể bảo nó hỏi lại Steam và tìm bộ rẻ hơn. Trên PC, bạn chọn điện thoại nào được xem.
- Nó cần khóa Steam Web API của bạn và hồ sơ công khai, còn cách dùng thẻ thì cần bạn đăng nhập trên website của Steam. Nếu muốn, chương trình xem đều đặn và báo cho bạn mỗi cấp mới; việc đó tắt cho đến khi bạn bật.
- **Không còn danh sách trống mà chẳng nói một lời (3.7.5):** nếu đường lên cấp tiếp theo không có gì, ứng dụng máy tính và ứng dụng điện thoại giờ nói rõ vì sao và điều gì giúp được, ví dụ vì huy hiệu của bạn đã hoàn thành hoặc vì game vẫn còn rơi thẻ miễn phí. Nếu Steam lại làm lại trang, chúng cũng nói điều đó.

## 🩺 Kiểm tra Steam nhận ra khi Steam thay đổi gì đó (3.3.7)

- **Nó làm gì:** Đôi khi Steam sửa lại các trang của mình mà chẳng nói một lời, và thế là một danh sách trong chương trình này cứ trống trơn. Cửa sổ “Kiểm tra Steam” trên tab Free Packages gửi cho Steam đúng 26 câu hỏi mà bình thường chương trình vẫn hỏi, và cho biết với từng câu xem câu trả lời có như mong đợi không và cái gì cần đến nó.
- **Nó nói cho bạn biết thật sự hỏng ở đâu:** Steam đã đổi gì đó, lần đăng nhập của bạn đã hết hạn, khóa Web API không được chấp nhận, hồ sơ của bạn ở chế độ riêng tư, hay Steam chỉ sập một lúc? Mỗi dòng có lời giải thích dễ hiểu và việc bạn có thể làm.
- **Báo cáo để chép:** một nút chép kết quả thành văn bản, để việc sửa bắt đầu đúng chỗ. Trong đó không có khóa, không có tên tài khoản và không có gì từ các câu trả lời của bạn.
- **Tự chạy, nếu bạn muốn:** chương trình xem đều đặn và báo cho bạn khi Steam trả lời khác đi, và báo lần nữa khi nó hoạt động lại. Nó chỉ lên tiếng khi lần xem thứ hai cũng thấy như vậy, nên một cơn nấc ngắn thì vẫn im lặng. Việc này tắt cho đến khi bạn bật.
- **Cả trên Android và iPhone:** trang “Kiểm tra Steam” trong thư viện hiện mọi dòng, dòng nào cần xem thì đứng trước. Điện thoại được phép điều khiển PC có thể bắt đầu một lần kiểm tra. Trên PC, bạn chọn điện thoại nào được xem.
- Nó chỉ đọc: không gì được mua, bán hay thay đổi. Những câu hỏi cần khóa hoặc lần đăng nhập của bạn được bỏ ra khi không có, và bạn có thể bỏ chọn từng câu.

## 💖 Danh sách ước và báo giảm giá (0.7.5)
*Danh sách ước …* trên tab Free Packages: danh sách ước của bạn kèm giá hôm nay, giảm giá và khi nào đợt giảm giá kết thúc. Phần **báo giảm giá** kiểm tra mỗi N giờ (`wishlist_check_hours`) và ghi một dòng nhật ký khi một game đạt mức giảm tối thiểu của bạn (`wishlist_min_discount`, mặc định 50%) hoặc giới hạn giá (`wishlist_max_price`). Mỗi mức giá được báo một lần.

### Giá mong muốn cho danh sách ước của bạn (3.3.3)

- **Hãy ra giá của bạn:** mỗi game trong danh sách ước có thể có giá riêng, mức giảm tối thiểu hoặc “chỉ ở giá thấp nhất”. Khi đạt được điều đó, bạn được báo. Mọi game khác theo quy tắc chung của bạn, và từng game có thể bị tắt tiếng.
- **Có thật sự rẻ không?** Danh sách hiện giá thấp nhất bên cạnh giá hôm nay. Với khóa IsThereAnyDeal miễn phí của riêng bạn, đó là giá thấp nhất Steam từng đòi; không có khóa thì chương trình dùng những giá mà chính nó đã thấy.
- **Báo một lần, và đúng lúc:** một thông báo trên PC, trên điện thoại và, nếu muốn, trên Discord và những nơi tương tự, mỗi ưu đãi một lần. Nếu muốn, bạn còn được nhắc vài giờ trước khi ưu đãi kết thúc. Trước giờ chỉ có một dòng trong nhật ký. Chương trình không bao giờ mua gì.
- **Cả trên Android và iPhone:** trang “Danh sách ước và báo giảm giá” trong thư viện hiện giá, giá thấp nhất và khi nào ưu đãi kết thúc, có tìm kiếm và bộ lọc. Điện thoại được phép điều khiển PC có thể đặt giá mong muốn ở đó. Trên PC, bạn chọn điện thoại nào được xem danh sách, và điện thoại không giữ lại gì.

## 📅 Lịch phát hành (2.8.1)
Cho biết khi nào các game trong danh sách ước Steam của bạn ra mắt và báo trước cho bạn. Với một số game Steam nêu ngày chính xác, với game khác chỉ có tháng, quý hoặc năm; những game đó đứng bên dưới tháng, vì lịch không bao giờ bịa ra ngày. Không cần đăng nhập, nhưng danh sách ước phải công khai hoặc phải nhập khóa Web API.

- **Danh sách ước của bạn thành một cuốn lịch:** *Free Packages → Lịch phát hành* hiện mỗi game vào đúng ngày nó ra mắt, kèm ảnh, theo từng tháng hoặc ở dạng danh sách có đếm ngược. Một cú bấm mở trang cửa hàng.
- **Báo cho bạn đúng lúc:** bạn nhận thông báo vào ngày trước đó, khi game ra mắt, khi một ngày được công bố và khi nó bị dời. Trên PC, trên điện thoại và, nếu muốn, trên Discord và những nơi tương tự. Từng game có thể bị tắt tiếng.
- **Không bao giờ bịa ra ngày:** nếu Steam chỉ nêu tháng, quý hoặc năm, game đứng bên dưới tháng thay vì ở một ngày tưởng tượng.
- **Mang theo bên mình:** mọi ngày chính xác có thể lưu thành tệp lịch cho Google Calendar, Outlook hoặc điện thoại. Không cần đăng nhập, nhưng danh sách ước phải công khai hoặc đã nhập khóa Web API.

## 📰 Tin tức về game của bạn (3.2.4)
Ghi chú bản vá và tin từ nhà làm game của bạn, đúng như Steam đăng. Không cần đăng nhập hay khóa. Steam được hỏi từng game: thường xuyên với game bạn chơi, thưa thớt với phần còn lại.

- **Một danh sách cho mọi game của bạn:** nút “Tin tức về game của bạn” trên trang *Thống kê* hiện ghi chú bản vá và thông báo của các game bạn sở hữu, mới nhất trước. Chỉ ghi chú bản vá, chỉ tin chưa đọc, chỉ game có sao, hoặc tìm kiếm. Bạn đọc bài ngay trong ứng dụng, bằng ngôn ngữ của bạn nếu nhà làm game đã dịch. Bấm chuột phải vào một game đang chạy mở tin tức riêng của nó.
- **Báo cho bạn khi bạn muốn:** gắn sao cho các game yêu thích và bạn nhận thông báo khi có gì mới, trên PC, trên điện thoại và, nếu muốn, trên Discord và những nơi tương tự. Nhiều bài được gộp vào một thông báo.
- **Nhẹ nhàng với Steam:** không đăng nhập và không khóa. Ứng dụng hỏi từng game một, nhiều nhất 240 lần mỗi giờ: thường xuyên cho những gì bạn chơi, thưa thớt cho phần còn lại. Với thư viện lớn, phải mất một hai ngày thì mọi game mới được hỏi một lần. Hỏi bao lâu một lần và cho game nào thì đặt được.
- **Android và iPhone:** cùng danh sách đó mở từ trang *Thư viện* của ứng dụng, và trang của mỗi game dẫn tới tin tức riêng của nó. Những gì bạn đọc trên một thiết bị thì được đánh dấu đã đọc trên mọi thiết bị.

## 🔑 Đổi key (0.7.4)
Dán nhiều key Steam cùng lúc; chương trình đổi từng cái một và tôn trọng giới hạn của Steam. Danh sách kết quả (`keys_redeemed.json`) chỉ lưu key ở dạng **đã che**.

## 💾 Bản lưu (0.7.8)
Liệt kê mọi game có bản lưu Steam Cloud trên PC này. Sao lưu các game đã chọn hoặc tất cả thành ZIP, giữ N bản mới nhất cho mỗi game (`savegame_keep`), khôi phục bất kỳ bản sao lưu nào. Trước mỗi lần khôi phục, các tệp hiện tại được sao lưu trước. Để chuyển bản lưu sang PC khác: chép thư mục sao lưu, chọn nó ở đó, rồi khôi phục.

**Nơi lưu ngoài Steam Cloud (1.3.9):** với cơ sở dữ liệu Ludusavi (danh mục mở, tải khi cần, được lưu đệm, cập nhật hằng tuần bằng ETag), cửa sổ còn tìm thấy bản lưu trong AppData, Documents, thư mục game và registry. Mỗi nơi được lưu ở dạng chuyển máy được (`<winAppData>/…`), nên khôi phục trên PC khác vẫn chạy. Tùy chọn: game nào, nơi lưu bản lưu/cấu hình, hệ thống khác, Proton, registry, phanh an toàn, thêm thư mục game – giao diện cơ bản cộng phần "Nâng cao". Giấy phép: Ludusavi Manifest MIT, dữ liệu PCGamingWiki CC BY-NC-SA 3.0.

**Trình sửa bản lưu (1.4.1):** *✏ Sửa bản lưu…* mở các tệp lưu của game đã chọn và đổi từng giá trị: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs trong registry và bản lưu nén bằng gzip/zlib theo đúng định dạng của chúng, mọi thứ khác ở dạng hex (tìm số và chữ, vá byte). Chỉ các giá trị đã đổi được ghi, phần còn lại giữ nguyên từng byte. Trước mỗi lần lưu, tệp được chép vào `savegames/editor/<AppID>/` (*Hoàn tác* đưa nó trở lại); nếu trong lúc đó game đã đổi tệp thì không gì được ghi. Hãy đóng game trước. 22 tùy chọn (`save_editor_*`).

**Tab chính mới *💾 Bản lưu* (1.4.7):** mọi game trong thư viện của bạn trong một danh sách, bên cạnh là các bản lưu tìm thấy trên PC này (thư mục Steam Cloud và các nơi lưu theo Ludusavi): nguồn, tệp, dung lượng, thay đổi gần nhất và các bản sao lưu đã làm. Tìm theo tên hoặc AppID, hiện mọi game, chỉ game có bản lưu hoặc chỉ game không có, và sắp xếp theo tên, thay đổi gần nhất, dung lượng hoặc AppID – bất kể đang treo gì. *✏ Sửa bản lưu…*, *💾 Sao lưu ngay*, *📂 Mở thư mục* và *Hiện vị trí* áp dụng cho game đã chọn; *📄 Mở tệp bất kỳ…* mở một bản lưu mà việc tìm không thấy. Trước đây trình sửa bản lưu nằm sâu bốn cú bấm dưới *Cài đặt → Phần phụ → Bản lưu*. *✏ Sửa bản lưu…* mở ngay trình sửa cho game đó, *🗂 Bản lưu …* mở cửa sổ sao lưu với game đã được chọn sẵn. Tùy chọn: tự tìm khi mở tab, liệt kê cả bản lưu của game không có trong thư viện, hiện bản sao lưu, và nhấp đúp thì làm gì (sửa, hiện vị trí, mở thư mục, sao lưu). Được lưu trong `config.json` (`savetab_*`).

**Bản lưu bằng lời dễ hiểu, menu cheat và mod (1.5.7):**
- **Tiền thay vì chữ loằng ngoằng:** tiền, kinh nghiệm, bánh quy hay ngọc được hiện thành giá trị rõ ràng với các nút nhanh (+1 triệu, ×10, Max) và các cheat làm sẵn như “sửa mọi thứ” hay “mọi kỹ năng”. Những game đầu tiên: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Cheat & văn bản rõ:** nút mới này trong tab Bản lưu còn liệt kê các mã, lệnh console và tùy chọn khởi chạy mà chính game có sẵn (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, tổng cộng 20 game) và đặt một bản lưu đã hoàn thành vào chỗ (Tomb Raider 2013, Just Cause 2).
- **Mod từ kho GitHub của chính chúng:** cài, cập nhật và gỡ bằng một cú bấm, đầu tiên là Buckshot Mod Menu. Bộ cài chỉ được chạy khi mã kiểm tra của nó khớp với mã mà GitHub báo.
- **Chỉ ngoại tuyến:** game trực tuyến và game có chống gian lận vẫn bị khóa. Mỗi bản lưu được sao lưu trước khi thay đổi và được đọc lại sau đó. Các giá trị của game xe tải đã được kiểm tra với bản lưu thật, nhưng chưa thử bên trong game đang chạy. Tùy chọn: `cheats_*` trong `config.json`, kể cả mô tả game của riêng bạn.

**Bản lưu của game không phải từ Steam, bản lưu registry an toàn hơn (2.5.5):**
- **Game không phải từ Steam:** Tab *Bản lưu* giờ còn tìm thấy bản lưu của các game bạn tự thêm vào Steam và của các game trong thư mục bạn chỉ định. Nó tra chúng trong cơ sở dữ liệu Ludusavi (khoảng 2.700 game không có trên Steam, cộng với những game có cả ở nơi khác).
- **Game riêng:** Với những gì không danh sách nào biết, hãy nhập tên và chọn thư mục hoặc tệp. Sao lưu và khôi phục hoạt động như mọi game khác. Cả ổ đĩa và các thư mục như Documents thì bị từ chối.
- **Bản lưu registry được khôi phục an toàn:** Trước khi khôi phục, các khóa registry hiện tại giờ cũng được sao lưu, và câu hỏi liệt kê các khóa đó. Chỉ những khóa mà cơ sở dữ liệu gán cho game này được ghi; mọi thứ khác trong bản sao lưu đều ở ngoài. Nếu một phần của bản sao lưu bị hỏng, hoàn toàn không gì bị thay đổi.
- **Không còn giá trị nửa vời:** Các game Unity lưu một số con số ở dạng khác thường mà trước đây bản sao lưu cắt mất một nửa. Giờ chúng được giữ nguyên từng byte. Tùy chọn mới: cả khóa cho mọi người dùng, giữ giá trị mới hơn hay khôi phục chính xác, giới hạn dung lượng. Bản lưu registry của game chạy qua Proton trên Linux thì chưa được hỗ trợ.

### Bản lưu tự được sao lưu (3.3.4)

- **Chơi, ngừng, đã lưu:** khi bạn ngừng chơi một game, chương trình chép các bản lưu của nó. Trước đó nó so với bản sao lưu gần nhất, nên không gì bị chép hai lần khi chẳng có gì thay đổi.
- **Nó tự dọn dẹp:** mỗi game giữ lại năm bản sao lưu tự động, hoặc bao nhiêu tùy bạn. Bạn cũng có thể đặt tuổi và giới hạn cho dung lượng chúng chiếm. Bản mới nhất luôn được giữ, và những bản sao lưu bạn làm bằng tay không bao giờ bị xóa vì việc này.
- **Quy tắc của bạn:** mọi game, chỉ một số, hoặc tất cả trừ một số. Nếu muốn, nó còn sao lưu khi game bắt đầu hoặc cứ vài phút một lần trong lúc bạn chơi. Nút “Sao lưu những gì đã thay đổi” làm việc đó ngay cho mọi game. Bạn chỉ được báo khi có gì trục trặc, sau mỗi lần sao lưu, hoặc không bao giờ.
- **Cả trên Android và iPhone:** trang “Bản lưu” trong thư viện cho biết game nào có bản sao lưu, từ khi nào và lớn cỡ nào. Điện thoại được phép điều khiển PC có thể bắt đầu sao lưu ở đó. Không tệp nào từng đi tới điện thoại, và bản sao lưu chỉ được đưa trở lại trên PC.
- Nó hoạt động khi chương trình đang chạy, cho những game bạn mở qua Steam. Trên máy Mac, Steam không cho biết game nào đang chạy, nên ở đó chỉ có nút là hoạt động. Nó tắt cho đến khi bạn bật trong cài đặt.

## 💽 Dung lượng đĩa & game đã cài (0.7.6)
Mọi thư mục thư viện Steam kèm dung lượng trống, mọi game đã cài theo dung lượng và ngày chơi gần nhất, *Mở thư mục*, *Gỡ trong Steam*. **Đồ còn sót** (bộ nhớ đệm shader, tệp workshop, lượt tải bỏ dở của game đã biến mất) chỉ đi vào **thùng rác** – không bao giờ bị xóa hẳn, không bao giờ là thư mục game.

### Game nào có thể ra đi khi ổ đĩa đầy (3.4.0)

- **Treo không phải là chơi:** Steam ghi “chơi gần nhất: hôm nay” cho mọi game từng được treo. Chương trình trừ phần treo của chính nó ra trước, nên bạn thấy những gì mình thật sự không đụng tới suốt nhiều năm.
- **Chỉ nhiều như cần thiết:** bạn nói cần trống bao nhiêu GB. Chương trình đánh dấu vừa đủ game cho chừng đó, trước hết là những game lớn mà bạn lâu rồi không chơi, và trước đó tính cả những gì Steam quên xóa.
- **Việc gỡ do Steam làm:** bạn chọn, Steam hỏi lại một lần cho từng game. Danh sách cho biết game nào có bản sao lưu của bản lưu, và một nút làm trước những bản còn thiếu. Bạn có thể treo một game mà không cần cài nó.
- **Quy tắc của bạn:** cảnh báo khi dưới một số GB hoặc một tỷ lệ của ổ đĩa; gợi ý game lớn nhất, lâu không chơi nhất hoặc chơi ít nhất trước; game chơi gần đây, game mới và game hay chơi được giữ lại; từng game và ổ đĩa có thể được loại ra hẳn.
- **Cả trên Android và iPhone:** trang “Dọn chỗ trống” trong thư viện hiện mọi ổ đĩa và cùng danh sách đó. Điện thoại được phép điều khiển PC có thể bảo vệ một game. Không gì có thể bị gỡ từ điện thoại.
- Danh sách nằm trong cửa sổ “Cài đặt game và dung lượng đĩa” trên tab “Dọn chỗ trống”. Thông báo về ổ đĩa gần đầy tắt cho đến khi bạn bật, dưới “Dọn chỗ trên ổ đĩa đầy” trong cài đặt. Chỉ phần treo mà chương trình này đã ghi lại mới trừ ra được.

## 🗂 Dọn bộ sưu tập (0.8.0, tùy chọn)
Tạo thêm các bộ sưu tập Steam theo quy tắc bạn đánh dấu: thể loại, nhóm thời gian chơi, đã cài, giấy phép miễn phí, 100% thành tựu. **Mặc định không có gì xảy ra.** Bộ sưu tập của riêng bạn không bao giờ bị đụng đến – chương trình chỉ ghi các bộ sưu tập có tiền tố tên của chính nó (`SIA · `). Steam phải đóng; một bản sao lưu được làm trước, *Khôi phục bản sao lưu* sẽ hoàn tác.

### Bộ sưu tập tự đầy lên theo quy tắc (1.5.3)
- **“Mọi demo”, “mọi game có 100% thành tựu”, “mọi thứ được đánh giá từ 90% trở lên”:** trong *🏷 Dọn bộ sưu tập*, mỗi quy tắc giữ cho một bộ sưu tập Steam luôn đầy đủ – hoặc mỗi thể loại, thẻ nhãn chính, đánh giá, loại, năm phát hành hay nhà phát triển một bộ.
- **Mẫu và trình sửa quy tắc:** 16 quy tắc làm sẵn dưới *Từ mẫu*, hoặc của riêng bạn từ 28 điều kiện (loại, thể loại, thẻ nhãn, đánh giá, thành tựu, thời gian chơi, giá, Steam Deck, bộ sưu tập riêng …), kết hợp bằng “tất cả” hoặc “ít nhất một”. Kích thước nhỏ nhất, “chỉ 20 game hay nhất” và ngoại lệ nằm dưới *Nâng cao*; số game khớp được hiện trực tiếp.
- **Không có gì khi chưa xem trước và sao lưu:** phần xem trước nêu tên mọi game đi vào (＋) hoặc đi ra (−), chỉ các bộ sưu tập đã đổi được ghi, và bản sao lưu được so với bản gốc trước. Khi còn thiếu dữ liệu cửa hàng, việc ghi bị khóa. Bộ sưu tập của riêng bạn không bao giờ bị đụng đến.
- **Trong quy tắc bộ sưu tập (1.9.0):** thời gian phá đảo, phần bạn đã chơi của nó, số ngày kể từ lần chơi gần nhất và ProtonDB là các điều kiện mới, nên “Steam Deck đã xác minh và dưới 10 giờ” chỉ là một quy tắc. Các mẫu mới gồm *Đã làm chủ* (100% thành tựu và chơi lâu hơn thời gian phá đảo) và *Bỏ dở* (đã bắt đầu, chưa xong và nhiều tháng không đụng tới). ProtonDB được hỏi từng game một và chỉ cho những game đạt mọi điều kiện khác. Câu trả lời được giữ lại. Khi còn thiếu một đánh giá, việc ghi bộ sưu tập vẫn bị khóa, nên không game nào rơi ra do nhầm lẫn. Thời gian phá đảo lấy từ IGDB bằng khóa miễn phí của riêng bạn hoặc từ thời gian bạn tự nhập.

## 🧹 Đồ còn sót của Steam
Xóa các thư mục `shadercache` trống và các khóa registry mồ côi của game đã gỡ (mặc định bật, `cleanup_steam_leftovers`). Các nút *Dọn đồ còn sót của Steam ngay* và *Khởi động lại Steam*.

## 👥 Tài khoản Steam (1.5.9)
- **Một cú bấm thay vì đăng nhập:** *Cài đặt → Tài khoản Steam* liệt kê các tài khoản mà Steam trên PC này đã nhớ. Chương trình dừng những gì đang chạy, đóng Steam, đặt tài khoản kia và mở lại Steam. Mật khẩu không bao giờ được đọc, hỏi hay lưu.
- **Mỗi tài khoản giữ đồ của riêng nó:** game đã xong, lịch sử Free Packages, cài đặt thời gian chơi và thành tựu, danh sách loại trừ, khóa Web API và lần đăng nhập cửa hàng thuộc về một tài khoản và quay lại khi bạn trở về. Bạn chọn những gì được tách riêng. Nếu một chương trình chuyển, chương trình kia đi theo.
- **Không gì bị mất:** hai cài đặt Steam được sao lưu trước mỗi lần chuyển và được đưa trở lại nếu có gì thất bại, một lần chuyển bị gián đoạn vì sập được hoàn tất ở lần mở tiếp theo, và sau đó chương trình kiểm tra xem ai thật sự đã đăng nhập.
- **Sau khi chuyển**, mặc định không có gì tự chạy; nếu muốn, có thể chạy lại những gì đang chạy trước đó hoặc những gì chạy lần cuối trên tài khoản ấy. Dưới *Nâng cao*: thời gian chờ, số bản sao lưu, chế độ ngoại tuyến, mở Steam ở dạng thu nhỏ, hiện tên đăng nhập (`account_*` trong `config.json`).
- Thêm tài khoản: trong Steam chọn “Đổi tài khoản” (không phải “Đăng xuất”), đăng nhập một lần và đánh dấu “Ghi nhớ tôi”.

## 🎪 Sự kiện Steam (1.6.2)
- **Đang có gì và còn lại gì:** *Cài đặt → Sự kiện Steam* hiện đợt giảm giá Steam hiện tại, bạn đã có bao nhiêu vật phẩm miễn phí của nó, hôm nay đã làm gì và ngày của các đợt giảm giá, lễ hội và Next Fest sắp tới.
- **Trước hết là lời nhắc:** mặc định chương trình chỉ báo cho bạn, trên PC này và trên điện thoại, và mỗi thông báo chỉ đến một lần. Nếu bạn cho phép, mỗi ngày nó đi hết lượt khám phá của bạn, nhưng chỉ khi đợt giảm giá có thưởng cho việc đó và có quãng nghỉ sau mỗi game. Nó cũng nhận nhãn dán miễn phí trong ngày nếu đợt giảm giá có.
- **Không bao giờ là tiền, điểm hay phiếu bầu:** không gì được mua, không điểm nào bị tiêu, và lá phiếu trong Steam Awards vẫn là của bạn. Sau đó các game trong lượt khám phá được tính là đã xem. Nếu Steam đổi gì đó, chương trình nói ra và dừng lại thay vì đoán mò.
- **Nhiều tùy chọn** dưới *Nâng cao*: lượt khám phá nào, mỗi ngày bao nhiêu, quãng nghỉ, giờ trong ngày, thông báo nào, trước bao nhiêu ngày (`event_*` trong `config.json`). Cả hai chương trình dùng chung tiến độ, nên không gì bị làm hai lần. Đã kiểm tra với một Steam mô phỏng; các bước cần đăng nhập chưa chạy trên tài khoản thật.
- Điện thoại cần ứng dụng phiên bản 1.6.2 và hiện thông báo bằng ngôn ngữ của chương trình trên PC. Phần trợ giúp chạy trong cửa sổ của cả hai chương trình, không chạy ở chế độ máy chủ.

## 📸 Ảnh chụp màn hình và tệp Workshop trong một cửa sổ (1.6.3)
- **Mọi ảnh chụp màn hình trên PC này:** sắp xếp theo game, có xem trước, tìm kiếm, bộ lọc và dung lượng. Tên game lấy từ PC của bạn, nên ngoại tuyến cũng hoạt động.
- **Xóa có lưới an toàn:** Steam phải đóng, chương trình hỏi trước, và mỗi ảnh đi vào một tệp ZIP sao lưu. Một cú bấm đưa tất cả trở lại, kể cả mục trong danh sách của Steam.
- **Xuất và thêm:** lưu ảnh thành ZIP hoặc thư mục với tên dễ đọc, hoặc đưa ảnh PNG và JPG của riêng bạn vào danh sách ảnh chụp màn hình của Steam. Chương trình không tải lên hay đăng gì cả, việc đó bạn tự làm trong Steam.
- **Workshop:** mọi mục đã tải kèm tên, dung lượng và trạng thái: mới nhất, có phiên bản mới đang chờ, thiếu, đã bị gỡ khỏi Workshop. Đồ còn sót của game không còn cài đi vào thùng rác sau khi hỏi lại.
- **Tùy chọn:** `shots_*` và `workshop_*` trong `config.json`. Đến nay chỉ mới thử với các thư mục Steam bịa ra, chưa thử với thư mục thật.

### Ảnh chụp màn hình tự được chép vào thư mục của riêng bạn (3.3.8)

- **Bấm F12, chơi tiếp, tìm lại được:** Steam giấu ảnh chụp màn hình trong những thư mục có tên toàn số. Khi bạn ngừng chơi, chương trình đặt một bản sao của mỗi ảnh mới vào thư mục của bạn, với tên dễ đọc như “Half-Life 2 2026-12-28 21-04-10.jpg” và mỗi game một thư mục.
- **Tiện thể có luôn bản sao lưu trên đám mây:** chọn một thư mục được Proton Drive, OneDrive hoặc dịch vụ khác đồng bộ, và ảnh cũng nằm ở đó. Bản thân chương trình không tải gì lên.
- **Bản gốc của bạn giữ nguyên:** thư mục của Steam chỉ được đọc, và trong thư mục của bạn không gì bị xóa hay thay thế. Ảnh đã có ở đó không bị chép hai lần, và bản sao bạn đã vứt đi thì không quay lại.
- **Quy tắc của bạn:** mọi game, chỉ một số, hoặc tất cả trừ một số; sắp xếp theo game, năm hoặc tháng; cả những ảnh bạn đã có, hoặc chỉ ảnh mới. Chương trình chừa chỗ trên ổ đĩa, 1000 MB trừ khi bạn chọn khác, và chỉ lên tiếng khi có gì trục trặc.
- **Cả trên Android và iPhone:** trang “Ảnh chụp màn hình” trong thư viện cho biết mỗi game có bao nhiêu ảnh và bao nhiêu ảnh đã có bản sao. Điện thoại được phép điều khiển PC có thể cho chép ảnh mới. Ảnh xem trước nhỏ trên điện thoại tắt cho đến khi bạn cho phép trên PC, vì ảnh chụp màn hình có thể lộ cuộc trò chuyện hoặc tên người.
- Nó hoạt động khi chương trình đang chạy và tắt cho đến khi bạn bật, dưới “Tự động chép ảnh chụp màn hình” trong cài đặt hoặc trong cửa sổ “Ảnh chụp & Workshop”. Ảnh của game bị ẩn được bỏ ra, trừ khi bạn muốn có chúng.

## 🖼️ Tải trước ảnh của toàn bộ cửa hàng Steam (1.7.4)
- **Cả cửa hàng trên ổ đĩa của bạn:** một tùy chọn trong Cài đặt tải ảnh của mọi trang cửa hàng Steam vào một tệp. Khi đó Tìm kiếm cửa hàng và Free Packages hiện ảnh ngay lập tức, kể cả không có internet. Mặc định tắt.
- **Bạn biết dung lượng trước khi bắt đầu:** chương trình tải vài ảnh thật rồi cho bạn biết phần còn lại cần bao nhiêu chỗ và thời gian. Đo vào tháng 12 năm 2026 cho cả cửa hàng: khoảng 12 GB ở cỡ thường, 3 GB cỡ nhỏ, 25 GB cỡ lớn, vài giờ ở chế độ nền.
- **Tùy bạn chọn:** cả cửa hàng, chỉ thư viện hoặc chỉ danh sách ước của bạn; game, DLC, demo và nhiều hơn nữa; cỡ ảnh, thư mục, giới hạn tính bằng GB, tốc độ và giờ trong ngày (`spic_*`). Nó tạm dừng khi bạn tự chơi.
- **Dừng rồi chạy tiếp:** tạm dừng bất cứ lúc nào, sau khi khởi động lại nó tiếp tục từ chỗ đã dừng. Cả hai chương trình dùng chung tệp và không bao giờ tải cùng một ảnh hai lần. Việc xóa luôn hỏi trước.
- **Thêm bộ nhớ cho ảnh:** 256 MB thay vì 64, tối đa 8 GB (`qt_pic_memory_mb`).

## 🗃️ Nhìn lại cả năm (1.9.8)
- **Hồ sơ nhân sự của PC bạn:** nút *Nhìn lại cả năm* trên trang thống kê mở một tập hồ sơ năm trang: Thẻ chấm công, Ca làm, Nhiệm vụ, Khen thưởng, Thư giới thiệu. Mỗi trang có thể lưu thành ảnh.
- **Chỉ những gì có bằng chứng:** nó tính các lượt chạy đã ghi và thời điểm mở khóa từ Steam, không ước lượng gì và nói rõ có dữ liệu từ ngày nào. Lần mở đầu tiên, nó đọc các lượt chạy cũ hơn từ nhật ký của chính chương trình. Khi có nhiều tài khoản Steam, nó bỏ bước đó, vì nhật ký không cho biết lượt chạy là của ai.
- **Cả hai chương trình đều ghi lại:** game nào đã chạy khi nào, và một gói miễn phí được nhận khi nào, giờ được giữ mãi trong một tệp nhỏ mỗi năm ở thư mục dữ liệu (`play_history_2026.json`). Nó ở lại trên máy tính của bạn.
- **Sáu tùy chọn:** ví dụ số game trong danh sách, ẩn tên game, hoặc câu chữ nghiêm chỉnh thay cho giọng nháy mắt.

**Steam Replay (2.6.8)**

- **Trang thứ sáu, “Steam Replay”:** Phần nhìn lại cả năm giờ còn hiện những gì chính Steam đã đếm: giờ, game, thành tựu, chuỗi ngày liên tiếp, số giờ mỗi tháng và các game chơi nhiều nhất, bên cạnh những gì ứng dụng đã ghi.
- **Không ước lượng gì:** Steam tính từ 1 tháng 1 đến 14 tháng 12 trên mọi thiết bị của bạn, ứng dụng chỉ tính những gì nó chạy trên PC này. Trang nói rõ điều đó. Nếu Steam không đưa ra con số, nó cho bạn biết vì sao, và một nút mở Replay trên trang của chính Steam.
- **Nói thật:** Việc đọc đã được thử với các Replay công khai có thật. Replay riêng tư cần lần đăng nhập Steam hoặc khóa Web API của bạn; đến nay việc đó chỉ được thử với một Steam mô phỏng.

## 🏆 Tủ cúp với những thành tựu hiếm nhất của bạn (3.4.3)

- **Hiếm nhất trước:** Steam chỉ cho biết một thành tựu hiếm đến đâu theo từng game. “Tủ cúp” đưa các thành tựu đã mở khóa của cả thư viện vào một danh sách, kèm tỷ lệ người chơi có từng cái.
- **Điểm:** càng hiếm càng nhiều: 1 điểm cho thứ ai cũng có, 100 điểm ở mức 1%, 1000 điểm từ 0,1% trở xuống. Bạn cũng thấy mình có bao nhiêu cái đến mức 1%, 5%, 10%, 25% và 100%.
- **Ba danh sách:** các thành tựu, các game kèm điểm và thành tựu hiếm nhất của chúng, và những gì mới thêm gần đây. Bạn có thể tìm trong đó và lưu thành bảng CSV.
- **Không có chương trình này giúp, nếu bạn muốn:** công tắc “Chỉ game không có chương trình này giúp” loại mọi game từng chạy chế độ thành tựu. Những gì còn lại là bạn thật sự tự giành được.
- **Thông báo khi có cái hiếm, nếu bạn muốn:** bạn chọn từ bao nhiêu phần trăm, và cho mọi game hay chỉ game không được giúp. Nó tắt cho đến khi bạn bật.
- **Cả trên Android và iPhone:** trang “Tủ cúp” trong thư viện hiện cùng các danh sách và công tắc đó. Điện thoại không lưu gì trong số đó.
- Bạn mở nó bằng nút “Tủ cúp” trên trang “Thống kê”. Nó cần khóa Web API của bạn, và “Chi tiết game” phải công khai trên Steam. Thư viện lớn được hỏi từng chút một có quãng nghỉ; về sau chỉ hỏi những game có thành tựu mới. Có thể bỏ ra từng game và những game có hàng nghìn thành tựu.

## 📚 Xử lý chồng game đáng xấu hổ của bạn (3.4.4)

- **Những gì còn đang chờ:** “Chồng game đáng xấu hổ” chia cả thư viện của bạn vào các nhóm sau: Chưa từng đụng tới, Đang chơi, Bỏ dở, Đã xong, Đã làm chủ, Đã bỏ cuộc, Không bao giờ hết.
- **Chỉ tính những gì bạn thật sự chơi:** phần treo được trừ ra, và thành tựu do chương trình này mở khóa không được tính. Một game đạt 100% mà chưa ai từng chơi thì vẫn nằm trên chồng.
- **Tiếp theo nên phá đảo game nào:** các game theo thứ tự bạn chọn, mỗi game kèm thời gian còn lại. Bạn cũng thấy cả chồng mất bao nhiêu giờ và khi nào nó hết theo nhịp độ của chính bạn.
- **Lời của bạn là quyết định:** bạn có thể tự đặt trạng thái và thời gian phá đảo của một game, bỏ ra từng game và lưu các danh sách thành bảng CSV.
- **Chỉ thông báo nếu bạn muốn:** khi bạn phá đảo xong một game, và mỗi tuần hoặc tháng một lần về tình hình của chồng game. Cả hai tắt cho đến khi bạn bật.
- **Cả trên Android và iPhone:** trang “Chồng game đáng xấu hổ” trong thư viện hiện cùng các danh sách đó. Điện thoại được phép điều khiển còn đặt được trạng thái của game. Điện thoại không lưu gì trong số đó.
- Bạn mở nó bằng nút “Chồng game đáng xấu hổ” trên trang “Thống kê”. Không có gì phải hỏi Steam cho việc này. Thời gian phá đảo lấy từ IGDB bằng khóa miễn phí của riêng bạn, hoặc do bạn nhập; không có chúng thì nó vẫn cho biết bạn chưa từng đụng tới gì.

## 📥 Nhìn một cái biết hết lượt tải của Steam (3.4.6)

- **Đang tải gì, đang chờ gì và vì sao:** “Tải xuống của Steam” hiện mọi game chưa ở bản mới nhất kèm mức đã tải, tốc độ và thời gian còn lại, và giữ một danh sách những gì đã xong.
- **Việc treo không còn chặn bản cập nhật của bạn:** nếu bạn không cho phép trong Steam, nó không tải khi có game đang chạy, và với Steam thì game đang treo là game đang chạy. Với “Việc treo nhường đường cho lượt tải”, thời gian chơi, thành tựu và thẻ bài tạm dừng cho đến khi mọi thứ tải xong rồi tự chạy tiếp. Nó tắt cho đến khi bạn bật; nút “Nhường đường ngay” làm việc đó một lần.
- **PC thức để chờ:** nó không đi ngủ trước khi Steam xong. Sau đó thế nào là tùy bạn, dưới “Giấc ngủ của PC”; nếu muốn, chỉ riêng lượt tải cũng có thể tắt máy.
- **Chỉ thông báo nếu bạn muốn:** cho mỗi game tải xong hoặc một lần khi mọi thứ đã có, và khi Steam giữ một lượt tải lại.
- **Cả trên Android và iPhone:** trang “Tải xuống của Steam” trong thư viện hiện y như vậy. Điện thoại được phép điều khiển có thể cho việc treo nhường đường hoặc chạy tiếp. Điện thoại không lưu gì trong số đó.
- Bạn mở nó bằng nút “Tải xuống của Steam” trên trang “Thống kê”. Các tệp của Steam chỉ được đọc, cài đặt của nó không bao giờ bị đổi, và không có gì phải hỏi Steam trên mạng cho việc này. Nó theo sát đến đâu là tùy Steam ghi các tệp đó thường xuyên thế nào.

## 🪦 Xem game nào của bạn không còn mua được nữa (3.4.7)

- **Những gì đã biến khỏi cửa hàng:** “Không còn bán” liệt kê các game trong thư viện của bạn mà Steam không bán nữa, theo ba nhóm: Không còn bán, Trang cửa hàng đã mất, Không có ở quốc gia của bạn. Bạn vẫn giữ chúng và chơi tiếp được.
- **Từ khi nào:** Steam không cho biết một game biến mất khi nào. Vì vậy chương trình tự xem mỗi ngày một lần và ghi lại ngày. Với mọi thứ đã mất trước lần xem đầu tiên, danh sách ghi là “trước” ngày đó.
- **Không báo động giả:** một game chỉ được tính khi nó vẫn thiếu ở lần xem thứ hai, 12 giờ sau. Nếu cửa hàng quả quyết rằng phần lớn game của bạn biến mất cùng lúc, không gì được ghi lại.
- **Chỉ thông báo nếu bạn muốn:** khi một game biến mất, hoặc cả khi một game quay lại. Danh sách ước của bạn cũng có thể được canh, vì thứ gì biến mất ở đó thì không còn mua được từ Steam nữa. Cả hai tắt cho đến khi bạn bật.
- **Cả trên Android và iPhone:** trang “Không còn bán” trong thư viện hiện cùng danh sách đó. Điện thoại không lưu gì trong số đó.
- Bạn mở nó bằng nút “Không còn bán” trên trang “Thống kê”. Cứ 200 game thì tốn một câu hỏi gửi Steam, không cần khóa hay đăng nhập. Demo, bản thử nghiệm và công cụ được bỏ ra, trừ khi bạn muốn thấy chúng. Danh sách có thể lưu thành bảng CSV.

## 🧩 Xem game của bạn còn thiếu DLC nào và chúng giá bao nhiêu (3.4.9)

- **Những gì còn thiếu:** “DLC cho game của bạn” liệt kê các DLC cho game của bạn mà tài khoản của bạn chưa có, kèm giá hôm nay, mức giảm và ngày đợt giảm giá kết thúc. Bạn có thể chuyển giữa: Tất cả cái thiếu, Giảm giá, Miễn phí, Mới, Game.
- **Mỗi game đầy đủ đến đâu:** các game cho biết bạn có bao nhiêu DLC của chúng, và những cái còn thiếu cộng lại giá bao nhiêu, hôm nay và khi không giảm giá.
- **Nó không đoán mò:** những gì bạn sở hữu nằm trong danh sách giấy phép của Steam trên PC này. Nếu danh sách đó không có, trang nói thẳng như vậy thay vì gọi mọi thứ là còn thiếu.
- **Chỉ thông báo nếu bạn muốn:** khi một game của bạn có DLC mới, hoặc khi có cái được giảm giá, từ mức giảm và đến mức giá bạn chọn. Mỗi ưu đãi được báo một lần. Tắt cho đến khi bạn bật.
- **Cả trên Android và iPhone:** trang “DLC cho game của bạn” trong thư viện hiện cùng các danh sách đó. Điện thoại không lưu gì trong số đó.
- Bạn mở nó bằng nút “DLC cho game của bạn” trên trang “Thống kê”. Cứ 200 game và cứ 200 DLC thì tốn một câu hỏi gửi Steam, không cần khóa hay đăng nhập. Chương trình không bao giờ mua gì: nhấp đúp chỉ mở trang cửa hàng. Các danh sách có thể lưu thành bảng CSV.

## 🚀 Xem, đổi và lấy lại tùy chọn khởi chạy của mọi game (3.5.0)

- **Tất cả trong một danh sách:** Steam giấu các tùy chọn khởi chạy như `-novid` trong phần thuộc tính của từng game. “Tùy chọn khởi chạy” hiện chúng cho cả thư viện của bạn, có tìm kiếm và ở dạng bảng CSV.
- **Chỉ đổi khi Steam đã đóng:** Steam tự ghi tệp của mình khi thoát và sẽ xóa mất mọi thay đổi. Vì vậy một thay đổi sẽ chờ và được ghi ngay khi Steam đã đóng. Chương trình không bao giờ đóng Steam vì việc này, và nó chép lại tệp trước.
- **Không còn gì bị mất:** tùy chọn khởi chạy không nằm trong Steam Cloud. Nếu chúng biến mất trên PC này, ví dụ sau khi cài lại Steam, “Lấy lại những gì đã mất” đưa chúng trở lại. Chương trình ghi lại mọi thay đổi kèm ngày.
- **Nhiều game cùng lúc:** chọn nhiều game để thêm gì đó, bỏ gì đó ra hoặc dùng một mẫu của riêng bạn. Những gì trông như gõ nhầm được đánh dấu: dấu ngoặc kép chưa đóng, một từ lặp hai lần, thiếu `%command%`.
- **Trên Android và iPhone chỉ để đọc:** một tùy chọn khởi chạy có thể mở bất kỳ chương trình nào, nên không điện thoại nào đổi được. Mật khẩu và khóa trong đó được bôi đen trước khi PC gửi đi.
- Bạn mở nó bằng nút “Tùy chọn khởi chạy” trên trang “Thống kê”. Không hỏi Steam điều gì, mọi thứ diễn ra trong một tệp trên PC này.

## 👥 Ngay lúc này có bao nhiêu người đang chơi game của bạn (3.5.2)

- **Ngó vào mọi sảnh chờ:** “Số người chơi” cho cả thư viện của bạn biết mỗi game lúc này có bao nhiêu người đang mở, có tìm kiếm, bộ lọc và ở dạng bảng CSV.
- **Từ đông nghịt đến vắng tanh:** mỗi game cho biết nó còn sống đến mức nào. Game không một bóng người được đánh dấu, và cả những game mà chiếc PC đang treo của bạn chính là toàn bộ cộng đồng. Nếu Steam không đếm một game, nó nói thẳng như vậy thay vì hiện số không.
- **Thế nào là bình thường:** Steam chỉ cho biết con số hiện tại. Vì vậy chương trình ghi lại con số tốt nhất mỗi ngày và sau ba ngày cho biết đang có nhiều hay ít người chơi hơn bình thường, cùng con số cao nhất nó từng thấy.
- **Khi một game tỉnh giấc hoặc ngủ thiếp đi:** nếu muốn, bạn nhận một thông báo, trên PC, điện thoại hoặc Discord. Nó chỉ được tính khi lần xem thứ hai vài giờ sau cũng nói như vậy, vì bốn giờ sáng thì game nào cũng vắng. Tắt trừ khi bạn bật.
- **Trên Android và iPhone:** cùng danh sách đó có tìm kiếm và bộ lọc, có cả trong bản demo. Game bị ẩn không xuất hiện.
- Bạn mở nó bằng nút “Số người chơi” trên trang “Thống kê”. Không cần khóa cũng không cần đăng nhập. Mỗi câu hỏi Steam chỉ trả lời cho một game, nên thư viện lớn được hỏi từng phần nhỏ rải ra trong ngày; bao lâu một lần và nhanh cỡ nào là tùy bạn.

## ☁️ Xem bản lưu trong Steam Cloud và chép chúng về PC (3.5.3)

- **Ngó vào đám mây:** “Bản lưu trên Steam Cloud” cho biết Steam giữ tệp của bạn cho những game nào, bao nhiêu và lớn cỡ nào, kể cả game chưa cài. Có tìm kiếm, bộ lọc và ở dạng bảng CSV, và mỗi game có danh sách các tệp của nó.
- **Bản sao ở nhà:** một nút đặt bản sao vào một thư mục trên PC của bạn, mỗi game một thư mục riêng. Sau đó chỉ tệp mới và tệp đã đổi mới được tải. Nếu muốn, chương trình tự làm; việc đó tắt trừ khi bạn bật.
- **Phiên bản cũ vẫn còn:** khi một bản lưu thay đổi, các bản sao trước của bạn được giữ lại, mặc định ba bản mỗi tệp. Những gì biến mất khỏi đám mây vẫn ở lại trên PC của bạn.
- **Nó chỉ đọc:** không gì trên đám mây bị đổi, xóa hay tải lên. Nếu ổ đĩa đầy quá, việc chép dừng lại kịp lúc và báo cho bạn.
- **Trên Android và iPhone:** cùng danh sách đó có tìm kiếm và bộ lọc, có cả trong bản demo, và một nút bảo PC chép một game hoặc tất cả. Bản sao luôn nằm trên PC, và điện thoại không thấy tên tệp nào.
- Bạn mở nó bằng nút “Bản lưu trên Steam Cloud” trên trang “Thống kê”. Nó dùng lần đăng nhập web bạn đã thiết lập cho các gói miễn phí. Xem thì tốn một câu hỏi gửi Steam; chép thì thêm một câu cho mỗi game có gì mới.

## 📌 Ghi chú, điểm và trạng thái của riêng bạn cho mọi game (3.5.5)

- **Mình đang ở đâu nhỉ?** “Ghi chú game” giữ một ghi chú cho mỗi game: bạn dừng ở đâu, tiếp theo là gì, cánh cửa nào đừng bao giờ mở lại. Có tìm kiếm trong tên và nội dung, bộ lọc, game được ghim ở trên cùng và ở dạng bảng CSV.
- **Điểm của bạn, phán quyết của bạn:** năm sao có nửa sao, 1 đến 10 hoặc 1 đến 100; bạn đổi thang điểm lúc nào cũng được và không gì bị mất. Cũng ở đó, bạn cho biết một game đã xong, tạm gác hay bỏ, và “Chồng game đáng xấu hổ” biết ngay. Một danh sách cho thấy những gì bạn đã phá đảo mà chưa chấm điểm.
- **Lời nhắc đúng lúc:** nếu muốn, ghi chú hiện ra khi bạn mở một game, và lúc kết thúc bạn được hỏi đã dừng ở đâu. Game đang treo không tính. Tắt trừ khi bạn bật.
- **Riêng tư:** ghi chú ở lại trong thư mục của chương trình. Steam không bao giờ thấy chúng, chúng không được ghi vào nhật ký, và thông báo tới điện thoại chỉ nói rằng có một ghi chú, chứ không nói trong đó có gì.
- **Trên Android và iPhone:** đọc, viết, chấm điểm và ghim ngay trên ghế sofa, có cả trong bản demo. Nếu trong lúc đó ghi chú đã bị đổi trên PC thì không gì bị ghi đè; bạn được báo thay vào đó. Điện thoại không giữ bản sao, và bạn quyết định điện thoại nào được xem ghi chú.
- Bạn mở nó bằng nút “Ghi chú game” trên trang “Thống kê”, hoặc bằng “Ghi chú và điểm” trong menu của một game. Lời nhắc cần biết game nào đang chạy; ở đâu Steam không cho biết, ghi chú vẫn hoạt động bình thường.

## 🛍️ Game của bạn từ cửa hàng khác, so với Steam (3.5.6)

- **Mình có gì ở đâu?** “Game từ cửa hàng khác” liệt kê những gì bạn sở hữu ở Epic, GOG và Amazon, đọc từ Epic Games Launcher, GOG Galaxy, Heroic và Amazon Games. Nếu bạn đã liên kết Xbox, Ubisoft hoặc tài khoản khác trong GOG Galaxy, game của chúng cũng có trong đó. Có tìm kiếm, bộ lọc, số giờ của bạn và ở dạng bảng CSV.
- **Đừng mua hai lần:** danh sách đánh dấu những gì bạn cũng có trên Steam và những gì nằm trong danh sách ước Steam dù bạn đã sở hữu nó ở nơi khác.
- **Trung thực về tên:** việc so sánh dựa theo tên. Nếu chỉ khác ấn bản, chẳng hạn “Ultimate Edition”, nó ghi là “có lẽ”, còn bản remaster vẫn là game riêng. Nếu hai game chỉ trùng tên, bấm chuột phải sẽ bỏ việc so sánh.
- **Một thông báo nếu bạn muốn:** khi bạn có một game hai lần, hoặc khi bạn đã sở hữu một điều ước ở nơi khác. Tắt trừ khi bạn bật.
- **Trên Android và iPhone:** cùng danh sách đó có tìm kiếm và bộ lọc, có cả trong bản demo. Thư mục không bao giờ được gửi đi, game bị ẩn không xuất hiện, và bạn quyết định điện thoại nào được xem.
- Bạn mở nó bằng nút “Game từ cửa hàng khác” trên trang “Thống kê”. Chỉ đọc các tệp mà những trình khởi chạy giữ trên PC này: không đăng nhập, không internet, và không gì ở đó bị thay đổi. Trình khởi chạy nào chưa cài thì đơn giản là được bỏ qua.

## 🤝 Chương trình bắt đầu và kết thúc cùng game của bạn (3.5.8)

- **Trợ thủ của bạn đi cùng:** OBS, Discord, trình quản lý mod hay script của riêng bạn tự mở khi bạn bắt đầu chơi, và đóng lại khi bạn chơi xong. Sau game có một khoảng chờ ngắn, để một lần sập không kéo theo tất cả.
- **Mỗi chương trình một kế hoạch riêng:** cho mọi game, tất cả trừ một số, hoặc chỉ những game nhất định; cùng lúc với game hoặc sau game (hợp cho việc sao lưu); có độ trễ, tùy chọn khởi động, thư mục riêng và thu nhỏ (Windows).
- **Nó đóng một cách lịch sự:** để mở, nhờ đóng lại, hoặc buộc đóng khi cần. Chương trình nào đã chạy từ trước thì không bao giờ bị đóng.
- **Chỉ tính chơi thật:** game chỉ đang treo thì không mở gì cả.
- **Trên Android và iPhone:** bạn thấy chương trình nào đang mở và vừa xảy ra chuyện gì, có cả trong bản demo, và bật tắt được từng cái. Điện thoại không thể thêm hay mở chương trình, và không bao giờ thấy tệp hay thư mục.
- Bạn mở nó bằng nút “Chương trình cho game của bạn” trên trang “Thống kê”; “Chạy cùng game này” trong menu của một game gán nhanh một chương trình. Chương trình nào đòi quyền quản trị thì không được mở; lịch sử ghi rõ điều đó.

## 🧩 Canh và lưu các mod Workshop của bạn (3.5.9)

- **Xem các mod của bạn đang làm gì:** “Mod Workshop” liệt kê mọi mod từ Steam Workshop trên PC này: mod nào có bản cập nhật, mod nào đã đổi từ lần bạn chơi gần nhất, và mod nào đã biến khỏi Workshop. Có tìm kiếm, bộ lọc, dung lượng và ở dạng bảng CSV.
- **Giữ lại những gì sắp mất:** khi tác giả xóa một mod, sớm muộn gì Steam cũng gỡ nó khỏi PC của bạn. Nếu bạn muốn, chương trình chép trước các mod vào thư mục bạn chọn: tất cả, chỉ của những game nhất định, hoặc chỉ những mod vừa biến mất.
- **Đường quay lại sau bản cập nhật tệ:** giữ tối đa 20 phiên bản cũ của mỗi mod, cho cái ngày một bản cập nhật làm hỏng bản lưu của bạn.
- **Không báo động giả:** mod biến mất chỉ được báo sau lần xem thứ hai, và nếu Steam quả quyết rằng nhiều mod, tức toàn bộ mod bạn có, biến mất cùng lúc, chương trình không tin điều đó. Thông báo về mod biến mất hoặc bản cập nhật đều tắt trừ khi bạn bật.
- **Trên Android và iPhone:** cùng danh sách đó có tìm kiếm và bộ lọc, có cả trong bản demo. Từ đó bạn có thể bắt đầu một lần xem mới hoặc một lần chép; các tệp luôn ở lại trên PC, và thư mục không bao giờ được gửi đi.
- Bạn mở nó bằng nút “Mod Workshop” trên trang “Thống kê”. Không cần khóa và không cần đăng nhập. Chương trình chỉ chép những gì Steam đã tải, và không đổi gì trong thư mục của Steam.

## 📔 Nhật ký những gì bạn thật sự đã chơi (3.4.1)

- **Không tính phần treo:** Steam cộng gộp chơi và treo, nên số giờ của nó ở đây chẳng nói lên bao nhiêu. Nhật ký ghi lại mọi game chạy mà không do chương trình này mở, kèm lúc bắt đầu và lúc kết thúc.
- **Số giờ thật của bạn, từ ngày đầu tiên:** danh sách “Giờ thật của thư viện” trừ phần treo mà chương trình này biết khỏi số giờ của Steam, cho từng game và cho cả thư viện.
- **Bốn danh sách và một biểu đồ:** game, ngày, phiên và giờ thật, cho hôm nay, 7 ngày, 30 ngày, một năm hoặc tất cả, bên cạnh khoảng thời gian bằng vậy trước đó. Bạn có thể tìm trong đó và lưu thành bảng CSV.
- **Quy tắc của bạn:** phiên quá ngắn, hoặc dài đến mức bạn quên đóng game, không được tính; quãng nghỉ ngắn thuộc về phiên; một đêm chơi có thể thuộc về buổi tối hôm trước; từng game có thể ở ngoài. Bạn có thể xóa phiên, hoặc cho quên đi các phiên cũ.
- **Thông báo, nếu bạn muốn:** nhắc nghỉ ngơi, một lời khi đạt giới hạn trong ngày, và bản tóm tắt mỗi tuần hoặc mỗi tháng. Chúng tắt cho đến khi bạn bật.
- **Cả trên Android và iPhone:** trang “Nhật ký chơi” trong thư viện hiện cùng các danh sách đó. Điện thoại không giữ gì trong số đó và không xóa được gì.
- Bạn mở nó bằng nút “Nhật ký chơi” trên trang “Thống kê”; các tùy chọn nằm dưới “Nhật ký chơi” trong cài đặt. Các phiên được ghi trên Windows và Linux khi chương trình đang chạy. Trên máy Mac, Steam không cho biết game nào đang chạy, nên ở đó chỉ giờ thật là hoạt động. Phần treo từ trước khi chương trình ghi chép thì không biết được và được tính là đã chơi.

## 👥 So sánh với bạn bè (3.1.2)
Thời gian chơi của bạn bên cạnh của bạn bè Steam: tổng số giờ, hai tuần gần đây và mọi game các bạn cùng có. Ứng dụng chỉ thấy những gì Steam hiện cho mọi người; hồ sơ đóng được ghi là riêng tư. Những gì nó đọc ở lại trên PC này.

- **Ba cách xem:** “Bạn bè” liệt kê mọi người theo số giờ, kèm hạng của bạn và ai ngay trước, ngay sau bạn. “Một người bạn” đặt bạn cạnh một người, từng game một. “Từng game” cho biết hạng của bạn trong số mọi người bạn có cùng game đó.
- **Cùng một quy tắc cho mọi người:** số giờ của bạn được hỏi theo đúng cách như của bạn bè, nên không ai được chạy trước. Khi game đang chạy, số giờ của bạn trong danh sách vẫn tăng.
- **Tìm nó ở đâu:** nút “So sánh với bạn bè” trên trang *Thống kê*. Ứng dụng hỏi từng người bạn một, nhiều nhất mỗi ngày một lần trừ khi bạn muốn sớm hơn. Có thể bỏ ra từng người, và cả từng game.

## 🏅 So sánh thành tựu (3.2.6)
Thành tựu của bạn đặt cạnh thành tựu của bạn bè trên Steam: gộp chung, theo từng người và từng game, đến từng thành tựu một. Ứng dụng chỉ thấy những gì Steam hiện cho mọi người. Những gì nó đọc ở lại trên PC này; ngoài ra chỉ các điện thoại đã ghép đôi của bạn mới hiện được.

- **Ba cách xem:** “Bạn bè” xếp hạng mọi người theo thành tựu đã mở khóa, số game đạt 100% hoặc mức hoàn thành trung bình. “Một người bạn” đặt bạn cạnh một người, từng game một, và có thể chỉ hiện những game mà một trong hai có nhiều hơn. “Từng game” cho biết hạng của bạn trong mỗi game và ai có nhiều nhất.
- **Chi tiết đến từng thành tựu:** nhấp đúp vào một game để xem mọi thành tựu, phải làm gì để có nó, nó hiếm đến đâu trên toàn cầu và mỗi người có nó từ khi nào. Những gì chỉ bạn của bạn có thì đứng trước. Nội dung thành tựu ẩn vẫn được giấu, trừ khi bạn muốn xem.
- **Nhẹ nhàng với Steam:** một câu hỏi bao được tối đa 100 game, và về sau chỉ những game có thời gian chơi mới mới được hỏi lại, nhiều nhất ba ngày một lần trừ khi bạn muốn sớm hơn. Quãng nghỉ, số bạn bè và tuổi dữ liệu đều đặt được.
- **Tìm nó ở đâu:** nút “So sánh thành tựu” trên trang *Thống kê*. Bạn bè và game bạn đã bỏ khỏi phần so sánh số giờ cũng được bỏ ở đây.
- **Cả trên Android và iPhone:** “So sánh thành tựu” trên trang thống kê của ứng dụng và trên trang của mỗi game: bảng xếp hạng, một người bạn và mọi thành tựu của một game kèm ngày. Trên PC, bạn quyết định điện thoại nào được xem (`remote_friend_achievements`): như với số giờ, tất cả, những cái có “Điều khiển”, chỉ điện thoại quản trị hoặc không cái nào. Trên đường đi nó được mã hóa, và điện thoại không lưu gì trong số đó.

## 🎲 Tối chơi game cùng bạn bè trên Steam (3.6.7)

- **Tối nay tất cả chúng ta chơi được gì?** Đánh dấu những ai tham gia, và “Tối chơi game” hiện các game nhiều người chơi của cả nhóm: ai có, tổng cộng bao nhiêu giờ, đánh giá và giá. Lưu nhóm lại, lần sau chỉ cần một cú nhấp.
- **Không chỉ những game ai cũng có:** game có Remote Play Together chỉ cần một bản cho tất cả. Game miễn phí và game chỉ một người chưa có cũng nằm trong danh sách, kèm tên và giá. Chương trình không bao giờ mua gì.
- **Hợp với buổi tối của các bạn:** trực tuyến, co-op, đấu với nhau, chung một ghế sofa hoặc trong mạng nội bộ; mới với tất cả hoặc ai cũng biết; theo giờ, đánh giá, tên hoặc giá. Vẫn không thống nhất được thì bốc thăm quyết định, và danh sách vào nhóm chat dưới dạng văn bản.
- **Không đoán mò:** ai ẩn game trên Steam thì được nêu tên nhưng không được tính. Chương trình chỉ hỏi cửa hàng về game, không bao giờ về người. Steam không cho biết một game chứa được bao nhiêu người, nên hãy xem trang cửa hàng trước khi tất cả cùng cài đặt.
- **Trên Android và iPhone:** cùng những nhóm, bộ lọc và bốc thăm đó, có cả trong bản demo. Bạn quyết định trên PC điện thoại nào được xem (`remote_night`): như với số giờ, tất cả, máy có quyền “Điều khiển”, chỉ điện thoại quản trị hoặc không máy nào. Tên được truyền mã hóa, và điện thoại không lưu lại gì.
- Mở bằng nút “Tối chơi game” trên trang “Thống kê”. Tính năng dùng khóa Steam Web API miễn phí của bạn. Những người và game bạn đã loại khỏi phần so sánh với bạn bè cũng không có ở đây.

## 🔎 Tìm kiếm cửa hàng (1.4.9)
Tab chính riêng sau **📊 Thống kê**: tìm trong toàn bộ danh mục Steam đã lưu đệm (~200.000 ứng dụng) khi ngoại tuyến. Lọc theo loại, giá, mức giảm, thành tựu, điểm đánh giá, ngày phát hành, nền tảng, Steam Deck, thẻ nhãn, danh mục, nhà phát triển và nhà phát hành – hoặc gõ một dòng tìm kiếm như `trophies>=5000 price<=2`. **Ẩn game đã sở hữu** mặc định bật. Mẫu có sẵn: *Từ 5.000 thành tựu*, *game rẻ nhất để tăng số game* (game trả phí thật, không có free-to-play, sắp xếp theo giá), *đánh giá tốt và rẻ* và nhiều nữa; lưu được mẫu của riêng bạn. Cột, sắp xếp và giới hạn kết quả nằm trong *Tùy chọn hiển thị*; xuất ra CSV. Lần đầu, danh mục lấy thêm các trường bổ sung một lần (khoảng 25 phút ở chế độ nền).

**Trong phần tìm kiếm cửa hàng (1.9.0):** hai cột mới, *Thời gian phá đảo* và *ProtonDB* (game chạy tốt đến đâu trên Linux và Steam Deck). Cả hai đều sắp xếp được, lọc được trong biểu mẫu và gõ được vào dòng tìm kiếm, ví dụ `deck:verified beat<=10` hoặc `proton:gold`. Nút *Tải thời gian phá đảo và ProtonDB* hỏi cho các game của lần tìm hiện tại.

- **Gói bên cạnh Game trong phần tìm kiếm cửa hàng:** mọi bundle và gói trên Steam (khoảng 49.500) kèm số game, bao nhiêu game trong đó là mới với bạn, và giá cho mỗi game mới. Có sẵn các lượt tìm như *Rẻ nhất mỗi game* hoặc *Mọi thứ đến 1 €*, kèm bộ lọc và sắp xếp. Lần tải đầu tiên mất khoảng mười phút, sau đó danh sách có ngay. (2.1.1)
- **Đánh dấu và gom lại:** tích chọn game và gói trong cả hai danh sách, ví dụ mọi thứ giá 49 xu, và *Cho vào giỏ hàng* đặt tất cả cùng lúc vào giỏ Steam của bạn. Trước đó bạn thấy danh sách với giá hôm nay. Những gì bạn đã sở hữu, đã có trong giỏ hoặc nằm trong một gói đã đánh dấu thì được bỏ ra.
- **Chương trình không bao giờ trả tiền:** nó chỉ bỏ vào giỏ. Bạn tự hoàn tất việc mua trên trang của Steam.
- **Nói thật:** việc tải gói và giá đã được thử với Steam thật. Việc bỏ vào giỏ của một tài khoản đã đăng nhập đến nay chỉ được thử với một Steam mô phỏng.

- **Danh mục gói:** phần tùy chọn bộ nhớ đệm có một khối mới bên dưới danh mục Steam. *Lưu đệm toàn bộ danh mục gói* hỏi Steam về mọi số gói tồn tại và giữ câu trả lời trong `steam_cache.db`: tên, giá, nội dung và mức giảm của mọi thứ trong cửa hàng, cộng với những gì Steam tiết lộ về các gói ngoài cửa hàng. Với nhiều gói trong số đó, Steam chỉ nói rằng chúng tồn tại. (2.1.9)
- **Theo nhịp độ của bạn:** bạn chạy, tạm dừng và làm mới nó tách riêng với mọi thứ khác. Lượt đầu tiên mất khoảng năm đến sáu giờ; sau khi tạm dừng hoặc khởi động lại, nó tiếp tục từ đúng chỗ đó. Nó tắt cho đến khi bạn bật, và bạn chọn tải bao nhiêu.
- **Tự giữ cho mới:** những gói được nêu trong danh sách thay đổi của Steam được hỏi lại trong vòng vài phút. Thêm vào đó là các lượt ngắn theo quy tắc trong bảng bộ nhớ đệm và một lượt đầy đủ mỗi 30 ngày. Làm mới không bao giờ xóa gì.
- **Kèm cả tìm gói:** khi danh mục được bật, việc tìm gói dùng danh sách của nó và không còn tải danh sách riêng.

## 🔎 Tìm trong từng cột (0.5.9)
Mỗi bảng có một ô tìm cho từng cột: chữ, `!word` (không có), `>20`, `<5`, `5..10`, `a | b` (hoặc).

## Tin tới Discord, Telegram và hơn nữa (2.6.0)

Mọi thứ đều tắt cho đến khi bạn bật lên, và bạn dùng tài khoản của chính mình; không có dịch vụ chung nào ở giữa. Discord và Telegram có thể đọc những gì được gửi tới đó. Địa chỉ và token được lưu mã hóa và không bao giờ xuất hiện trong nhật ký.

- **Thêm bốn nơi nhận tin:** Discord, Telegram, Home Assistant và bất kỳ webhook nào của riêng bạn (n8n, Node-RED, Slack …). Game đã xong, lần dừng, gói miễn phí, sự kiện Steam, mất internet và báo cáo buổi sáng đi tới đó, cả khi không có điện thoại.
- **Ai cũng dùng quyền truy cập của chính mình:** không có dịch vụ chung nào ở giữa, và mọi thứ đều tắt cho đến khi bạn bật. Địa chỉ và token được lưu ở dạng mã hóa và bị bôi đen trong nhật ký.
- **Mỗi nơi có quy tắc riêng:** thông báo nào, có hay không có tên game, im lặng hay không. Giờ yên tĩnh, việc gộp tin và giới hạn mỗi ngày áp dụng cho tất cả. Home Assistant và địa chỉ của riêng bạn còn có thể nhận dấu hiệu còn sống đều đặn.
- **Thử trước khi tin:** mỗi nơi có một nút thử và nói bằng lời dễ hiểu cái gì sai. Cuộc trò chuyện Telegram được tìm thấy chỉ bằng một nút bấm. Nếu một dịch vụ bị treo, các dịch vụ khác và các game vẫn chạy tiếp.

### Discord

1. Trong Discord: bấm chuột phải vào kênh của bạn → Chỉnh sửa kênh → Tích hợp → Webhook → Webhook mới.
2. Chép URL webhook và dán vào phía trên.
3. Gửi thử, rồi bật lên.

### Telegram

1. Trong Telegram, viết /newbot cho @BotFather, chọn một cái tên và dán token vào phía trên.
2. Mở bot mới của bạn, chạm Start và viết cho nó bất cứ gì.
3. Bấm “Tìm cuộc trò chuyện của tôi”, gửi thử, rồi bật lên.

### Home Assistant

1. Trong Home Assistant, mở hồ sơ của bạn → Bảo mật → tạo một token truy cập dài hạn và dán vào phía trên. Cách “webhook” không cần token, chỉ cần ID của bộ kích hoạt webhook.
2. Gửi thử, rồi bật lên.
Dưới dạng sự kiện (steam_idle_message) hoặc webhook, các tự động hóa của bạn có thể phản ứng theo loại, tiêu đề và nội dung.

### Địa chỉ riêng của bạn (webhook)

Cho mọi thứ khác nhận webhook, như n8n, Node-RED, Slack, Mattermost hoặc script của chính bạn. Ngoài mạng nhà, địa chỉ phải bắt đầu bằng https.

## 🌐 Một tiện ích trình duyệt cho biết ngay trên trang của Steam rằng game ở đây đã đến đâu (2.7.8)

- **Một ô ngay trên trang của game:** trong cửa hàng, trong cộng đồng và ở phần thẻ bài, bạn thấy số giờ, mục tiêu, thành tựu và game có đang chạy không. Một cú bấm chạy hoặc dừng nó. Nếu nó nằm trong danh sách miễn phí của bạn, ô này cũng nói ra.
- **Dấu nhỏ trên ảnh:** trong phần tìm kiếm, trong danh sách và trên trang đầu, mọi game trong thư viện của bạn đều mang số giờ của nó. ▶ = đang chạy, ✓ = đã đạt mục tiêu.
- **Giá và giá thấp nhất (3.2.3):** trên trang cửa hàng của một game bạn chưa có, ô này hiện giá hôm nay, giá thấp nhất từ trước đến nay kèm ngày, và hai giá cách nhau bao xa. Ở giá thấp nhất, nó chuyển xanh. Việc này cần khóa IsThereAnyDeal miễn phí của riêng bạn trong cài đặt giá của chương trình.
- **Không có khóa:** ô này hiện giá thấp nhất mà chính chương trình đã thấy, và nó đã canh từ khi nào. Nó không quả quyết rằng đó là mức thấp nhất từ trước đến nay.
- **Chỉnh được:** tắt nó trong chương trình hoặc trong tiện ích, hiện nó cho cả game bạn đã có, và chọn gần giá thấp nhất đến mức nào thì ô chuyển xanh.
- **Đồ của bạn đáng giá bao nhiêu (3.6.4):** khi tìm kiếm trên chợ và trong kho đồ của bạn, một dấu nhỏ trên mỗi vật phẩm cho biết bạn nhận được bao nhiêu sau phí và bạn có mấy món. Các giá trị lấy từ những gì chương trình đã biết, nên một trang đầy vật phẩm cũng không tốn của Steam một lượt hỏi nào. “≈” là giá trị ước chừng từ danh sách toàn bộ chợ.
- **Vật phẩm có trang đang mở:** giá, số bạn nhận sau phí, số lượng bạn có, thay đổi trong 30 ngày và trong một năm, khoảng giá của một năm qua và số lượng bán trong 24 giờ gần nhất.
- **Kho đồ của bạn:** trang kho đồ cho biết bạn có bao nhiêu vật phẩm và chúng mang lại bao nhiêu sau phí.
- **Huy hiệu:** trên trang của một huy hiệu, một cú nhấp sẽ lấy số tiền cần cho các thẻ còn thiếu để lên cấp tiếp theo và cấp cao nhất. Nút tiếp theo mở trang mua của chính Steam với đúng những thẻ đó.
- **Chỉ xem:** tiện ích không bao giờ mua, bán hay xác nhận bất cứ thứ gì, việc đó bạn tự làm trên Steam. Mỗi phần đều tắt được, và bạn chọn dấu hiện số tiền nào và từ số tiền bao nhiêu thì dấu xuất hiện.
- **Biểu tượng trong trình duyệt:** nó cho biết bao nhiêu game đang chạy. Bấm vào để xem chúng, dừng từng cái, và chạy hoặc dừng thời gian chơi.
- **Cách lấy nó:** Cài đặt → Tiện ích trình duyệt → “Thiết lập tiện ích” hiện ba bước. Nó hoạt động trong Chrome, Edge, Brave, Opera, Vivaldi và Firefox. Tiện ích chưa có trong cửa hàng của các trình duyệt, nên bạn tải nó từ một thư mục; sau khi chương trình cập nhật, nó tự làm mới. Firefox quên nó khi đóng.
- **Riêng tư:** nó chỉ nói chuyện với chương trình trên cùng PC, bằng khóa riêng. Nó không thấy mật khẩu hay lần đăng nhập Steam của bạn và không thể mở khóa thành tựu. Nếu muốn, bạn có thể chỉ cho nó xem.

## 🔤 Chọn phông chữ của bạn: 60 phông kèm sẵn, hơn 1.800 phông nữa khi cần (3.6.1)

- **Mỗi phần một phông riêng:** dưới “Diện mạo” → “Phông chữ”, bạn chọn chữ thường, tiêu đề, danh sách và mã được viết bằng phông nào. Cửa sổ đổi ngay, và một cú bấm đưa phông quen thuộc trở lại.
- **Một danh sách kham nổi hàng nghìn phông:** mỗi tên được viết bằng chính phông của nó, kể cả trước khi bạn tải. Tìm và lọc theo loại, nguồn gốc và hệ chữ viết, và thử câu của riêng bạn ở cỡ bất kỳ.
- **Chỉ tải cái bạn thích:** 60 họ phông đi kèm chương trình. Hơn 1.800 phông miễn phí từ Google Fonts có thể tải từng cái bằng “Tải”, luôn được kiểm tra và kèm giấy phép.
- **Bộ sưu tập của riêng bạn:** với “Thư mục riêng”, bạn chỉ cho chương trình các thư mục phông của mình. Chúng chỉ được đọc, không gì trong đó bị đổi hay chép.
- **Không có ô vuông trống:** những gì một phông không viết được, như tiếng Ả Rập, tiếng Hindi hay tiếng Nhật, được viết bằng một phông khác phù hợp. Với 19 hệ chữ viết, các phông Noto nhỏ được kèm theo phòng khi hệ thống của bạn không có.

## 🎲 Xúc xắc phông chữ: cứ vài phút, giờ, ngày, tuần hoặc tháng lại một phông khác (3.6.6)

- **Bất ngờ theo lịch:** với “Đổi phông chữ ngẫu nhiên” trong “Phông chữ”, cửa sổ rút một phông chữ mới mỗi 20 phút, mỗi 3 ngày hoặc mỗi tháng một lần, tùy bạn. Lúc đầu tính năng này tắt.
- **Luật do bạn đặt:** chọn phông nào tham gia (đi kèm, yêu thích, có trên PC này hoặc tất cả), loại nào, và đổi toàn bộ, chỉ tiêu đề hay từng phần riêng. Không phông nào xuất hiện hai lần trước khi tất cả đã đến lượt.
- **Luôn có đường về:** “Trả lại phông chữ của tôi” trong thông báo, trong menu khay hoặc Ctrl+Shift+F đưa phông của bạn trở lại ngay. Các nút đó luôn được viết bằng phông thường dùng, kể cả khi xúc xắc ra chữ tượng hình.
- **Không gây vướng:** chỉ những phông viết được ngôn ngữ của bạn mới tham gia, không tải gì từ internet, và việc đổi phông sẽ chờ khi bạn đang gõ, cuộn hoặc trả lời câu hỏi. Việc treo game không bị ảnh hưởng gì.
- **Thử phông bằng câu của bạn:** trong “Phông chữ”, văn bản thử của bạn có thể hiện ở mọi dòng của danh sách (“Cả trong danh sách”), kèm các mẫu có sẵn cho chữ cái và ký tự giống nhau như 0 và O. Hãy gắn sao cho những phông đẹp nhất.
- **Trang riêng:** cuối phần cài đặt giờ có “Phông chữ” và bên dưới là “Ngôn ngữ”. Bạn tải và gỡ ngôn ngữ ngay tại đó, không cần cửa sổ khác, và phương ngữ sẽ có danh sách riêng.
