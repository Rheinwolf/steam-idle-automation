# Dữ liệu và quyền riêng tư

## Dữ liệu của tôi ở đâu?

Mặc định ở **`Documents/Steam Idle Automation`** – mọi phiên bản dùng chung. *Cài đặt → Thư mục dữ liệu* có thể chuyển sang: cạnh chương trình (portable), thư mục dữ liệu ứng dụng của hệ thống, hoặc bất kỳ thư mục nào bạn chọn. Các tệp hiện có được chép sang, không gì bị xóa.

## Tệp

| Tệp | Nội dung |
|---|---|
| `config.json` | mọi cài đặt |
| `done.json` / `achievements_done.json` | các game đã xong (để bạn có thể dừng rồi chạy tiếp) |
| `claimed_free.json` | các gói miễn phí đã nhận và đã bỏ qua, bộ đếm lượt kích hoạt |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | bộ nhớ đệm dữ liệu cửa hàng Steam; `free_cache.json` và `appdetails_cache.json` được lưu ở dạng đọc được, mỗi mục một dòng (0.9.5) |
| `steam_catalog.json` (1.1.9) | mọi bộ nhớ đệm, trong thư mục riêng (mặc định `<data folder>\cache`, đổi được trong cài đặt); mới trong 1.1.9: `steam_catalog.json` = mọi ứng dụng trên Steam kèm số thành tựu |
| `steam_cache.db` (1.3.1) | mọi bộ nhớ đệm trong một tệp SQLite ở thư mục bộ nhớ đệm (danh mục, kiểm tra hồ sơ, tìm kiếm Free Packages, chi tiết cửa hàng, giá, thẻ, loại giấy phép); các bộ nhớ đệm JSON ở trên được nhận sang một lần rồi xóa. *Cài đặt → Quản lý bộ nhớ đệm*: làm mới, xóa, xuất ra JSON, chỉ trong bộ nhớ |
| `store_pictures.db` (2.1.4) | Ảnh game (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Danh sách game, Gia đình Steam, Danh sách ước, Kho đồ, Giá trên chợ, Kho thẻ của bot trao đổi, Phiên bản mod mới nhất |
| `ping_history` / `steam_cache.db` (2.3.3) | Lịch sử ping. Điện thoại và PC cần bao lâu để trả lời nhau. Ứng dụng điện thoại hiện nó. Nó chỉ có ở đây, nên "Làm mới" không đổi gì và xóa là mất hẳn. |
| `net_history` / `steam_cache.db` (2.8.5) | Những lần mất internet: bắt đầu, kết thúc, độ dài và kết quả so sánh với Steam. Nó chỉ có ở đây, nên xóa là mất hẳn. |
| `store_pictures.db` (1.7.4) | Ảnh của toàn bộ cửa hàng Steam, chỉ khi bạn đã bật |
| `family.json` (1.6.9) | Gia đình Steam: thành viên, game được chia sẻ, lần chơi gần nhất |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Nhật ký thay đổi, tải từ GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Danh mục gói: mọi gói của Steam: tên, giá, nội dung, kể cả những gói ngoài Cửa hàng. Làm mới thì hỏi giá và thay đổi, không xóa gì. |
| `price_history` / `steam_cache.db` (2.3.8) | Lịch sử giá: vật phẩm từng có giá bao nhiêu và kho đồ của bạn từng đáng giá bao nhiêu. Làm mới đánh dấu chúng là cũ, lần xem tiếp theo hỏi lại Steam; không gì bị mất. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Lịch sử kho đồ: Bạn từng có bao nhiêu của mỗi vật phẩm và khi nào, kèm giá. Nó chỉ có ở đây, nên "Làm mới" không đổi gì và xóa là mất hẳn. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Chợ Steam: mọi vật phẩm trên chợ Steam kèm giá và số lượt rao bán. Làm mới thì đi qua chợ lần nữa và không xóa gì. |
| `market_history.db` (2.4.4) | Lịch sử giá của chợ: Mọi vật phẩm trên chợ Steam từng có giá bao nhiêu, trong một tệp riêng (market_history.db). Làm mới thì tải tiếp những gì còn thiếu. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Danh sách bạn bè của bạn và thẻ bài của những người bạn đã so sánh. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Danh sách bạn bè của bạn và số giờ của bạn bè trong game của họ, như Steam hiện cho mọi người. Tên và số giờ của bạn bè khi đó đi từ PC này tới điện thoại, luôn qua đường truyền đã mã hóa. Điện thoại không lưu gì trong số đó. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Bạn bè của bạn có bao nhiêu thành tựu trong game của họ, như Steam hiện cho mọi người. Tên của bạn bè và thành tựu của họ khi đó đi từ PC này tới điện thoại, luôn qua đường truyền đã mã hóa. Dù sao Steam cũng cho mọi người xem cả hai, và điện thoại không lưu gì trong số đó. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Các nhóm đã lưu cho tối chơi game: tên và SteamID của những người bạn trong đó, cùng những ai được đánh dấu lần cuối. Thông tin của cửa hàng về một game được giữ vài giờ. Tất cả ở lại trên PC này. Khi đó tên bạn bè và những game họ có đi từ PC này tới điện thoại, luôn qua đường truyền mã hóa. Steam vốn đã hiện cả hai cho mọi người, và điện thoại không lưu lại gì. |
| `purchases.json` (3.3.0) | Các lần mua trên Steam của bạn: ngày, tên, giá và số giao dịch, và bạn đã chọn game nào cho một cái tên. Không có thông tin thanh toán. Nó ở lại trên PC này. |
| `card_watch.json` (3.3.1) | Cho từng tài khoản Steam: lần cuối lính canh thẻ xem là khi nào, game nào còn thẻ và những game nào bạn đã tự dừng. Nó ở lại trên PC này. |
| `wish_prices.json` (3.3.3) | Cho từng tài khoản Steam: giá mong muốn của bạn, giá thấp nhất của các game trong danh sách ước và những ưu đãi đã báo cho bạn. Nó ở lại trên PC này. |
| `steam_level.json` (3.3.5) | Cho từng tài khoản Steam: cấp độ của bạn, XP theo từng ngày và bạn có bao nhiêu huy hiệu. Nó ở lại trên PC này. |
| `steam_check.json` (3.3.7) | Kết quả của mỗi câu hỏi gửi Steam, câu trả lời mất bao lâu, lần cuối ổn là khi nào và cho tài khoản Steam nào. Không bao giờ ghi nội dung câu trả lời. Nó ở lại trên PC này. |
| `shot_guard.json` (3.3.8) | Những ảnh chụp màn hình nào đã được chép, dưới tên nào, và thư mục của từng game. Không có ảnh. Nó ở lại trên PC này. |
| `room_guard.json` (3.4.0) | Những ổ đĩa nào đã được báo là gần đầy, và khi nào. Nó ở lại trên PC này. |
| `play_diary.json` (3.4.1) | Bạn đã tự chơi những game nào, từ lúc nào đến lúc nào. Nó ở lại trên PC này; điện thoại đã ghép đôi xem được nó trừ khi bạn tắt. |
| `trophies.json` (3.4.3) | Các thành tựu bạn đã mở khóa kèm tên và độ hiếm, mỗi tài khoản Steam một danh sách. Nó ở lại trên PC này; điện thoại đã ghép đôi xem được nó trừ khi bạn tắt. |
| `shame_pile.json` (3.4.4) | Những trạng thái bạn tự đặt và chồng game cao bao nhiêu mỗi ngày, theo từng tài khoản Steam. Nó ở lại trên PC này; điện thoại đã ghép đôi xem được nó trừ khi bạn tắt. |
| `gone_games.json` (3.4.7) | Cửa hàng Steam lần cuối nói gì về từng game của bạn, một game biến mất từ khi nào và những thay đổi mới nhất, theo từng tài khoản Steam. Nó ở lại trên PC này; điện thoại đã ghép đôi xem được danh sách trừ khi bạn tắt. |
| `addons.json` (3.4.9) | DLC cho game của bạn, giá đã biết gần nhất, cái nào bạn đã có và cái nào mới, theo từng tài khoản Steam. Nó ở lại trên PC này; điện thoại đã ghép đôi xem được các danh sách trừ khi bạn tắt. |
| `launch_options.json` (3.5.0) | Các tùy chọn khởi chạy của Steam như chương trình đọc lần cuối, những gì đang chờ được ghi và các thay đổi trong năm qua, theo từng tài khoản Steam. Thư mục `launch_backups` bên cạnh giữ bản sao tệp của Steam từ trước mỗi lần ghi. Cả hai có thể chứa mật khẩu nếu bạn đã đặt mật khẩu vào một tùy chọn khởi chạy. Chúng ở lại trên PC này. |
| `players_now.json` (3.5.2) | Bao nhiêu người đang chơi từng game của bạn: con số gần nhất, con số tốt nhất mỗi ngày, con số cao nhất từng thấy và các thông báo về chúng. Steam chỉ được hỏi về con số của một game, không bao giờ kèm tài khoản của bạn. |
| `cloud_saves.json` (3.5.3) | Game nào của bạn có tệp trong Steam Cloud, bao nhiêu tệp và lớn cỡ nào, và tệp nào đã được chép khi nào. Bản thân các bản sao nằm trong thư mục bạn đã chọn. Chương trình hỏi trang của chính Steam bằng lần đăng nhập web của bạn, và không ai khác biết chuyện đó. |
| `jotter.json` (3.5.5) | Những gì bạn viết về từng game, điểm bạn chấm, nó có được ghim không và bạn đổi nó lần cuối khi nào. Với ghi chú đã xóa thì chỉ còn thời điểm, để một bản sao cũ không đưa chúng trở lại. Không gì trong đó đi tới Steam hay nơi nào khác. |
| `other_shops.json` (3.5.6) | Các game của những cửa hàng khác như lần đọc gần nhất: tên, cửa hàng, đã cài hay chưa, số giờ của bạn ở đó, và những trùng khớp đã báo cho bạn. Không có thư mục và không có thông tin đăng nhập. Không gì trong đó đi tới Steam, tới các cửa hàng hay nơi nào khác. |
| `companions.json` (3.5.8) | Các chương trình bạn đã thêm: tên, tệp, tùy chọn khởi động, thư mục, game và chuyện gì xảy ra khi kết thúc, cùng lịch sử các lần mở và đóng. Ở lại trên PC này; điện thoại chỉ nhận tên và trạng thái. |
| `mod_watch.json` (3.5.9) | Các mod Workshop của bạn: số, tên, game, dung lượng, thay đổi gần nhất, một mod biến mất từ khi nào, và mod nào có bản sao. Ở lại trên PC này; Steam chỉ được hỏi bằng số của các mod. Các bản sao nằm trong thư mục bạn đã chọn. |
| `languages/` (3.6.0) | Những ngôn ngữ bạn tải thêm sau. Chương trình tải chúng từ GitHub. Bạn cũng có thể đặt tệp ngôn ngữ của riêng mình vào đây, bản cập nhật không động đến chúng (3.6.5). |
| `downloads.json` (3.4.6) | Steam đã tải những game nào, kèm dung lượng, thời lượng và tốc độ, trong một năm trừ khi bạn chọn khác. Nó ở lại trên PC này; điện thoại đã ghép đôi xem được nó trừ khi bạn tắt. |
| `friend_status.json` (3.2.9) | Trạng thái Steam của bạn từ trước lượt chạy, cho từng tài khoản Steam, để nó quay lại cả sau khi bị sập. Nó ở lại trên PC này. |
| `card_buy` / `steam_cache.db` (3.2.7) | Huy hiệu của bạn, các thẻ trong đó và giá những thẻ còn thiếu trên chợ. |
| `game_news` / `steam_cache.db` (3.2.4) | tiêu đề và những từ đầu của các bài mới nhất về game của bạn. Nếu làm trống, nó tự đầy lại; dấu đã đọc và sao vẫn còn. |
| `market_watch.json` (2.6.1) | Danh sách theo dõi / Báo giá |
| `own_games.json` (1.7.2) | game của chính bạn trong vài phút gần đây, để lần mở chương trình sau không tưởng chúng là của thiết bị khác |
| `eta_stats.json` | những gì phần ước tính thời gian đã học được |
| `window_python.json` | cửa sổ lần trước ở đâu (màn hình, vị trí, kích thước, phóng to/toàn màn hình) |
| `first_seen.json` | một game xuất hiện lần đầu khi nào (bảo vệ hoàn tiền) |
| `own_prices.json` | giá bạn tự nhập (mục tiêu giá mỗi giờ) |
| `own_times.json` (1.6.4) | thời gian phá đảo bạn tự nhập |
| `rank_hunter.json` (1.9.5) | tổng thời gian chơi đã đo và câu trả lời gần nhất của Steam Ladder; hạng của bạn ở mỗi lần xem (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | bộ nhớ của lính canh và báo giảm giá |
| `release_calendar.json` (2.8.1) | các ngày trong lịch phát hành, những gì đã báo, các game bị tắt tiếng |
| `news_marks.json` (3.2.4) | Tin tức về game của bạn: bạn đã đọc bài nào, game được gắn sao và game bị ẩn |
| `perfect_games.json` (3.2.0) | game đạt 100% kèm số thành tựu, và game nào đã mất 100% |
| `free_live.json` (1.8.4) | những phát hiện trực tiếp và các gói miễn phí chưa phát hành (danh sách thay đổi của Steam) |
| `phone_push.json` (1.8.8) | thông báo đẩy còn đang chờ, số lượng hôm nay và thời điểm của báo động ngoại tuyến |
| `morning_report.json` (1.9.6) | Bức tranh thư viện của bạn cho báo cáo chào buổi sáng, và báo cáo gần nhất |
| `messenger.json`, `messenger_post.json` (2.5.8) | Nhắn tin: khóa và các cuộc trò chuyện của PC này, đã mã hóa, cùng những lá thư niêm phong còn chờ người đọc |
| `rgb_restore.json` (2.0.9) | Ánh sáng PC cũ, để nó có thể quay lại; chỉ có khi chương trình đang điều khiển nó |
| `steam_login_profile/phone_login.json` (2.0.3) | Đăng nhập Steam bằng điện thoại: Lưu mã hóa lần đăng nhập này và tự gia hạn |
| `keys_redeemed.json` | các key đã đổi, **đã che** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | chứng chỉ của điều khiển từ điện thoại |
| `steam_idle.log` (+ các phần) | tệp nhật ký |
| `self_destruct_….log` (2.6.6) | Chế độ tự hủy: nhật ký sập, mỗi lượt chạy một tệp |
| `self_destruct_backup/` (2.6.6) | Chế độ tự hủy: bản sao cài đặt, danh sách và cơ sở dữ liệu từ trước ba lần chạy gần nhất |
| `accounts/` (1.5.9) | danh sách và cài đặt của các tài khoản không dùng, mỗi tài khoản một thư mục, bí mật được mã hóa; `steam_backup/` giữ các bản sao lưu cài đặt Steam. Gói chuyển máy chỉ chứa dữ liệu đăng nhập của tài khoản đang dùng |
| `version_backups/`, `version_back_*.json` (2.2.0) | Hạ cấp: Chép cài đặt và danh sách trước khi hạ cấp |
| `screenshots/` (1.6.3) | bản sao lưu của ảnh chụp màn hình đã xóa (`shots_backup_dir` đổi thư mục). Tên các mục Workshop được hỏi từ Steam mà không kèm tài khoản của bạn và được lưu vào bộ nhớ đệm |
| `control_….json` (1.5.5) | cách dòng lệnh tìm thấy chương trình đang chạy (cổng và khóa dùng một lần, chỉ bạn đọc được, bị xóa khi chương trình kết thúc) |
| `savegames/`, `collections_backup/` | các bản sao lưu, cả bản tự động (3.3.4) |
| `location.json` (theo người dùng) | thư mục dữ liệu nào đang được dùng |

## Tệp dễ đọc, có sắp xếp (1.1.7)

Mọi tệp JSON được lưu ở dạng đọc được, mỗi mục một dòng, các mục sắp xếp từ A đến Z và từ 0 đến vô cùng (AppID theo giá trị: 9, 10, 100). Một mục mới, ví dụ game vừa được kiểm tra, được xếp vào đúng chỗ thay vì ở cuối. Những danh sách mà thứ tự có ý nghĩa (quy tắc bộ sưu tập, kết quả tìm kiếm, dòng thời gian) giữ nguyên thứ tự. Tệp nhật ký không bị thay đổi.

## Lưu an toàn và phục hồi (1.0.2)

- Mỗi tệp trước hết được ghi vào một tệp tạm có tên duy nhất, được kiểm tra, rồi mới được đổi vào chỗ. Sập, mất điện hay đầy ổ đĩa đều không đụng đến phiên bản trước.
- Trước mỗi lần lưu, phiên bản tốt gần nhất được giữ dưới tên `<file>.bak` (mỗi tệp một bản). Nếu một tệp bị hỏng lúc khởi động, chương trình tự phục hồi nó từ `.bak`, giữ tệp hỏng dưới tên `<file>.corrupt` và báo cho bạn biết.
- Nếu lưu thất bại (đầy ổ đĩa, không có quyền ghi), bạn thấy một thông báo rõ ràng – nó không bao giờ được hiện là đã lưu.

## Cái gì đi đâu

- Chương trình **chỉ** nói chuyện với Steam (cửa hàng, cộng đồng, Web API) và – nếu bạn dùng – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder và GitHub (kiểm tra cập nhật).
- Nếu bạn chọn thông báo đẩy cho bản cập nhật (1.8.5) thì cả với ntfy.sh: nó thấy địa chỉ IP của bạn và phiên bản chương trình. Nó không nhận gì khác từ chương trình.
- Không thu thập dữ liệu từ xa, không tài khoản với chúng tôi, không đám mây.
- Điều khiển từ điện thoại: điện thoại ↔ PC trực tiếp, đã mã hóa.
- Điều khiển từ điện thoại khi ra ngoài (2.1.6, chỉ khi bạn thiết lập): các thông điệp niêm phong đi qua tài khoản Cloudflare của chính bạn. Cloudflare thấy địa chỉ internet, thời gian và dung lượng, nhưng không thấy nội dung.
- Internet và địa chỉ IP (2.8.5): Hỏi Cloudflare xem PC này đến từ địa chỉ nào, và chỉ khi có người đang xem phần tổng quan trên PC hoặc điện thoại. Không gửi gì khác.
- Thông báo – thẳng từ ứng dụng điện thoại (2.3.7): Thông báo là tùy chọn. Ứng dụng tự hỏi PC của bạn xem có gì mới. Chỉ khi bạn đặt một khóa đẩy của Apple vào hộp thư Cloudflare của riêng mình thì hộp thư đó mới giữ địa chỉ đẩy của iPhone này và Apple chuyển một thông báo chung ngắn; trong đó không có tên game. Ứng dụng riêng ntfy là một cách khác, với quy định của riêng nó.
- Nhắn tin (2.5.8): Mỗi tin nhắn được niêm phong trên thiết bị gửi và chỉ mở được trên thiết bị nhận (HPKE với X25519 và AES-256, ký bằng Ed25519). Cloudflare không đọc được, và giữa hai điện thoại thì PC ở giữa cũng không. PC thấy ai viết cho ai và khi nào, và khoảng bao nhiêu. Cloudflare chỉ thấy có gì đó đi qua.
- Cài đặt của chương trình trên điện thoại (2.9.8): **Vẫn chỉ có trên PC:** bảng, đăng nhập, nút, giao diện và vài thứ có thể khóa bạn ở ngoài. Mật khẩu và khóa không bao giờ được truyền đi, điện thoại chỉ thấy có lưu cái nào hay không. Từng bước sẽ có thêm.
- Nhắn tin (2.9.5): Với cùng cài đặt trên mọi thiết bị, những thiết bị tham gia báo cho nhau cài đặt của mình, được niêm phong như mọi tin nhắn. Không thiết bị nào tham gia nếu chưa đồng ý ngay trên chính nó. Ai tham gia cũng có thể đổi cài đặt cho các thiết bị khác, ví dụ khi nào tin nhắn cũ bị xóa.
- Tin tới Discord, Telegram, Home Assistant hoặc địa chỉ của riêng bạn (2.6.0, chỉ khi bạn thiết lập): thông báo đi thẳng tới đó từ PC của bạn. Discord và Telegram đọc được nó và thấy địa chỉ IP của bạn. Có thể bỏ tên game ra.
- Game miễn phí ở Epic, GOG và Prime Gaming (2.6.4, có thể tắt): ứng dụng đọc các trang công khai của Epic, GOG và Amazon, không đăng nhập và không cookie. Các cửa hàng thấy địa chỉ IP của bạn; Epic và GOG còn nhận hai chữ cái của quốc gia bạn.
- Steam Replay (2.6.8, có thể tắt): khi bạn mở phần nhìn lại cả năm, ứng dụng hỏi Steam về Replay của bạn, bằng lần đăng nhập Steam hoặc khóa Web API của bạn. Yêu cầu chỉ đi tới Steam, và không gì trong câu trả lời được lưu.
- Tải phông chữ (3.6.1): chỉ khi bạn bấm “Tải” thì chương trình mới lấy tệp từ Google (fonts.gstatic.com, và fonts.google.com nếu tệp đã chuyển chỗ). Khi đó Google thấy địa chỉ IP của bạn và đó là phông chữ nào. Không có cú bấm đó thì không ai bị hỏi.

## Bí mật

- **Mật khẩu Steam:** không bao giờ cần, không bao giờ lưu.
- **Mọi bí mật khác** (khóa API, ghép đôi điện thoại, khóa AI, khóa IsThereAnyDeal/SteamGridDB, lần đăng nhập Steam được ghi nhớ): trong `config.json`, mã hóa bằng AES-256-GCM (`sia1:…`). Khóa chính nằm trong két của hệ thống (Windows DPAPI, chuỗi khóa macOS, Linux Secret Service) hoặc, nếu không có, trong một tệp khóa chỉ bạn đọc được (`master_key.json`). Nhật ký tự che khóa, cookie và mã.
- **PC hoặc tài khoản mới (1.3.6):** *Cài đặt → Mã hóa & chuyển máy → Tạo gói chuyển máy*, chọn mật khẩu, chép thư mục dữ liệu và gói đó, rồi *Nhập gói chuyển máy* trên PC mới.
- Đừng chia sẻ `config.json` hay ảnh chụp màn hình của phần cài đặt.

## Xóa tất cả

Gỡ cài đặt chương trình, rồi xóa `Documents/Steam Idle Automation` và thư mục khóa chính: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (cùng mục chuỗi khóa `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Nhìn vào bên trong steam_cache.db (1.3.1)

`steam_cache.db` là một tệp SQLite bình thường, nên trình xem SQLite nào cũng mở được. [DB Browser for SQLite](https://sqlitebrowser.org) miễn phí dùng rất tốt:

1. Cài DB Browser for SQLite và chọn *File → Open Database Read Only…*, rồi chọn `steam_cache.db` trong thư mục bộ nhớ đệm của bạn (*Cài đặt → Thư mục bộ nhớ đệm → Mở*). Chế độ chỉ đọc an toàn khi ứng dụng đang chạy.
2. Tab *Browse Data*, bảng `docs`: `doc` là bộ nhớ đệm (ví dụ `steam_catalog`), `key` là mục (thường là AppID), `value` là mục đó ở dạng JSON. Gõ vào dòng lọc phía trên một cột để tìm, ví dụ `steam_catalog` dưới `doc` và `620` dưới `key`.
3. Bảng `doc_info` cho biết từng bộ nhớ đệm thay đổi lần cuối khi nào, bảng `meta` cho biết phiên bản định dạng và thời điểm làm mới gần nhất của từng bộ nhớ đệm.
4. Tab *Execute SQL* trả lời các câu hỏi, ví dụ `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Bạn thích một tệp đơn giản hơn? *Cài đặt → Quản lý bộ nhớ đệm → Xuất ra JSON* ghi bộ nhớ đệm đã chọn vào `<cache folder>\export\<cache>.json`. Đừng sửa cơ sở dữ liệu khi ứng dụng đang chạy.
