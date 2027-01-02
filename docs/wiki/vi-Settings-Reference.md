# Tra cứu cài đặt

Mọi cài đặt được lưu trong `config.json` ở thư mục dữ liệu. Tên trong `code` là khóa trong tệp đó.

Trên màn hình rộng, trang Cài đặt xếp các nhóm thành tối đa ba cột: Python từ khoảng 2100 px bề rộng cửa sổ (hai cột từ 1300 px). Cửa sổ hẹp hơn giữ một cột.

## Chung
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `api_key` | trống | khóa Steam Web API (tùy chọn, 32 ký tự) |
| `steam_id` | tự động | SteamID64 17 chữ số của bạn |
| `language` | tự động | ngôn ngữ chương trình: trống = ngôn ngữ hệ thống (nếu không thì tiếng Anh), hoặc một trong `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; áp dụng sau khi khởi động lại (1.4.0) |
| `language_autofetch` | bật | Tự tải ngôn ngữ còn thiếu. Ngôn ngữ đã chọn, ngôn ngữ đã cũ sau khi cập nhật, và ngôn ngữ của điện thoại đang hỏi. Không bật thì chỉ khi bạn bảo. (3.6.0) |
| `setup_show` | `first` | Hiện trợ lý thiết lập: `first` (Chỉ lần đầu tiên), `always` (Mỗi lần khởi động), `never` (Không bao giờ). Nó đi từng bước qua những cài đặt quan trọng nhất. Sau khi khởi động cùng máy tính hoặc sau khi cập nhật, nó không bao giờ tự mở. (2.9.1) |
| `steam_path` | tự động | Thư mục Steam |
| `steam_library` | `steamclient` | `steamclient` = của chính Steam `steamclient64.dll` (khuyên dùng); `game` = gỡ lỗi: của một game `steam_api64.dll`, nếu không thì của chính Steam. Giá trị cũ `auto` trở thành `steamclient` |
| `check_updates` | bật | `update_mode` = `off`: Vẫn tìm phiên bản mới và chỉ báo cho tôi |
| `update_mode` | `load` | Cập nhật tự động: `off` = Tắt, `load` = Chỉ tải, và báo khi bản cập nhật sẵn sàng (khuyên dùng), `auto` = Tự cài, game đang chạy vẫn chạy tiếp (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Tìm bản cập nhật khi chương trình khởi động / Tìm bản cập nhật khi đang chạy: `every` = Lặp lại sau mỗi khoảng thời gian (khuyên dùng), `push` = Ngay khi có phiên bản mới (đẩy) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Xem mỗi (1–999) / Đơn vị: `minutes` = phút, `hours` = giờ, `days` = ngày, `weeks` = tuần, `months` = tháng (30 ngày) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Đẩy: cho chắc, vẫn xem mỗi (giờ) / Đẩy: sau thông báo, chờ một khoảng ngẫu nhiên tối đa (giây) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Lúc thích hợp: `unused` = Khi tôi không dùng chương trình này một lúc (khuyên dùng), `away` = Khi không có ai ở PC (không chuột, không bàn phím), `no_games` = Khi không có game nào chạy ở đây, `start` = Chỉ ngay sau khi chương trình được mở, `now` = Ngay lập tức, vừa tải xong là cài / Chờ không ai dùng trong ngần này (phút) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Chỉ cài vào những giờ nhất định trong ngày / Từ (giờ, 0 đến 23) / Đến (giờ, 0 đến 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Báo trước ngần này (giây, 0 = không báo) / “Để sau” nghĩa là: hỏi lại sau (giờ) / Sau đó báo cho tôi đã cài gì (1.7.7) |
| `qt_update_note` | `system` | Hiện thông báo cập nhật: `system` = Bằng thông báo của Windows, `window` = Trong cửa sổ chương trình, `both` = Cả hai. Nếu Windows giữ thông báo cho riêng mình (đã tắt, phiên tập trung), nó hiện trong cửa sổ. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Nút cập nhật trên thanh tiêu đề / Nút nhật ký thay đổi trên thanh tiêu đề (2.3.5) |
| `qt_title_click` | `now` | Khi bấm “Cập nhật lên v…”: `now` = Cập nhật ngay, `window` = Trước hết cho xem có gì mới (2.3.5) |
| `qt_update_card` | true | Thẻ nhỏ trong lúc cửa sổ vắng mặt để cập nhật. Cho biết rằng một bản cập nhật đang chạy. Không hiện nếu cửa sổ đang ẩn hoặc thu nhỏ. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Chỉ cài phiên bản đã ra được ít nhất (giờ) / Để ít nhất ngần này thời gian giữa hai lần cập nhật tự động (giờ) (1.7.7) |
| `update_unfinished` | `previous` | Khi phiên bản mới nhất còn đang được dựng: `previous` = Lấy phiên bản hoàn chỉnh mới nhất (khuyên dùng), `wait` = Chờ phiên bản mới nhất, `early` = Lấy ngay khi có tệp cho PC này (1.7.1) |
| `update_pending_minutes` | 15 | Trong lúc một phiên bản đang được dựng, xem lại mỗi (phút) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Ngôn ngữ của nhật ký thay đổi ("" = Giống chương trình) / Nhật ký thay đổi: hiện cả ứng dụng điện thoại / Nhật ký thay đổi: hiện cả các dòng về bài kiểm thử mới (1.7.1) |
| `update_back_updates` | "ở lại" | Cập nhật tự động sau khi hạ cấp: `stay` = Tắt, nhưng vẫn báo cho tôi về phiên bản mới / `quiet` = Tắt, và không tìm phiên bản mới / `keep` = Để nguyên như vậy (có thể kéo chương trình lên lại ngay) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Chép cài đặt và danh sách trước khi hạ cấp / Giữ lại ngần này bản chép như vậy, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Một Setup do bạn tự mở được phép cập nhật chương trình khi nó đang chạy: game vẫn tiếp tục, chương trình tự khởi động lại. Tắt: Setup hỏi rồi đóng chương trình trước, như trước đây. Khi đó các game dừng lại. / Chờ Setup lâu nhất ngần này (phút), 1–60 (1.7.3) |
| `autostart` | tắt | khởi động cùng PC (mỗi ấn bản một mục khi đăng nhập) |
| `autostart_resume` | bật | sau khi khởi động lại, tiếp tục các chế độ đã chạy |
| `autostart_minimized` | bật | chạy thu nhỏ khi khởi động cùng PC |
| `autostart_delay` | 60 | số giây chờ sau khi đăng nhập trước khi tiếp tục (0–900); cũng chờ Steam |
| `start_order` | `staged` | `staged` = cửa sổ và tổng quan trước, phần còn lại lần lượt, `together` = mọi thứ cùng lúc (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: số giây chờ sau khi tổng quan đã hiện (0–120) |
| `start_pause_seconds` | `2` | `staged`: số giây giữa hai phần (0–60) |
| `start_limit_seconds` | `90` | `staged`: sau ngần này giây thì tiếp tục mà không có tổng quan (10–600) |
| `start_pages` | `quiet` | Các trang phía sau tổng quan: `quiet` = Dựng chúng vào lúc rảnh sau khi khởi động (khuyên dùng) · `needed` = Chỉ khi tôi mở chúng (tiết kiệm bộ nhớ) · `together` = Tất cả trước khi cửa sổ xuất hiện (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Chuột phải nằm yên ngần này trước trang kế tiếp (giây) (0–30) (2.5.6) |
| `close_action` | hỏi | nút X của cửa sổ làm gì: `ask`, `tray` (chạy tiếp cạnh đồng hồ) hoặc `quit` |
| `minimize_to_tray` | tắt | nút thu nhỏ cũng ẩn cửa sổ xuống cạnh đồng hồ |
| `tray_always` | bật | Luôn hiện biểu tượng cạnh đồng hồ khi chương trình đang chạy (1.8.7) |
| `tray_keep_shown` | bật | Giữ biểu tượng luôn được bật trong cài đặt thanh tác vụ (2.7.0) |
| `remember_window` | bật | mở lại trên cùng màn hình, cùng chỗ và cùng kích thước, phóng to/toàn màn hình như lần trước |
| `stop_all_buttons` | `both` | Các nút trong cửa sổ (1.9.7): `both` = Cả hai (khuyên dùng) / `stop` = Chỉ "Dừng tất cả" / `quit` = Chỉ "Dừng tất cả và thoát" / `none` = Không có (vẫn có trong menu cạnh đồng hồ) |
| `stop_all_hold` | `manual` | Khởi động tự động sau đó: `manual` = Nghỉ cho đến khi tôi chạy gì đó (khuyên dùng) / `minutes` = Nghỉ trong một thời gian cố định / `none` = Được phép ngay (lịch hẹn có thể chạy lại) |
| `stop_all_hold_minutes` | 60 | Số phút nghỉ |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | "Dừng tất cả" dừng những gì: `playtime` = Thời gian chơi / `achievements` = Thành tựu / `free` = Free Packages / `cards` = Thẻ bài / `tools` = Chợ, mã và dọn giấy phép / `events` = Trợ giúp sự kiện / `pictures` = Đang tải ảnh cửa hàng / `scans` = Các lượt tìm (danh mục, danh sách miễn phí, giá, danh sách ước) |
| `stop_all_ask` | `never` | Hỏi trước khi dừng: `never` = Không bao giờ, một cú bấm là đủ (khuyên dùng) / `running` = Chỉ khi có gì đó đang chạy / `always` = Luôn luôn |
| `stop_quit_ask` | `never` | Hỏi trước khi dừng và thoát: `never` = Không bao giờ, một cú bấm là đủ (khuyên dùng) / `running` = Chỉ khi có gì đó đang chạy / `always` = Luôn luôn |
| `stop_quit_wait_seconds` | 15 | Số giây cho game kết thúc gọn gàng khi thoát |
| `stop_quit_resume` | bật | Lần khởi động tự động tiếp theo làm tiếp những gì đang chạy |
| `stop_quit_server` | bật | Kết thúc cả chế độ máy chủ đang chạy nền |
| `ui_window` | `qt` | Python (1.5.8 đến 2.2.7): cửa sổ nào được mở. Không còn tác dụng từ 2.2.8, chỉ còn cửa sổ Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): giao diện, màu riêng và đèn chạy vòng quanh (vị trí, kiểu, màu, tốc độ, bề rộng …) |
| `rgb_sync` (2.0.9) | tắt | Python: Đồng bộ đèn của PC với ứng dụng. Thử nghiệm: chưa được thử với thiết bị RGB thật. Dù nó có chạy ở chỗ bạn hay không, hãy cho chúng tôi biết trong một issue trên GitHub. |
| `rgb_source` | `auto` | Kết nối: `auto` = Tự động: OpenRGB, nếu không thì Windows, `openrgb` = Chỉ OpenRGB, `windows` = Chỉ Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Địa chỉ của máy chủ OpenRGB / Cổng của máy chủ OpenRGB |
| `rgb_effect` | `app` | Hiệu ứng: `app` = Như trong cửa sổ, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Màu sắc: `app` = Như trong cửa sổ, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Ánh sáng được chia thế nào: `device` = Mỗi thiết bị hiện trọn một vòng, `chain` = Một ánh sáng chạy qua mọi thiết bị, `same` = Mọi đèn cùng một màu |
| `rgb_when` | `always` | Khi nào PC sáng đèn: `always` = Luôn luôn, `window` = Chỉ khi cửa sổ này ở phía trước, `games` = Chỉ khi có game đang chạy |
| `rgb_brightness` | 100 | Độ sáng (phần trăm), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Số giây mỗi vòng (0 = như trong cửa sổ) / Số hình mỗi giây (khuyên dùng 30) |
| `rgb_reverse` / `rgb_restore` | tắt / bật | Chạy theo chiều ngược lại / Sau đó trả lại ánh sáng cũ |
| `rgb_skip` | [] | Thiết bị tham gia: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): cuộn mượt, dừng ở dòng nguyên vẹn, số dòng mỗi nấc bánh xe, chiều cao dòng, cỡ chữ |
| `qt_font` | `""` | Phông chữ – Phông cho văn bản (3.6.1) |
| `qt_font_title` | `""` | Phông chữ – Phông cho tiêu đề (3.6.1) |
| `qt_font_list` | `""` | Phông chữ – Phông cho danh sách (3.6.1) |
| `qt_font_mono` | `""` | Phông chữ – Phông cho mã và chữ số đang chạy (3.6.1) |
| `font_folders` | `[]` | Phông chữ – Thư mục riêng (3.6.1) |
| `font_web` | bật | Phông chữ – Hiện các phông miễn phí có thể tải (3.6.1) |
| `font_shuffle` | `false` | Phông chữ – Đổi phông chữ ngẫu nhiên (3.6.6) |
| `font_shuffle_every` | `1` | Phông chữ – Đổi sau mỗi (3.6.6) |
| `font_shuffle_unit` | `"days"` | Phông chữ – Đơn vị (3.6.6) |
| `font_shuffle_from` | `"program"` | Phông chữ – Từ những phông nào (3.6.6) |
| `font_shuffle_parts` | `"one"` | Phông chữ – Phần nào thay đổi (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Phông chữ – Những loại nào (3.6.6) |
| `font_shuffle_start` | `false` | Phông chữ – Cả mỗi khi khởi động chương trình (3.6.6) |
| `font_shuffle_fair` | `true` | Phông chữ – Không lặp lại trước khi tất cả đã đến lượt (3.6.6) |
| `font_shuffle_tell` | `true` | Phông chữ – Báo ngắn gọn phông chữ hiện tại (3.6.6) |
| `font_favourites` | `[]` | Phông chữ – Yêu thích (3.6.6) |
| `font_sample` | `""` | Phông chữ – Văn bản thử của bạn (3.6.6) |
| `font_sample_size` | `22` | Phông chữ – Văn bản thử của bạn (px) (3.6.6) |
| `font_sample_list` | `false` | Phông chữ – Cả trong danh sách (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): thu phóng danh sách và cả cửa sổ tính bằng phần trăm, menu kèm tên |
| `qt_zoom_snap` | `true` | Bước thu phóng bám theo dòng nguyên vẹn (khuyên dùng) (3.0.5) |
| `qt_zoom_rows` | `1` | Số dòng thêm hoặc bớt mỗi bước thu phóng (khuyên dùng 1), 1–5 (3.0.5) |
| `review_top` | 8 | Nhìn lại cả năm: Số game trong danh sách trực (3–12) (Python, 1.9.8) |
| `review_ach_runs` | bật | Nhìn lại cả năm: Tính cả lượt chạy chỉ mở khóa thành tựu (Python, 1.9.8) |
| `review_names` | bật | Nhìn lại cả năm: Hiện tên game (cả trong ảnh đã lưu) (Python, 1.9.8) |
| `review_humor` | bật | Nhìn lại cả năm: Thư giới thiệu kèm cái nháy mắt (Python, 1.9.8) |
| `review_animate` | bật | Nhìn lại cả năm: Trang và con dấu chuyển động (Python, 1.9.8) |
| `review_remind` | bật | Nhìn lại cả năm: Nhắc đến nó vào dịp năm mới (Python, 1.9.8) |
| `review_steam` | bật | Nhìn lại cả năm: Trang có số liệu của Steam Replay. Hỏi Steam về Replay của bạn khi bạn mở phần nhìn lại cả năm. Không gì trong đó được lưu. (2.6.8) |
| `review_steam_compare` | bật | Nhìn lại cả năm: Hiện số liệu của chính ứng dụng bên cạnh (2.6.8) |
| `review_steam_months` | bật | Nhìn lại cả năm: Số giờ mỗi tháng, do Steam đếm (2.6.8) |
| `review_steam_top` | 5 | Nhìn lại cả năm: Game chơi nhiều nhất, do Steam đếm (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Nhìn lại cả năm: Mở trang của chính Steam: `browser` = trong trình duyệt, `steam` = trong Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / bật | Python: Cảm giác khi trượt: `direct` = Bắt đầu ngay, kết thúc êm (khuyên dùng), `soft` = Bắt đầu và kết thúc êm / Giữ sẵn các dòng đã vẽ (cuộn mượt hơn, khuyên dùng) (1.7.2) |
| `row_numbers` | bật | Python: Đánh số các dòng của danh sách game (chỉ để định hướng khi cuộn, không sắp xếp gì) (1.7.6) |
| `test_appid` | 480 | game cho nút thử |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | bật / tắt / tắt | Hỏi trước khi chuyển / Hiện tên đăng nhập / Cho phép cả tài khoản chưa được ghi nhớ đăng nhập (khi đó Steam sẽ hỏi mật khẩu) |
| `account_after` | `none` (`same`, `last`) | Tài khoản Steam – Sau khi chuyển: `none` = Không chạy gì cả, `same` = Chạy tiếp những gì đang chạy trước đó, `last` = Chạy lại thứ đã chạy gần nhất trên tài khoản đó |
| `account_parts` | `lists, free, targets, library` | Tách riêng cho từng tài khoản: `lists` = Game đã xong, `free` = Lịch sử Free Packages, `targets` = Cài đặt thời gian chơi và thành tựu, `library` = Danh sách loại trừ và bộ lọc thư viện |
| `account_start_steam` / `account_silent` / `account_go_online` | bật / bật / bật | Sau đó khởi động lại Steam / Khởi động Steam thu nhỏ / Tắt chế độ ngoại tuyến của Steam cho tài khoản này |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | tắt / 60 / 120 / 10 | Buộc tắt Steam nếu nó không chịu đóng (bản lưu đám mây có thể chưa đầy đủ) / Số giây chờ Steam đóng / Số giây chờ đăng nhập / Số bản sao lưu cần giữ (0 = tất cả) |
| `shots_show` | `all` | Ảnh chụp màn hình: `all` = Mọi ảnh, `local` = Chỉ ảnh chưa tải lên, `uploaded` = Chỉ ảnh đã tải lên, `unlisted` = Chỉ ảnh thiếu trong danh sách của Steam |
| `shots_sort` | `newest` | Ảnh chụp màn hình – Thứ tự: `newest` = Mới nhất trước, `oldest` = Cũ nhất trước, `largest` = Lớn nhất trước, `smallest` = Nhỏ nhất trước |
| `shots_double` / `workshop_double` | `open` / `web` | Nhấp đúp: `open` = Còn lại, `folder` = Mở thư mục, `steam` = Trình quản lý ảnh chụp màn hình của Steam / `web` = Trang Workshop, `steam` = Mở trong Steam, `folder` = Mở thư mục |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / bật / tắt | Chiều rộng xem trước tính bằng pixel / Đọc khi mở trang / Hiện mọi tài khoản Steam của PC này |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / bật / bật | Xuất: `zip` = Một tệp ZIP, `folder` = Một thư mục / Đặt tên tệp theo game và ngày / Mỗi game một thư mục |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Thêm ảnh: `file` = Dùng ngày của tệp, `now` = Dùng ngày hôm nay / Chất lượng JPG tính bằng phần trăm / Cạnh dài nhất tính bằng pixel (0 = lớn đến mức Steam cho phép) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Thư mục sao lưu / Số bản sao lưu cần giữ (0 = tất cả) |
| `workshop_show` / `workshop_titles` | `all` / bật | Workshop: `all` = Mọi mục, `outdated` = Chỉ mục có bản cập nhật đang chờ, `problems` = Chỉ mục có vấn đề, `orphan` = Chỉ game chưa cài / Hỏi Steam tên và phiên bản mới nhất |
| `event_mode` | `remind` (`off`, `auto`) | Sự kiện Steam – Ứng dụng được làm gì: `off` = Không gì cả, `remind` = Chỉ nhắc tôi (không đổi gì trên Steam), `auto` = Tự lướt danh sách khám phá và nhận vật phẩm miễn phí |
| `event_queue_type` | `new` (`soon`, `releases`) | Sự kiện Steam – Danh sách khám phá nào: `new` = Mới cho bạn, `soon` = Sắp ra mắt, `releases` = Mọi game mới phát hành |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | bật / tắt / bật / bật / bật | Sự kiện Steam – Lướt danh sách khám phá khi đợt giảm giá có quà cho việc đó / Cả khi không có giảm giá (chẳng được gì) / Nhận nhãn dán miễn phí trong ngày, nếu đợt giảm giá có / Thông báo trên PC này / Thông báo trên điện thoại |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Sự kiện Steam – Số giờ giữa hai lần kiểm tra [1–48] / Không chạy trước giờ này trong ngày (0–23) [0–23] / Số lượt lướt tối đa mỗi ngày [1–10] / Nghỉ mỗi game tính bằng giây [1–60] / Báo trước ngần này ngày (0 = chỉ lúc bắt đầu) [0–14] / Cảnh báo ngần này ngày trước khi kết thúc (0 = không bao giờ) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Sự kiện Steam – Báo cho tôi về: `sale` = Bắt đầu đợt giảm giá lớn, `open` = Vật phẩm hôm nay chưa lấy, `ending` = Sắp hết giảm giá mà còn vật phẩm chưa lấy, `awards` = Steam Awards, `nextfest` = Next Fest với demo miễn phí, `fest` = Lễ hội theo chủ đề |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | bật / bật / bật / bật / bật | Game miễn phí ở các cửa hàng khác – Tìm game miễn phí ở các cửa hàng khác / Xem lại ngay sau khi một game đã báo trước bắt đầu / Hiện cả game đã báo trước / Thông báo trên PC này / Thông báo trên điện thoại |
| `gw_stores` | `epic, gog, prime` | Game miễn phí ở các cửa hàng khác – Cửa hàng: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Game miễn phí ở các cửa hàng khác – Báo cho tôi về: `new` = game miễn phí mới, `ending` = ưu đãi sắp hết, `next` = game đã báo trước |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Game miễn phí ở các cửa hàng khác – Xem mỗi (giờ) [1–168] / "Sắp hết" tính từ (số giờ trước khi kết thúc) [1–72] |
| `gw_prime_days` | 34 | Game miễn phí ở các cửa hàng khác – Giữ game Prime trong danh sách (ngày) [7–120]. Amazon chỉ nêu ngày một game bắt đầu, không bao giờ nêu ngày hết. Sau ngần này ngày, game rời danh sách; có thể nó vẫn còn nhận được. |
| `gw_extras` / `gw_hide_done` | tắt / tắt | Game miễn phí ở các cửa hàng khác – Hiện cả nội dung bổ sung miễn phí (DLC) / Ẩn game tôi đã có |
| `gw_country` | – | Game miễn phí ở các cửa hàng khác – Quốc gia cửa hàng. Hai chữ cái, quyết định loại tiền (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | bật / bật / bật / bật | Lịch phát hành – Theo dõi ngày phát hành của danh sách ước / Xem lại ngay sau giờ phát hành dự kiến / Thông báo trên PC này / Thông báo trên điện thoại |
| `cal_tell` | `soon, out, moved, dated` | Lịch phát hành – Báo cho tôi về: `soon` = Sắp ra mắt, `out` = Đã ra mắt, `moved` = Ngày bị dời, `dated` = Ngày được công bố |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Lịch phát hành – Nhắc tôi trước ngần này ngày [1–60] / Nhắc thêm, số ngày trước đó (0 = không) [0–180] / Không nhắc trước (giờ) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | bật / bật / bật / bật | Lịch phát hành – Cả DLC, nhạc nền và phần mềm / Cả các bản phát hành Truy cập sớm / Cả game chỉ có tháng, quý hoặc năm / Cả game chưa có ngày nào |
| `cal_hours` / `cal_past_days` | 12 / 30 | Lịch phát hành – Xem mỗi (giờ) [1–168] / Giữ game đã ra mắt trong danh sách (ngày) [0–365] |
| `cal_view` | `month` | Lịch phát hành – Lịch mở ra ở dạng: `month` = Tháng, `list` = Danh sách |
| `cal_week` | `auto` | Lịch phát hành – Tuần bắt đầu vào: `auto` = Như trong hệ thống, `monday` = Thứ Hai, `sunday` = Chủ Nhật |
| `gn_on` | bật | Tin tức về game của bạn – Thu thập tin về game của tôi (3.2.4) |
| `gn_games` | `all` | Tin tức về game của bạn – Xem: `all` = mọi game trong thư viện / `played` = game tôi đã chơi / `recent` = game trong hai tuần vừa qua (3.2.4) |
| `gn_notify` | `star` | Tin tức về game của bạn – Báo cho tôi tin về: `off` = không có game / `star` = game có sao / `recent` = game trong hai tuần vừa qua và game có sao / `played` = mọi game tôi đã chơi / `all` = mọi game (3.2.4) |
| `gn_tell` | `patch, news` | Tin tức về game của bạn – Báo cho tôi về: `patch` = Ghi chú bản vá / `news` = Tin tức / `press` = Báo chí (3.2.4) |
| `gn_hours_recent` | 6 | Tin tức về game của bạn – Game có sao và game trong hai tuần vừa qua: mỗi (giờ) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Tin tức về game của bạn – Các game khác tôi đã chơi: mỗi (giờ) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Tin tức về game của bạn – Toàn bộ phần còn lại: mỗi (giờ) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Tin tức về game của bạn – Số câu hỏi tối đa tới Steam mỗi giờ [10–1200] (3.2.4) |
| `gn_pause` | 2 | Tin tức về game của bạn – Nghỉ giữa hai câu hỏi (giây) [1–60] (3.2.4) |
| `gn_each` | 5 | Tin tức về game của bạn – Số bài mới nhất mỗi game [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Tin tức về game của bạn – Bài đăng rời danh sách sau (ngày) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Tin tức về game của bạn – Gom tin vào một thông báo (phút, 0 = ngay lập tức) [0–1440] (3.2.4) |
| `gn_press` | tắt | Tin tức về game của bạn – Cả bài báo của giới báo chí (3.2.4) |
| `gn_guess` | bật | Tin tức về game của bạn – Tiêu đề kiểu "Update 1.2" được tính là ghi chú bản vá, kể cả khi Steam không đánh dấu (3.2.4) |
| `gn_translate` | bật | Tin tức về game của bạn – Hiện bản dịch nếu có (3.2.4) |
| `gn_open_reads` | bật | Tin tức về game của bạn – Mở bài đăng là đánh dấu đã đọc (3.2.4) |
| `gn_unread` | tắt | Tin tức về game của bạn – Khi mở chỉ hiện bài chưa đọc (3.2.4) |
| `gn_view` | `all` | Tin tức về game của bạn – Hiện trước: `all` = Tất cả / `patch` = Ghi chú bản vá / `news` = Tin tức / `press` = Báo chí (3.2.4) |
| `gn_desktop` | bật | Tin tức về game của bạn – Thông báo trên PC này (3.2.4) |
| `gn_phone` | bật | Tin tức về game của bạn – Thông báo trên điện thoại (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | bật / bật / bật | Dây bẫy – Theo dõi thời gian chơi (khuyên dùng) / Báo cho tôi khi Steam không cộng thời gian chơi / Báo cho tôi khi ứng dụng và Steam cho số giờ khác nhau |
| `tripwire_minutes` | 120 | Dây bẫy – Số phút không có thời gian chơi mới trước khi báo động (30–1440, khuyên dùng 120) |
| `tripwire_diff_hours` | 3 | Dây bẫy – Chênh lệch cho phép tính bằng giờ (0.5–100, khuyên dùng 3) |
| `tripwire_check_minutes` | 10 | Dây bẫy – Hỏi Steam mỗi … phút (5–120, khuyên dùng 10) |
| `tripwire_confirm` | 3 | Dây bẫy – Số lần kiểm tra liên tiếp trước khi báo động (1–20, khuyên dùng 3) |
| `tripwire_repeat_hours` | 24 | Dây bẫy – Nhắc tôi về cùng một vấn đề sau … giờ (0 = không bao giờ, khuyên dùng 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | bật / bật / bật / bật | Dây bẫy – Học xem Steam thường báo muộn bao lâu, và chờ lâu hơn nếu cần (khuyên dùng) / Báo cả khi mọi thứ ổn trở lại / Thông báo trên PC này / Thông báo trên điện thoại |
| `tripwire_restart` | bật | Dây bẫy – Kết thúc và chạy lại game mà Steam không còn đếm (2.8.6) |
| `tripwire_catch_up` | bật | Dây bẫy – Bù phần thời gian còn thiếu ở Steam (2.8.6) |
| `tripwire_tries` | 2 | Dây bẫy – Số lần thử mỗi game trước khi ứng dụng bỏ cuộc (2.8.6) |
| `tripwire_done_minutes` | 30 | Dây bẫy – Game đã xong: độ lệch cho phép tính bằng phút (2.8.6) |
| `tripwire_ignore` | trống | Dây bẫy – Không bao giờ kiểm tra các game này (AppID, cách nhau bằng dấu phẩy) |
| `dice_state` | `any` | Hôm nay chơi gì đây? – Game nào (2.8.0): `any` = tất cả, `new` = chưa chơi thật sự, `started` = đã bắt đầu, `forgotten` = bị lãng quên |
| `dice_players` | `any` | Hôm nay chơi gì đây? – Ai chơi: `any` = không quan trọng, `solo` = một mình, `coop` = cùng nhau (co-op), `couch` = chung một ghế sofa, `multi` = nhiều người chơi |
| `dice_installed` / `dice_genres` | `any` / `[]` | Hôm nay chơi gì đây? – Đã cài: `any`, `yes`, `no` / Thể loại |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Hôm nay chơi gì đây? – Phá đảo trong tối đa … giờ [0–500] / Phá đảo trong ít nhất … giờ [0–500] / Ít nhất … % đánh giá tích cực [0–100]; 0 = không quan trọng |
| `dice_count` | 1 | Hôm nay chơi gì đây? – Số game mỗi lần gieo [1–6] |
| `dice_weight` | `equal` | Hôm nay chơi gì đây? – Dễ trúng hơn: `equal` = như nhau, `new` = hầu như chưa chơi, `reviews` = được đánh giá tốt, `short` = phá đảo nhanh, `forgotten` = lâu không đụng tới |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Hôm nay chơi gì đây? – “Chưa chơi thật sự” là đến … giờ [0–100] / “Bị lãng quên” sau … ngày không chơi [1–3650] / Không lặp lại … gợi ý gần nhất [0–500] |
| `dice_real` / `dice_free` / `dice_family` | bật / bật / bật | Hôm nay chơi gì đây? – Chỉ tính chơi thật: trừ đi thời gian ứng dụng này đã treo / Cả game miễn phí / Cả game của gia đình Steam |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | tắt / tắt / tắt / tắt / tắt / bật | Hôm nay chơi gì đây? – Cả chương trình / Cả công cụ / Cả demo / Cả nhạc nền và nội dung phụ khác / Cả game còn thiếu thông tin / Cho xúc xắc lăn |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Máy tính đuổi kịp – Giờ mỗi ngày của tôi (3.0.8): `nonstop` = suốt ngày đêm, `weeks` = như hai tuần vừa qua, `own` = số tự đặt [1–24] |
| `chase_lead` | 1 | Máy tính đuổi kịp – Hơn chừng này giờ thì tính là đã vượt |
| `chase_still` / `chase_same` / `chase_nonstop` | bật / bật / bật | Máy tính đuổi kịp – Hiện các trường hợp này: Nếu họ dừng / Nếu họ cứ như trước giờ / Nếu họ chạy 24/7 |
| `chase_sort` | `hours` | Máy tính đuổi kịp – Thứ tự: `hours` = nhiều giờ nhất trước, `soon` = vượt sớm nhất trước |
| `chase_refresh_hours` | 12 | Máy tính đuổi kịp – Đọc lại các hồ sơ công khai sau … giờ (0 = chỉ bằng nút) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Máy tính đuổi kịp – Tìm game (AppID) / Người chơi |
| `dice_conds` / `dice_match` | `[]` / `all` | Hôm nay chơi gì đây? – Điều kiện riêng / Game phù hợp nếu đáp ứng: `all` = mọi điều kiện, `any` = ít nhất một điều kiện |
| `dice_never` / `dice_last` | `[]` / `[]` | Hôm nay chơi gì đây? – Không bao giờ gợi ý (AppID) / Không lặp lại … gợi ý gần nhất (AppID) |
| `awake_on` | bật | Giấc ngủ của PC – Giữ PC thức khi có gì đó đang chạy (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Giấc ngủ của PC – Giữ thức cho: `playtime` = Thời gian chơi, `achievements` = Thành tựu, `free` = Free Packages, `cards` = Gom thẻ |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | tắt / bật / tắt / tắt | Giấc ngủ của PC – Giữ cả màn hình sáng / Cả khi có gì đó chỉ đang chờ (tự chơi game, lịch hẹn, internet, Steam) / Cả khi chỉ đang chờ game mới / Cả khi dùng pin |
| `awake_battery_min` | 30 | Giấc ngủ của PC – Khi dùng pin chỉ đến mức (phần trăm) [5–100] |
| `inv_on` | tắt | Vô hình với bạn bè – Ẩn tôi với bạn bè khi đang treo game (3.2.9) |
| `inv_status` | `invisible` | Vô hình với bạn bè – Trạng thái khi treo game: `invisible` = Vô hình, trò chuyện vẫn hoạt động (khuyên dùng) / `offline` = Ngoại tuyến, không trò chuyện (3.2.9) |
| `inv_after` | `before` | Vô hình với bạn bè – Trạng thái sau đó: `before` = Như trước (khuyên dùng) / `online` = Trực tuyến / `away` = Vắng mặt / `busy` = Bận / `nothing` = Tiếp tục ẩn (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Vô hình với bạn bè – Ẩn tôi trong lúc: `playtime` = Thời gian chơi / `achievements` = Thành tựu / `cards` = Gom thẻ (3.2.9) |
| `inv_paused` | bật | Vô hình với bạn bè – Tiếp tục ẩn khi game tạm dừng (3.2.9) |
| `inv_own` | tắt | Vô hình với bạn bè – Hiện tôi khi tôi tự chơi game (3.2.9) |
| `inv_delay` | 60 | Vô hình với bạn bè – Hiện lại sau game cuối cùng (giây) [0–3600] (3.2.9) |
| `inv_respect` | bật | Vô hình với bạn bè – Để yên trạng thái của tôi nếu tôi đã đổi nó trong lúc đó (3.2.9) |
| `inv_strict` | tắt | Vô hình với bạn bè – Chỉ chạy game khi tôi đã được ẩn (3.2.9) |
| `inv_window` | tắt | Vô hình với bạn bè – Chỉ vào những giờ nhất định (3.2.9) |
| `inv_from` | 8 | Vô hình với bạn bè – Từ (giờ) [0–23] (3.2.9) |
| `inv_to` | 18 | Vô hình với bạn bè – Đến (giờ) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Vô hình với bạn bè – Thông báo trên PC và điện thoại: `trouble` = Chỉ khi có trục trặc / `all` = Mỗi lần / `none` = Không bao giờ (3.2.9) |
| `after_action` | `none` | Giấc ngủ của PC – Khi mọi thứ đã xong: `none` = Vẫn bật, `sleep` = Ngủ, `hibernate` = Ngủ đông, `shutdown` = Tắt máy |
| `after_parts` | `playtime, achievements, free, cards` | Giấc ngủ của PC – Những thứ này phải xong |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Giấc ngủ của PC – Không ai chạm chuột và bàn phím trong (phút, 0 = không xem) [0–240] / Đếm ngược để kịp hủy (giây) [30–3600] / "Để sau" chờ (phút) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | tắt / bật / tắt | Giấc ngủ của PC – Hết khung giờ của lịch hẹn cũng tính là xong / Chờ khi chương trình khác giữ PC thức (phim, tải xuống) / Lần nào cũng vậy (nếu không thì chỉ một lần, sau đó PC lại vẫn bật) |
| `after_window` / `after_from` / `after_to` | tắt / 22 / 7 | Giấc ngủ của PC – Chỉ vào những giờ nhất định / Từ (giờ) / Đến (giờ) |
| `after_desktop` / `after_phone` | bật / bật | Giấc ngủ của PC – Thông báo trên PC này / Thông báo trên điện thoại |
| `cost_on` | bật | Chi phí tiền điện – Hiện chi phí tiền điện (3.0.9) |
| `cost_watts` | 60 | Chi phí tiền điện – Mức tiêu thụ của PC khi treo game (watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Chi phí tiền điện – Giá mỗi kWh [0–10000] / Loại tiền (3.0.9) |
| `cost_anyway` | `never` | Chi phí tiền điện – PC đằng nào cũng bật chứ?: `never` = Không, nó chỉ chạy để treo game, `hours` = Có, vào những giờ nhất định, `always` = Có, luôn luôn (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Chi phí tiền điện – Đằng nào cũng bật từ (giờ) / Đằng nào cũng bật đến (giờ) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Chi phí tiền điện – Vào các ngày này: `0` = T2, `1` = T3, `2` = T4, `3` = T5, `4` = T6, `5` = T7, `6` = CN (3.0.9) |
| `cost_extra_watts` | 5 | Chi phí tiền điện – Mức điện thêm của việc treo khi PC đằng nào cũng bật (watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Chi phí tiền điện – Những gì được tính: `playtime` = Thời gian chơi, `achievements` = Thành tựu (3.0.9) |
| `cost_main` | `month` | Chi phí tiền điện – Con số lớn: `today` = Hôm nay, `week` = 7 ngày qua, `month` = Tháng này, `year` = Năm nay, `all` = Toàn bộ đã ghi (3.0.9) |
| `cost_night` | tắt | Chi phí tiền điện – Giá thứ hai vào giờ nhất định (giá đêm) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Chi phí tiền điện – Giá thứ hai mỗi kWh [0–10000] / Giá thứ hai từ (giờ) / Giá thứ hai đến (giờ) (3.0.9) |
| `net_watch` | bật | Mất internet – Nhận ra khi internet bị mất (khuyên dùng) (2.5.1) |
| `net_check_minutes` | 1 | Mất internet – Kiểm tra mỗi … phút xem có internet không (1–60, khuyên dùng 1) (2.5.1) |
| `net_compare` | bật | Mất internet – So với Steam sau đó (khuyên dùng) (2.5.1) |
| `net_compare_minutes` | 120 | Mất internet – Cho Steam ngần này phút để báo lại (30–720, khuyên dùng 120) (2.5.1) |
| `net_catch_up` | bật | Mất internet – Bù thời gian chơi và thành tựu còn thiếu (khuyên dùng) (2.5.1) |
| `net_min_minutes` | 2 | Mất internet – Chỉ báo những lần mất mạng từ ngần này phút (0–120, khuyên dùng 2) (2.5.1) |
| `net_note_back` | bật | Mất internet – Báo cho tôi khi internet trở lại (khuyên dùng) (2.5.1) |
| `net_note_result` | bật | Mất internet – Báo cho tôi việc so sánh tìm thấy gì (khuyên dùng) (2.5.1) |
| `net_board` | bật | Mất internet – Hiện kết quả một lần thành tấm bảng trong ứng dụng điện thoại (khuyên dùng) (2.5.1) |
| `net_desktop` | bật | Mất internet – Thông báo trên PC này (2.5.1) |
| `net_phone` | bật | Mất internet – Thông báo trên điện thoại (2.5.1) |
| `net_keep` | bật | Mất internet – Giữ lịch sử các lần mất internet. Mỗi lần mất mạng được ghi vào cơ sở dữ liệu bộ nhớ đệm của PC này kèm lúc bắt đầu, lúc kết thúc và độ dài, và kèm những gì việc so sánh với Steam đã tìm thấy. PC và điện thoại cho xem dưới "Internet và địa chỉ IP". (2.8.5) |
| `net_keep_days` | 365 | Mất internet – Giữ các lần mất mạng trong (ngày). 0 = mãi mãi. Giữ tối đa 5.000 lần mới nhất. (2.8.5) |
| `net_keep_short` | bật | Mất internet – Cũng ghi lại những lần mất mạng ngắn không có thông báo (2.8.5) |
| `net_public_ip` | bật | Mất internet – Tra địa chỉ trên internet. Hỏi Cloudflare xem PC này đến từ địa chỉ nào, và chỉ trong lúc có người xem phần tổng quan trên PC hoặc điện thoại. Không gửi gì khác. (2.8.5) |

## Thư viện
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | bật | cái gì được tính là thư viện |
| `include_demos` | tắt | Demo. Tắt: không demo nào nhận giờ chơi, dù được khởi động bằng cách nào. Chính Steam cho biết đâu là demo, không phải cái tên. (4.0.6) |
| `include_unclear` | tắt | Mục mà Steam không phân loại. Steam không cho biết đây có phải demo không. Khi tùy chọn này tắt, chúng không nhận giờ chơi. (4.0.6) |
| `extra_appids` | trống | AppID tự thêm bằng tay |
| `excluded` | game có chống gian lận | không bao giờ được chạy |
| `hidden_games` | `[]` | Game đã ẩn (AppID) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Ẩn trong: `library` = Thời gian chơi và thành tựu, `tools` = Thống kê, báo cáo và công cụ, `files` = Bản lưu, ảnh chụp màn hình và Workshop, `phone` = Ứng dụng điện thoại, giọng nói và AI (3.2.2) |
| `hide_running` | tắt | Hiện game đã ẩn trong lúc nó đang chạy (3.2.2) |
| `hide_alone` | tắt | Không treo game đã ẩn và không mở khóa thành tựu của chúng (3.2.2) |
| `hide_sums` | bật | Tính game đã ẩn vào tổng số và tiến độ (3.2.2) |
| `hide_note` | bật | Hiện bên dưới danh sách có bao nhiêu game bị ẩn (3.2.2) |
| `auto_refresh_minutes` | 3 | tải lại thư viện khi đang chạy, 0 = tắt |
| `watch_for_new_games` | bật | chờ sẵn thay vì kết thúc |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | bật / bật / bật | Ảnh game – Hiện ảnh trong danh sách thư viện / Hỏi Steam ảnh của các game mới hơn / Lấp chỗ trống từ SteamGridDB (1.6.8) |
| `sgdb_key` | trống | Khóa SteamGridDB. Miễn phí: đăng nhập ở đó bằng Steam và chép khóa từ trang API. Nó được lưu ở dạng mã hóa. |
| `pic_sgdb_style` | `any` | Phong cách ảnh SteamGridDB: `any` = Được đánh giá cao nhất, phong cách nào cũng được, `alternate` = Tranh khác, `blurred` = Nền mờ, `white_logo` = Logo trắng, `material` = Phẳng và đơn giản, `no_logo` = Không có logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | tắt / tắt | Cho phép ảnh hài / Cho phép ảnh được đánh dấu người lớn |
| `pic_retry_days` | 14 | Tìm lại các ảnh còn thiếu sau (ngày), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | bật / bật / 256 | Python: Đọc mọi ảnh đã lưu vào bộ nhớ sau khi khởi động (khuyên dùng) / Lặng lẽ lấy ảnh còn thiếu của cả thư viện từ Steam (khuyên dùng) / Bộ nhớ cho ảnh (MB, khuyên dùng 256), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | bật | Hiện ảnh cả trong Tìm kiếm cửa hàng và Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | tắt / tắt | Ảnh của toàn bộ cửa hàng Steam / Bạn đã tạm dừng (1.7.4) |
| `spic_scope` | `store` | Những ảnh nào: `store` = Toàn bộ cửa hàng (thư viện và danh sách ước trước), `library` = Chỉ thư viện của tôi, `wishlist` = Chỉ danh sách ước của tôi (1.7.4) |
| `spic_size` | `normal` | Kích thước ảnh: `small` = Nhỏ, 231 x 87 (khoảng 12 KB mỗi ảnh), `normal` = Bình thường, 460 x 215 (khoảng 42 KB mỗi ảnh, khuyên dùng), `large` = Lớn, 920 x 430 (khoảng 95 KB mỗi ảnh) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | bật / bật / bật / bật / bật / bật | Ảnh của game / Ảnh của DLC / Ảnh của bản demo / Ảnh của phần mềm / Mọi thứ khác (nhạc nền, video, mod, phần cứng) / Cả những gì chưa ra mắt (1.7.4) |
| `spic_min_reviews` | 0 | Chỉ game có ít nhất ngần này đánh giá (0 = tất cả) (1.7.4) |
| `spic_folder` | "" | Các ảnh này được giữ ở đâu (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Chỗ tối đa cho các ảnh này (GB, 0 = không giới hạn) / Luôn để trống ngần này trên ổ đĩa (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Số ảnh cùng lúc (khuyên dùng 6) / Số ảnh tối đa mỗi giây (khuyên dùng 20, đỡ cho máy chủ của Steam) / Giới hạn tốc độ (Mbit/s, 0 = không) (1.7.4) |
| `spic_when` | `always` | Tải khi nào: `always` = Luôn luôn, ở chế độ nền (khuyên dùng), `idle` = Chỉ khi ứng dụng không làm gì khác, `window` = Chỉ vào những giờ nhất định (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Từ (giờ, 0–23) / Đến (giờ, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | bật / 90 | Tạm dừng khi tôi đang chơi (khuyên dùng) / Tìm ảnh đã thay đổi sau (ngày, 0 = không bao giờ) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | bật / bật / bật / bật / bật | Gia đình Steam (game mượn) (1.6.9) – Đọc gia đình Steam / Gia đình (mượn) / Liệt kê cả game mượn được mà tôi chưa từng chơi / Hiện cột "Chủ sở hữu" trong thư viện / Đọc ai đã chơi game nào và khi nào |
| `family_idle` / `family_achievements` | tắt / tắt | Treo game mượn (thời gian chơi) / Mở khóa thành tựu trong game mượn |
| `family_quiet_days` | 14 | Để yên một game nếu người khác đã chơi nó trong … ngày qua (0 = tắt) [0–365] |
| `family_min_copies` | 1 | Chỉ game mà gia đình có ít nhất … bản [1–6] |
| `family_max_parallel` | 0 | Số game mượn cùng lúc (0 = không có giới hạn riêng) [0–32] |
| `family_guard_own_days` | 0 | Cũng để yên game tôi chia sẻ nếu người khác đã chơi chúng trong … ngày qua (0 = tắt) [0–365] |
| `family_skip_members` | trống | Không bao giờ treo game của những người này (Tên hoặc SteamID64, cách nhau bằng dấu phẩy) |
| `family_refresh_hours` | 24 | Hỏi lại Steam sau … giờ [1–720] |

## Thời gian chơi
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `skip_above_hours` | 100 | thời gian chơi mục tiêu, 0 = không có mục tiêu |
| `hours_per_game` | 12 | giới hạn trên mỗi lượt chạy, 0 = không có |
| `max_parallel` | 30 | game cùng lúc (1–32) |
| `slot_share` | tắt | Dùng chỗ thành tựu còn trống cho thời gian chơi |
| `slot_share_total` | 32 | Số chỗ cho cả hai chế độ cộng lại (1–32) |
| `slot_share_pick` | `most_left` | Game nào nhường chỗ: `most_left` = Xa mục tiêu nhất / `least_left` = Gần mục tiêu nhất / `newest` = Bắt đầu sau cùng / `longest_run` = Chạy lâu nhất |
| `slot_share_same_game` | bật | Nếu game đang chờ cũng đang được treo, nó dùng chỗ của chính nó |
| `playlist_active` | `""` | Chạy gì (2.0.8): `""` = Cả thư viện / `@paid` = Chỉ game trả phí / `@free` = Chỉ game miễn phí / `@free_first` = Game miễn phí trước, rồi game trả phí / `@paid_first` = Game trả phí trước, rồi game miễn phí / `@touch` = Chơi mỗi game vài phút (3.0.3) / `id` = Playlist |
| `playlists` | `[]` | Playlist: `name`, `games` (≤ 32), `goal` = `endless` (đến khi bạn dừng) / `total` (đến khi mỗi game có X h) / `each` (X h mỗi game, rồi dừng) / `app` (mục tiêu trong cài đặt), `hours`, `parallel` (Số game cùng lúc (0 = tự động)), `order` = `list` (như trong danh sách này) / `app` (như đã chọn phía trên thư viện), `excluded` (Chạy cả game trong danh sách loại trừ) |
| `playlist_paid` | `goal: app` | Chỉ game trả phí: `goal`, `hours`, `parallel`, `unsold` (Cả game Steam không còn bán (chưa rõ giá)) |
| `playlist_split` | `goal: app` | Game miễn phí trước, rồi game trả phí / Game trả phí trước, rồi game miễn phí / Chỉ game miễn phí: `goal`, `hours`, `parallel`, `fill` (Cho bảng dưới dùng những chỗ bảng trên để trống), `unknown` (Game không có giá), `family` (Game mượn từ gia đình) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Chơi mỗi game vài phút: Số phút mỗi game, 1–600 (3.0.3) |
| `touch_games` | `all` | Game nào: `all` = Mọi game chung với nhau / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Số phút thêm, 0–30. Steam đếm phút tròn và hơi muộn. Với một chút dự trữ thì chắc chắn đạt mục tiêu. (3.0.3) |
| `touch_parallel` | `0` | Chơi mỗi game vài phút: Số game cùng lúc (0 = tự động), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Khi bạn lưu trong lúc game đang chạy: `all` = Dừng mọi game rồi chạy lại / `needed` = Chỉ chạy lại game có thời gian thay đổi. Cho các cài đặt có nút Lưu. Thời gian game đã chạy thì đằng nào cũng được tính. (3.1.6) |
| `plan_active` | `""` | Kế hoạch nào chạy: `id` (3.1.7) |
| `plans` | `[]` | Một kế hoạch gồm các khối chạy lần lượt. Mỗi khối nói rõ game nào, bao lâu và theo thứ tự nào. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Danh sách đầu tiên của trang: `all` = Tất cả / `open` = Còn lại / `done` = Xong / `skipped` = Bỏ qua (3.0.3) |
| `list_start_when` | `switch` | Khi nào chọn nó: `switch` = Mỗi lần bạn chuyển sang một trang / `start` = Chỉ khi khởi động chương trình, sau đó mỗi trang nhớ danh sách của mình (3.0.3) |
| `list_start_playtime` | `""` | Danh sách đầu tiên của trang – Thời gian chơi: `""` = Như mọi trang (3.0.3) |
| `list_start_achievements` | `""` | Danh sách đầu tiên của trang – Thành tựu: `""` = Như mọi trang / `checked` = Đã kiểm tra (3.0.3) |
| `list_start_free` | `""` | Danh sách đầu tiên của trang – Free Packages: `""` = Như mọi trang (3.0.3) |
| `slot_share_resume` | `first` | Game tạm dừng chạy tiếp: `first` = trước tiên, trước mọi game khác / `queue` = theo thứ tự bình thường |
| `slot_share_batch` | 1 | Nhường chỗ khi có ngần này game đang chờ |
| `slot_share_wait_minutes` | 60 | … hoặc sau ngần này phút chờ (0 = không bao giờ) |
| `slot_share_keep_minutes` | 5 | Không tạm dừng game sẽ xong trong vòng (phút) |
| `slot_share_min_run_minutes` | 0 | Cho mỗi game chạy ít nhất (phút) |
| `slot_share_return_seconds` | 30 | Trả lại chỗ sau (giây) |
| `slot_share_slow_minutes` | 30 | Mở khóa bị coi là chậm từ (phút mỗi game) |
| `slot_share_slow_max` | 0 | Số lượt mở khóa chậm cùng lúc (0 = không có giới hạn riêng) |
| `playtime_order` | `least_left` | thứ tự |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / trống | mục tiêu giá mỗi giờ |
| `paid_on` | tắt | Giá đã trả – Tự đọc lịch sử mua hàng (3.3.0) |
| `paid_days` | 1 | Giá đã trả – Đọc lại sau số ngày [1–30] (3.3.0) |
| `paid_else` | `regular` | Giá đã trả – Game không rõ lần mua: `regular` = Dùng giá Steam bình thường / `current` = Dùng giá Steam hôm nay / `none` = Bỏ ra (3.3.0) |
| `paid_split` | `price` | Giá đã trả – Nhiều game trong một lần mua: `price` = Chia theo giá bình thường / `even` = Chia đều (3.3.0) |
| `paid_dlc` | tắt | Giá đã trả – Cộng DLC và nhạc nền vào giá của game đi kèm (3.3.0) |
| `paid_gifts` | bật | Giá đã trả – Tính quà cho người khác là đã chi (3.3.0) |
| `paid_ingame` | bật | Giá đã trả – Tính các lần mua trong game là đã chi (3.3.0) |
| `paid_guard` | bật | Giá đã trả – Bảo vệ hoàn tiền tính từ ngày mua thật (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Giá đã trả – Báo cho tôi về: `deadline` = Sắp hết thời hạn hoàn tiền / `cheaper` = Một game tôi còn trả lại được đã rẻ hơn (3.3.0) |
| `paid_tell_days` | 2 | Giá đã trả – Báo trước hạn chót số ngày [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Giá đã trả – Báo cho tôi khi rẻ hơn từ ngần này phần trăm [1–90] (3.3.0) |
| `paid_desktop` | bật | Giá đã trả – Thông báo trên PC này (3.3.0) |
| `paid_phone` | bật | Giá đã trả – Thông báo trên điện thoại (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | thời gian phá đảo làm mục tiêu (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | truy cập IGDB, cột trong thư viện, số ngày đến khi hỏi lại IGDB (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | bật / 14 / 2.0 | bảo vệ hoàn tiền |
| `licence_check` / `licence_retry_days` | bật / 7 | Bỏ ra những game không có giấy phép / Hỏi lại Steam sau (ngày) [1–365] (1.7.5) |
| `dlc_check` | bật | Bỏ qua thành tựu của DLC không có trong tài khoản (2.4.5) |
| `dlc_archived` | bật | Bỏ qua cả thành tựu đã lưu trữ (2.4.5) |
| `dlc_button` | bật | Hiện "DLC còn thiếu" phía trên danh sách (2.4.5) |
| `dlc_prices` | bật | Tra giá các DLC còn thiếu (2.4.5) |
| `dlc_retry_days` | 7 | Kiểm tra lại các game như vậy sau (ngày) (2.4.5) |
| `dlc_click_minutes` | 10 | Kiểm tra lại sau khi một DLC được mở trong Steam (phút) (2.4.5) |
| `dlc_price_hours` | 24 | Giữ giá DLC còn thiếu trong (giờ) (2.4.5) |
| `achs_on` | bật | Trang "Bộ" trong cửa sổ thành tựu (2.5.9) |
| `achs_run` | bật | Chạy tự động tuân theo mục tiêu (2.5.9) |
| `achs_goal` | 100 | Mục tiêu mỗi bộ (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Mục tiêu mỗi bộ DLC (%) (2.5.9) |
| `achs_pick` | phổ biến | Cái nào trước khi dưới 100%: `common` = Phổ biến nhất trước (khuyên dùng), `rare` = Hiếm nhất trước, `order` = Theo thứ tự trong game, `random` = Ngẫu nhiên (2.5.9) |
| `achs_sort` | steam | Thứ tự các bộ: `steam` = Như trên Steam, `name` = Theo tên, `least` = Tiến độ thấp nhất trước, `most` = Tiến độ cao nhất trước, `size` = Bộ lớn nhất trước (2.5.9) |
| `achs_show` | tất cả | Bộ hiện đầu tiên: `all` = Mọi bộ, `open` = Còn phải làm, `done` = Đã đạt mục tiêu, `closed` = Ngoài tầm với (2.5.9) |
| `achs_single` | bật | Cả game chỉ có một bộ (2.5.9) |
| `achs_column` | bật | Cột "Bộ" trong danh sách thành tựu (2.5.9) |
| `achs_english` | tắt | Tên các bộ bằng tiếng Anh (2.5.9) |
| `pause_when_playing` / `pause_ignore` | bật / trống | tạm dừng khi bạn chơi |
| `limit_watch` | bật | Báo cho tôi khi tôi tự mở một game mà mọi chỗ của Steam đã đầy (1.9.9) |
| `limit_watch_action` | `room` | Khi đó sẽ làm gì: `tell` = Chỉ báo cho tôi / `room` = Báo cho tôi, và một game đang treo nhường chỗ |
| `limit_watch_pick` | `most_left` | Game nào nhường chỗ: `most_left` = Xa mục tiêu nhất / `least_left` = Gần mục tiêu nhất / `newest` = Bắt đầu sau cùng / `longest_run` = Chạy lâu nhất |
| `limit_watch_total` | 32 | Coi là đầy khi vượt quá số game này (1–32) |
| `limit_watch_seconds` | 5 | Kiểm tra mỗi (giây) |
| `limit_watch_after_seconds` | 0 | Chỉ khi game của tôi đã chạy được (giây) |
| `limit_watch_repeat_minutes` | 0 | Nhắc lại mỗi (phút, 0 = một lần mỗi game) |
| `limit_watch_desktop` | bật | Thông báo trên PC này |
| `limit_watch_phone` | bật | Thông báo trong ứng dụng điện thoại |
| `limit_watch_room_default` | bật | Việc chuyển một lần sang `room` (2.1.7) đã xong |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | bật / `pause` (`notify`) / `playtime, achievements, cards` | Chơi trên thiết bị khác |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Số giây giữa hai lần kiểm tra / Số phút chờ sau khi game kết thúc / Tiếp tục sau ngần này phút không có câu trả lời (0 = cứ chờ) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | bật / bật / tắt / trống | Hỏi các thiết bị Steam tôi đã đăng nhập (đăng nhập Steam) / Hỏi hồ sơ Steam (khóa Web API) / Tính cả game ngoài Steam (chỉ danh sách thiết bị) / Thiết bị không tính |
| `rank_card` | bật | Hiện thợ săn hạng ở trang thống kê (1.9.5) |
| `rank_cards_first` | bật | Hiện các thẻ số phía trên thợ săn hạng (3.0.1) |
| `rank_view` | `all` | Đếm ngược và mốc cho: `all` = Tất cả / `paid` = Chỉ game trả phí / `known` = Steam tính (2.4.9) |
| `rank_table` | bật | Hiện bảng "tất cả / chỉ game trả phí" (2.4.9) |
| `rank_goal_mode` | `list` | Các mốc: `list` = từ một danh sách / `step` = cứ mỗi vài giờ một mốc |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Danh sách các mốc. Cách nhau bằng dấu chấm phẩy, viết 50k cũng được. Thêm một cái tên là thành đối thủ: Bạn = 40k. Đối thủ được tính trong cả hai chế độ. |
| `rank_step_hours` | 2000 | Một mốc mỗi … giờ |
| `rank_step_rows` | 5 | Hiện bao nhiêu mốc |
| `rank_far_goal` | 100000 | Mục tiêu thứ hai bên cạnh, tính bằng giờ (0–100000000). Một mốc xa với đếm ngược riêng, bên cạnh mốc của bước kế tiếp. 0 tắt nó đi; khi đã đạt, nó biến mất. |
| `rank_stripes` | `rows` | Tô nền danh sách hạng và mốc: `rows` = cách một dòng / `columns` = cách một cột / `both` = dòng và cột / `off` = hoàn toàn không (3.0.1) |
| `rank_clock` | `seconds` | Đếm ngược: `seconds` = chính xác đến giây / `minutes` = chính xác đến phút / `days` = theo ngày |
| `rank_titles` | bật | Hiện danh hiệu của tôi |
| `rank_decimals` | 3 | Số chữ số thập phân của tổng thời gian chơi (0–20). Dành cho con số lớn ở trang thống kê và trong ứng dụng điện thoại; các thẻ nhỏ vẫn ngắn. Bản thân Steam chỉ đếm phút, chương trình đếm trực tiếp mọi thứ nhỏ hơn. Đồng hồ của nó dừng ở nano giây: ps, fs và as bên dưới thuần túy là trình diễn. |
| `rank_split` | bật | Từ 4 chữ số thập phân thì tách thành giờ, phút, giây, mili giây và tiếp nữa |
| `rank_live_rate` | 10 | Số lần cập nhật mỗi giây khi tách nhỏ (1–30) |
| `rank_days` | `total` | Đổi tổng thời gian chơi ra ngày ở bên dưới: `total` = Ngày có số thập phân (730.4 ngày) / `split` = Ngày, giờ, phút và giây / `off` = Tắt |
| `rank_pace` | `auto` | Nhịp độ: `auto` = tự động / `measured` = do ứng dụng đo / `two_weeks` = hai tuần gần nhất trên Steam / `plan` = trường hợp tốt nhất (mọi chỗ chạy suốt ngày đêm) |
| `rank_window_days` | 7 | Đo trong … ngày gần nhất |
| `rank_min_hours` | 12 | Tin vào số đo sau … giờ |
| `rank_history_days` | 0 | Giữ lịch sử đo trong … ngày. 0 = mãi mãi. Lịch sử là mỗi giờ một con số, về sau là mỗi ngày một con số. |
| `rank_count_free` | bật | Tính cả game miễn phí |
| `rank_count_apps` | bật | Tính cả chương trình |
| `rank_count_tools` | bật | Tính cả công cụ (4.0.6) |
| `rank_count_family` | tắt | Tính cả game mượn từ gia đình |
| `rank_paid_unsold` | tắt | Tính game không còn bán là game trả phí (2.4.9) |
| `rank_ladder` | tắt | Hỏi Steam Ladder về hạng của tôi. Gửi Steam ID và khóa của bạn tới steamladder.com, ngoài ra không gì khác. Mọi thứ ở trên vẫn hoạt động mà không cần nó. (2.1.2) |
| `ladder_key` | `""` | Khóa Steam Ladder. Lấy từ tài khoản của bạn trên steamladder.com. Nó được lưu ở dạng mã hóa. |
| `rank_ladder_area` | `country` | Hiện đối thủ từ: `country` = quốc gia của tôi / `region` = khu vực của tôi (3.0.0) / `world` = cả thế giới |
| `rank_ladder_minutes` | 10 | Tải lại các con số từ Steam Ladder mỗi … phút. 0 = chỉ bằng nút. (3.0.0) |
| `rank_ladder_rows` | 5 | Hiện bao nhiêu đối thủ |
| `rank_ladder_patron` | tắt | Tôi là người ủng hộ Steam Ladder trên Patreon. Khi đó Steam Ladder tự cập nhật hồ sơ của bạn mỗi giờ. Ứng dụng không còn yêu cầu việc đó nữa mà chỉ tải số liệu. (4.0.7) |
| `rank_ladder_refresh` | bật | Nhờ Steam Ladder đọc lại hồ sơ của tôi trước khi hỏi. Không có việc này, hạng của bạn có thể dựa trên số giờ cũ. Nhiều nhất mỗi 4 giờ. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Cho đọc lại số giờ của tôi mỗi … giờ. Vào giờ cố định, tính từ nửa đêm. 4 = lúc 0, 4, 8, 12, 16 và 20 giờ. Nếu Steam Ladder từ chối, ứng dụng thử lại mỗi phút. (3.0.0) |
| `rank_places` | bật | Hiện các hạng tiếp theo, cả khi còn xa dưới top 100 (2.9.2) |
| `rank_place_rows` | 5 | Hiện bao nhiêu hạng tiếp theo (2.9.2) |
| `rank_place_step` | 0 | Bước giữa các hạng. 1 = từng hạng một. 0 = tự động: những số tròn hợp với hạng của bạn. (2.9.2) |
| `rank_place_since` | `day` | So hạng của tôi với: `day` = ngày hôm trước, `week` = một tuần trước, `month` = một tháng trước, `start` = lần xem đầu tiên (2.9.2) |
| `party_on` | bật | Ăn mừng khi tổng thời gian chơi đạt một mốc (3.0.7) |
| `party_goals` | `20000` | Các mốc để ăn mừng. Cách nhau bằng dấu ; và đặt tên cho chúng nếu bạn thích: 20k; Nửa đường = 50000 (3.0.7) |
| `party_source` | `own` | Ăn mừng: `own` = chỉ các mốc này / `countdown` = các mốc của bộ đếm ngược / `both` = cả hai (3.0.7) |
| `party_view` | `all` | Tổng số được tính: `all` = Tất cả / `paid` = Chỉ game trả phí / `known` = Steam tính (3.0.7) |
| `party_late_days` | 7 | Mừng bù muộn nhất … ngày sau. Cho những mốc đã vượt qua trước khi ứng dụng kịp ăn mừng. 0 = không bao giờ. (3.0.7) |
| `party_show` | `note` | Trên PC: `note` = một thông báo nhỏ có nút / `open` = hiện ảnh ngay, nếu cửa sổ đang ở phía trước / `off` = không có gì, chỉ một dòng trong thống kê (3.0.7) |
| `party_animate` | bật | Cho rơi một ít hoa giấy (3.0.7) |
| `party_wait_play` | bật | Chờ khi tôi đang chơi (3.0.7) |
| `party_quiet` | bật | Chờ trong giờ yên tĩnh (3.0.7) |
| `party_quiet_from` | 22 | Yên tĩnh từ (giờ) (3.0.7) |
| `party_quiet_to` | 8 | Yên tĩnh đến (giờ) (3.0.7) |
| `party_phone` | bật | Báo cho cả ứng dụng điện thoại (3.0.7) |
| `party_humor` | bật | Một câu khô khốc bên dưới con số (3.0.7) |
| `party_pic_form` | `wide` | Định dạng: `wide` = ngang (1920 × 1080) / `square` = vuông (1080 × 1080) / `story` = dọc (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Màu sắc: `auto` = như cửa sổ / `dark` = tối / `light` = sáng (3.0.7) |
| `party_pic_name` | – | Tên trên ảnh. Để trống nếu muốn ảnh không có tên. (3.0.7) |
| `party_pic_date` | bật | Ngày trên ảnh (3.0.7) |
| `party_pic_days` | bật | Số ngày liền không nghỉ trên ảnh (3.0.7) |
| `party_pic_games` | bật | Số game trên ảnh (3.0.7) |

## Thành tựu
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `achievements_max_parallel` | 1 | game cùng lúc |
| `achievements_max` | 0 | tối đa mỗi game, 0 = tất cả |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | quãng nghỉ giữa các thành tựu |
| `achievements_natural` | tắt | cái phổ biến trước |
| `ach_pace_mode` | `manual` | Thứ tự và quãng nghỉ: `manual` = Thủ công (quãng nghỉ riêng tính bằng giây) / `global` = Theo tỷ lệ mở khóa toàn thế giới / `friend` = Như hồ sơ công khai của một người bạn |
| `ach_pace_basis` | `game` | Thời gian được đặt theo `game` = số giờ mỗi game / `achievement` = số phút trung bình mỗi thành tựu |
| `ach_pace_hours` | 10 | Số giờ cho mọi thành tựu của một game |
| `ach_pace_minutes` | 15 | Số phút mỗi thành tựu (trung bình) |
| `ach_pace_even_share` | 25 | Phần thời gian được chia đều (%) |
| `ach_pace_jitter` | 30 | Độ dao động ngẫu nhiên của mỗi quãng nghỉ (± %) |
| `ach_pace_min_gap_seconds` | 20 | Quãng nghỉ ngắn nhất (giây) |
| `ach_pace_max_gap_minutes` | 180 | Quãng nghỉ dài nhất (phút, 0 = không giới hạn) |
| `ach_pace_first_delay_minutes` | 5 | Chờ trước thành tựu đầu tiên (phút) |
| `ach_pace_friend` | – | Bạn bè (SteamID64, liên kết hồ sơ hoặc tên tự chọn) |
| `ach_pace_friend_speed` | 1 | Tốc độ (2 = nhanh gấp đôi người bạn) |
| `ach_pace_missing` | `global` | Thành tựu mà người bạn không có: `global` = mở khóa sau cùng theo tỷ lệ toàn thế giới / `blend` = mở khóa xen vào chỗ tỷ lệ toàn cầu phù hợp / `skip` = để chúng bị khóa |
| `ach_pace_fallback` | `global` | Khi hồ sơ không cho thấy gì về một game: `global` = dùng tỷ lệ mở khóa toàn thế giới / `skip` = để yên game đó |
| `ach_pace_more` | – | Thêm hồ sơ (cách nhau bằng dấu phẩy) (2.5.4) |
| `ach_pace_pick` | `first` | Khi có nhiều hồ sơ: `first` = lấy cái đầu tiên phù hợp / `most` = lấy cái có nhiều thành tựu nhất (2.5.4) |
| `ach_pace_take` | `both` | Lấy từ hồ sơ: `both` = thứ tự và khoảng nghỉ / `order` = chỉ thứ tự (2.5.4) |
| `ach_pace_stretch` | `speed` | Độ dài của một game: `speed` = như trong hồ sơ, thay đổi theo tốc độ / `total` = kéo dài hoặc co lại theo thời gian đặt bên dưới (2.5.4) |
| `ach_pace_min_cover` | 20 | Số thành tựu có giờ mở khóa mà hồ sơ phải có (%, 0 = bao nhiêu cũng được) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Bỏ qua một hồ sơ nếu cùng một lúc có nhiều hơn mức này được mở (%, 100 = không bao giờ) (2.5.4) |
| `ach_pace_keep_days` | 30 | Giữ các mẫu (ngày, 0 = lần nào cũng hỏi Steam) (2.5.4) |
| `ach_pace_night` | tắt | Không mở khóa gì vào ban đêm (2.5.4) |
| `ach_pace_night_from` | 23 | Yên tĩnh từ (giờ) (2.5.4) |
| `ach_pace_night_to` | 7 | Yên tĩnh đến (giờ) (2.5.4) |
| `ach_pace_night_spread` | 45 | Tiếp tục ngẫu nhiên trong vòng … phút sau khi hết đêm (2.5.4) |
| `ach_pace_games` | – | Hồ sơ riêng cho game này (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 100% nhanh nhất: thứ tự (`effort`, `rarest`, `open`, `progress`, `hours`), số thành tựu còn lại nhiều nhất, tỷ lệ thấp nhất, tiến độ thấp nhất, game nào bị bỏ ra, trọng số của thành tựu hiếm |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Tỷ lệ toàn cầu còn mới trong bao lâu, số game đọc cùng lúc, nghỉ giữa hai yêu cầu |
| `ach_guide_*` | `steam` | Tìm hướng dẫn: trang (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), địa chỉ riêng, từ thêm vào, cụm từ chính xác, thứ tự trên Steam |
| `ach_chart_*` | 90, `day`, `auto` | Biểu đồ: khoảng thời gian tính bằng ngày (0 = tất cả), cột theo `day`/`week`/`month`/`year`, nguồn, thang logarit, tổng cộng dồn |
| `ach_count_library` | bật | đếm mọi thành tựu của thư viện |
| `ach_count_steam` | bật | đếm như hồ sơ Steam (1.0.9) |
| `ach_table_on` | bật | Hiện bảng "thư viện, Free Packages, toàn Steam" trong tab Thành tựu (2.2.1) |
| `ach_table_games` | bật | Cột số lượng game (2.2.1) |
| `ach_table_have` | bật | Cột những gì bạn đã có (2.2.1) |
| `ach_table_gone` | tắt | Tính cả game không còn bán (2.2.1) |
| `ach_table_only_games` | tắt | "Mọi game trên Steam": chỉ game thật, không có demo hay phần mềm (2.2.1) |
| `perfect_on` | `true` | Theo dõi các game đang 100% (3.2.0) |
| `perfect_hours` | `12` | Kiểm tra mỗi (giờ) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Báo cho tôi về: `new` Có thêm thành tựu mới / `gone` Thành tựu đã bị đặt lại / `back` Một game đã trở lại 100% (3.2.0) |
| `perfect_min` | `1` | Báo từ ngần này thành tựu mới trở lên (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Khi nào chế độ Thành tựu mở khóa những cái mới: `run` Lần tới khi nó chạy / `wait` Chỉ sau vài ngày / `hand` Chỉ khi tôi bảo (3.2.0) |
| `perfect_wait_days` | `7` | Chờ ngần này ngày (1–90) (3.2.0) |
| `perfect_family` | `false` | Cả game mượn từ Gia đình Steam (3.2.0) |
| `perfect_keep_days` | `365` | Giữ game đã trở lại 100% trong danh sách (ngày) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Thông báo trên PC này (3.2.0) |
| `perfect_phone` | `true` | Thông báo trên điện thoại (3.2.0) |
| `catalog_cache` | tắt | lưu đệm câu trả lời cho mọi ứng dụng trên Steam, không chỉ thư viện của bạn (1.1.9) |
| `cache_dir` | trống | thư mục riêng cho mọi bộ nhớ đệm; trống = `<data folder>\cache` (1.1.9) |
| `log_dir` | trống | thư mục riêng cho các tệp nhật ký; trống = thư mục dữ liệu (1.8.3) |
| `move_compare` | `content` | đối chiếu bản đã chuyển thế nào: `content` hoặc `size` (1.8.3) |
| `move_originals` | `delete` | bản gốc sau khi chuyển: `delete` hoặc `keep` (1.8.3) |
| `connect_settings` | `old` | cài đặt của bên nào được tính khi kết nối một thư mục cũ: `old` (của thư mục) hoặc `new` (của PC này) (2.1.5) |
| `achievements_order` | `progress` | thứ tự |

## Free Packages
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | bật/tắt/bật/bật/tắt/tắt | loại |
| `free_only_achievements` / `free_only_trading_cards` | bật / tắt | đặc điểm |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | bật | kiểm tra trước khi nhận |
| `free_only_wishlist` / `free_only_promos` | tắt | thu hẹp |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | bật / bật / bật / tắt | 🔄 Hộp thoại tải lại: cái gì bị xóa (lựa chọn gần nhất được ghi nhớ) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | giới hạn kích hoạt của Steam |
| `free_random_checks` | 2 | số gói ngẫu nhiên quyết định sau khi bị từ chối, 0 = cho đến khi một gói được nhận |
| `free_request_delay` | 1.5 | số giây giữa các yêu cầu |
| `free_include_playtests` / `free_playtest_request` | tắt / tắt | playtest là một loại; xin vào các playtest kín |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / tắt / bật | mức đánh giá tối thiểu tính bằng %, số lượng đánh giá tối thiểu, giữ mục chưa có đánh giá, dùng đánh giá của game gốc |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / bất kỳ | ID thẻ nhãn Steam mong muốn / không muốn; `any` hoặc `all` trong số đó |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / bất kỳ / tắt / bật | số ngôn ngữ của Steam; `any` hoặc `all`, chỉ khi có lồng tiếng đầy đủ, giữ mục không có chi tiết |
| `free_pause_when_playing` / `free_pause_resume_minutes` | bật / 0 | tạm dừng nhận khi bạn chơi; số phút thêm sau khi thoát game |
| `free_watch_hours` / `free_watch_claim` | 0 / bật | lính canh |
| `free_live` / `free_live_minutes` | bật / 5 | đọc danh sách thay đổi của Steam; số phút giữa hai lần xem (1–1440) |
| `free_live_first` / `free_live_tell` | tất cả / tất cả | cái gì lên đầu / cái gì được báo: `all`, `timed` (chỉ cái có ngày hết), `off` |
| `free_live_claim` | tắt | thêm ngay những gì tìm được, kể cả khi Free Packages không chạy |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | bật / 6 / 30 | ghi nhớ các gói chưa ra mắt; xem lại chúng mỗi … giờ; quên một thứ đã tìm được sau … ngày |
| `free_live_catalog` | bật | ghi các game đã thay đổi vào danh mục Steam (cần `catalog_cache`) |
| `free_dlc` | bật | Tìm DLC miễn phí của mọi game (2.4.6) |
| `free_dlc_own` | bật | Cả game bạn đã có (2.4.6) |
| `free_dlc_first` | mới | Lên đầu hàng đợi: `new` = DLC của game vừa thêm, `all` = Mọi DLC miễn phí, `off` = Không có, giữ thứ tự danh sách (2.4.6) |
| `free_dlc_claim` | mới | Thêm mà không cần "Chạy": `new` = Ngay sau khi game của chúng được thêm, `all` = Tất cả, `off` = Không bao giờ, chỉ khi Free Packages đang chạy (2.4.6) |
| `free_dlc_always` | bật | Kể cả khi DLC bị tắt ở trên (2.4.6) |
| `free_dlc_steam` | tắt | Mở trong Steam những DLC mà chỉ chính Steam mới thêm được (2.4.6) |
| `free_dlc_tell` | bật | Báo cho tôi khi tìm thấy (2.4.6) |
| `free_dlc_days` | 14 | Xem lại một game sau (ngày) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Nghỉ giữa hai câu hỏi (ms) (2.4.6) |
| `pipeline_loop` | bật | vòng lặp vô tận: các gói tiếp theo sau thời gian nghỉ (các bước khác của chuỗi đã bị bỏ trong 1.0.5) |

## Công cụ
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | thẻ bài |
| `cards_order` | fewest_drops | Thứ tự: `fewest_drops` ít thẻ rơi nhất trước, `most_drops` nhiều thẻ rơi nhất trước, `least_played` chơi ít nhất trước, `most_played` chơi nhiều nhất trước, `name` theo tên, `appid` theo AppID, `random` ngẫu nhiên (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Khởi động: trước hết chạy chung các game dưới ngần này giờ (0 = tắt) / Số game cùng lúc trong giai đoạn khởi động (1.6.1) |
| `cards_mode` | `sweep` | Thẻ bài – Cách làm: `sweep` = Một đợt quét (khuyên dùng) / `all` = Tất cả cùng lúc / `own` = Số của riêng tôi (3.0.4) |
| `cards_sweep_hours` | 3.0 | Thẻ bài – Số giờ game cần có trước (3.0.4) |
| `cards_quick_minutes` | 5 | Thẻ bài – Tìm thẻ mới mỗi (phút) (3.0.4) |
| `cards_skip_hours` | 6.0 | Thẻ bài – Số giờ không có thẻ cho đến khi các game khác đi trước (3.0.4) |
| `cards_hold_others` | bật | Thẻ bài – Trong lúc đó tạm dừng Thời gian chơi và Thành tựu (3.0.4) |
| `cards_tell` | `card` | Thẻ bài – Thông báo tới điện thoại: `card` = cho mỗi thẻ / `game` = cho mỗi game xong / `end` = chỉ khi mọi thứ xong / `off` = không bao giờ (3.0.4) |
| `cw_on` | tắt | Lính canh thẻ – Tự tìm thẻ bài còn lấy được (3.3.1) |
| `cw_hours` | 12 | Lính canh thẻ – Xem mỗi (giờ) [1–168] (3.3.1) |
| `cw_do` | `start` | Lính canh thẻ – Khi còn thẻ để lấy: `start` = Gom luôn / `tell` = Chỉ báo cho tôi (3.3.1) |
| `cw_which` | `all` | Lính canh thẻ – Tính những thẻ nào: `all` = Mọi thẻ còn lại / `new` = Chỉ thẻ mới có từ lần xem trước (3.3.1) |
| `cw_only` | tắt | Lính canh thẻ – Chỉ gom từ game có thẻ mới (3.3.1) |
| `cw_min` | 1 | Lính canh thẻ – Chỉ bắt đầu khi còn từ chừng này thẻ [1–100] (3.3.1) |
| `cw_busy` | `now` | Lính canh thẻ – Nếu đang chạy thời gian chơi hoặc thành tựu: `now` = Vẫn bắt đầu gom thẻ / `wait` = Chờ đến khi chúng xong (3.3.1) |
| `cw_refund` | bật | Lính canh thẻ – Để yên game còn hoàn tiền được (3.3.1) |
| `cw_desktop` | bật | Lính canh thẻ – Thông báo trên PC này (3.3.1) |
| `cw_phone` | bật | Lính canh thẻ – Thông báo trên điện thoại (3.3.1) |
| `market_sell_enabled` | tắt | Cho phép bán (luôn có xem trước và câu hỏi) (1.6.1) |
| `market_strategy` | thấp nhất | Quy tắc giá: `lowest` bằng giá rẻ nhất, `undercut` thấp hơn giá rẻ nhất một chút, `median` trung vị của các lần bán gần đây, `higher` cái cao hơn giữa giá rao và trung vị (1.6.1) |
| `market_undercut` | 1 | Bán rẻ hơn (xu) (1.6.1) |
| `market_adjust_percent` | 0 | Tăng hoặc giảm giá (%) (1.6.1) |
| `market_min_price` | 0.05 | Giá thấp nhất người mua trả (1.6.1) |
| `market_review_above` | 2 | Trên giá này chỉ bán từng món một (0 = tắt) (1.6.1) |
| `market_keep_copies` | 1 | Số bản giữ lại của mỗi vật phẩm (1.6.1) |
| `market_keep_foil` | bật | Không bao giờ bán thẻ foil (1.6.1) |
| `market_kinds` | thẻ | “Đề xuất” chọn: `card` Thẻ bài, `foil` Thẻ foil, `booster` Gói thẻ, `background` Hình nền, `emoticon` Biểu tượng cảm xúc, `gems` Đá quý, `other` Khác (1.6.1) |
| `market_exclude` | "" | Không bao giờ bán vật phẩm của các game này (AppID) (1.6.1) |
| `market_daily_items` | 50 | Số món tối đa mỗi ngày (0 = không giới hạn) (1.6.1) |
| `market_daily_value` | 0 | Số tiền tối đa mỗi ngày (0 = không giới hạn) (1.6.1) |
| `market_price_pause` | 4 | Nghỉ giữa các lần hỏi giá (giây) (1.6.1) |
| `market_sell_pause` | 10 | Nghỉ giữa các lần bán (giây) (1.6.1) |
| `market_sell_block` | 0 | Nghỉ dài hơn sau ngần này món (0 = không bao giờ) (3.2.5) |
| `market_sell_rest` | 5 | Độ dài của lần nghỉ đó (phút) (3.2.5) |
| `market_sell_waiting` | 0 | Chờ khi có ngần này tin bán chưa được xác nhận (0 = không kiểm tra) (3.2.5) |
| `market_sell_order` | `list` | Thứ tự bán: `list` = như trong danh sách, `dear` = đắt nhất trước, `cheap` = rẻ nhất trước, `game` = từng game (3.2.5) |
| `market_backoff_minutes` | 5 | Chờ sau “quá nhiều yêu cầu” (phút) (1.6.1) |
| `market_price_hours` | 12 | Dùng một giá trong (giờ) (1.6.1) |
| `market_currency` | 3 | Loại tiền khi chưa biết ví (1.6.1) |
| `market_destroy_enabled` | tắt | Cho phép đá quý, huy hiệu và gói thẻ (không hoàn tác được) (1.6.1) |
| `market_orders_with_prices` | tắt | “Lấy giá” cũng hỏi lệnh mua cao nhất (1.8.9) |
| `market_order_min_percent` | 70 | Chỉ bán cho một lệnh mua từ tỷ lệ này của giá rao rẻ nhất trở lên (%, 0 = luôn luôn) (1.8.9) |
| `market_order_levels` | 1 | Dùng bao nhiêu mức giá của lệnh mua (1.8.9) |
| `market_reprice_raise` | bật | Giá mới cũng được phép cao hơn (1.8.9) |
| `market_reprice_max_drop` | 50 | Không bao giờ giảm giá quá (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Bỏ qua thay đổi giá nhỏ hơn (xu) (1.8.9) |
| `market_reprice_min_days` | 0 | Chỉ những tin bán đã được ít nhất ngần này ngày (1.8.9) |
| `market_booster_keep` | 0 | Số gói thẻ mỗi game được để nguyên (1.8.9) |
| `market_booster_gems_keep` | 0 | Số đá quý giữ lại (1.8.9) |
| `market_booster_untradable` | tắt | Dùng cả đá quý làm ra gói không trao đổi được (1.8.9) |
| `market_booster_max` | 10 | Số gói thẻ tối đa tạo trong một lượt (0 = không giới hạn) (1.8.9) |
| `market_trade_bot` | bật | Hiện thẻ còn thiếu ở bot trao đổi (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | tất cả | Danh sách huy hiệu hiện: `all` mọi huy hiệu, `some` chỉ khi bot trao đổi có thẻ, `complete` chỉ khi bot trao đổi có đủ thẻ còn thiếu (1.9.1) |
| `market_trade_max_missing` | 0 | Với bộ lọc này: số thẻ còn thiếu tối đa (0 = bao nhiêu cũng được) (1.9.1) |
| `market_trade_max_credits` | 0 | Với bộ lọc này: số credit tối đa mỗi thẻ (0 = bao nhiêu cũng được) (1.9.1) |
| `market_trade_auto` | tắt | Hỏi bot trao đổi mỗi khi tải các huy hiệu (1.9.1) |
| `market_trade_details` | bật | “Thẻ còn thiếu” cũng đọc trang của bot trao đổi về game đó (1.9.1) |
| `market_trade_hours` | 6 | Dùng số hàng của bot trao đổi trong (giờ) (1.9.1) |
| `inventory_filter` | {} | Bộ lọc (1.9.3) |
| `inventory_protect` | [] | Bảo vệ / bỏ bảo vệ (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “Bán tất cả” bao gồm (1.9.3) |
| `inventory_keep_copies` | 0 | Số bản giữ lại của mỗi vật phẩm (1.9.3) |
| `inventory_keep_foil` | tắt | Không bao giờ bán thẻ foil (1.9.3) |
| `inventory_min_price` | 0.03 | Giá thấp nhất người mua trả (1.9.3) |
| `inventory_review_above` | 2.0 | Trên giá này chỉ bán từng món một (0 = tắt) (1.9.3) |
| `inventory_daily_items` | 0 | Số món tối đa mỗi ngày (0 = không giới hạn) (1.9.3) |
| `inventory_daily_value` | 0.0 | Số tiền tối đa mỗi ngày (0 = không giới hạn) (1.9.3) |
| `inventory_fresh_hours` | 6 | Trước khi bán, hỏi lại những giá cũ hơn (giờ) (1.9.3) |
| `inventory_autoload` | bật | Tải kho đồ khi mở trang này (1.9.3) |
| `inventory_autoprice` | tắt | Lấy giá ngay sau khi tải (1.9.3) |
| `inventory_skip_games` | "" | Không tải kho đồ của các game này (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Nghỉ giữa hai kho đồ (giây) (1.9.3) |
| `inventory_double` | market | Nhấp đúp (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Cột (1.9.3) |
| `inventory_old_prices` | bật | Vẫn hiện giá cũ (màu xám) cho đến khi có giá mới (2.3.8) |
| `inventory_worth` | bật | Mỗi ngày ghi lại một lần kho đồ đáng giá bao nhiêu (2.3.8) |
| `inventory_history_auto` | tắt | Tải lịch sử giá cùng với giá (thêm một câu hỏi cho mỗi vật phẩm) (2.3.8) |
| `inventory_update_days` | 1 | Vật phẩm của tôi (nội dung và giá) (2.4.4) |
| `inventory_history_hours` | 168 | Hỏi lại lịch sử giá sau (giờ) (2.3.8) |
| `inventory_history_days` | 0 | Số ngày lịch sử giữ lại cho mỗi vật phẩm (0 = tất cả) (2.3.8) |
| `inventory_log_keep` | tắt | Giữ bao lâu (2.4.0) |
| `inventory_log_own_days` | 60 | Số ngày tự chọn (các mục cũ hơn bị xóa) (2.4.0) |
| `inventory_log_counts` | bật | Ghi lại khi số món thay đổi (2.4.0) |
| `inventory_log_prices` | bật | Ghi lại khi giá thay đổi (2.4.0) |
| `inventory_log_step` | change | Theo dõi giá sát đến mức nào (2.4.0) |
| `inventory_log_auto_hours` | 24 | Tự đọc kho đồ mỗi … giờ (0 = chỉ khi bạn bấm Tải) (2.4.0) |
| `inventory_log_auto_prices` | tắt | Khi đó hỏi cả giá (một câu hỏi cho mỗi vật phẩm) (2.4.0) |
| `inventory_log_items` | {} | Giữ vật phẩm này (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / tự động | báo giảm giá |
| `wp_scope` | `all` | Danh sách ước và báo giảm giá – Báo cho tôi về: `all` = mọi game trong danh sách ước / `own` = chỉ game có giá mong muốn riêng (3.3.3) |
| `wp_low` | `off` | Danh sách ước và báo giảm giá – Mọi game: cả khi bằng giá thấp nhất: `off` = không / `match` = khi đạt đến nó / `new` = chỉ khi thấp hơn nó (3.3.3) |
| `wp_ends` | 0 | Danh sách ước và báo giảm giá – Nhắc tôi … giờ trước khi một ưu đãi kết thúc (0 = không) [0–168] (3.3.3) |
| `wp_desktop` | bật | Danh sách ước và báo giảm giá – Thông báo trên PC này (3.3.3) |
| `wp_phone` | bật | Danh sách ước và báo giảm giá – Thông báo trên điện thoại (3.3.3) |
| `savegame_dir` / `savegame_keep` | thư mục dữ liệu / 10 | bản lưu |
| `asv_on` | tắt | Tự động sao lưu bản lưu – Sao lưu sau khi chơi (3.3.4) |
| `asv_keep` | 5 | Tự động sao lưu bản lưu – Bản sao lưu tự động mỗi game (0 = tất cả) [0–999] (3.3.4) |
| `asv_scope` | `all` | Tự động sao lưu bản lưu – Game nào: `all` = Mọi game tôi chơi / `only` = Chỉ những game trong danh sách / `except` = Tất cả trừ những game trong danh sách (3.3.4) |
| `asv_games` | `[]` | Tự động sao lưu bản lưu – Danh sách game (AppID) (3.3.4) |
| `asv_wait` | 20 | Tự động sao lưu bản lưu – Số giây chờ sau khi game kết thúc [5–600] (3.3.4) |
| `asv_start` | tắt | Tự động sao lưu bản lưu – Sao lưu cả khi một game bắt đầu (3.3.4) |
| `asv_every` | 0 | Tự động sao lưu bản lưu – Cả trong lúc chơi, cứ mỗi … phút (0 = không) [0–240] (3.3.4) |
| `asv_min` | 0 | Tự động sao lưu bản lưu – Chỉ sau khi chơi ít nhất … phút [0–120] (3.3.4) |
| `asv_days` | 0 | Tự động sao lưu bản lưu – Xóa các bản sao lưu tự động sau … ngày (0 = không bao giờ) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Tự động sao lưu bản lưu – Bỏ qua game có bản lưu trên … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Tự động sao lưu bản lưu – Chỗ cho tất cả bản sao lưu tự động gộp lại, tính bằng MB (0 = không giới hạn) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Tự động sao lưu bản lưu – Tin về sao lưu tự động: `trouble` = Chỉ khi có gì trục trặc / `all` = Sau mỗi lần sao lưu / `none` = Không bao giờ (3.3.4) |
| `asv_desktop` | bật | Tự động sao lưu bản lưu – Thông báo trên PC này (3.3.4) |
| `asv_phone` | bật | Tự động sao lưu bản lưu – Thông báo trên điện thoại (3.3.4) |
| `lv_on` | tắt | Cấp độ Steam – Xem cấp độ của tôi đều đặn (3.3.5) |
| `lv_hours` | 12 | Cấp độ Steam – Xem mỗi (giờ) [1–168] (3.3.5) |
| `lv_goal` | `next` | Cấp độ Steam – Mốc: `next` = Cấp tiếp theo / `ten` = Mốc chục tiếp theo (thêm ô trưng bày) / `own` = Một cấp tự chọn (3.3.5) |
| `lv_own` | 100 | Cấp độ Steam – Mục tiêu của tôi: cấp [1–5000] (3.3.5) |
| `lv_badge` | 5 | Cấp độ Steam – Chế tạo huy hiệu đến cấp này [1–5] (3.3.5) |
| `lv_foil` | tắt | Cấp độ Steam – Cả huy hiệu foil (đắt) (3.3.5) |
| `lv_skip_drops` | bật | Cấp độ Steam – Bỏ ra những game vẫn còn rơi thẻ miễn phí (3.3.5) |
| `lv_step` | 0 | Cấp độ Steam – Nhiều nhất cho một cấp huy hiệu (0 = không giới hạn) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Cấp độ Steam – Tổng cộng nhiều nhất (0 = không giới hạn) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Cấp độ Steam – Tính ngần này bộ trong một lượt [1–200] (3.3.5) |
| `lv_tell` | `up` | Cấp độ Steam – Báo cho tôi: `up` = Ở mỗi cấp mới / `goal` = Chỉ khi đạt mục tiêu của riêng tôi / `none` = Không bao giờ (3.3.5) |
| `lv_desktop` | bật | Cấp độ Steam – Thông báo trên PC này (3.3.5) |
| `lv_phone` | bật | Cấp độ Steam – Thông báo trên điện thoại (3.3.5) |
| `sc_on` | tắt | Kiểm tra Steam – Kiểm tra Steam đều đặn (3.3.7) |
| `sc_tell` | `changed` | Kiểm tra Steam – Báo cho tôi về: `changed` = Chỉ khi Steam đã thay đổi gì đó / `all` = Cả khi đăng nhập hết hạn, khóa sai hoặc có sự cố / `none` = Không bao giờ (3.3.7) |
| `sc_hours` | 24 | Kiểm tra Steam – Xem mỗi (giờ) [1–336] (3.3.7) |
| `sc_sure` | 2 | Kiểm tra Steam – Chỉ báo sau ngần này lần xem liên tiếp [1–5] (3.3.7) |
| `sc_well` | bật | Kiểm tra Steam – Báo cả khi nó hoạt động lại (3.3.7) |
| `sc_pause` | 1 | Kiểm tra Steam – Nghỉ giữa hai câu hỏi (giây) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Kiểm tra Steam – Một câu trả lời bị coi là chậm từ (giây, 0 = không bao giờ) [0–60] (3.3.7) |
| `sc_probes` | `all` | Kiểm tra Steam – Hỏi Steam những gì: `price` = Giá trong cửa hàng / `dlcs` = DLC của một game (3.4.9) / `details` = Thông tin về một game / `page` = Trang cửa hàng của một game / `search` = Tìm game miễn phí / `tags` = Tên các thẻ nhãn / `rare` = Độ hiếm của thành tựu / `sets` = Danh sách thành tựu cùng các bộ của nó / `news` = Tin tức của một game / `players` = Bao nhiêu người đang chơi một game (3.5.2) / `mods` = Phiên bản của mod Workshop (3.5.9) / `servers` = Danh sách máy chủ của Steam / `market` = Giá trên chợ / `library` = Game của bạn và số giờ của chúng / `counts` = Thành tựu của bạn theo từng game / `trophies` = Thành tựu của bạn hiếm đến đâu (3.4.3) / `level` = Cấp độ và huy hiệu của bạn / `profile` = Hồ sơ của bạn / `wishes` = Danh sách ước của bạn / `friends` = Danh sách bạn bè của bạn / `owned` = Những gì tài khoản của bạn sở hữu / `licences` = Các giấy phép của bạn / `history` = Lịch sử mua hàng của bạn / `cloud` = Tệp trên Steam Cloud (3.5.3) / `badges` = Trang huy hiệu của bạn với số thẻ rơi / `inventory` = Kho đồ của bạn / `wallet` = Tiền tệ và phí của ví bạn / `listings` = Các tin bán của bạn trên chợ / `boosters` = Trang tạo gói thẻ / `family` = Gia đình Steam của bạn / `devices` = Các thiết bị đang đăng nhập Steam (3.3.7) |
| `sc_desktop` | bật | Kiểm tra Steam – Thông báo trên PC này (3.3.7) |
| `sc_phone` | bật | Kiểm tra Steam – Thông báo trên điện thoại (3.3.7) |
| `ssg_on` | tắt | Tự động chép ảnh chụp màn hình – Tự chép ảnh chụp màn hình mới (3.3.8) |
| `ssg_dir` | `""` | Tự động chép ảnh chụp màn hình – Thư mục cho các bản chép. Trống = “Steam-Screenshots” trong thư mục ảnh của bạn. Nếu bạn chọn một thư mục được đám mây của bạn đồng bộ, ví dụ Proton Drive hoặc OneDrive, ảnh sẽ tự đến đó. (3.3.8) |
| `ssg_layout` | `game` | Tự động chép ảnh chụp màn hình – Các bản chép được xếp thế nào: `game` = Mỗi game một thư mục / `game_year` = Game, rồi đến năm / `year_game` = Năm, rồi đến game / `month` = Mỗi tháng một thư mục / `flat` = Tất cả trong một thư mục (3.3.8) |
| `ssg_scope` | `all` | Tự động chép ảnh chụp màn hình – Game nào: `all` = Mọi game tôi chơi / `only` = Chỉ những game trong danh sách / `except` = Tất cả trừ những game trong danh sách (3.3.8) |
| `ssg_games` | `[]` | Tự động chép ảnh chụp màn hình – Danh sách game (AppID) (3.3.8) |
| `ssg_play` | bật | Tự động chép ảnh chụp màn hình – Xem khi tôi ngừng chơi một game (3.3.8) |
| `ssg_wait` | 10 | Tự động chép ảnh chụp màn hình – Số giây chờ sau khi game kết thúc [5–600] (3.3.8) |
| `ssg_every` | 60 | Tự động chép ảnh chụp màn hình – Xem cả mỗi … phút (0 = không) [0–1440] (3.3.8) |
| `ssg_start` | bật | Tự động chép ảnh chụp màn hình – Xem cả sau khi chương trình đã khởi động (3.3.8) |
| `ssg_past` | bật | Tự động chép ảnh chụp màn hình – Chép cả những ảnh cũ hơn (3.3.8) |
| `ssg_readable` | bật | Tự động chép ảnh chụp màn hình – Đặt tên tệp theo game và ngày (3.3.8) |
| `ssg_hidden` | tắt | Tự động chép ảnh chụp màn hình – Chép cả ảnh của game đã ẩn (3.3.8) |
| `ssg_accounts` | tắt | Tự động chép ảnh chụp màn hình – Ảnh của mọi tài khoản Steam trên PC này (3.3.8) |
| `ssg_free_mb` | 1000 | Tự động chép ảnh chụp màn hình – Chừa lại ít nhất … MB trống trên ổ đĩa (0 = không kiểm tra) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Tự động chép ảnh chụp màn hình – Tin về ảnh chụp màn hình đã chép: `trouble` = Chỉ khi có gì trục trặc / `all` = Mỗi khi có gì đó được chép / `none` = Không bao giờ (3.3.8) |
| `ssg_desktop` | bật | Tự động chép ảnh chụp màn hình – Thông báo trên PC này (3.3.8) |
| `ssg_phone` | bật | Tự động chép ảnh chụp màn hình – Thông báo trên điện thoại (3.3.8) |
| `room_on` | tắt | Dọn chỗ trên ổ đĩa đầy – Theo dõi các ổ đĩa và báo cho tôi khi có ổ gần đầy (3.4.0) |
| `room_mode` | `gb` | Dọn chỗ trên ổ đĩa đầy – Ổ đĩa được coi là gần đầy khi: `gb` = dưới một số GB / `percent` = dưới một tỷ lệ của ổ đĩa (3.4.0) |
| `room_gb` | 50 | Dọn chỗ trên ổ đĩa đầy – Báo khi còn trống dưới … GB [1–100000] (3.4.0) |
| `room_percent` | 10 | Dọn chỗ trên ổ đĩa đầy – Báo khi còn trống dưới … phần trăm [1–90] (3.4.0) |
| `room_goal` | 100 | Dọn chỗ trên ổ đĩa đầy – Cuối cùng nên còn trống ngần này GB [1–100000]. Chương trình chỉ đánh dấu đúng số game cần cho việc đó. Trên ổ đĩa nhỏ, nó đòi nhiều nhất là 90 phần trăm. (3.4.0) |
| `room_order` | `mix` | Dọn chỗ trên ổ đĩa đầy – Đề xuất trước: `mix` = Lớn và lâu không chơi / `old` = Lâu không chơi nhất / `size` = Lớn nhất / `hours` = Game ít giờ tự chơi nhất (3.4.0) |
| `room_real` | bật | Dọn chỗ trên ổ đĩa đầy – Trừ phần tôi treo ra trước. Chỉ trừ được những lần chạy mà chương trình này đã ghi lại. Không có việc này, một game hôm qua treo sẽ bị coi là hôm qua có chơi. (3.4.0) |
| `room_rest` | 90 | Dọn chỗ trên ổ đĩa đầy – Game thật sự được chơi trong … ngày gần nhất thì ở lại (0 = không quan trọng) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Dọn chỗ trên ổ đĩa đầy – Game chưa thử ở lại … ngày sau khi cài hoặc cập nhật [0–365] (3.4.0) |
| `room_hours` | 0 | Dọn chỗ trên ổ đĩa đầy – Game có từ … giờ tự chơi trở lên thì ở lại (0 = không quan trọng) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Dọn chỗ trên ổ đĩa đầy – Không đề xuất game dưới … MB [0–1000000] (3.4.0) |
| `room_leftovers` | bật | Dọn chỗ trên ổ đĩa đầy – Tính trước những gì Steam bỏ quên. Bộ nhớ đệm shader, tệp workshop và lượt tải của game không còn được cài. Chúng vào thùng rác ở mục “Đồ còn sót”, nhờ vậy ít game phải ra đi hơn. (3.4.0) |
| `room_never` | `[]` | Dọn chỗ trên ổ đĩa đầy – Không bao giờ đề xuất các game này. AppID, cách nhau bằng dấu phẩy. Danh sách trong cửa sổ và ứng dụng điện thoại có nút cho việc này. (3.4.0) |
| `room_skip` | `""` | Dọn chỗ trên ổ đĩa đầy – Để yên các ổ đĩa này. Ví dụ D: hoặc /media/games, nhiều ổ thì cách nhau bằng dấu chấm phẩy. (3.4.0) |
| `room_every` | 60 | Dọn chỗ trên ổ đĩa đầy – Xem lại mỗi … phút [5–1440] (3.4.0) |
| `room_again` | 7 | Dọn chỗ trên ổ đĩa đầy – Nhắc lại sau … ngày (0 = chỉ một lần) [0–365] (3.4.0) |
| `room_desktop` | bật | Dọn chỗ trên ổ đĩa đầy – Thông báo trên PC này (3.4.0) |
| `room_phone` | bật | Dọn chỗ trên ổ đĩa đầy – Thông báo trên điện thoại (3.4.0) |
| `diary_on` | bật | Nhật ký chơi – Ghi nhật ký (3.4.1) |
| `diary_min` | 3 | Nhật ký chơi – Phiên ngắn hơn không tính (phút) [0–120] (3.4.1) |
| `diary_gap` | 10 | Nhật ký chơi – Nghỉ đến … phút vẫn là cùng một phiên [0–240]. Dành cho lúc khởi động lại hoặc game bị sập. Bản thân quãng nghỉ không được tính là đang chơi. (3.4.1) |
| `diary_break` | 0 | Nhật ký chơi – Nhắc tôi nghỉ giải lao sau … phút (0 = không bao giờ) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Nhật ký chơi – Báo cho tôi khi tôi đã chơi … phút trong một ngày (0 = không bao giờ) [0–1440] (3.4.1) |
| `diary_report` | `none` | Nhật ký chơi – Gửi tổng kết: `none` = Không bao giờ / `week` = Hằng tuần, vào thứ Hai / `month` = Hằng tháng, vào ngày mùng một (3.4.1) |
| `diary_max` | 24 | Nhật ký chơi – Phiên dài hơn không tính (giờ) [0–168]. Có ai đó đã quên thoát game. 0 = phiên nào cũng tính. (3.4.1) |
| `diary_day` | 0 | Nhật ký chơi – Ngày mới bắt đầu lúc … giờ [0–12]. Với 5, một đêm chơi đến bốn giờ sáng thuộc về buổi tối hôm trước. (3.4.1) |
| `diary_never` | `[]` | Nhật ký chơi – Không ghi vào nhật ký. AppID, cách nhau bằng dấu phẩy: chẳng hạn các chương trình từ Steam chạy suốt cả ngày. (3.4.1) |
| `diary_keep` | 0 | Nhật ký chơi – Quên các phiên sau … ngày [0–36500]. 0 = giữ mãi mãi. Cái gì đã quên thì không lấy lại được. (3.4.1) |
| `diary_break_again` | 30 | Nhật ký chơi – … và nhắc lại mỗi … phút (0 = chỉ một lần) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Nhật ký chơi – Không gửi tổng kết trước … giờ [0–23] (3.4.1) |
| `diary_desktop` | bật | Nhật ký chơi – Thông báo trên PC này (3.4.1) |
| `diary_phone` | bật | Nhật ký chơi – Thông báo trên điện thoại (3.4.1) |
| `trophy_own` | tắt | Tủ cúp – Chỉ game không có chương trình này giúp. Bỏ ra mọi game mà chế độ thành tựu từng chạy hoặc đã làm xong, trong chừng mực chương trình này còn nhớ. (3.4.3) |
| `trophy_on` | tắt | Tủ cúp – Tự tìm cái mới (3.4.3) |
| `trophy_hours` | 24 | Tủ cúp – Xem mỗi … giờ [1–336] (3.4.3) |
| `trophy_tell` | `none` | Tủ cúp – Báo khi có thêm một cái hiếm: `none` = Không bao giờ / `own` = Chỉ game không có chương trình này giúp / `all` = Mọi game (3.4.3) |
| `trophy_rare` | 5 | Tủ cúp – Đủ hiếm để báo: đến … % người chơi [0.1–50] (3.4.3) |
| `trophy_secret` | bật | Tủ cúp – Hiện nội dung của thành tựu ẩn (3.4.3) |
| `trophy_zero` | bật | Tủ cúp – Tính cả thành tựu ở mức 0.0%. Steam cũng ghi 0.0% khi một thành tựu mới tinh hoặc số liệu của nó bị hỏng. (3.4.3) |
| `trophy_per_game` | 0 | Tủ cúp – Nhiều nhất … cái mỗi game trong danh sách [0–50]. 0 = 50 cái hiếm nhất của mỗi game. Các con số tổng luôn tính tất cả. (3.4.3) |
| `trophy_most` | 0 | Tủ cúp – Bỏ qua game có hơn … thành tựu [0–10000]. 0 = không giới hạn. Có game phát không hàng nghìn cái. (3.4.3) |
| `trophy_skip` | `[]` | Tủ cúp – Bỏ qua các game này. AppID, có dấu phẩy ở giữa. Chúng không được tính trong danh sách lẫn trong tổng. (3.4.3) |
| `trophy_days` | 30 | Tủ cúp – Đọc lại tỷ lệ phần trăm sau … ngày [1–365]. Giữa hai lần, chỉ những game có thành tựu mới mới được hỏi. Với một thư viện lớn, việc đó giúp cả Steam lẫn bạn đỡ phải chờ rất nhiều. (3.4.3) |
| `trophy_batch` | 50 | Tủ cúp – Số game mỗi câu hỏi gửi Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Tủ cúp – Nghỉ giữa hai câu hỏi, giây [0.5–30] (3.4.3) |
| `trophy_desktop` | bật | Tủ cúp – Thông báo trên PC này (3.4.3) |
| `trophy_phone` | bật | Tủ cúp – Thông báo trên điện thoại (3.4.3) |
| `pile_on` | bật | Chồng game đáng xấu hổ – Để mắt tới chồng game. Xem vài lần mỗi ngày và mỗi ngày ghi lại một lần chồng game cao bao nhiêu, dùng cho biểu đồ và thông báo. Không hỏi Steam gì cho việc này. (3.4.4) |
| `pile_touch` | 15 | Chồng game đáng xấu hổ – Thật sự chơi dưới … phút = chưa từng đụng tới [0–600] (3.4.4) |
| `pile_rest` | 60 | Chồng game đáng xấu hổ – Bỏ dở sau … ngày không chơi [1–3650] (3.4.4) |
| `pile_time` | `main` | Chồng game đáng xấu hổ – Tính theo thời gian phá đảo nào: `main` = Cốt truyện (khuyên dùng) / `extra` = Cốt truyện kèm phần phụ / `full` = Tất cả (100%). Nếu thiếu, thời gian gần nhất khác sẽ được dùng. Thời gian do bạn tự đặt luôn thắng. (3.4.4) |
| `pile_done` | 100 | Chồng game đáng xấu hổ – Coi là phá đảo từ … % thời gian phá đảo [10–500]. Steam không cho biết bạn đã xem phần danh đề cuối hay chưa, nên đành dựa vào số giờ. Nếu một game bị sai, hãy đặt nó bằng tay trong danh sách. (3.4.4) |
| `pile_full` | bật | Chồng game đáng xấu hổ – Mọi thành tựu = tinh thông. Chỉ khi chính bạn đã mở khóa chúng. Những game mà chương trình này đã mở khóa thành tựu thì không tính, những game bạn chưa từng chơi cũng vậy. (3.4.4) |
| `pile_guess` | 0 | Chồng game đáng xấu hổ – Game không rõ thời gian: coi như … giờ (0 = để ngỏ) [0–1000]. Dùng cho thời gian còn lại và cho "đã phá đảo". Những thời gian như vậy được đánh dấu bằng ~. (3.4.4) |
| `pile_igdb` | bật | Chồng game đáng xấu hổ – Hỏi IGDB về thời gian còn thiếu. Chỉ khi có khóa IGDB miễn phí của riêng bạn, chính là khóa dùng cho thời gian phá đảo trong thư viện. Không có nó, chỉ thời gian đã lưu và thời gian tự đặt được tính. (3.4.4) |
| `pile_going` | bật | Chồng game đáng xấu hổ – Game tôi đang chơi dở cũng nằm trong chồng (3.4.4) |
| `pile_free` | tắt | Chồng game đáng xấu hổ – Tính cả game miễn phí (3.4.4) |
| `pile_family` | tắt | Chồng game đáng xấu hổ – Tính cả game mượn từ Gia đình Steam (3.4.4) |
| `pile_never` | `[]` | Chồng game đáng xấu hổ – Không đưa vào chồng. AppID, cách nhau bằng dấu phẩy: chẳng hạn benchmark và công cụ. (3.4.4) |
| `pile_order` | `near` | Chồng game đáng xấu hổ – Tiếp theo nên phá đảo game nào: `near` = Đi xa nhất trước / `short` = Còn ít thời gian nhất trước / `old` = Chờ lâu nhất trước / `long` = Còn nhiều thời gian nhất trước (3.4.4) |
| `pile_next_max` | 0 | Chồng game đáng xấu hổ – Chỉ đề xuất game còn nhiều nhất … giờ (0 = bao nhiêu cũng được) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Chồng game đáng xấu hổ – Tôi chơi … giờ mỗi tuần (0 = tự tính) [0–168]. Tính từ nhật ký chơi của bạn, hoặc từ hai tuần vừa qua trên Steam khi nhật ký còn mới. Treo không phải là chơi. (3.4.4) |
| `pile_pace_days` | 30 | Chồng game đáng xấu hổ – Tính từ … ngày gần nhất [7–365] (3.4.4) |
| `pile_cheer` | tắt | Chồng game đáng xấu hổ – Báo cho tôi khi tôi phá đảo xong một game (3.4.4) |
| `pile_report` | `none` | Chồng game đáng xấu hổ – Gửi tổng kết: `none` = Không bao giờ / `week` = Hằng tuần, vào thứ Hai / `month` = Hằng tháng, vào ngày mùng một (3.4.4) |
| `pile_hour` | 9 | Chồng game đáng xấu hổ – Không gửi tổng kết trước … giờ [0–23] (3.4.4) |
| `pile_desktop` | bật | Chồng game đáng xấu hổ – Thông báo trên PC này (3.4.4) |
| `pile_phone` | bật | Chồng game đáng xấu hổ – Thông báo trên điện thoại (3.4.4) |
| `gone_on` | bật | Không còn bán – Tự theo dõi cửa hàng. Chỉ khi đó mới biết được một game biến mất vào ngày nào. Tốn một câu hỏi tới Steam cho mỗi 200 game, không cần khóa hay đăng nhập. (3.4.7) |
| `gone_tell` | `none` | Không còn bán – Gửi thông báo: `none` = Không bao giờ / `gone` = Khi một game biến mất / `both` = Khi có game biến mất hoặc quay lại (3.4.7) |
| `gone_order` | `newest` | Không còn bán – Thứ tự danh sách: `newest` = Biến mất gần đây nhất trước / `name` = Theo tên / `hours` = Chơi nhiều nhất trước (3.4.7) |
| `gone_wishes` | tắt | Không còn bán – Theo dõi cả danh sách ước của tôi. Cái gì biến mất ở đó thì bạn không còn mua được từ Steam nữa. Những game như vậy được đánh dấu bằng một trái tim trong danh sách. (3.4.7) |
| `gone_elsewhere` | bật | Không còn bán – Kiểm tra xem nó có còn được bán ở quốc gia khác không. Hỏi cửa hàng Mỹ về các game bị thiếu (ở Mỹ thì hỏi cửa hàng Anh). Cái gì còn bán ở đó được ghi là "không có ở quốc gia của bạn". Quốc gia của bạn là quốc gia được đặt cho danh sách ước. (3.4.7) |
| `gone_apps` / `gone_tools` | tắt / tắt | Không còn bán – Cả chương trình / Cả công cụ (4.0.6) |
| `gone_demos` | tắt | Không còn bán – Cả demo và bản thử nghiệm. Chúng vốn chưa bao giờ được bán riêng. Khi trang cửa hàng đã mất, chỉ cái tên cho biết nó từng là gì, ví dụ "Playtest" hoặc "Demo". (4.0.6) |
| `gone_family` | tắt | Không còn bán – Tính cả game mượn từ Gia đình Steam (3.4.7) |
| `gone_sure` | 12 | Không còn bán – Xem lại lần hai sau … giờ rồi mới tính [0–72]. Cửa hàng Steam thỉnh thoảng cũng có ngày xấu trời. 0 = lần xem đầu đã tính. (3.4.7) |
| `gone_hours` | 24 | Không còn bán – Xem mỗi … giờ [6–336] (3.4.7) |
| `gone_batch` | 200 | Không còn bán – Số game mỗi câu hỏi gửi Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Không còn bán – Nghỉ giữa hai câu hỏi, giây [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Không còn bán – Bỏ qua các game này. AppID, có dấu phẩy ở giữa. Chúng không được tính trong danh sách lẫn trong tổng. (3.4.7) |
| `gone_desktop` | bật | Không còn bán – Thông báo trên PC này (3.4.7) |
| `gone_phone` | bật | Không còn bán – Thông báo trên điện thoại (3.4.7) |
| `addon_on` | bật | DLC cho game của bạn – Tự cập nhật giá. Một câu hỏi tới Steam cho mỗi 200 game và mỗi 200 DLC, không cần khóa hay đăng nhập. (3.4.9) |
| `addon_tell` | `none` | DLC cho game của bạn – Gửi thông báo: `none` = Không bao giờ / `sale` = Khi DLC còn thiếu giảm giá / `new` = Khi có DLC mới / `both` = Cả hai (3.4.9) |
| `addon_cut` | 50 | DLC cho game của bạn – Từ mức giảm giá này, tính bằng % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC cho game của bạn – Chỉ đến mức giá này (0 = tùy ý) [0–1000]. Theo loại tiền của cửa hàng của bạn. Chỉ áp dụng cho thông báo, danh sách luôn hiện tất cả. (3.4.9) |
| `addon_order` | `cut` | DLC cho game của bạn – Thứ tự danh sách: `cut` = Giảm nhiều nhất trước / `price` = Rẻ nhất trước / `name` = Theo tên / `game` = Theo game / `newest` = Mới phát hành trước (3.4.9) |
| `addon_games_order` | `near` | DLC cho game của bạn – Thứ tự các game: `near` = Thiếu ít nhất trước / `cost` = Rẻ nhất để đủ bộ trước / `name` = Theo tên / `hours` = Chơi nhiều nhất trước (3.4.9) |
| `addon_music` | bật | DLC cho game của bạn – Tính cả nhạc nền (3.4.9) |
| `addon_soon` | tắt | DLC cho game của bạn – Hiện cả DLC đã công bố (3.4.9) |
| `addon_off` | tắt | DLC cho game của bạn – Hiện DLC không mua được. Chúng không bao giờ bị tính là thiếu, vì chẳng ai có thể sưu tập đủ một game theo cách đó. (3.4.9) |
| `addon_family` | tắt | DLC cho game của bạn – Tính cả game mượn từ Gia đình Steam (3.4.9) |
| `addon_played` | 0 | DLC cho game của bạn – Chỉ game có ít nhất … giờ [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC cho game của bạn – Xem mỗi … giờ [6–336] (3.4.9) |
| `addon_days` | 7 | DLC cho game của bạn – Tìm DLC mới mỗi … ngày [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC cho game của bạn – Số game mỗi câu hỏi gửi Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC cho game của bạn – Nghỉ giữa hai câu hỏi, giây [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC cho game của bạn – Bỏ qua các game này. AppID của game hoặc của từng DLC, có dấu phẩy ở giữa. Chúng không được tính trong danh sách lẫn trong tổng. (3.4.9) |
| `addon_desktop` | bật | DLC cho game của bạn – Thông báo trên PC này (3.4.9) |
| `addon_phone` | bật | DLC cho game của bạn – Thông báo trên điện thoại (3.4.9) |
| `lo_on` | bật | Tùy chọn khởi chạy – Tự xem lại. Đọc đúng một tệp trên PC này. Không hỏi Steam gì cả. (3.5.0) |
| `lo_auto` | bật | Tùy chọn khởi chạy – Ghi thay đổi ngay khi Steam đóng. Tắt: chúng chờ đến khi bạn bấm “Ghi ngay”. Steam không bao giờ bị đóng vì việc này. (3.5.0) |
| `lo_notice` | bật | Tùy chọn khởi chạy – Ghi lại những gì bị đổi ngoài chương trình này. Không có việc này, những gì Steam đã quên sẽ không lấy lại được. (3.5.0) |
| `lo_order` | `name` | Tùy chọn khởi chạy – Thứ tự danh sách: `name` = Theo tên / `hours` = Chơi nhiều nhất trước / `changed` = Mới sửa trước (3.5.0) |
| `lo_minutes` | 60 | Tùy chọn khởi chạy – Xem lại mỗi … phút [5–1440] (3.5.0) |
| `lo_wait` | 10 | Tùy chọn khởi chạy – Chờ … giây sau khi Steam đã đóng [0–120] (3.5.0) |
| `lo_hints` | bật | Tùy chọn khởi chạy – Báo khi có gì trông như gõ nhầm. Một dấu ngoặc kép chưa đóng, một từ viết hai lần, thiếu %command%. Chỉ là gợi ý: một game hiểu được gì thì chỉ mình nó biết. (3.5.0) |
| `lo_tools` | tắt | Tùy chọn khởi chạy – Cả những gì không có trong thư viện của bạn. Game đã hoàn tiền và công cụ thường để lại tùy chọn khởi chạy của chúng. Ở đây Steam chỉ nêu con số của chúng. (3.5.0) |
| `lo_keep` | 365 | Tùy chọn khởi chạy – Giữ các thay đổi trong … ngày (0 = mãi mãi) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Tùy chọn khởi chạy – Số bản sao tệp của Steam [1–50]. Trước mỗi lần ghi, một bản được tạo ra. Khi có nhiều hơn, bản cũ nhất phải đi. (3.5.0) |
| `lo_desktop` | bật | Tùy chọn khởi chạy – Thông báo trên PC này (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Tùy chọn khởi chạy – Lưu làm mẫu (3.5.0) |
| `players_on` | bật | Số người chơi – Tự xem lại. Mỗi câu hỏi Steam chỉ trả lời cho một game. Vì vậy một thư viện lớn được hỏi từng nắm nhỏ rải đều trong ngày, không cần khóa hay đăng nhập. (3.5.2) |
| `players_hours` | 24 | Số người chơi – Xem mỗi … giờ [3–336] (3.5.2) |
| `players_tell` | `none` | Số người chơi – Gửi thông báo: `none` = Không bao giờ / `wake` = Khi một game tỉnh giấc / `fall` = Khi một game thiu thiu ngủ / `both` = Cả hai (3.5.2) |
| `players_order` | `most` | Số người chơi – Thứ tự danh sách: `most` = Nhiều người chơi nhất trước / `least` = Ít người chơi nhất trước / `change` = Chênh lệch lớn nhất trước / `name` = Theo tên / `hours` = Chơi nhiều nhất trước (3.5.2) |
| `players_tiny` | 20 | Số người chơi – Hầu như không ai: ít hơn … người chơi [2–1000] (3.5.2) |
| `players_big` | 10000 | Số người chơi – Đông nghẹt: từ … người chơi [100–1000000] (3.5.2) |
| `players_rise` | 200 | Số người chơi – Tỉnh giấc: nhiều hơn thường lệ ít nhất … % [20–5000] (3.5.2) |
| `players_fall` | 70 | Số người chơi – Thiu thiu ngủ: ít hơn thường lệ ít nhất … % [20–95] (3.5.2) |
| `players_least` | 50 | Số người chơi – … và ít nhất ngần này người chơi [1–100000]. Nếu không, từ một người lên bốn người đã là cơn sốt 300%. (3.5.2) |
| `players_days` | 14 | Số người chơi – Thường lệ là mức giữa của … ngày gần nhất [3–60]. Chương trình cần ba ngày số liệu của riêng mình rồi mới nói được thế nào là thường lệ với một game. (3.5.2) |
| `players_sure` | 3 | Số người chơi – Chỉ tính khi vẫn như vậy sau … giờ [0–72]. Bốn giờ sáng thì game nào cũng vắng. 0 = lần xem đầu đã tính. (3.5.2) |
| `players_played` | tắt | Số người chơi – Chỉ game tôi đã chơi (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | tắt / tắt / tắt | Số người chơi – Cả chương trình / Cả công cụ / Cả demo (4.0.6) |
| `players_family` | bật | Số người chơi – Tính cả game mượn từ Gia đình Steam (3.5.2) |
| `players_skip` | `[]` | Số người chơi – Bỏ qua các game này. AppID, có dấu phẩy ở giữa. Chúng không được tính trong danh sách lẫn trong tổng. (3.5.2) |
| `players_batch` | 200 | Số người chơi – Số game mỗi lần xem [20–2000]. Một lần tự xem hỏi về ngần này game, các game tiếp theo đến lượt sau 15 phút. Nút bấm thì hỏi về tất cả. (3.5.2) |
| `players_pause` | 1.5 | Số người chơi – Nghỉ giữa hai câu hỏi, giây [0.5–30] (3.5.2) |
| `players_keep` | 60 | Số người chơi – Giữ số liệu của từng ngày trong … ngày [7–365] (3.5.2) |
| `players_desktop` | bật | Số người chơi – Thông báo trên PC này (3.5.2) |
| `players_phone` | bật | Số người chơi – Thông báo trên điện thoại (3.5.2) |
| `cl_on` | bật | Bản lưu trên Steam Cloud – Luôn cập nhật danh sách. Cần đăng nhập web của Free Packages và mỗi lần một câu hỏi tới Steam. (3.5.3) |
| `cl_days` | 3 | Bản lưu trên Steam Cloud – Kiểm tra mỗi … ngày [1–90] (3.5.3) |
| `cl_copy` | tắt | Bản lưu trên Steam Cloud – Tự sao chép tệp mới và tệp đã đổi. Lần đầu có thể mất một lúc: mỗi game tốn một câu hỏi, mỗi tệp một lượt tải. (3.5.3) |
| `cl_dir` | `""` | Bản lưu trên Steam Cloud – Thư mục cho các bản chép. Trống = “Steam-Cloud” trong thư mục tài liệu của bạn. Mỗi game có một thư mục riêng. (3.5.3) |
| `cl_scope` | `all` | Bản lưu trên Steam Cloud – Game nào: `all` = Mọi game có tệp trên đám mây / `only` = Chỉ những game trong danh sách / `except` = Tất cả trừ những game trong danh sách / `absent` = Chỉ game chưa cài trên PC này (3.5.3) |
| `cl_games` | `[]` | Bản lưu trên Steam Cloud – Danh sách game (AppID). Các số cách nhau bằng dấu phẩy, ví dụ 620, 440. AppID nằm trong địa chỉ của trang cửa hàng. (3.5.3) |
| `cl_hidden` | tắt | Bản lưu trên Steam Cloud – Sao chép cả tệp của game đã ẩn. Khi đó tên của chúng sẽ nằm trên một thư mục cho ai cũng thấy. (3.5.3) |
| `cl_keep` | 3 | Bản lưu trên Steam Cloud – Số phiên bản cũ cần giữ của mỗi tệp [0–50]. Chúng nằm trong thư mục “_old” của game. 0 = phiên bản mới thay thế phiên bản cũ. (3.5.3) |
| `cl_recheck` | 14 | Bản lưu trên Steam Cloud – Xem lại từng game sau … ngày [1–365]. Danh sách của Steam chỉ cho thấy số lượng và dung lượng đã làm tròn. Một tệp đã đổi mà không lớn thêm được tìm ra bằng cách này. (3.5.3) |
| `cl_file_mb` | 500 | Bản lưu trên Steam Cloud – Bỏ qua tệp lớn hơn … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Bản lưu trên Steam Cloud – Chừa lại ít nhất … MB trống trên ổ đĩa (0 = không kiểm tra) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Bản lưu trên Steam Cloud – Nghỉ giữa hai câu hỏi, giây [0.5–30] (3.5.3) |
| `cl_order` | `size` | Bản lưu trên Steam Cloud – Thứ tự danh sách: `size` = Lớn nhất trước / `name` = Theo tên / `files` = Nhiều tệp nhất trước / `copied` = Sao chép gần nhất trước (3.5.3) |
| `cl_tell` | `trouble` | Bản lưu trên Steam Cloud – Thông báo về tệp đã sao chép: `trouble` = Chỉ khi có gì trục trặc / `all` = Mỗi khi có gì đó được chép / `none` = Không bao giờ (3.5.3) |
| `cl_desktop` | bật | Bản lưu trên Steam Cloud – Thông báo trên PC này (3.5.3) |
| `cl_phone` | bật | Bản lưu trên Steam Cloud – Thông báo trên điện thoại (3.5.3) |
| `jot_tell` | `none` | Ghi chú game – Nhắc tôi: `none` = Không bao giờ / `start` = Khi một game bắt đầu / `stop` = Khi một game kết thúc / `both` = Cả hai. Khi game bắt đầu, ghi chú của nó hiện ra; khi kết thúc, bạn được hỏi đã dừng ở đâu. Game do chương trình này treo thì không tính. (3.5.5) |
| `jot_scale` | `stars` | Ghi chú game – Chấm điểm theo: `stars` = Năm sao, có nửa sao / `ten` = 1 đến 10 / `hundred` = 1 đến 100 (3.5.5) |
| `jot_order` | `changed` | Ghi chú game – Thứ tự danh sách: `changed` = Mới sửa trước / `name` = Theo tên / `rating` = Điểm cao nhất trước / `hours` = Chơi nhiều nhất trước (3.5.5) |
| `jot_pinned` | tắt | Ghi chú game – Chỉ nhắc về game đã ghim (3.5.5) |
| `jot_known` | tắt | Ghi chú game – Khi kết thúc chỉ hỏi nếu game đã có ghi chú (3.5.5) |
| `jot_after` | 10 | Ghi chú game – Chỉ hỏi sau khi chơi được ngần ấy phút [0–600] (3.5.5) |
| `jot_again` | 60 | Ghi chú game – Hiện lại cùng ghi chú sớm nhất sau … phút [0–1440] (3.5.5) |
| `jot_show` | 300 | Ghi chú game – Số ký tự của ghi chú trong thông báo [20–1000] (3.5.5) |
| `jot_never` | `[]` | Ghi chú game – Không bao giờ nhắc về các game này (AppID, có dấu phẩy ở giữa) (3.5.5) |
| `jot_desktop` | bật | Ghi chú game – Thông báo trên PC này (3.5.5) |
| `jot_phone` | tắt | Ghi chú game – Thông báo trên điện thoại. Thông báo nêu tên game và nói rằng có một ghi chú. Những gì bạn viết không nằm trong đó. (3.5.5) |
| `shops_on` | tắt | Game từ cửa hàng khác – Tự đọc các danh sách. Chỉ cần cho thông báo. Không có nó, các tệp được đọc khi bạn mở trang. (3.5.6) |
| `shops_hours` | 24 | Game từ cửa hàng khác – Xem mỗi … giờ [1–336] (3.5.6) |
| `shops_tell` | `none` | Game từ cửa hàng khác – Gửi thông báo: `none` = Không bao giờ / `double` = Khi tôi có một game hai lần / `wish` = Khi tôi đã có một món mơ ước ở nơi khác / `both` = Cả hai (3.5.6) |
| `shops_order` | `name` | Game từ cửa hàng khác – Thứ tự danh sách: `name` = Theo tên / `shop` = Theo cửa hàng / `hours` = Chơi nhiều nhất trước (3.5.6) |
| `shops_epic` | bật | Game từ cửa hàng khác – Trình khởi chạy Epic Games. Biết các game bạn đã cài, và thường cả phần còn lại của thư viện Epic. (3.5.6) |
| `shops_galaxy` | bật | Game từ cửa hàng khác – GOG Galaxy (3.5.6) |
| `shops_linked` | bật | Game từ cửa hàng khác – Cả những gì được liên kết với GOG Galaxy. Nếu bạn đã liên kết Epic, Xbox, Ubisoft hoặc nơi khác trong Galaxy, game ở đó cũng được liệt kê. Steam được bỏ ra. (3.5.6) |
| `shops_heroic` | bật | Game từ cửa hàng khác – Trình khởi chạy Heroic Games. Biết Epic, GOG và Amazon, cả trên Linux và Mac. (3.5.6) |
| `shops_amazon` | bật | Game từ cửa hàng khác – Amazon Games (3.5.6) |
| `shops_loose` | bật | Game từ cửa hàng khác – Bỏ qua phiên bản khi so sánh. "Ultimate Edition" hay "GOTY" sau tên không được tính. Những kết quả khớp như vậy được đánh dấu "có lẽ". Bản remaster vẫn là game riêng. (3.5.6) |
| `shops_family` | tắt | Game từ cửa hàng khác – Tính cả game mượn từ Gia đình Steam (3.5.6) |
| `shops_wishes` | bật | Game từ cửa hàng khác – So sánh với danh sách ước Steam của tôi. Dùng danh sách ước mà chương trình này đọc gần nhất, nên không phải hỏi Steam. (3.5.6) |
| `shops_apart` | `[]` | Game từ cửa hàng khác – Không bao giờ so sánh các game này. Tên game, có dấu phẩy ở giữa, dành cho những game chỉ tình cờ trùng tên. Nhấp chuột phải trong danh sách cũng làm được việc này. (3.5.6) |
| `shops_desktop` | bật | Game từ cửa hàng khác – Thông báo trên PC này (3.5.6) |
| `shops_phone` | bật | Game từ cửa hàng khác – Thông báo trên điện thoại (3.5.6) |
| `comp_on` | bật | Chương trình cho game của bạn – Tự chạy và tự đóng các chương trình. Tắt: không có gì được chạy nữa. Những gì đang mở vẫn được đóng sau khi thoát game. (3.5.8) |
| `comp_linger` | 15 | Chương trình cho game của bạn – Chờ sau khi thoát game (giây) [0–600]. Một game bị sập hoặc chạy lại trong khoảng này sẽ không làm các chương trình bị đóng. (3.5.8) |
| `comp_grace` | 10 | Chương trình cho game của bạn – Thời gian để đóng (giây) [1–120]. Sau đó nó bị coi là chưa đóng. Chỉ đóng cưỡng bức khi bạn đã chọn thế cho chương trình đó. (3.5.8) |
| `comp_keep` | 100 | Chương trình cho game của bạn – Số mục trong lịch sử (0 = không) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Chương trình cho game của bạn – Gửi thông báo: `none` = Không bao giờ / `trouble` = Chỉ khi có trục trặc / `all` = Mỗi lần chạy và mỗi lần kết thúc (3.5.8) |
| `comp_never` | `[]` | Chương trình cho game của bạn – Game không bao giờ chạy chương trình nào (AppID, có dấu phẩy ở giữa) (3.5.8) |
| `comp_desktop` | bật | Chương trình cho game của bạn – Thông báo trên PC này (3.5.8) |
| `comp_phone` | tắt | Chương trình cho game của bạn – Thông báo trên điện thoại (3.5.8) |
| `mods_on` | bật | Mod Workshop – Theo dõi mod của tôi. Một câu hỏi tới Steam cho mỗi 100 mod, không cần khóa và không cần đăng nhập. (3.5.9) |
| `mods_hours` | 12 | Mod Workshop – Xem mỗi … giờ [1–336] (3.5.9) |
| `mods_fresh` | 14 | Mod Workshop – Coi là mới cập nhật trong … ngày [1–365] (3.5.9) |
| `mods_sure` | 6 | Mod Workshop – Chỉ báo mod biến mất sau … giờ [0–72]. Đến lúc đó, lần xem thứ hai phải cho cùng kết quả. Có tác giả chỉ ẩn mod trong chốc lát khi đang sửa nó. (3.5.9) |
| `mods_skip` | `[]` | Mod Workshop – Bỏ ra mod của các game này. Các số cách nhau bằng dấu phẩy, ví dụ 620, 440. AppID nằm trong địa chỉ của trang cửa hàng. (3.5.9) |
| `mods_copy` | tắt | Mod Workshop – Tự chép mod mới và mod đã đổi. Cần thêm đúng bằng chừng chỗ mà bản thân các mod đang chiếm. Danh sách cho thấy đó là bao nhiêu. (3.5.9) |
| `mods_dir` | `` | Mod Workshop – Thư mục cho các bản chép. Trống = “Steam-Workshop” trong thư mục tài liệu của bạn. Trong đó có một thư mục cho mỗi game, và trong thư mục ấy là một thư mục cho mỗi mod. (3.5.9) |
| `mods_scope` | `all` | Mod Workshop – Chép mod của những game nào: `all` = Mọi game có mod / `only` = Chỉ những game trong danh sách / `except` = Tất cả trừ những game trong danh sách (3.5.9) |
| `mods_games` | `[]` | Mod Workshop – Danh sách game (AppID). Các số cách nhau bằng dấu phẩy, ví dụ 620, 440. AppID nằm trong địa chỉ của trang cửa hàng. (3.5.9) |
| `mods_gone_only` | tắt | Mod Workshop – Chỉ chép mod đã biến mất. Tiết kiệm rất nhiều chỗ, nhưng Steam có thể nhanh tay hơn và xóa tệp trước khi chương trình kịp nhận ra. (3.5.9) |
| `mods_hidden` | tắt | Mod Workshop – Chép cả mod của game đã ẩn. Khi đó tên của chúng sẽ nằm trên một thư mục cho ai cũng thấy. (3.5.9) |
| `mods_keep` | 1 | Mod Workshop – Số phiên bản cũ giữ lại của mỗi mod [0–20]. Chúng nằm trong thư mục “_old” của game: đường lui khi một bản cập nhật làm hỏng bản lưu của bạn. 0 = phiên bản mới thay thế phiên bản cũ. (3.5.9) |
| `mods_item_mb` | 5000 | Mod Workshop – Bỏ ra những mod lớn hơn … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Mod Workshop – Chừa lại ít nhất … MB trống trên ổ đĩa (0 = không kiểm tra) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Mod Workshop – Thứ tự danh sách: `state` = Cái cần để ý trước / `changed` = Mới thay đổi trước / `name` = Theo tên / `game` = Theo game / `size` = Lớn nhất trước (3.5.9) |
| `mods_tell` | `none` | Mod Workshop – Thông báo về mod: `none` = Không bao giờ / `gone` = Chỉ khi có mod biến mất / `update` = Chỉ về bản cập nhật / `both` = Cả hai (3.5.9) |
| `mods_desktop` | bật | Mod Workshop – Thông báo trên PC này (3.5.9) |
| `mods_phone` | bật | Mod Workshop – Thông báo trên điện thoại (3.5.9) |
| `dl_on` | bật | Tải xuống của Steam – Trông chừng các lượt tải của Steam. Đọc những gì Steam vốn đã ghi trên PC này, và giữ một danh sách những gì đã xong. Không hỏi Steam gì qua mạng cho việc này. (3.4.6) |
| `dl_yield` | tắt | Tải xuống của Steam – Việc treo nhường đường cho lượt tải. Chỉ khi Steam giữ một lượt tải lại vì có thứ đang được treo. Thời gian chơi, thành tựu và thẻ bài tạm dừng cho đến khi tải xong tất cả, rồi tự chạy tiếp. Nếu bạn cho phép tải xuống trong lúc chơi ở Steam thì không cần đến nó. (3.4.6) |
| `dl_power` | `wait` | Tải xuống của Steam – Lượt tải và chế độ ngủ của PC: `off` = Không liên quan gì đến nhau / `wait` = PC thức cho đến khi tải xong tất cả (khuyên dùng) / `alone` = … và chỉ riêng lượt tải cũng có thể tắt PC sau đó. Cuối cùng xảy ra gì là do bạn chọn ở “Giấc ngủ của PC”; chừng nào ở đó chưa chọn gì, PC chỉ thức mà thôi. Những lượt tải bạn đã tạm dừng hoặc Steam hẹn để sau thì không tính. (3.4.6) |
| `dl_tell` | `none` | Tải xuống của Steam – Báo cho tôi khi có thứ tải xong: `none` = Không bao giờ / `each` = Từng game / `all` = Một lần, khi đã xong tất cả (3.4.6) |
| `dl_held` | tắt | Tải xuống của Steam – Báo cho tôi khi Steam giữ lại một lượt tải (3.4.6) |
| `dl_unit` | `bytes` | Tải xuống của Steam – Hiện tốc độ theo: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Tải xuống của Steam – Hành động khi bị giữ lại … phút [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Tải xuống của Steam – Nhường đường tối đa … phút [5–1440]. Sau đó việc treo chạy tiếp và chỉ nhường đường lần nữa cho một lượt tải khác. Nếu đã nhường mà vẫn không có gì được tải, việc treo chạy tiếp sau 15 phút. (3.4.6) |
| `dl_yield_from` | 0 | Tải xuống của Steam – Chỉ nhường đường từ … giờ [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Tải xuống của Steam – … đến … giờ [0–23]. Hai giờ giống nhau nghĩa là cả ngày. (3.4.6) |
| `dl_every` | 15 | Tải xuống của Steam – Khi còn thứ đang tải: kiểm tra mỗi … giây [5–600] (3.4.6) |
| `dl_calm` | 60 | Tải xuống của Steam – Ngoài ra: kiểm tra mỗi … giây [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Tải xuống của Steam – Chỉ báo cho tôi từ … MB [0–1000000] (3.4.6) |
| `dl_tools` | tắt | Tải xuống của Steam – Tính cả công cụ của chính Steam (Proton, gói thư viện phân phối lại) (3.4.6) |
| `dl_never` | `[]` | Tải xuống của Steam – Bỏ qua các game này. AppID, cách nhau bằng dấu phẩy. Không hiện, không báo, và việc treo không nhường đường cho chúng. (3.4.6) |
| `dl_keep` | 365 | Tải xuống của Steam – Giữ danh sách trong … ngày (0 = mãi mãi) [0–3650] (3.4.6) |
| `dl_desktop` | bật | Tải xuống của Steam – Thông báo trên PC này (3.4.6) |
| `dl_phone` | bật | Tải xuống của Steam – Thông báo trên điện thoại (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | bản lưu (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Tìm cả bản lưu của chúng (khuyên dùng) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Game bạn tự thêm vào Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Cả những game đã ẩn trong Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Liệt kê cả khi không biết nơi lưu nào (2.5.5) |
| `savegame_nonsteam_match` | folder | Tìm trong cơ sở dữ liệu (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Kiểm tra cả những nơi chỉ dành cho bản Steam (2.5.5) |
| `savegame_nonsteam_folders` | [] | Thư mục chứa game khác (cách nhau bằng ;) (2.5.5) |
| `savegame_own_games` | [] | Game riêng (2.5.5) |
| `savegame_registry_machine` | true | Cả các khóa cho mọi người dùng của PC (khôi phục chúng cần quyền quản trị viên) (2.5.5) |
| `savegame_registry_mode` | merge | Khi khôi phục (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Phanh an toàn – nhiều nhất bao nhiêu KB mỗi game (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | trình sửa bản lưu (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Bản lưu (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Bản lưu dễ hiểu bằng lời thường, menu gian lận và mod (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | dọn bộ sưu tập |
| `collections_auto_rules` | [] | quy tắc tự động riêng cho bộ sưu tập (1.5.3) |
| `collections_min_size` | 2 | bộ sưu tập nhỏ nhất của các quy tắc có sẵn (1.5.3) |
| `store_search_facts_limit` | 200 | số game được hỏi mỗi lần bấm “Tải thời gian phá đảo và ProtonDB” trong tìm kiếm cửa hàng (1.9.0) |
| `proton_cache_days` | 30 | số ngày trước khi hỏi lại ProtonDB về một game (1.9.0) |
| `proton_pause_ms` | 300 | nghỉ giữa hai câu hỏi tới ProtonDB, tính bằng mili giây (1.9.0) |
| `bundles_auto` | bật | Tự cập nhật khi danh sách quá cũ (2.1.1) |
| `bundles_cache_hours` | 24 | Quá cũ sau (giờ) (2.1.1) |
| `bundles_full_days` | 14 | Dò lại mọi số sau (ngày) (2.1.1) |
| `bundles_pause_ms` | 500 | Nghỉ giữa các câu hỏi (ms) (2.1.1) |
| `bundles_limit` | 5000 | Số dòng tối đa được hiện (0 = tất cả, khuyên dùng 5000) (2.1.1) |
| `bundles_double` | store | Nhấp đúp (2.1.1) |
| `cart_max_items` | 50 | Tối đa mỗi lần bấm (2.1.1) |
| `cart_batch` | 10 | Gửi cùng nhau (2.1.1) |
| `cart_pause_ms` | 1000 | Nghỉ giữa hai lần gửi (ms) (2.1.1) |
| `cart_confirm` | bật | Hiện danh sách với giá hôm nay trước (2.1.1) |
| `cart_warn_total` | 50 | Hỏi lại lần nữa khi vượt (€, 0 = không bao giờ) (2.1.1) |
| `cart_unmark` | bật | Sau đó bỏ các dấu (2.1.1) |
| `cart_open` | browser | Sau đó (2.1.1) |
| `pkgs_on` | tắt | Lưu đệm toàn bộ danh mục gói (2.1.9) |
| `pkgs_scope` | hidden | Phạm vi (2.1.9) |
| `pkgs_stream` | bật | Làm mới các gói đã đổi từ danh sách thay đổi của Steam (2.1.9) |
| `pkgs_minutes` | 5 | Xem danh sách thay đổi mỗi (phút) (2.1.9) |
| `pkgs_full_days` | 30 | Đi qua tất cả lần nữa sau (ngày) (2.1.9) |
| `pkgs_recent` | 100000 | Số gói mới nhất trong lượt ngắn (2.1.9) |
| `pkgs_pause_ms` | 500 | Nghỉ giữa các câu hỏi (ms) (2.1.9) |
| `pkgs_single` | tắt | Hiện cả gói chỉ có một game trong tìm kiếm gói (2.1.9) |
| `mkt_on` | tắt | Giữ cả chợ Steam trong bộ nhớ đệm (2.3.8) |
| `mkt_scope` | all | Tải những gì (2.3.8) |
| `mkt_auto` | bật | Tự động cập nhật (2.3.8) |
| `mkt_days` | 7 | Cập nhật mỗi (ngày) (2.3.8) |
| `mkt_pause` | 5 | Nghỉ giữa hai câu hỏi (giây) (2.3.8) |
| `mkt_rest_minutes` | 5 | Nghỉ sau "quá nhiều yêu cầu" (phút, mỗi lần tăng gấp đôi) (2.3.8) |
| `mkt_only` | "" | Chỉ các game này (AppID) (2.3.8) |
| `mkt_skip` | "" | Bỏ ra các game này (AppID) (2.3.8) |
| `mkt_points` | 60 | Số giá trước đây giữ cho mỗi vật phẩm (2.3.8) |
| `mkt_results` | 1000 | Số kết quả tối đa mỗi lần tìm (2.3.8) |
| `mkt_convert` | bật | Đổi giá sang loại tiền của tôi (2.3.8) |
| `mh_on` | tắt | Tải lịch sử giá của mọi vật phẩm (2.4.4) |
| `mh_scope` | all | Tải những gì (2.4.4) |
| `mh_own_first` | bật | Vật phẩm của tôi trước mọi thứ khác (2.4.4) |
| `mh_order` | offers | Cái gì đi trước (2.4.4) |
| `mh_days` | 0 | Hỏi lại Steam về một lịch sử (2.4.4) |
| `mh_keep_days` | 0 | Giữ bao nhiêu lịch sử (2.4.4) |
| `mh_min_offers` | 0 | Chỉ vật phẩm có ít nhất ngần này lượt rao bán (2.4.4) |
| `mh_min_price` | 0.0 | Chỉ vật phẩm từ giá này (đô la Mỹ) (2.4.4) |
| `mh_only` | "" | Chỉ các game này (AppID) (2.4.4) |
| `mh_skip` | "" | Bỏ ra các game này (AppID) (2.4.4) |
| `mh_pause` | 8 | Nghỉ giữa hai câu hỏi (giây) (2.4.4) |
| `mh_adapt` | bật | Tự chậm lại sau "quá nhiều yêu cầu" (2.4.4) |
| `mh_rest_minutes` | 5 | Nghỉ sau "quá nhiều yêu cầu" (phút, mỗi lần tăng gấp đôi) (2.4.4) |
| `mh_cap_gb` | 10 | Tệp này được lớn tối đa (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Luôn để trống ngần này trên ổ đĩa (GB) (2.4.4) |
| `swap_need` | missing | Trao đổi thẻ – Bạn nhận (2.6.5) |
| `swap_fair` | missing | Trao đổi thẻ – Người kia nhận (2.6.5) |
| `swap_keep` | 1 | Trao đổi thẻ – Bạn giữ lại bao nhiêu mỗi loại thẻ (2.6.5) |
| `swap_max` | 20 | Trao đổi thẻ – Nhiều nhất ngần này trao đổi mỗi đề nghị (0 = tất cả) (2.6.5) |
| `swap_foil` | bật | Trao đổi thẻ – Trao đổi cả thẻ foil (chỉ foil đổi foil) (2.6.5) |
| `swap_skip_full` | bật | Trao đổi thẻ – Bỏ ra những huy hiệu đã ở cấp cao nhất (2.6.5) |
| `swap_keep_theirs` | 1 | Trao đổi thẻ – Người kia giữ lại bao nhiêu mỗi loại thẻ (2.6.5) |
| `swap_max_loss` | 0.0 | Trao đổi thẻ – Thẻ của bạn được đắt hơn tối đa ngần này (0 = bao nhiêu cũng được) (2.6.5) |
| `swap_skip_games` | – | Trao đổi thẻ – Bỏ qua các game này (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Trao đổi thẻ – Để riêng các thẻ của một đề nghị đã mở trong ngần này ngày (0 = không) (2.6.5) |
| `swap_most` | 50 | Trao đổi thẻ – Nhiều nhất ngần này người mỗi lần tìm (0 = tất cả) (2.6.5) |
| `swap_pause` | 8 | Trao đổi thẻ – Nghỉ giữa hai câu hỏi (giây) (2.6.5) |
| `swap_login` | tắt | Trao đổi thẻ – Đọc bằng đăng nhập của chính bạn (hiện cả những kho đồ chỉ mở cho bạn bè) (2.6.5) |
| `swap_fill` | bật | Trao đổi thẻ – Ghi tên các thẻ trong liên kết tới trang trao đổi (2.6.5) |
| `swap_only` | tắt | Trao đổi thẻ – Chỉ liệt kê người có trao đổi hợp (2.6.5) |
| `swap_hours` | 12 | Trao đổi thẻ – Thẻ của bạn bè được coi là còn mới trong ngần này giờ (2.6.5) |
| `swap_people` | [] | Trao đổi thẻ – Thêm người (2.6.5) |
| `swap_hidden` | [] | Trao đổi thẻ – Không bao giờ hỏi người này (2.6.5) |
| `buy_goal` | `set` | Mua thẻ còn thiếu – Mục tiêu: `set` = hoàn thành mỗi bộ một lần / `level` = đến cấp huy hiệu đã chọn (4.0.1) |
| `buy_level` | 5 | Mua thẻ còn thiếu – Gom thẻ đến cấp huy hiệu này [1–5] (3.2.7) |
| `buy_foil` | tắt | Mua thẻ còn thiếu – Cả huy hiệu foil (đắt) (3.2.7) |
| `buy_min_have` | 1 | Mua thẻ còn thiếu – Chỉ bộ đã có ít nhất chừng này thẻ khác nhau (0 = cả bộ chưa bắt đầu) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Mua thẻ còn thiếu – Chỉ bộ đã đủ ít nhất chừng này phần trăm [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Mua thẻ còn thiếu – Chỉ game có ít nhất chừng này giờ [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Mua thẻ còn thiếu – Chừng này bộ trong một lần (0 = tất cả) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Mua thẻ còn thiếu – Bộ nào đứng trước: `fewest` = thiếu ít thẻ nhất / `cheap` = rẻ nhất / `played` = chơi nhiều nhất trước / `name` = theo tên (3.2.7) |
| `buy_max_card` | 0 | Mua thẻ còn thiếu – Bỏ ra bộ có thẻ đắt hơn mức này (0 = không giới hạn) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Mua thẻ còn thiếu – Bỏ ra bộ có tổng giá cao hơn mức này (0 = không giới hạn) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Mua thẻ còn thiếu – Không vượt quá số tiền này trong một lần (0 = không giới hạn) [0–100000] (3.2.7) |
| `buy_skip_drops` | tắt | Mua thẻ còn thiếu – Bỏ ra game vẫn còn rơi thẻ miễn phí (3.2.7) |
| `buy_skip_games` | – | Mua thẻ còn thiếu – Bỏ qua các game này (AppID) (3.2.7) |
| `buy_again_days` | 1 | Mua thẻ còn thiếu – Không đề xuất lại một bộ trong chừng này ngày sau khi đã mở nó trên Steam [0–60] (3.2.7) |
| `buy_per_page` | 15 | Mua thẻ còn thiếu – Số thẻ khác nhau trên một trang Steam [1–100] (3.2.7) |
| `buy_open` | bật | Mua thẻ còn thiếu – Khi mở trang, đọc lại những gì đã quá cũ (3.2.7) |
| `buy_pause` | 3 | Mua thẻ còn thiếu – Nghỉ giữa hai câu hỏi (giây) [1–60] (3.2.7) |
| `buy_hours` | 6 | Mua thẻ còn thiếu – Thẻ và giá được coi là còn mới trong chừng này giờ [1–720] (3.2.7) |
| `buy_all` | bật | Mua thẻ còn thiếu – Đọc dần giá của mọi bộ phù hợp ở chế độ nền (3.9.8) |
| `buy_all_pause` | 8 | Mua thẻ còn thiếu – Nghỉ giữa hai câu hỏi ở chế độ nền (giây) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Mua thẻ còn thiếu – Đọc lại giá ở chế độ nền sau chừng này ngày [1–90] (3.9.8) |
| `fc_by` | `total` | So sánh với bạn bè – Thứ hạng tính theo: `total` = tổng số giờ / `recent` = hai tuần vừa qua (3.1.2) |
| `fc_view` | `friends` | So sánh với bạn bè – Hiện trước: `friends` = Bạn bè / `together` = Một người bạn / `games` = Từng game (3.1.2) |
| `fc_open` | bật | So sánh với bạn bè – Khi mở trang, đọc lại những gì đã quá cũ (3.1.2) |
| `fc_free` | bật | So sánh với bạn bè – Tính cả game miễn phí đã chơi (3.1.2) |
| `fc_private` | bật | So sánh với bạn bè – Liệt kê cả bạn bè không hiện số giờ (3.1.2) |
| `fc_played` | tắt | So sánh với bạn bè – Chỉ game cả hai đã chơi (3.1.2) |
| `fc_min_hours` | 0 | So sánh với bạn bè – Game: chỉ từ chừng này giờ (0 = tất cả) [0–10000] (3.1.2) |
| `fc_skip_games` | – | So sánh với bạn bè – Bỏ qua các game này (AppID) (3.1.2) |
| `fc_most` | 0 | So sánh với bạn bè – Nhiều nhất chừng này bạn bè trong một lần (0 = tất cả) [0–2000] (3.1.2) |
| `fc_pause` | 1 | So sánh với bạn bè – Nghỉ giữa hai câu hỏi (giây) [0–60] (3.1.2) |
| `fc_hours` | 24 | So sánh với bạn bè – Số giờ của bạn bè được coi là còn mới trong chừng này giờ [1–720] (3.1.2) |
| `fc_hidden` | [] | So sánh với bạn bè – Không bao giờ hỏi người này (3.1.2) |
| `ng_kind` | `any` | Tối chơi game – Chơi được kiểu gì: `any` = Mọi game nhiều người chơi / `online` = Trực tuyến / `coop` = Cùng nhau (co-op) / `versus` = Đấu với nhau / `couch` = Chung một ghế sofa / `lan` = Trong mạng nội bộ (3.6.7) |
| `ng_show` | `any` | Tối chơi game – Ai có game: `any` = Mọi game chơi được / `all` = Ai cũng có / `share` = Một bản là đủ / `buy` = Có người chưa có (3.6.7) |
| `ng_sort` | `played` | Tối chơi game – Thứ tự: `played` = Nhiều giờ chơi cộng lại nhất / `fresh` = Ít chơi nhất trước / `liked` = Đánh giá tốt nhất trước / `name` = Theo tên / `price` = Rẻ nhất trước (3.6.7) |
| `ng_played` | `any` | Tối chơi game – Đã chơi đến đâu: `any` = Mới và quen / `new` = Mới với tất cả / `known` = Ai cũng biết (3.6.7) |
| `ng_missing` | 1 | Tối chơi game – Gợi ý mua khi số người chưa có game nhiều nhất là (0 = không bao giờ) [0–10] (3.6.7) |
| `ng_price` | 0 | Tối chơi game – Gợi ý mua tới mức giá này mỗi người (0 = giá nào cũng được) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Tối chơi game – Đánh giá: ít nhất chừng này phần trăm tích cực (0 = bao nhiêu cũng được) [0–100] (3.6.7) |
| `ng_share` | bật | Tối chơi game – Tính cả game có Remote Play Together, chỉ cần một bản là đủ (3.6.7) |
| `ng_free` | bật | Tối chơi game – Hiện game miễn phí mà ai đó còn phải thêm vào thư viện (3.6.7) |
| `ng_most` | 2000 | Tối chơi game – Hỏi cửa hàng về nhiều nhất chừng này game [100–20000] (3.6.7) |
| `ng_open` | bật | Tối chơi game – Đọc phần còn thiếu ngay khi nhóm thay đổi (3.6.7) |
| `ng_names` | bật | Tối chơi game – Ghi trong văn bản đã chép ai chưa có game (3.6.7) |
| `ng_skip` | – | Tối chơi game – Bỏ qua các game này (AppID) (3.6.7) |
| `ng_hours` | 24 | Tối chơi game – Thông tin từ cửa hàng có giá trị trong chừng này giờ [1–168] (3.6.7) |
| `fa_by` | `unlocked` | So sánh thành tựu – Thứ hạng tính theo: `unlocked` = thành tựu đã mở khóa / `perfect` = game đạt 100% / `average` = mức hoàn thành trung bình (3.2.6) |
| `fa_view` | `friends` | So sánh thành tựu – Hiện trước: `friends` = Bạn bè / `together` = Một người bạn / `games` = Từng game (3.2.6) |
| `fa_show` | `all` | So sánh thành tựu – Với một người bạn, hiện: `all` = mọi game / `theirs` = bạn bè của bạn có nhiều hơn / `mine` = bạn có nhiều hơn (3.2.6) |
| `fa_open` | bật | So sánh thành tựu – Khi mở trang, đọc lại những gì đã quá cũ (3.2.6) |
| `fa_secret` | tắt | So sánh thành tựu – Hiện nội dung của thành tựu ẩn (3.2.6) |
| `fa_started` | tắt | So sánh thành tựu – Chỉ game cả hai đã bắt đầu (3.2.6) |
| `fa_min_total` | 0 | So sánh thành tựu – Game: chỉ từ chừng này thành tựu (0 = tất cả) [0–5000] (3.2.6) |
| `fa_unplayed` | tắt | So sánh thành tựu – Hỏi cả về game chưa có thời gian chơi (nhiều câu hỏi tới Steam hơn) (3.2.6) |
| `fa_most` | 0 | So sánh thành tựu – Nhiều nhất chừng này bạn bè trong một lần (0 = tất cả) [0–2000] (3.2.6) |
| `fa_pause` | 1 | So sánh thành tựu – Nghỉ giữa hai câu hỏi (giây) [0–60] (3.2.6) |
| `fa_single` | 50 | So sánh thành tựu – Nếu Steam chỉ trả lời từng game một: hỏi về nhiều nhất chừng này game mỗi người bạn (0 = không hỏi) [0–500] (3.2.6) |
| `fa_hours` | 72 | So sánh thành tựu – Thành tựu của bạn bè được coi là còn mới trong chừng này giờ [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Chế độ tự hủy – Đồng hồ an toàn (giây, ít nhất 120) (2.6.6) |
| `boom_what` | `idle` | Chế độ tự hủy – Kiểu tự hủy. "Chạy thật" nghĩa là: Steam mở game như thể bạn đã bấm Chơi. Chương trình, công cụ và game còn cần cập nhật bị để ngoài, và mọi thứ mà các lớp bảo vệ chặn lại cũng vậy. Game chạy qua một trình khởi chạy khác có thể bạn phải tự đóng. `idle` = Treo toàn bộ thư viện / `real` = Chạy thật mọi game đã cài / `both` = Cả hai: game đã cài chạy thật, còn lại treo (3.0.2) |
| `boom_phone` | tắt | Chế độ tự hủy – Điện thoại được phép bật chế độ này. Tắt (khuyên dùng): không điện thoại nào bật được nó, kể cả điện thoại quản trị. Dừng thì lúc nào cũng được. Công tắc này chỉ đổi được ở đây, trên PC. (3.0.2) |
| `boom_real_pause` | 5.0 | Chế độ tự hủy – Game thật: nghỉ giữa hai game (giây) (3.0.2) |
| `boom_real_max` | 0 | Chế độ tự hủy – Game thật: nhiều nhất (0 = tất cả) (3.0.2) |
| `boom_real_grace` | 10 | Chế độ tự hủy – Game thật: thời gian để tự đóng (giây) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Chế độ tự hủy – Chạy những gì (2.6.6) |
| `boom_excluded` | tắt | Chế độ tự hủy – Chạy cả game bị loại trừ (2.6.6) |
| `boom_wave` | 10 | Chế độ tự hủy – Số game mỗi đợt (2.6.6) |
| `boom_wave_pause` | 1.0 | Chế độ tự hủy – Nghỉ giữa hai đợt (giây) (2.6.6) |
| `boom_minutes` | 0 | Chế độ tự hủy – Kết thúc sau (phút, 0 = đến khi tôi dừng) (2.6.6) |
| `boom_min_free_mb` | 0 | Chế độ tự hủy – Phanh khẩn cấp: kết thúc khi xuống dưới (MB bộ nhớ trống, 0 = tắt) (2.6.6) |
| `boom_low_priority` | bật | Chế độ tự hủy – Nhường bộ xử lý cho Windows và nhật ký trước (2.6.6) |
| `boom_resume` | bật | Chế độ tự hủy – Sau đó chạy tiếp những gì đã chạy trước đó (2.6.6) |
| `boom_backup` | bật | Chế độ tự hủy – Sao lưu cài đặt và cơ sở dữ liệu trước khi chạy (2.6.6) |
| `boom_beat_seconds` | 1.0 | Chế độ tự hủy – Nhật ký sập: ghi trạng thái mỗi (giây) (2.6.6) |
| `boom_keep_logs` | 10 | Chế độ tự hủy – Số nhật ký sập cần giữ (2.6.6) |
| `mw_on` | bật | Báo giá – Kiểm tra giá của danh sách theo dõi (khuyên dùng) (2.6.1) |
| `mw_minutes` | 30 | Báo giá – Kiểm tra mỗi … phút (2.6.1) |
| `mw_desktop` | bật | Báo giá – Thông báo trên PC này (2.6.1) |
| `mw_phone` | bật | Báo giá – Thông báo trên điện thoại (2.6.1) |
| `mw_quiet` | tắt | Báo giá – Giờ yên tĩnh: không báo giá trong thời gian này (2.6.1) |
| `mw_quiet_from` | 22 | Báo giá – Yên tĩnh từ (giờ) (2.6.1) |
| `mw_quiet_to` | 8 | Báo giá – Yên tĩnh đến (giờ) (2.6.1) |
| `mw_quiet_do` | later | Báo giá – Lần báo trong giờ yên tĩnh (2.6.1) |
| `mw_new_drop` | 10 | Báo giá – Báo khi giá giảm … % (0 = không) (2.6.1) |
| `mw_new_rise` | 0 | Báo giá – Báo khi giá tăng … % (0 = không) (2.6.1) |
| `mw_new_days` | 7 | Báo giá – Thay đổi được tính trong (2.6.1) |
| `mw_new_once` | tắt | Báo giá – Chỉ báo một lần, rồi tắt (2.6.1) |
| `mw_source` | lowest | Báo giá – Tính theo giá nào (2.6.1) |
| `mw_confirm` | 1 | Báo giá – Chỉ báo sau ngần này lần kiểm tra liên tiếp (2.6.1) |
| `mw_rearm` | 3 | Báo giá – Sẵn sàng báo lại khi giá đã quay ngược … % (2.6.1) |
| `mw_more` | 10 | Báo giá – Báo lại nếu giá đi thêm … % nữa (0 = không) (2.6.1) |
| `mw_repeat_hours` | 0 | Báo giá – Nhắc tôi mỗi … giờ khi giá còn như vậy (0 = không) (2.6.1) |
| `mw_min_sold` | 0 | Báo giá – Chỉ báo nếu bán được ít nhất ngần này trong 24 giờ (2.6.1) |
| `mw_pause` | 8 | Báo giá – Nghỉ giữa hai câu hỏi (giây) (2.6.1) |
| `mw_adapt` | bật | Báo giá – Tự chậm lại sau "quá nhiều yêu cầu" (2.6.1) |
| `mw_rest_minutes` | 5 | Báo giá – Nghỉ sau "quá nhiều yêu cầu" (phút, mỗi lần tăng gấp đôi) (2.6.1) |
| `mw_log_most` | 200 | Báo giá – Số lần báo trước đây được giữ (2.6.1) |
| `cleanup_steam_leftovers` | bật | Đồ còn sót của Steam |

## Điều khiển từ điện thoại
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `remote_enabled` | tắt | bật/tắt |
| `remote_port` | 8765 | cổng |
| `remote_address` (2.2.3) | – | Địa chỉ trong mã QR; trống = địa chỉ đầu tiên (mạng nhà) |
| `remote_tls` | bật | mã hóa |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | gia hạn chứng chỉ |
| `remote_relay` (2.1.6) | tắt | Ở nhà và khi ra ngoài |
| `remote_relay_url` | – | Địa chỉ của hộp thư |
| `remote_relay_access` / `remote_relay_key` | – | Hai khóa của hộp thư, được lưu ở dạng mã hóa |
| `remote_relay_actions` | bật | Điều khiển cả khi ra ngoài (tắt: chỉ xem) |
| `remote_relay_login` | bật | Đăng nhập Steam cả khi ra ngoài |
| `remote_relay_log` | bật | Hiện nhật ký cả khi ra ngoài |
| `remote_phones` (2.5.7) | – | Các điện thoại đã ghép đôi cùng khóa và quyền của chúng, được lưu ở dạng mã hóa |
| `remote_new_role` | `control` | Quyền của điện thoại mới ghép đôi (`read`, `control`) |
| `remote_relay_admin` | bật | Điện thoại quản trị được quản lý điện thoại cả khi ra ngoài |
| `remote_control_login` | bật | Điện thoại có quyền “Điều khiển” cũng được đăng nhập Steam |
| `remote_control_settings` (2.9.8) | bật | Điện thoại có quyền “Điều khiển” được đổi cài đặt của chương trình. Các trang về quyền truy cập, đăng nhập và dịch vụ khác luôn cần điện thoại quản trị. |
| `remote_sync_phones` (3.1.5) | bật | Điện thoại đã ghép đôi được phép đổi cài đặt sẽ dùng chung cài đặt của PC này |
| `remote_friends` (3.2.1) | `all` | Điện thoại được xem so sánh với bạn bè: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Khi đó tên và số giờ của bạn bè đi từ PC này sang điện thoại, luôn qua đường truyền mã hóa. Điện thoại không lưu gì trong số đó. |
| `remote_friend_achievements` (3.2.6) | `same` | Điện thoại được xem so sánh thành tựu: `same` = Như với số giờ / `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Khi đó tên của bạn bè và thành tựu của họ đi từ PC này sang điện thoại, luôn qua đường truyền mã hóa. Dù sao Steam cũng cho mọi người thấy cả hai, và điện thoại không lưu gì trong số đó. |
| `remote_night` (3.6.7) | `same` | Điện thoại được xem tối chơi game: `same` = Như với số giờ / `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Khi đó tên bạn bè và những game họ có đi từ PC này tới điện thoại, luôn qua đường truyền mã hóa. Steam vốn đã hiện cả hai cho mọi người, và điện thoại không lưu lại gì. |
| `remote_paid` (3.3.0) | `admin` | Điện thoại nào được xem giá đã trả: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Khi đó những gì bạn đã mua và giá của chúng đi từ PC này sang các điện thoại ấy, chỉ qua đường truyền mã hóa. Không đọc và không gửi dữ liệu thanh toán nào. |
| `remote_wishes` (3.3.3) | `all` | Những điện thoại nào được xem danh sách ước: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Khi đó danh sách, giá và mong muốn của bạn đi từ PC này sang các điện thoại ấy, chỉ qua đường truyền mã hóa. Muốn sửa một mong muốn thì cần điện thoại được điều khiển. |
| `remote_saves` (3.3.4) | `all` | Những điện thoại nào được xem các bản sao lưu bản lưu: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Chỉ tên game cùng ngày và dung lượng của các bản sao lưu đi sang các điện thoại ấy, không bao giờ là một tệp. Điện thoại được điều khiển cũng có thể bắt đầu một lần sao lưu. |
| `remote_level` (3.3.5) | `all` | Những điện thoại nào được xem cấp độ Steam: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Cấp độ, XP của bạn và các huy hiệu của con đường rẻ nhất đi sang các điện thoại ấy. Điện thoại được điều khiển cũng có thể bảo PC hỏi lại Steam. |
| `remote_steam_check` (3.3.7) | `all` | Điện thoại được xem phần kiểm tra Steam: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Trang này chỉ cho biết câu trả lời nào đúng như mong đợi, không bao giờ cho biết trong đó viết gì. |
| `remote_shots` (3.3.8) | `all` | Những điện thoại nào được xem có bao nhiêu ảnh chụp màn hình: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Chỉ tên game, số lượng, ngày và dung lượng đi sang các điện thoại ấy. Điện thoại được điều khiển cũng có thể cho chép các ảnh mới. |
| `remote_shot_pics` (3.3.8) | `off` | Những điện thoại nào được xem ảnh nhỏ của ảnh chụp màn hình: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Tắt cho đến khi bạn bật lên, vì ảnh chụp có thể lộ tin nhắn hoặc tên. Chỉ ảnh xem trước nhỏ của Steam được gửi, rộng khoảng 200 pixel, qua đường truyền mã hóa, và chỉ khi bạn mở một game trong ứng dụng. Điện thoại không lưu nó. |
| `remote_room` (3.4.0) | `all` | Ai được xem các ổ đĩa và game đã cài: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại nhận tên ngắn của mỗi ổ đĩa, chỗ còn trống, cùng tên, dung lượng, số giờ của bạn, lần chơi gần nhất và tuổi của bản sao lưu bản lưu của từng game. Không có thư mục nào. Từ điện thoại không gỡ cài đặt được gì. |
| `remote_diary` (3.4.1) | `all` | Ai được xem nhật ký chơi: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại nhận thông tin bạn chơi game nào, khi nào và bao lâu, cùng số giờ thật của thư viện. Từ điện thoại không sửa hay xóa được gì. |
| `remote_trophies` (3.4.3) | `all` | Tủ cúp trên điện thoại: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại nhận tên các thành tựu hiếm nhất của bạn kèm game, điểm và các tổng số. Game đã ẩn bị để ngoài. |
| `remote_pile` (3.4.4) | `all` | Ai được xem chồng game đáng xấu hổ: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại nhận tên các game của bạn kèm trạng thái, số giờ của bạn, thời gian phá đảo và lần gần nhất bạn thật sự chơi. Nó cũng đặt được trạng thái của một game. |
| `remote_gone` (3.4.7) | `all` | Game không còn bán trên điện thoại: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại nhận tên các game này, chúng biến mất từ khi nào và số giờ của bạn trong đó, theo yêu cầu thì cả những game trong danh sách ước. Game đã ẩn bị để ngoài. |
| `remote_addons` (3.4.9) | `all` | DLC cho game của bạn trên điện thoại: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại nhận tên và giá của các DLC còn thiếu, và số DLC bạn có của mỗi game. Game đã ẩn bị để ngoài. |
| `remote_launch` (3.5.0) | `control` | Tùy chọn khởi chạy trên điện thoại: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Chỉ để đọc: tùy chọn khởi chạy có thể mở bất kỳ chương trình nào, nên chỉ sửa được trên PC. Mật khẩu và khóa trong đó bị bôi đen, game đã ẩn bị để ngoài. |
| `remote_players` (3.5.2) | `all` | Số người chơi trên điện thoại: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại nhận tên các game của bạn, số người đang chơi chúng và số giờ của bạn. Game đã ẩn bị để ngoài. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud trên điện thoại: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại thấy các game kèm số lượng và dung lượng tệp, không bao giờ thấy tên hay nội dung tệp. Các bản chép luôn về PC. Game đã ẩn bị để ngoài. |
| `remote_jotter` (3.5.5) | `control` | Ghi chú game trên điện thoại: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại nhận mọi thứ bạn đã viết, điểm bạn chấm, các trạng thái và số giờ của bạn, luôn được mã hóa. Nó không giữ lại gì. Điện thoại được điều khiển cũng viết được. Game đã ẩn bị để ngoài. |
| `remote_shops` (3.5.6) | `all` | Game từ cửa hàng khác trên điện thoại: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại nhận tên game, cửa hàng, game đã cài hay chưa, số giờ của bạn và game tương ứng trên Steam. Nó không bao giờ nhận một thư mục. Game đã ẩn bị để ngoài. |
| `remote_companions` (3.5.8) | `control` | Chương trình cho game trên điện thoại: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại thấy tên các chương trình, chúng có đang mở không và chuyện gì xảy ra gần nhất, không bao giờ thấy tệp hay thư mục. Điện thoại được điều khiển có thể bật hoặc tắt một chương trình. Chúng không thêm được, cũng không khởi động được chương trình nào. |
| `remote_mods` (3.5.9) | `all` | Mod Workshop trên điện thoại: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại thấy các mod kèm trạng thái và dung lượng, không bao giờ thấy thư mục của PC này. Bản chép luôn nằm trên PC. Game đã ẩn vẫn bị ẩn. |
| `remote_downloads` (3.4.6) | `all` | Ai được xem lượt tải của Steam: `all` = Mọi điện thoại đã ghép đôi / `control` = Chỉ điện thoại có quyền “Điều khiển” hoặc “Quản trị” / `admin` = Chỉ điện thoại quản trị / `off` = Không điện thoại nào, chỉ PC này. Điện thoại nhận tên và dung lượng của những gì Steam đang tải và đã tải, tốc độ, và việc treo có đang nhường đường không. Không có thư mục nào. Điện thoại được điều khiển có thể cho việc treo nhường đường hoặc chạy tiếp. |
| `remote_read_log` | bật | Điện thoại có quyền “Chỉ xem” được xem nhật ký |
| `remote_phone_note` | bật | Thông báo trên PC này khi có điện thoại được ghép đôi |
| `remote_away_days` | 0 | Đăng xuất điện thoại không thấy đâu trong ngần này ngày (0 = không bao giờ) |
| `remote_patch_show` (2.9.4) | bật | Hiện ngày của bản cập nhật bảo mật với điện thoại Android |
| `remote_patch_days` | 90 | Đánh dấu bản cập nhật bảo mật cũ hơn ngần này ngày (0 = không bao giờ) |
| `remote_relay_pair` (2.7.2) | bật | Ghép đôi điện thoại mới qua hộp thư |
| `remote_invite_minutes` | 10 | Ghép đôi từ bất cứ đâu: số phút trước khi mã QR hết hạn |
| `remote_invite_phones` | 1 | Ghép đôi từ bất cứ đâu: số điện thoại một mã QR cho vào |
| `chat_on` (2.5.8) | bật | Trình nhắn tin giữa PC này và các điện thoại |
| `chat_between` | bật | Các điện thoại được nhắn cho nhau |
| `chat_read_only` | bật | Điện thoại chỉ được xem vẫn được nhắn tin |
| `chat_road` | bật | Cả khi ra ngoài, qua hộp thư Cloudflare của bạn |
| `chat_receipts` | bật | Cho người khác biết tôi đã đọc gì |
| `chat_sound` | bật | Âm thanh khi có tin nhắn mới |
| `chat_secret` | tắt | Che tin nhắn mới (tối mật) |
| `chat_enter` | bật | Enter để gửi, Shift + Enter để xuống dòng |
| `chat_note` | `name` | Thông báo khi có tin nhắn mới (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Tin nhắn mới tự hủy sau khi đọc (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Xóa tin nhắn trên thiết bị này sau (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Tin nhắn chưa gửi được sẽ chờ (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Khóa thư mới sau (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Cùng cài đặt trên mọi thiết bị: Chia sẻ từ trình nhắn tin (`note` = Thông báo khi có tin nhắn mới, `receipts` = Cho người khác biết tôi đã đọc gì, `secret` = Che tin nhắn mới (tối mật), `burn` = Tin nhắn mới tự hủy sau khi đọc, `keep` = Xóa tin nhắn trên thiết bị này sau, `keys` = Khóa thư mới sau, `groups` = Sửa nhóm từ mọi thiết bị) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Cùng cài đặt trên mọi thiết bị: Chia sẻ từ các cài đặt khác (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | bật | Giữ lịch sử ping |
| `ping_keep_days` | 365 | Giữ ping trong (ngày). 0 = mãi mãi. Nhiều nhất 4.000 lần đo mới nhất được giữ. |
| `nb_way` (2.9.6) | `calm` | Khi nào thì gửi thông báo? `calm` = Gộp lại, ngay khi không còn gì mới (khuyên dùng), `every` = Gộp lại, theo khoảng cách cố định, `daily` = Gộp lại, mỗi ngày một lần, `each` = Ngay lập tức, từng cái một (nhiều thông báo) |
| `nb_kinds` | `free, game` | Những gì được gộp: `free` = Đã thêm gói miễn phí mới, `game` = Một game đã đạt mục tiêu, `other` = Mọi thứ khác (sự kiện Steam, giá, mất internet …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Không có gì mới trong (phút) / Nhưng chờ không quá (phút) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Khoảng cách (phút) / Vào giờ này (0–23) |
| `nb_names` | 5 | Nêu tên ngần này gói hoặc game (0 = chỉ con số) |
| `nb_ver_way` (4.0.2) | `pace` | Phiên bản mới của chương trình này: `pace` = Bản đầu tiên báo ngay, các bản sau gộp lại (khuyên dùng), `daily` = Gộp lại, mỗi ngày một lần, `each` = Ngay lập tức, từng cái một (nhiều thông báo) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Thông báo tiếp theo sớm nhất sau (giờ) / Vào giờ này (0–23) |
| `push_enabled` (1.8.8) | tắt | Gửi thông báo tới điện thoại |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Những gì được báo: `game` = Một game đã đạt mục tiêu, `finished` = Mọi thứ đã xong, `stopped` = Đã dừng khi vẫn còn việc, `standby` = Đang chờ game mới, `free` = Đã thêm gói miễn phí mới, `notice` = Sự kiện Steam (giảm giá, nhãn dán, ngày tháng), `offline` = Báo giá: không còn liên lạc được với PC, `started` = Có gì đó đã được chạy |
| `push_topic` | – | Kênh riêng (giữ bí mật như mật khẩu) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | Máy chủ ntfy / Token truy cập (tùy chọn) |
| `push_offline_minutes` / `push_offline_running` | 30 / bật | Báo động mất kết nối sau (phút) / Chỉ báo động mất kết nối khi có gì đó đang chạy |
| `push_names` / `push_pc_name` | bật / tắt | Nêu tên các game / Nêu tên của PC này |
| `push_collect_minutes` | 5 | Gom các game đã xong trong (phút, 0 = báo ngay) |
| `push_priority` | 3 | Mức quan trọng (1 = không có tiếng, 5 = khẩn cấp) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | tắt / 22 / 8 | Giờ yên tĩnh: đến mà không có tiếng / Yên tĩnh từ (giờ) / Yên tĩnh đến (giờ) |
| `push_alarm_loud` | tắt | Báo động mất kết nối vẫn được reo cả khi đó |
| `push_day_max` | 100 | Số thông báo tối đa mỗi ngày |
| `push_click` | bật | Chạm vào thông báo sẽ mở ứng dụng điện thoại của chúng tôi |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | tắt | Tin tới Discord, Telegram và hơn nữa – Gửi tin tới đây (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Những gì được báo: `game` = Một game đã đạt mục tiêu, `finished` = Mọi thứ đã xong, `stopped` = Đã dừng khi vẫn còn việc, `standby` = Đang chờ game mới, `free` = Đã thêm gói miễn phí mới, `event` = Sự kiện Steam (giảm giá, nhãn dán, ngày tháng), `check` = Dây bẫy: theo dõi thời gian chơi, `limit` = Mọi chỗ của Steam đã đầy, `net` = Mất internet, `morning` = Báo cáo chào buổi sáng, `price` = Báo giá, `giveaway` = Game miễn phí ở các cửa hàng khác, `release` = Lịch phát hành, `news` = Tin tức về game của bạn, `power` = Giấc ngủ của PC, `started` = Có gì đó đã được chạy, `paid` = Giá đã trả (3.3.0), `cards` = Lính canh thẻ (3.3.1), `wish` = Danh sách ước và báo giảm giá (3.3.3), `saves` = Tự động sao lưu bản lưu (3.3.4), `level` = Cấp độ Steam (3.3.5), `steam` = Kiểm tra Steam (3.3.7), `shots` = Tự động chép ảnh chụp màn hình (3.3.8), `room` = Dọn chỗ trên ổ đĩa đầy (3.4.0), `diary` = Nhật ký chơi (3.4.1), `trophy` = Tủ cúp (3.4.3), `pile` = Chồng game đáng xấu hổ (3.4.4), `download` = Tải xuống của Steam (3.4.6), `gone` = Không còn bán (3.4.7), `addon` = DLC cho game của bạn (3.4.9), `players` = Số người chơi (3.5.2), `cloud` = Bản lưu trên Steam Cloud (3.5.3), `mods` = Mod Workshop (3.5.9), `shops` = Game từ cửa hàng khác (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | bật | Nêu tên các game |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | tắt | Luôn đến không có tiếng |
| `out_discord_url` / `out_discord_card` | – / bật | Discord: URL webhook (hãy giữ bí mật) / Dạng thẻ màu thay cho văn bản thường |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token của bot / Số của cuộc trò chuyện hoặc @channel / Chủ đề của nhóm (số, 0 = không) |
| `out_home_way` | `panel` | Home Assistant: Đến dưới dạng: `panel` = Ghi chú trong Home Assistant, `notify` = Tin nhắn tới một thiết bị (notify), `event` = Sự kiện cho tự động hóa, `webhook` = Webhook (không cần mã) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Địa chỉ của Home Assistant / Mã truy cập dài hạn / Dịch vụ, ví dụ mobile_app_my_phone / ID của webhook (hãy giữ bí mật) |
| `out_web_url` / `out_web_token` | – | Địa chỉ riêng của bạn (webhook): Địa chỉ (https://…) / Token truy cập (tùy chọn, gửi dạng Bearer) |
| `out_web_form` | `json` | Định dạng: `json` = JSON với mọi chi tiết, `slack` = Slack (cả Mattermost, Rocket.Chat), `text` = Văn bản thường |
| `out_home_alive` / `out_web_alive` | 0 | Báo còn sống mỗi (phút, 0 = không) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | tắt / 22 / 8 | Giờ yên tĩnh: đến mà không có tiếng / Yên tĩnh từ (giờ) / Yên tĩnh đến (giờ) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / tắt / 200 | Gom các game đã xong trong (phút, 0 = báo ngay) / Nêu tên của PC này / Số thông báo tối đa mỗi ngày |
| `phone_login` (2.0.3) | bật | Đăng nhập Steam bằng điện thoại: Cho phép đăng nhập bằng điện thoại |
| `phone_login_keep` | bật | Lưu mã hóa lần đăng nhập này và tự gia hạn |
| `phone_login_notify` | bật | Báo cho điện thoại khi cần đăng nhập |
| `phone_login_screen` | bật | Hiện mã QR trên màn hình PC |
| `phone_login_warn` | bật | Báo sớm khi đăng nhập không thể tự gia hạn nữa |
| `phone_login_minutes` | 5 | Chờ phê duyệt (phút) (1–30) |
| `phone_login_name` | – | Tên Steam hiện cho PC này (trống = tự động) |
| `morning_enabled` (1.9.6) | bật | Báo cáo chào buổi sáng: Gửi báo cáo |
| `morning_hour` / `morning_minute` | 8 / 0 | Giờ (0–23) / Phút (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Vào các ngày này |
| `morning_late_hours` | 6 | PC đã tắt: vẫn gửi nếu trễ không quá ngần này giờ (0 = chỉ đúng giờ) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Có gì trong đó: `hours` = Số giờ đã chơi, `games` = Game nhiều giờ nhất, `free` = Game miễn phí mới, `ach` = Thành tựu mới, `errors` = Lỗi, `now` = Những gì đang chạy, `total` = Tổng thời gian chơi, `joke` = Một câu kết |
| `morning_top` | 3 | Số tên tối đa mỗi dòng |
| `morning_skip_empty` | tắt | Không gửi gì khi không có gì xảy ra |
| `morning_phone` / `morning_desktop` | bật / tắt | Thông báo trên điện thoại / Thông báo trên PC này |
| `morning_push_names` | tắt | Gửi cả tên game qua máy chủ thông báo đẩy của bên khác (ntfy) |

## Trợ lý AI (MCP)
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `ai_enabled` | tắt | Bật/tắt trợ lý AI |
| `ai_control` | tắt | cho phép điều khiển (tắt = chỉ đọc) |
| `ai_port` | 8766 | cổng (chỉ 127.0.0.1) |
| `ai_key` | – | khóa của điểm truy cập |
| `ai_blocked_tools` | `[]` | AI được dùng những gì: Bỏ đánh dấu thì không ứng dụng AI nào còn thấy mục đó. Đánh dấu hết = khuyên dùng. |
| `ai_max_page` | 200 | Số mục tối đa mỗi câu trả lời (10–1000) |
| `ai_lock_tries` | 10 | Số lần sai khóa trước khi bị chặn (3–100) |
| `ai_lock_seconds` | 60 | Thời gian khóa tính bằng giây (10–3600) |
| `ai_plugin_link` | tắt | Để tiện ích/plugin Claude tự tìm địa chỉ và khóa (một tệp chỉ dành cho tài khoản người dùng của bạn) |

## Tiện ích trình duyệt (2.7.8)

Hiện trên các trang Steam trong trình duyệt game đã tới đâu ở đây: số giờ, mục tiêu, thành tựu, đang chạy hay không. Một cú nhấp là chạy hoặc dừng.

| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `browser_enabled` | tắt | Cho tiện ích trình duyệt vào |
| `browser_control` | bật | Tiện ích được phép chạy và dừng game. Tắt: nó chỉ xem. Nó không bao giờ mở khóa được thành tựu, và game bạn đã loại ra vẫn bị loại ra. |
| `browser_port` | 8767 | cổng (chỉ 127.0.0.1) |
| `browser_key` | – | khóa của điểm truy cập |
| `browser_lock_tries` | 10 | Số lần sai khóa trước khi bị chặn (3–100) |
| `browser_lock_seconds` | 60 | Thời gian khóa tính bằng giây (10–3600) |

## Dòng lệnh & chế độ máy chủ (1.5.5)
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `cli_enabled` | bật | Cửa sổ này trả lời dòng lệnh (khuyên dùng) |
| `cli_achievements` | bật | Lệnh được phép bắt đầu mở khóa thành tựu (mỗi lần chỉ khi có --yes) |
| `server_start` | `playtime` | Chế độ máy chủ khởi động `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Số phút chờ Steam và việc đăng nhập của nó lúc khởi động (0 = mãi mãi) |
| `server_check_seconds` | 60 | Số giây giữa hai lần xem Steam còn đó không (0 = không bao giờ) |
| `server_status_minutes` | 30 | Số phút giữa hai dòng trạng thái trong nhật ký (0 = không bao giờ) |
| `server_exit_when_done` | tắt | Kết thúc chế độ máy chủ khi không còn gì để làm |
| `server_remote` | bật | Chế độ máy chủ phục vụ cả điều khiển từ điện thoại (khi nó được bật) |
| `server_ai` | bật | Chế độ máy chủ phục vụ cả trợ lý AI (khi chúng được bật) |

## Bộ nhớ đệm
**Tất cả nằm ở Cài đặt → “Bộ nhớ đệm & danh mục Steam”:** Các tùy chọn cho kho đồ, lịch sử, giá chợ, gói game, ProtonDB, thời gian phá đảo, tỷ lệ thành tựu, gia đình, bảng xếp hạng, ping và ảnh từng nằm rải rác ở các trang và cửa sổ khác. Chúng đã chuyển về đây, xếp theo chủ đề; mọi giá trị của bạn vẫn như cũ. (2.4.3)

| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = chỉ trong bộ nhớ, dựng lại sau mỗi lần khởi động (1.3.1) |
| `catalog_memory` | `auto` | bao nhiêu phần của danh mục Steam nằm trong RAM: `full` = tất cả, `part` = chỉ phần đang dùng, `auto` = tùy vào lượng RAM của máy (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: để tất cả trong RAM từ ngần này GB trở lên (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: số ứng dụng giữ dữ liệu đầy đủ trong RAM (500–400000) |
| `cache_refresh` | `{}` | quy tắc làm mới cho từng bộ nhớ đệm: `auto`, `never` hoặc mỗi N `minutes`/`hours`/`days` khi đã đầy đủ; thấp nhất 60 phút (danh mục, kiểm tra hồ sơ, Free Packages) hoặc 15 phút (1.3.1) |
| `catalog_prices` | `false` | giữ giá hiện tại và giá thấp nhất từ trước đến nay của mọi ứng dụng trả phí trong danh mục, nhiều nhất một lần mỗi ngày (1.3.1) |
| `profile_scan_scope` | `catalog` | việc kiểm tra hồ sơ Steam bao gồm những game nào: `library` = chỉ thư viện của bạn, `catalog` = thư viện của bạn, rồi đến phần còn lại của danh mục Steam (khuyên dùng); câu trả lời được coi là mới ít nhất 7 ngày, dù `cache_refresh` nói gì (1.4.6) |
| `profile_page_delay` | `2.0` | số giây giữa hai trang cửa hàng khi kiểm tra hồ sơ Steam, 1–60 (1.4.6) |

## Lịch hẹn treo game
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `schedule_enabled` | `false` | bật/tắt lịch hẹn (1.3.8) |
| `schedule_rules` | `[]` | tối đa 50 quy tắc: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = thứ Hai), `start`/`end` (`HH:MM`, kết thúc trước bắt đầu = qua nửa đêm, bằng nhau = cả ngày), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = không đổi) |
| `schedule_modes` | `{}` | theo chức năng: `outside` (`pause`, `stop`, `ignore`) và `auto_start` |
| `schedule_log` | `true` | ghi mỗi lần chuyển vào nhật ký |
| `schedule_apply_parallel` | `true` | quy tắc được phép giảm số game chạy cùng lúc |

## Nhật ký
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | chia nhật ký khi đạt dung lượng này, 0 = không bao giờ |
| `log_keep_files` | 3 | số phần cũ được giữ, 0 = tất cả |

## Trình sửa thống kê & thành tựu (1.3.7)
| Khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `stats_editor_enabled` | `true` | có trình sửa thống kê (bấm chuột phải → *Sửa thống kê*) |
| `stats_confirm` | `always` | hỏi trước khi lưu: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | giữ mức tối thiểu/tối đa của game |
| `stats_respect_increment_only` | `true` | giữ “chỉ được tăng” (`false` = chỉ cảnh báo) |
| `stats_respect_max_change` | `true` | cảnh báo khi bước nhảy lớn hơn mức game cho phép mỗi lần lưu |
| `stats_edit_protected` | `false` | vẫn sửa thống kê được bảo vệ |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | hiện thống kê được bảo vệ / tỷ lệ trung bình |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | cảnh báo khi thay đổi từ ngần này phần trăm / lượng này, 0 = không bao giờ |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | sao lưu trước khi lưu / số bản sao lưu giữ cho mỗi game, 0 = tất cả |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | hiện *Đặt lại tất cả* / đặt lại cả thành tựu |
| `stats_save_wait_seconds` | 5 | số giây chờ đến khi Steam lưu xong |
| `stats_float_decimals` | 2 | số chữ số thập phân được hiện |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | hỏi trước khi mở khóa/khóa / tải tỷ lệ toàn cầu |
| `achv_default_filter` | `all` | bộ lọc khi mở: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | vẫn sửa thành tựu được bảo vệ |
| `achv_allow_closed` | `false` | Thử cả thành tựu của DLC còn thiếu và thành tựu đã lưu trữ (2.5.9) |
