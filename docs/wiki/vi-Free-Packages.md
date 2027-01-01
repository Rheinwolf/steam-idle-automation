# Free Packages 🎁

Steam thường xuyên tặng game, DLC và công cụ miễn phí ("giấy phép miễn phí"). Chương trình tìm ra chúng và thêm vào tài khoản của bạn – như một nhà sưu tầm đi khắp cửa hàng và nhặt từng món dùng thử miễn phí.

## Đăng nhập

Việc nhận cần một lần đăng nhập cửa hàng Steam (cookie `sessionid` + `steamLoginSecure`).

1. Tab 🎁 → **🌐 Đăng nhập Steam**. Một cửa sổ trình duyệt nhỏ (Edge/Chrome/Brave) mở ra.
2. Đăng nhập như bình thường (kể cả Steam Guard). Cửa sổ tự đóng.
3. Cookie được lưu trong `config.json`, mã hóa bằng AES-256-GCM trên mọi hệ thống (từ 1.3.6; trước đó Windows giữ chúng trong Credential Manager), không bao giờ ở dạng văn bản thường. *Ghi nhớ đăng nhập* gia hạn chúng mỗi 24 giờ ở chế độ nền.
4. **Từ 1.2.7**, lần đăng nhập còn sống sót qua bản cập nhật và khởi động lại: khi chương trình mở lên mà không có cookie, nó đọc chúng từ Mini-Browser ở chế độ nền (trình duyệt này giữ lần đăng nhập Steam riêng). Đóng cửa sổ đăng nhập được tính là *đã hủy*.
5. **Gia hạn đúng lúc:** tối đa ba giờ trước khi lần đăng nhập Steam hết hạn, chương trình lấy một lần mới ở chế độ nền, không làm gián đoạn Free Packages. Để có điều này, hãy tích *Ghi nhớ đăng nhập* một lần khi bạn đăng nhập. Cửa sổ trình duyệt nhỏ giờ được đóng đúng cách, nên lần đăng nhập thật sự được giữ lại. **Chỉ Free Packages phải chờ:** nếu bạn thật sự phải đăng nhập lại, thời gian chơi và thành tựu vẫn chạy. Sau khi đăng nhập, Free Packages tiếp tục với đúng gói đó. Không thông báo nào còn giữ chân cả chương trình nữa. (2.0.0)

## Tìm kiếm và bộ lọc

- Loại: game, demo (mặc định tắt), DLC, phần mềm, nhạc nền, mod.
- Chỉ có thành tựu (bật), chỉ có thẻ bài, từ khóa tìm kiếm.
- **Chỉ quà tặng** (`free_only_promos`): chỉ các ưu đãi -100% có thời hạn, không có free-to-play.
- **Chỉ danh sách ước**, bỏ qua ứng dụng đã bị phớt lờ, bỏ qua những gì bạn đã có.
- Dán một danh sách SubID từ **SteamDB**.

### Bộ lọc tinh cho Free Packages (1.5.1)

- **Lọc theo đánh giá, thẻ nhãn và ngôn ngữ:** Có thể thu hẹp Free Packages theo mức đánh giá tối thiểu (tỷ lệ đánh giá tích cực, số đánh giá tối thiểu), thẻ nhãn muốn và không muốn, và ngôn ngữ, nếu thích thì chỉ khi có lồng tiếng đầy đủ. Với DLC và demo không có đánh giá riêng thì tính theo đánh giá của game gốc. Không gì bị vứt đi: nới bộ lọc ra là các tựa game quay lại ngay.
- **Playtest là một loại riêng:** mặc định tắt. Playtest mở thì được tham gia thẳng, playtest kín chỉ được xin vào nếu bạn cho phép. Chúng không tính vào giới hạn kích hoạt của Steam.
- **Việc nhận tạm dừng khi bạn chơi:** khi có game chạy mà không do chương trình mở, việc nhận sẽ chờ và chạy tiếp khi bạn đóng game đó, nếu thích thì sau thêm vài phút. Mặc định bật.
- **Sau khi cập nhật:** danh mục hỏi Steam một lần về ngôn ngữ của mọi tựa game (khoảng 25 phút ở chế độ nền). Mọi tùy chọn nằm trong `config.json` (`free_*`).

### Gói miễn phí mới, trực tiếp từ Steam (1.8.4)

- **Vài phút thay vì lần tìm tiếp theo:** Steam giữ một danh sách công khai về mọi thứ thay đổi trong cửa hàng của mình. Giờ chương trình đọc nó mỗi năm phút, và một gói miễn phí mới được đưa lên đầu hàng đợi trong Free Packages, trước hàng nghìn gói đang chờ. Trước giờ nó chỉ xuất hiện khi cả danh sách được tìm lại.
- **Không cần đăng nhập:** danh sách được đọc ẩn danh, không có tài khoản, tên hay mật khẩu của bạn. Chỉ việc nhận mới cần lần đăng nhập Steam của bạn, như trước.
- **Miễn phí, nhưng chưa ra mắt:** những gói như vậy được ghi nhớ và được thêm khi chúng phát hành. Những gì bị lỡ trong lúc chương trình đóng được bù lại ở lần mở tiếp theo.
- **Danh mục Steam cũng luôn mới:** cùng danh sách đó nêu tên mọi game, DLC và demo vừa thay đổi. Khi danh mục Steam được bật, chương trình tra chúng trong Cửa hàng và ghi câu trả lời thẳng vào bộ nhớ đệm: giá, mức giảm, ngày phát hành, đánh giá, tựa game mới. Việc cập nhật danh mục định kỳ vẫn chạy cho những gì danh sách của Steam không còn bao quát.
- **Bạn quyết định:** chín tùy chọn trong khung mới *Trực tiếp từ Steam* ở Free Packages: bao lâu một lần, cái gì lên đầu, cái gì được báo, có nhận ngay thứ tìm được kể cả khi Free Packages không chạy không (mặc định tắt), và mọi thứ được nhớ bao lâu.

### Mỗi game mang theo DLC miễn phí của nó (2.4.6)

- **Game trước, DLC ngay sau:** Mỗi khi thêm một game, chương trình hỏi Steam xem DLC nào của nó miễn phí và xếp chúng vào lượt kế tiếp. Vì vậy game gốc đã có sẵn, và chúng không còn gặp “cần game gốc” nữa.
- **Game bạn đã có:** Chúng được đi qua ở chế độ nền, và làm lại sau 14 ngày. Những gì tìm được nằm trong danh sách kèm số thành tựu. Thứ gì tốn tiền thì bị loại.
- **Miễn phí, nhưng chỉ qua Steam:** Một số DLC miễn phí không có gói trên web, nên chỉ chính Steam mới thêm được chúng. Danh sách giữ chúng dưới *Bỏ qua*, bấm chuột phải để mở chúng trong Steam, và nếu bạn yêu cầu thì chương trình tự làm việc đó.
- **Tùy bạn chọn:** Chín tùy chọn trong khung mới *DLC miễn phí cho game của bạn*: game nào, cái gì lên đầu, cái gì được thêm mà không cần *Chạy*, thông báo, và bao lâu xem lại một lần.

### “19 cái chưa tải”, dù mọi thứ đều đã có (2.4.7)

- **Đếm cho đúng:** Các gói từ luồng trực tiếp và DLC miễn phí có trong danh sách, nhưng không có trong con số *đã tải*. Vì vậy trang đòi những gói mà không cú bấm nào tải được. Giờ mọi thứ trong danh sách đều được tính, và chỉ thiếu gì đó khi việc tìm thật sự chưa xong.
- ***Tải TẤT CẢ* có trả lời:** Khi đang thêm gói hoặc chương trình đang chờ Steam, bấm vào nó chẳng hiện gì cả. Giờ một thông báo ngắn cho biết kết quả.

### Cửa sổ đứng yên dù chỉ phần nền đang bận (2.5.3)

- **Free Packages:** Trang cứ đọc đi đọc lại danh sách gói dài của Steam ngay trong cửa sổ. Giờ việc đó diễn ra ở chế độ nền, và chỉ khi Steam đã đổi danh sách.
- **Kho đồ và thống kê:** Giá sau phí được tính một lần cho mỗi mức giá thay vì một lần cho mỗi dòng. Thống kê được đếm bên cạnh cửa sổ.
- **Không game nào bị mất khi cập nhật:** Nếu Windows hoặc một công cụ dọn dẹp đã làm trống thư mục tạm, từng game có thể không bàn giao được cho phiên bản mới. Giờ thư mục đơn giản là được tạo lại.
- **Nhật ký nêu tên thủ phạm:** Nếu cửa sổ không phản hồi hơn 1,5 giây, nhật ký còn ghi lại phần nào khác của chương trình đang bận.

## Kiểm tra trước khi nhận (0.6.2)

Chương trình hỏi Steam xem bạn đã có gì, có gì trong danh sách ước và danh sách phớt lờ, và bỏ qua những gói mà đằng nào Steam cũng từ chối (DLC không có game gốc, không có trang cửa hàng). Tiết kiệm thời gian và lượt kích hoạt.

**DLC, nhạc nền và mod (0.9.2):** game gốc lấy từ dữ liệu cửa hàng của Steam hoặc, với mod cộng đồng, từ trang cửa hàng. Steam từ chối gói như vậy khi không có game gốc bằng một HTTP 500 trống; khi đó chương trình kiểm tra cửa hàng, bỏ qua gói hẳn (*cần game gốc …*) và không coi đó là dấu hiệu phải nghỉ chờ.

**Từ danh mục** (1.2.0): khi bật *Lưu toàn bộ danh mục Steam vào bộ nhớ đệm*, game gốc và việc kiểm tra trả phí/miễn phí lấy từ danh mục trước, và các ứng dụng miễn phí trong danh mục mà bạn chưa có (0 € kèm một gói, free to play) được thêm vào danh sách.

**Free Packages: game gốc miễn phí, game trả phí, nút thử lại (0.9.3):**

- **Game gốc miễn phí trước:** khi một DLC cần game gốc mà bản thân game đó miễn phí (free to play hoặc quà tặng -100%), chương trình thêm game gốc trước rồi đến DLC, thay vì bỏ qua DLC hẳn. Một số game free-to-play (ví dụ *Simutrans*) chỉ thêm được trong ứng dụng Steam – khi đó DLC ghi rõ như vậy, và bấm chuột phải › *Thêm game gốc trong Steam (ứng dụng)* mở cửa sổ cài đặt của Steam (cứ đóng nó lại, game vẫn ở trong thư viện của bạn).
- **Mục bỏ qua tự quay lại:** DLC đang chờ game gốc trở về *Còn lại* ngay khi bạn có game gốc.
- **Game trả phí không còn bị thử:** phần tìm "miễn phí" của Steam còn liệt kê game đang trong cuối tuần miễn phí hoặc bản dùng thử (ví dụ *Battlefield 6* giá 17,49 €). Giờ chúng được bỏ qua với lý do *Tốn tiền* trước cả khi chương trình tìm giấy phép.
- **Đã sửa nút thử lại:** *Thử lại mục bỏ qua ▾* mở một menu: mọi gói đã bỏ qua (trừ những gói đã sở hữu và bị bỏ qua bằng tay) hoặc một kiểu bỏ qua, mỗi mục kèm số lượng. Trước đây nó chỉ lấy lại các gói "bị từ chối", nên trông như chẳng làm gì. Các mục "Tốn tiền" được kiểm tra lại sau một tuần.

**Thử lại thành tựu được bảo vệ, tải lại Free Packages thật sự, tô sáng dòng (0.9.4):**

- **🔄 Tải lại thật sự bắt đầu từ số không:** một hộp thoại ngắn hỏi cần xóa gì: bộ nhớ đệm tìm kiếm (danh sách, tổng, số thành tựu), bộ nhớ đệm chi tiết ứng dụng (giá, game gốc), các mục bỏ qua tự động (tốn tiền, thiếu game gốc, không có gói miễn phí …) và, nếu bạn muốn, cả những mục bạn tự bỏ qua. Lựa chọn được ghi nhớ. Những tựa đã thêm luôn được giữ. Các bộ đếm bắt đầu từ 0 và lớn dần lên trong lúc cả Cửa hàng được tìm. Ngược lại, *⚡ Tải TẤT CẢ* giữ mọi thứ và chỉ tiếp tục từ chỗ lần tìm trước đã dừng.
- **Dòng tô sáng biến mất:** bấm vào bất cứ đâu ngoài danh sách (phía trên nó, vào một nút, trong danh sách khác) hoặc vào phần trống của danh sách giờ sẽ bỏ dòng tô sáng. Chọn một mục từ menu chuột phải thì vẫn giữ nó.

**Bộ đếm trong khi tìm, cửa sổ trên đúng màn hình (0.9.7):**

- **Bộ đếm trong khi việc tìm chạy:** *Đã tải / Tổng* hiện tổng số của Steam kèm dấu *~* cho đến khi mọi trang được tải (Steam chỉ ước lượng nó), và *còn lại* chỉ đếm những tựa đã tải – cùng con số với tab *Còn lại*, ví dụ *10.530 còn lại · ~13.104 chưa tải*. Trước đây, những tựa chưa tải cũng được đếm là còn lại (23.634 thay vì 10.530). Dòng tiến độ ghi *Đã tải: 11.600 / ~24.704*.
- **Cửa sổ mở trên đúng màn hình:** các cửa sổ phụ (hộp thoại Tải lại, lịch sử, dọn giấy phép …) và hộp thông báo mở ở giữa cửa sổ chương trình, trên cùng màn hình. Trước đây Windows đặt chúng ở góc trên bên trái của màn hình chính – khi chương trình ở toàn màn hình trên màn hình thứ hai, trông như bị sập.

**Một lý do rõ ràng thay cho "không có SubID miễn phí" (0.9.8):**

- **Lý do rõ ràng thay cho "không có SubID miễn phí":** khi một trang cửa hàng không có gì để thêm, danh sách giờ nói vì sao: *tốn tiền (17,49€, -75%)* cho game chỉ được giảm giá hoặc đang trong cuối tuần miễn phí, *Truy cập sớm không có lựa chọn mua – không còn bán cho người chơi mới*, *đã ngừng bán*, *chưa phát hành (sắp ra mắt)*, *chỉ chơi miễn phí qua ứng dụng Steam* hoặc *không có lựa chọn mua trên trang cửa hàng – đã bị gỡ hoặc không bán ở khu vực của bạn*. Các tựa trả phí vào nhóm *tốn tiền* và được kiểm tra lại sau một tuần.
- Những mục đã bỏ qua từ trước giữ nội dung cũ cho đến khi bạn dùng *Thử lại mục bỏ qua*.

**Truy cập sớm, playtest kín, Steam quyết định về giới hạn (1.0.0):**

- **Giờ đã nhận ra Truy cập sớm:** 0.9.8 vẫn ghi "không có SubID miễn phí" cho Idle Medieval Tavern. Lý do: mọi trang cửa hàng Steam đều mang một quy tắc kiểu dáng có nhắc đến khung mua, kể cả khi trang hoàn toàn không có khung mua, và việc kiểm tra đã tưởng đó là khung mua. Giờ chỉ khung mua thật mới được tính, nên danh sách ghi *Truy cập sớm không có lựa chọn mua – không còn bán cho người chơi mới*. Khi `/api/appdetails` không biết gì về một ứng dụng (game đã bị gỡ), chính trang cửa hàng cũng được đọc thay vì "không có trang cửa hàng cho tài khoản của bạn".
- **Playtest kín:** Gridiron, NightSpawn và các trang tương tự chỉ có *Yêu cầu truy cập* – danh sách giờ ghi *playtest kín – chỉ qua "Yêu cầu truy cập" trên trang cửa hàng*.
- **Steam quyết định về giới hạn, không phải bộ đếm của chúng tôi:** bộ đếm riêng (khoảng 30 mỗi 90 phút) chỉ đoán giới hạn của Steam; việc thêm bằng tay và ứng dụng kia có thể làm nó chạy quá (nó hiện 32/30 trong khi thêm bằng tay vẫn được). Khi nó báo "đầy", gói tiếp theo vẫn được thử: nếu Steam chấp nhận, từ đó Steam quyết định cho đến khi chính nó báo giới hạn; chỉ khi đó thời gian nghỉ chờ mới bắt đầu.

**Thứ tự nhận = thứ tự danh sách (1.0.3):**

- **Phần trên cùng nhìn thấy được lấy trước:** với *Quét cửa hàng: mới nhất* và danh sách sắp xếp theo thành tựu, bộ nhận lấy những tựa mới nhất (thường chưa biết số thành tựu, nên nằm tít dưới danh sách) trong khi phần trên cùng của danh sách chẳng bao giờ nhúc nhích. Giờ nó lấy các gói đúng theo thứ tự danh sách đang hiện: tựa trên cùng được kiểm tra, được thêm và rời danh sách *Còn lại*, rồi tựa kế tiếp nhích lên.

**Trang đăng nhập dù đã đăng nhập = giới hạn kích hoạt (1.0.5):**

- **Không còn "phiên đã hết hạn" giả:** sau khoảng 30 lượt nhận trong vài phút, Steam trả lời những lượt kế tiếp bằng cách đẩy chúng sang trang đăng nhập – trong khi bản thân lần đăng nhập vẫn ổn (lần kiểm tra nào cũng báo *đã đăng nhập*). Chương trình tưởng đó là phiên đã hết hạn, gia hạn hết lần này đến lần khác và cuối cùng đòi cookie mới. Giờ nó kiểm tra lần đăng nhập: đã đăng nhập mà vẫn bị đẩy sang trang đăng nhập = giới hạn kích hoạt của Steam, nên thời gian nghỉ chờ bình thường bắt đầu và phiên được để yên.

## Giới hạn của Steam

Steam cho phép khoảng **30 lượt kích hoạt mỗi 90 phút** (cửa sổ trượt). Chương trình tự đếm chúng (`free_window_limit` / `free_window_minutes`, chỉnh được) và chờ trong thời gian nghỉ (mặc định 91 phút) thay vì nện Steam liên hồi.

## Giải thích các lỗi

Mọi câu trả lời của Steam (cả 84 mã kết quả mua hàng) được hiện bằng lời dễ hiểu, chia theo nhóm (giới hạn, đã sở hữu, khóa khu vực, …). **HTTP 403 với lần đăng nhập hợp lệ** = gói này bị chặn, nó được bỏ qua. Nếu một gói bị từ chối, các gói ngẫu nhiên khác sẽ quyết định (`free_random_checks`, mặc định 2): nếu một gói được thêm, gói bị từ chối được bỏ qua, nếu không thì chương trình tạm nghỉ. Bấm chuột phải › *Bỏ qua* / *Thử lại* để tự làm bằng tay.

**Không có internet (0.8.9):** nếu hoàn toàn không liên lạc được với Steam, việc này không bị tính là từ chối. Chương trình hiện *Không có internet*, chờ đến khi có kết nối trở lại rồi thử lại đúng gói đó. Vì vậy mất mạng không bao giờ gây ra thời gian nghỉ chờ hay tự động bỏ qua.

## Chỉ nhận gói (từ 1.0.5)

*Chạy* chỉ nhận gói. Khi bật vòng lặp vô tận (`pipeline_loop`), các gói tiếp theo được tự động lấy sau thời gian nghỉ. Thành tựu và Thời gian chơi được chạy riêng trên tab của chúng; chuỗi tự động trước đây (tải lại thư viện → thành tựu → thời gian chơi) đã bị bỏ trong 1.0.5.

## Lính canh (0.6.9)

Kiểm tra mỗi N giờ xem có quà tặng mới không (`free_watch_hours`, 0 = tắt) và nhận chúng (hoặc chỉ báo cho bạn).

## Dọn giấy phép miễn phí (0.7.0)

Liệt kê các giấy phép miễn phí trong tài khoản của bạn kèm loại (game, demo, DLC, phần mềm) và thành tựu. Gỡ những cái bạn không muốn (ví dụ mọi demo). **Game có thành tựu mặc định được bảo vệ**.

**Vì sao Free Packages bỗng hiện ~29.000 mục thay vì ~24.700?** Đến 1.4.4, danh mục của toàn Steam thêm vào khoảng 4.600 game đã công bố nhưng chưa phát hành (*Sắp ra mắt*) mà Steam gọi là miễn phí. Không có demo nào được thêm. Từ 1.4.5, chúng ở lại trong bộ nhớ đệm và chỉ hiện ra khi đã phát hành.

## Game miễn phí ở các cửa hàng khác (2.6.4)

Xem Epic, GOG và Prime Gaming đang tặng gì và báo cho bạn. Không cần đăng nhập vào các cửa hàng đó, và không có gì được nhận thay bạn: nút mở trang cửa hàng, phần còn lại là của bạn. Prime cần gói thành viên Amazon Prime trả phí, và Amazon không nêu ngày kết thúc.

- **Một danh sách cho ba cửa hàng:** *Free Packages → Epic, GOG và Prime* cho thấy Epic, GOG và Prime Gaming đang tặng gì ngay lúc này, đến khi nào, và những gì đã được công bố. Một cú bấm mở trang cửa hàng.
- **Báo bạn kịp lúc:** Game miễn phí mới được báo trên PC, trên điện thoại và, nếu bạn thích, trên Discord và những nơi tương tự. Dưới “Nâng cao”, bạn có thể thêm lời nhắc trước khi kết thúc và cả game đã công bố. Cái gì bạn đánh dấu xong thì không bao giờ được nhắc lại nữa.
- **Không đăng nhập, không nhận hộ:** Chương trình chỉ đọc các trang công khai của cửa hàng. Lấy game vẫn là việc của bạn; hãy coi nó như người bạn hét “pizza miễn phí” nhưng không xách về nhà giúp bạn.
- **Thành thật về Prime:** Amazon chỉ nêu ngày một game bắt đầu, không bao giờ nêu ngày hết, nên danh sách ghi “không nêu ngày hết”. Game Prime cần gói thành viên Amazon Prime trả phí.
