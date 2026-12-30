# Dòng lệnh & chế độ máy chủ ⌨️

Chạy, dừng và theo dõi mọi thứ bằng cách gõ lệnh, hoặc cho chương trình chạy không cần cửa sổ, ví dụ trên máy chủ ở nhà. Steam phải chạy và đăng nhập ở đó. Chỉ máy tính này và tài khoản người dùng của bạn dùng được.

Hãy hình dung cửa sổ là bảng điều khiển của một chiếc xe. Dòng lệnh là chìa khóa từ xa, còn chế độ máy chủ là cùng động cơ đó nhưng không có bảng điều khiển.

> Chỉ chương trình Python (từ 1.5.5), Windows, macOS và Linux. Nó dùng cùng cài đặt và cùng tiến độ với cửa sổ.

## Lệnh nằm ở đâu?

*Cài đặt → Dòng lệnh & chế độ máy chủ* hiện đúng dòng lệnh cho máy tính của bạn. Nói chung:

| | Lệnh |
|---|---|
| Windows (trong thư mục chương trình) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (từ mã nguồn) | `python -m steam_idle.cli status` |

## Các lệnh

| Lệnh | Tác dụng |
|---|---|
| `steam-idle status` | cho biết cái gì đang chạy, đã đến đâu và khi nào xong |
| `steam-idle start playtime` | chạy thời gian chơi |
| `steam-idle start achievements --yes` | bắt đầu mở khóa thành tựu, chỉ khi có `--yes` |
| `steam-idle stop` | dừng một chức năng hoặc tất cả |
| `steam-idle game 220` | chạy một game riêng lẻ, hoặc dừng nó nếu nó đang chạy |
| `steam-idle slots 10` | treo 10 game cùng lúc |
| `steam-idle list` | liệt kê các game; cả `running`, `open`, `done`, `checked` |
| `steam-idle log` | hiện các dòng nhật ký mới nhất |
| `steam-idle remote on` | bật điều khiển từ điện thoại, hiện địa chỉ, mã và mã QR |
| `steam-idle relay show` | điều khiển từ điện thoại khi ra ngoài: cả `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | mã QR ghép đôi điện thoại từ bất cứ đâu (`--no-qr`: chỉ liên kết) |
| `steam-idle notify-test` | thông báo thử tới Discord, Telegram, Home Assistant hoặc địa chỉ của riêng bạn (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | liệt kê các điện thoại đã ghép đôi; còn có `role`, `rename` và `remove` cho từng cái |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | liệt kê các cài đặt, hoặc đổi một cài đặt |
| `steam-idle check` | kiểm tra Steam, việc đăng nhập và thư mục dữ liệu |
| `steam-idle quit` | kết thúc chế độ máy chủ và đóng gọn gàng các game của nó |

`--json` in câu trả lời cho script, `--help` giải thích từng lệnh.

## Mã thoát cho script

| Mã | Ý nghĩa |
|---|---|
| 0 | xong |
| 1 | bị từ chối, hoặc đã có lỗi |
| 2 | lệnh sai |
| 3 | cả cửa sổ lẫn chế độ máy chủ đều không chạy |
| 4 | không có Steam hoặc chưa ai đăng nhập |
| 5 | chương trình đã đang chạy |

## Chế độ máy chủ: hoàn toàn không có cửa sổ

Steam phải đang mở và đã đăng nhập trên máy tính này. Sau đó:

```bash
steam-idle serve playtime
```

Mọi thứ khác lấy từ cài đặt; `steam-idle serve --help` liệt kê các tùy chọn cho một lượt chạy riêng. Nếu Steam đóng hoặc đăng xuất, máy chủ tạm dừng rồi tự chạy tiếp sau đó. *Ctrl+C* hoặc `steam-idle quit` kết thúc nó gọn gàng.

`steam-idle serve playtime --playlist "Name"` chạy một playlist theo tên. `paid` chỉ lấy game trả phí, `library` lấy toàn bộ thư viện. (2.0.8) `free` chỉ lấy game miễn phí, `free-first` và `paid-first` lấy hết loại này rồi đến loại kia. `touch` chơi mỗi game vài phút. (3.0.3)

Tự khởi động trên Linux: lưu nội dung này thành `~/.config/systemd/user/steam-idle.service`, rồi chạy `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. Tải [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) và khởi động bằng `docker compose up -d`.
2. `docker compose logs` hiện mật khẩu của cửa sổ trình duyệt.
3. Mở `http://localhost:6080/vnc.html`, đồng ý cài Steam và tự đăng nhập, chọn “Ghi nhớ đăng nhập”. Chương trình không bao giờ làm các bước này thay bạn và không bao giờ thấy mật khẩu của bạn.
4. Từ giờ nó tự chạy. Xem bằng `docker compose exec steam-idle steam-idle status`.
5. Cập nhật: `docker compose pull && docker compose up -d`. Steam, việc đăng nhập và tiến độ vẫn nằm trong volume.

## Những gì không hoạt động

- **Chưa thử với tài khoản thật:** việc khởi động, cửa sổ Steam, trang đăng nhập và dừng gọn gàng đã được thử trong container. Đăng nhập và treo game ở đó thì chưa, vì máy thử của nhà phát triển không có tài khoản Steam.
- Không có Steam thì không gì hoạt động: bản thân Steam phải chạy và đã đăng nhập, trên máy chủ cũng vậy. Đôi khi Steam muốn đăng nhập lại, khi đó làm lại bước 3.
- Free Packages và thẻ bài cần cửa sổ, vì chúng dùng một lần đăng nhập trong trình duyệt.
- Image cần bộ xử lý x86-64. Raspberry Pi không chạy được nó.
- Steam tự dựng hộp cát của mình, nên container cần `seccomp=unconfined` (trên Ubuntu 24.04 còn cần `apparmor=unconfined`). Điều đó làm bức tường của container mỏng đi một chút.

## An toàn

- Chỉ máy tính này và tài khoản người dùng của bạn dùng được dòng lệnh.
- Mở khóa thành tựu lần nào cũng cần `--yes` và có thể bị cấm hoàn toàn trong cài đặt.
- Đừng bao giờ mở cổng 6080 ra internet: ai vào được là ngồi ngay trước tài khoản Steam của bạn. Từ máy tính khác, hãy dùng `ssh -L 6080:localhost:6080 user@server`.
- Khóa và mật khẩu không bao giờ được hiện. Hãy nhập chúng bằng `steam-idle config set KEY --stdin` để chúng không nằm lại trong lịch sử lệnh.
