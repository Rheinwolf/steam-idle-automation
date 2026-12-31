# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **Ứng dụng này được làm ra thế nào**
>
> Toàn bộ mã nguồn do một AI (Claude) viết. Tôi chưa tự viết dòng nào. Ý tưởng, tính năng và thiết kế là của tôi.
>
> Tôi không biết lập trình, nhưng việc phát triển và thử nghiệm ứng dụng này làm tôi vui vô cùng.
>
> Vì sao nó tồn tại? Nhiều công cụ tương tự chủ yếu là văn bản, terminal và tệp cấu hình. Tôi muốn một giao diện thật sự mà ai cũng hiểu, có điều khiển từ điện thoại và đủ mọi thứ kèm theo.
>
> **Rất mong bạn giúp một tay!** Bạn tìm thấy lỗi, có ý tưởng hay biết cách diễn đạt tốt hơn? AI cũng viết các bản dịch, nên những chỗ bạn sửa giúp trong ngôn ngữ của mình rất có ích. Hãy cho tôi biết trên [máy chủ Discord](https://discord.gg/tMVYPW7TgJ) hoặc bằng một trong các cách ở [Trợ giúp và liên hệ](SUPPORT.md). Tôi vui với từng chút ủng hộ.
>
> **🐞 [Báo lỗi](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [Đề xuất ý tưởng](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [Sửa bản dịch](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [Bắt đầu thảo luận](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-22-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · **Tiếng Việt** · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)
>
> ℹ️ Đây là bản dịch. Bản tiếng Anh mới là bản có giá trị.

Một hộp công cụ tất cả trong một cho máy tính, có giao diện đồ họa, dành cho thư viện Steam **của chính bạn**: nó gom thời gian chơi, mở khóa thành tựu theo nhịp độ và thứ tự bạn chọn (tùy chọn, mặc định tắt), nhận các gói Steam miễn phí ở chế độ nền và có thêm nhiều trợ giúp khác cho Steam – mà không thật sự mở game nào, không cần terminal và không phải sửa tệp cấu hình bằng tay. Đây là một chương trình cho Windows, macOS (Apple Silicon) và Linux, kèm tùy chọn điều khiển từ điện thoại (Android/iOS).

> ✅ **Bản phát hành hiện tại: [GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)** cho Windows (x64 & ARM64), macOS (Apple Silicon), Linux (x86_64 & ARM64), Android và iPhone.

<!-- tour:start -->
## 📸 Nhìn vào bên trong

<a href="../../../docs/screenshots/vi/playtime.webp"><img src="../../../docs/screenshots/vi/playtime.webp" alt="Thời gian chơi" width="100%"></a>

**Thời gian chơi:** Tối đa 30 game chạy cùng lúc. Dòng màu xanh lá là đang chạy, thanh tiến độ cho biết mỗi game còn cách mục tiêu bao xa, và các ô ở phía trên cho biết khi nào mọi thứ xong.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/vi/achievements.webp"><img src="../../../docs/screenshots/vi/achievements.webp" alt="Thành tựu" width="100%"></a><br>
<b>Thành tựu</b><br>
Xem mỗi game còn lại bao nhiêu thành tựu. Việc mở khóa mặc định là tắt; bạn đặt nhịp độ và thứ tự.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/vi/free-packages.webp"><img src="../../../docs/screenshots/vi/free-packages.webp" alt="Free Packages" width="100%"></a><br>
<b>Free Packages</b><br>
Tìm các gói Steam miễn phí và nhận chúng ở chế độ nền, trong giới hạn của Steam. Các bộ lọc bên phải quyết định bạn nhận được gì.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/vi/statistics.webp"><img src="../../../docs/screenshots/vi/statistics.webp" alt="Thống kê" width="100%"></a><br>
<b>Thống kê</b><br>
Tổng thời gian chơi của bạn với đồng hồ đếm ngược đến mốc tiếp theo, hạng của bạn và ngày bạn dự kiến đạt được.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/vi/designs.webp"><img src="../../../docs/screenshots/vi/designs.webp" alt="Giao diện" width="100%"></a><br>
<b>Giao diện</b><br>
Mười giao diện có sẵn hoặc màu của riêng bạn. Một cú bấm là đủ, cửa sổ đổi ngay.
</td>
</tr>
</table>

<sub>Bấm vào ảnh để xem cỡ lớn. Các game và con số trong ảnh là bịa.</sub>
<!-- tour:end -->

## Một chương trình cho PC

Steam Idle Automation là **một chương trình** cho Windows, macOS và Linux, ở đâu cũng cùng một cửa sổ.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Nhật ký thay đổi | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

Chỉ hai tệp cập nhật `…-Python-Tkinter-…-Update.zip` còn mang tên cũ, để các phiên bản đến 2.7.0 tìm được bản cập nhật của mình. Bản thân Tkinter đã biến mất từ 2.2.8.

**🧩 Mỗi hệ thống một Setup:** Windows `…-Windows-Setup.exe` (có hoạt ảnh, tự chọn x64 hoặc ARM64), Linux `…-Linux-Setup.run` (có hoạt ảnh, tự chọn x86_64 hoặc ARM64, chạy bằng `sh <file>`) và macOS `…-macOS-Setup.dmg`. Mọi tệp riêng lẻ trong bảng trên (Setup, Portable, gói cài) nằm trong `…-All-Files.zip` trên trang phát hành.

**🎒 Bản Portable trên Linux & Mac:** `…-linux-x86_64-Portable.AppImage` (hoặc `-arm64-`) là MỘT tệp duy nhất – cho phép nó chạy (`chmod +x`, hoặc *Thuộc tính → Cho phép thực thi*) rồi nhấp đúp, không phải cài gì. Trên Mac, giải nén `…-macos-arm64-Portable.zip` và mở `SteamIdleAutomation.app` (lần đầu: bấm chuột phải → **Mở**, vì nó không được Apple ký).

Chương trình tự tìm bản cập nhật. Từ 1.2.5, nó tự cập nhật trong vài giây mà không cần Setup: nó tải `…-Update.zip` ở chế độ nền, và **⟳ Cập nhật ngay** thay bản mới vào trong khi các game đang chạy vẫn chạy tiếp.

**Chương trình Flutter cho PC đã kết thúc:** Phiên bản cuối của nó là v2.2.8 và vẫn có trên [một trang riêng](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Bản đã cài vẫn hoạt động nhưng không còn được cập nhật. Cài đặt và tiến độ là dùng chung: hãy cài chương trình từ bản phát hành này và tiếp tục. Các ứng dụng điện thoại vẫn còn và đi kèm mỗi bản phát hành.

## Nó làm được gì

- Tải toàn bộ thư viện Steam của bạn từ cả Steam Web API (`IPlayerService/GetOwnedGames`) lẫn bộ nhớ đệm Steam trên máy (`appinfo.vdf`, `packageinfo.vdf`, `localconfig.vdf`) – kể cả giấy phép miễn phí, ứng dụng và công cụ chưa chơi hoặc ít chơi mà Web API bỏ sót.
- Mở một tiến trình nền vô hình cho mỗi game. Tiến trình này đăng ký với Steam dưới AppID của game qua thư viện Steamworks gốc (`steam_api64.dll` trên Windows, `libsteam_api.dylib` trên macOS ARM64, `libsteam_api.so` trên Linux qua `ctypes`), nên Steam hiện game là "đang chạy" và tính thời gian chơi.
- **Tùy chọn:** mở khóa thành tựu của một game (**mặc định tắt**) – đặt được số tối đa mỗi game và khoảng chờ tính bằng giây giữa các lần mở khóa.
- Cho mỗi game chạy trong thời gian đặt được (mặc định: 12 giờ), rồi tắt nó gọn gàng.
- Tối đa 30 game cùng lúc (giới hạn của Steam là 32), có thể chỉnh.
- Bỏ qua game đã xong (tiến độ được lưu, nên bạn có thể dừng và tiếp tục sau), game vượt giới hạn thời gian chơi, và một danh sách loại trừ (mặc định là game nhiều người chơi/chống gian lận như CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege và GTA V).
- **🎁 Free Packages:** Tìm các gói Steam miễn phí với bộ lọc chi tiết (**TẤT CẢ gói**, **Tất cả trừ demo**, **Không demo + có thành tựu**, bộ lọc riêng theo loại/tính năng, hoặc danh sách SubID dán từ **SteamDB**), nhận chúng ở chế độ nền và đếm theo giới hạn kích hoạt của Steam (khoảng 30 mỗi 90 phút, có thể chỉnh) (không bao giờ bị ngủ như một tab trình duyệt) và chuyển thẳng mỗi game mới vào danh sách Thời gian chơi và Thành tựu (bạn tự chạy chúng trong các tab đó).
- Tự dọn các thư mục `steamapps/shadercache/<appid>` trống và các khóa registry mồ côi mà Steam tạo cho game chưa cài (không bao giờ đụng đến game thật sự đã cài), cùng các nút một cú bấm **Dọn đồ còn sót của Steam ngay** và **Khởi động lại Steam** trong Cài đặt.
- Cửa sổ nhật ký trực tiếp, dòng trạng thái, cài đặt lưu trong `config.json`, khởi động bằng `start.bat` (Windows) hoặc `./start.sh` (macOS / Linux).

## Yêu cầu

- **Windows 10/11 (64-bit, x64 hoặc ARM64)**, **macOS 14+ (Apple Silicon ARM64)**, hoặc **Linux (`x86_64` — gồm cả Steam Deck/SteamOS — hoặc `arm64`)**
- Steam đang chạy và đã đăng nhập *(cần cho việc treo game và mở khóa thành tựu; Free Packages và các tính năng Web API cũng hoạt động khi không có Steam trên máy; ứng dụng không bao giờ cần mật khẩu Steam / mã Steam Guard của bạn)*
- *(Tùy chọn, khuyên dùng để chính xác nhất)* Khóa Steam Web API và SteamID64 của bạn – xem so sánh bên dưới
- *(Chỉ khi chạy từ mã nguồn thay vì bộ cài đóng gói sẵn)* [Python 3.10 hoặc mới hơn](https://www.python.org/downloads/); `start.bat` / `start.sh` tự cài thư viện cửa sổ (Qt)
- Thư viện Steamworks gốc (`steam_api64.dll` / Universal2 `libsteam_api.dylib` / `libsteam_api.so`) được tìm **tự động** trong các game Steam đã cài của bạn (nếu cần bạn vẫn có thể tự chép nó vào thư mục dữ liệu; nó **không** nằm trong kho mã này vì nó thuộc về Valve)

## Chế độ trên máy (không khóa API) so với khóa Steam Web API

| Khía cạnh | ⚡ Steam trên máy (không khóa API) | ✔ Khóa Steam Web API + bộ nhớ đệm trên máy *(khuyên dùng)* |
|---|---|---|
| **Thiết lập** | Không cần gì – chạy ngay, tự nhận tài khoản từ `loginusers.vdf` | Khóa API miễn phí từ <https://steamcommunity.com/dev/apikey> (tài khoản không bị giới hạn) |
| **Hồ sơ Steam riêng tư** | ✅ Hoạt động cả khi chi tiết game ở chế độ riêng tư | ❌ Cần *Chi tiết game → Công khai* |
| **Độ đầy đủ của thư viện** | Mọi game, ứng dụng & công cụ đã sở hữu/miễn phí có trong bộ nhớ đệm (`packageinfo.vdf` / `appinfo.vdf`) | Web API đầy đủ + bộ nhớ đệm trên máy kết hợp (không sót gì) |
| **Độ chính xác của thời gian chơi** | Thời gian chơi được đồng bộ trên **PC này** (`localconfig.vdf`) | ✅ **Thời gian chơi trên đám mây** chính xác từ mọi PC / Steam Deck |
| **Số thành tựu biết trước** | Chỉ game đã có trong `appcache/stats/*.bin` (game khác hiện `?` cho đến khi chạy) | ✅ `đã mở khóa / tổng số` chính xác cho **mọi** game ngay từ đầu (~3 s), tự bỏ qua game đạt 100% |
| **Treo game & mở khóa** | ✅ Giống hệt 100% (qua Steam đang chạy + `steam_api64.dll`) | ✅ Giống hệt 100% (qua Steam đang chạy + `steam_api64.dll`) |

## Cài đặt (từng bước)

1. **Tải xuống:** Mở [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) và chọn gói cho hệ thống của bạn:

| Nền tảng | Tệp tải xuống dùng được ngay | Ghi chú |
|---|---|---|
| **Windows (x64)** | `SteamIdleAutomation-v…-Setup.exe` *(bộ cài)* hoặc `…-Portable.exe` *(một tệp duy nhất)* | Bộ cài, hoặc một tệp không cần cài |
| **Windows ARM64 (ví dụ Snapdragon X)** | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | Cửa sổ ARM64 nguyên bản. Tiến trình Steam của từng game vẫn là x64 (Valve chỉ cung cấp `steam_api64.dll` cho x64) và chạy trong trình giả lập x64 của Windows, như chính Steam. |
| **macOS Apple Silicon (ARM64)** | `SteamIdleAutomation-v…-macos-arm64.dmg` | Kéo `.app` vào *Applications*. Lần mở đầu (ký ad-hoc): bấm chuột phải → **Mở** hoặc chạy `xattr -cr /Applications/SteamIdleAutomation.app`. Treo game trên máy cần `libsteam_api.dylib` Universal2/ARM64 (Steamworks SDK 1.52+). |
| **Linux (`x86_64` / Steam Deck)** | `SteamIdleAutomation-v…-linux-amd64.deb` hoặc `…-linux-x86_64.tar.gz` *(kèm `install.sh`)* | Cài `.deb` bằng `sudo apt install ./SteamIdleAutomation-…deb`, hoặc giải nén `.tar.gz` và chạy `./install.sh` (không cần `sudo`). Hỗ trợ Steam nguyên bản, Flatpak & Snap. |
| **Linux (`arm64`)** | `SteamIdleAutomation-v…-linux-arm64.deb` hoặc `…-linux-arm64.tar.gz` *(kèm `install.sh`)* | Giao diện đầy đủ, Free Packages & Web API chạy nguyên bản trên Linux ARM64 |
| **Mã nguồn (mọi hệ điều hành)** | `steam-idle-automation-….zip` | Giải nén và chạy `start.bat` (Windows) hoặc `./start.sh` (macOS / Linux) |

   *(Mặc định mọi biến thể dùng chung `Documents/Steam Idle Automation` cho cài đặt và tiến độ – bạn có thể chuyển sang thư mục portable tại chỗ, AppData/Application Support/`~/.config` của hệ điều hành, hoặc thư mục tùy chọn trong **Cài đặt**.)*
2. **Bắt đầu ngay (không cần khóa API):** Hãy chắc rằng Steam đang chạy và đã đăng nhập, rồi mở **Steam Idle Automation** – thư viện Steam trên máy của bạn tự được tải.
3. *(Tùy chọn, để chính xác hoàn toàn theo đám mây)* **Thêm khóa API & SteamID64:** Mở <https://steamcommunity.com/dev/apikey>, đăng nhập, nhập `localhost` làm tên miền và bấm **Register**. Nhập khóa trong **Cài đặt** (SteamID64 gồm 17 chữ số của bạn được tự nhận từ Steam, hoặc xem trong Steam → **Chi tiết tài khoản**) và bấm **Lưu**.
4. **Chạy:** Dùng **Thử (2 phút)** để kiểm tra Steam có hiện game thử là đang chạy không, chuyển giữa **⏱ Thời gian chơi** và **🏆 Thành tựu** tùy ý, rồi bấm **▶ Chạy**. Bạn có thể đóng cửa sổ bất cứ lúc nào – game đang chạy dừng gọn gàng và lần sau tiếp tục từ chỗ đã dừng.

## 📱 Điều khiển từ điện thoại (mới từ 0.5.7)

Điều khiển chương trình từ trình duyệt trên điện thoại – không cửa hàng ứng dụng, không tài khoản, không có gì trên đám mây.

1. **Trên PC:** *Cài đặt → Điều khiển từ điện thoại* → bật lên. Một mã QR và mã ghép đôi 8 ký tự hiện ra.
2. **Trên điện thoại (cùng Wi-Fi):** quét mã QR bằng camera. Lần đầu Windows hỏi về tường lửa – bấm *Cho phép truy cập*.
3. **Như một ứng dụng:** iPhone: *Chia sẻ → Thêm vào MH chính*; Android: *Cài đặt ứng dụng*.

Bạn có trang tổng quan với tiến độ và thời gian còn lại, chạy/dừng cho ⏱ Thời gian chơi, 🏆 Thành tựu và 🎁 Free Packages, các danh sách có ô tìm, từng game chỉ bằng một lần chạm, số game chạy song song, nhật ký và thông báo (game đạt mục tiêu, gói được thêm, lượt chạy xong).

- **Khi ra ngoài:** cài [Tailscale](https://tailscale.com/) trên PC và điện thoại rồi dùng địa chỉ có đánh dấu *Tailscale* (100.x.x.x).
- **Bảo mật:** mặc định tắt. Mỗi yêu cầu cần mã ghép đôi, 10 mã sai khóa địa chỉ đó trong một phút, *Mã mới* ngắt mọi điện thoại. Thành tựu chỉ chạy sau khi xác nhận trên điện thoại.
- **Mã hóa (mới từ 0.7.7):** kết nối là HTTPS với chứng chỉ do chính PC tạo; ứng dụng điện thoại kiểm tra vân tay của nó từ mã QR, nên không ai ở giữa có thể nghe lén hay giả làm PC. *Chứng chỉ mới* có thể là *không bao giờ*, *mỗi lần mở chương trình* hoặc *mỗi X ngày/tuần* – điện thoại đã ghép đôi tự nhận chứng chỉ mới. Trình duyệt cảnh báo một lần cho mỗi chứng chỉ (tự tạo); đó là chuyện bình thường.
- **Nhà phát triển:** API (được trang web và ứng dụng điện thoại dùng) được mô tả trong [docs/REMOTE_API.md](../../../docs/REMOTE_API.md).

### 📱 Ứng dụng điện thoại cho Android và iPhone (mới từ 0.6.5)

Một ứng dụng thật thay cho trang trong trình duyệt – cùng tính năng, thêm máy quét QR, nhiều PC và thông báo ở chế độ nền. Trên mỗi điện thoại là một ứng dụng nguyên bản: Kotlin với Material 3 Expressive của Google trên Android, SwiftUI với Liquid Glass trên iPhone (`mobile/`); mỗi bản phát hành đều kèm nó với cùng số phiên bản như chương trình trên PC.

- **Android:** tải `SteamIdleAutomation-vX.Y.Z-Android.apk` từ bản phát hành, mở nó, cho phép *Cài ứng dụng không rõ nguồn gốc* một lần. Bản cập nhật cài đè lên phiên bản cũ.
- **iPhone:** tải `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` và cài bằng [Sideloadly](https://sideloadly.io/) với Apple ID của chính bạn (miễn phí). Apple cho những ứng dụng như vậy chạy 7 ngày; Sideloadly tự gia hạn chúng khi nó đang chạy trên PC.
- **Ghép đôi:** trên PC bật *Cài đặt → Điều khiển từ điện thoại*, trong ứng dụng chạm *Thêm PC → Quét mã QR*.
- **Thông báo – thẳng từ ứng dụng điện thoại (2.3.7):** Ứng dụng điện thoại giữ một đường nối riêng tới PC, ở nhà thì trực tiếp và khi ra ngoài thì qua hộp thư của chính bạn. Android hiện một thông báo nhỏ im lặng cho việc này, bạn có thể ẩn nó. Bạn chọn những gì được báo. Thông báo đẩy thật sự cần tài khoản nhà phát triển Apple trả phí và một khóa trong hộp thư Cloudflare của riêng bạn. Cho đến lúc đó iOS quyết định khi nào ứng dụng được nhìn qua, nên thông báo có thể đến muộn.
- **Thông báo đẩy tới điện thoại (1.8.8):** một game đạt mục tiêu, mọi thứ đã xong, có gì đó dừng lại, gói miễn phí mới được thêm. Giờ thông báo tới được bạn cả khi ra ngoài mà không cần ứng dụng điện thoại đang chạy. Apple không cho phép đẩy với ứng dụng cài bằng Sideloadly, nên ứng dụng miễn phí *ntfy* (iPhone và Android) nhận các thông báo. Hãy bật lên, nhập kênh riêng vào ntfy một lần, gửi thử.

## 🤖 Trợ lý AI (MCP) (mới từ 1.1.0)

Hãy hỏi AI về việc treo game thay vì bấm qua các danh sách: *"Thư viện của tôi đến đâu rồi?"*, *"10 game nào gần xong nhất?"*, *"Vì sao Free Packages tạm dừng?"* – và, nếu bạn cho phép, *"Dừng Thời gian chơi"*.

Chương trình nói **MCP** (Model Context Protocol), chuẩn mở mà Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio và nhiều ứng dụng khác hiểu được. Một giao diện cho mọi AI – không cái nào cần giao diện riêng.

1. *Cài đặt → Trợ lý AI (MCP) → Cho phép trợ lý AI.*
2. Bấm **Kết nối Claude** → **Mở tiện ích trong Claude** và xác nhận *Cài đặt* trong Claude. Ứng dụng AI khác: **Ứng dụng AI khác…**, chọn nó và chép văn bản được hiện.
3. Cửa sổ hiện ba đèn; đèn thứ ba chuyển xanh ngay khi Claude đã ghé qua. Hãy hỏi Claude: *"Thư viện Steam của tôi đến đâu rồi?"*

- **Luôn luôn (chỉ đọc):** trạng thái của cả ba chế độ kèm thời gian còn lại · tìm trong các danh sách lớn (hàng nghìn game) theo tên, trạng thái, tiến độ, giờ hoặc thành tựu còn lại · thống kê của một danh sách · tìm một game ở mọi nơi · nhật ký (đã lọc bí mật) · sự kiện (lượt chạy xong, đạt mục tiêu, gói được thêm) · hướng dẫn này bằng 22 ngôn ngữ.
- **Chỉ khi có *Cho phép điều khiển*:** chạy/dừng Thời gian chơi, Thành tựu và Free Packages · tải lại thư viện · số game cùng lúc · chạy/dừng một game. Riêng thành tựu còn cần bạn nói *có* trong chat: AI phải hỏi trước.
- **Mặc định tắt.** Quyền điều khiển là một công tắc thứ hai, riêng biệt (hỏi một lần).
- Chỉ lắng nghe trên **127.0.0.1** – không gì trong mạng của bạn hay internet với tới được.
- Không bao giờ đưa ra khóa Steam Web API, cookie đăng nhập, mã điện thoại hay bí mật của nó. Các dòng nhật ký được lọc.
- 📖 [Wiki: Trợ lý AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Plugin Claude](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Dòng lệnh & chế độ máy chủ (mới từ 1.5.5)

Chạy, dừng và theo dõi mọi thứ bằng cách gõ lệnh, hoặc cho chương trình chạy không cần cửa sổ, ví dụ trên máy chủ ở nhà. Steam phải chạy và đăng nhập ở đó. Chỉ máy tính này và tài khoản người dùng của bạn dùng được.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker image:** `ghcr.io/rheinwolf/steam-idle-automation:server` kèm Steam và một cửa sổ trình duyệt để đăng nhập. Bạn tự đăng nhập. Việc đăng nhập và treo game trong container chưa được thử với tài khoản thật.
- 📖 [Wiki: Dòng lệnh & chế độ máy chủ](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Command-Line-and-Server)

## Lộ trình

| Phiên bản | Nội dung | Trạng thái |
|---|---|---|
| 0.0.1 | Commit đầu tiên: kho mã cùng README của nó | ✅ |
| 0.0.2 | Khung dự án, giấy phép, tài liệu, bản dịch | ✅ |
| 0.0.3 | Sửa lỗi: quy trình phát hành cho kho mã SHA-256 | ✅ |
| 0.0.4 | Tiến trình nền (`steam_api64.dll` qua `ctypes`, nhiều phiên bản SDK, thành tựu tùy chọn) | ✅ |
| 0.0.5 | Giao diện Tkinter, tải thư viện, bộ lọc, hàng đợi, tệp tiến độ, `start.bat` | ✅ |
| 0.0.6 | Giao diện tối hiện đại với tổng quan trực tiếp: game đang chạy, thời gian còn lại, thanh tiến độ | ✅ |
| 0.0.7 | Thời gian chơi mục tiêu: mỗi game chỉ chạy đến khi vừa vượt mục tiêu, game ngắn nhất trước | ✅ |
| 0.0.8 | Chế độ “Chỉ thành tựu”: mở khóa thành tựu mà không treo để lấy thời gian chơi | ✅ |
| 0.0.9 | Toàn bộ thư viện: giấy phép miễn phí, ứng dụng/công cụ đã cài, AppID tự thêm, bộ lọc, tiến độ trên cả thư viện | ✅ |
| 0.1.0 | Thư viện Steam cục bộ đầy đủ (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), tự tìm `steam_api64.dll`, `.exe` portable và bộ cài | ✅ |
| 0.1.1 | Sửa lỗi: bài kiểm tra nhanh bản phát hành Windows trong GitHub Actions | ✅ |
| 0.1.2 | Sửa lỗi: thành tựu với các DLL của Steam SDK 1.35–1.49 (qua ISteamClient) | ✅ |
| 0.1.3 | Nhịp độ thành tựu (tối đa mỗi game + độ trễ tính bằng giây) và thư mục dữ liệu chung tự chọn (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Tổng quan thành tựu đầy đủ (`unlocked / total`, thanh tiến độ, game còn lại và đã xong, cập nhật trực tiếp) | ✅ |
| 0.1.5 | Nút Bắt đầu biết chế độ hiện tại, xem trước nhịp độ thành tựu | ✅ |
| 0.1.6 | Số game chạy song song riêng cho thành tựu (`Games at once`, mặc định 1), không phụ thuộc vào việc treo lấy thời gian chơi | ✅ |
| 0.1.7 | Khóa API là tùy chọn (chế độ cục bộ qua ứng dụng Steam dùng được ngay + so sánh ưu/nhược điểm, chế độ kết hợp vẫn bật khi có khóa) | ✅ |
| 0.1.8 | Tự động dọn đồ còn sót của Steam (bộ nhớ đệm shader trống và mục registry mồ côi của game chưa cài), mẹo trong giao diện và khởi động lại Steam bằng một cú bấm | ✅ |
| 0.1.9 | **🎁 Free Packages và chuỗi tự động:** tìm kiếm và bộ lọc chi tiết cho gói miễn phí (TẤT CẢ / không demo / thành tựu / nhập từ SteamDB) → nhận (vòng lặp nền 50/giờ) → tải lại → thành tựu → thời gian chơi | ✅ |
| 0.2.0 | **🎁 Tổng quan trực tiếp Free Packages và xếp theo nhiều thành tựu nhất:** bảng trực tiếp 6 cột có màu, thứ tự `🏆 Most Achievements first`, sửa lỗi phiên CookieJar, `✔ Test session` và nhận ra thời gian nghỉ 50/giờ một cách đáng tin | ✅ |
| 0.2.1 | **🎁 Free Packages nằm dưới Tổng quan, Cài đặt gọn gàng và tự thử khi đang nghỉ:** chế độ xem gọn trong Tổng quan (`⏱` / `🏆` / `🎁`), phiên web và chuỗi tự động chuyển vào Cài đặt, tự thử sau mỗi 60 giây (chỉnh được) và chạy lại từ đầu mà không mất gì | ✅ |
| 0.2.2 | **32 chỗ dùng chung, bắt đầu/dừng riêng, `0 = off` / chế độ vô tận và dòng trực tiếp cho MỌI gói miễn phí + bộ nhớ đệm:** Thời gian chơi, Thành tựu và Free Packages chạy độc lập với cảnh báo `32/32`, bỏ ô thành tựu cũ trong Phần phụ, hiện theo thời gian thực và lưu vào `free_cache.json` mà không còn giới hạn `x/50` | ✅ |
| 0.2.3 | **Ước tính biết học trong cả 3 chế độ (`eta_stats.json`):** thời gian còn lại và ngày giờ xong cho Thời gian chơi, Thành tựu và Free Packages (học nhịp qua nhiều ngày, càng lâu càng chính xác) + ước tính trực tiếp cho lúc quét | ✅ |
| 0.2.4 | **Bảng ảo cho toàn bộ danh mục (`VirtualTable`, 60 FPS với hơn 66.000 dòng):** bỏ giới hạn 450 dòng, cuộn được mọi gói miễn phí đã tải, có cột thứ hạng `#` và khoảng dòng trực tiếp (`Rows 1–18 of 66,122`), thêm bảng ảo cho Thời gian chơi/Thành tựu và lưu đệm việc tra `packageinfo.vdf` | ✅ |
| 0.2.5 | **Tự làm mới (lúc bắt đầu và khi đang chạy) + chế độ chờ sẵn:** luôn làm mới thư viện khi bắt đầu, đều đặn khi đang chạy (chỉnh được, mặc định 3 phút) và ngay khi Free Packages nhận được game mới; khi xong, Thời gian chơi/Thành tựu ở lại **⏸ Chờ sẵn** để đợi game mới cho đến khi bạn tự dừng | ✅ |
| 0.2.6 | **Máy quét Free Packages bền bỉ đến 100%:** kiên nhẫn chờ khi gặp `HTTP 429` rồi tự chạy tiếp với đếm ngược trực tiếp và nhịp độ thích ứng, tự thử lại khi gặp `5xx` / hết thời gian chờ / `IncompleteRead` và trang trống giữa chừng, nhờ vậy những lượt quét 10.000–66.000+ mục chạy đến tận 100% mà không dừng sớm | ✅ |
| 0.2.7 | **Tô sáng dòng + nhấp đúp mở Steam, sửa lỗi UTF-8 của tiến trình nền và quét 100% ổn định:** nhấp để tô sáng cả dòng, nhấp đúp (`Enter`) để mở trang cửa hàng Steam; sửa lỗi sập `cp1252` khi tên thành tựu có ký tự Unicode; quét danh mục theo thứ tự cố định `Released_DESC` (không còn ~30% mục trùng) + cảnh báo phiên hết hạn không chặn việc chạy | ✅ |
| 0.2.8 | **Đăng nhập Steam bằng trình duyệt nhỏ có sẵn và tự gia hạn phiên mỗi 24 giờ (`steam_login.py`):** một cú bấm `🌐 Steam Login` (Edge/Chrome/Brave) tự lấy và kiểm tra `sessionid` + `steamLoginSecure` mà không cần DevTools F12, cộng thêm việc âm thầm gia hạn cookie mỗi 24 giờ khi bật "Ghi nhớ tôi" | ✅ |
| 0.2.9 | **Sửa lỗi trình duyệt nhỏ với Edge trên Windows 11:** không còn bị hủy sớm do Edge tự khởi chạy lại (`--edge-skip-compat-layer-relaunch`), theo dõi cửa sổ qua CDP, đóng gọn gàng qua `Browser.close` không để lại tiến trình mồ côi, và chuyển đến trang chủ cửa hàng Steam thay vì `/account/licenses/` | ✅ |
| 0.3.0 | **Nhật ký gỡ lỗi liên tục, chỉnh được (`debug_log.py`):** 3 mức (**Tắt** / **Chỉ điều quan trọng** / **Tất cả** kể cả `worker --debug`, HTTP/CDP/nhóm chỗ/bẫy lỗi sập) trong một tệp `steam_idle.log` liên tục, có dòng trống sau mỗi lần khởi động lại, tự che thông tin bí mật và thanh công cụ nhanh ở tab **📜 Nhật ký** | ✅ |
| 0.3.1 | **Tự bỏ qua sau 3 lần, an toàn với thời gian nghỉ, và hộp thoại chi tiết bấm được:** tự bỏ qua từng gói không nhận được / bị khóa vùng sau 3 lần từ chối đã xác nhận (luân phiên thử khi đang nghỉ nên không gì bị kẹt), lưu lý do chính xác trong `claimed_free.json`, và biến **`X skipped ↗`** dưới **Đã thêm** thành chỗ bấm được với bộ lọc, tìm kiếm, liên kết cửa hàng Steam và **↻ Thử lại** | ✅ |
| 0.3.2 | **Thanh cuộn luôn hiện, to hơn, tương phản hơn:** con trượt cao ít nhất 10% (`virtual_table.py`) nên danh sách 25.000–100.000+ dòng không còn bóp nó xuống 1 px, mọi thanh cuộn rộng ~19 px màu xanh thép kiểu Steam có vạch bám, không bao giờ bị cắt, và thay cả thanh cuộn tự ẩn trong tab Nhật ký | ✅ |
| 0.3.3 | **Menu chuột phải để tự bỏ qua gói miễn phí:** nhấp chuột phải vào một gói để bỏ qua (hoặc hoàn tác), mở trang Steam hoặc chép AppID/SubID; có tác dụng ngay cả khi đang nghỉ và hiện dưới **👤 Bỏ qua bằng tay** trong hộp thoại **`X skipped ↗`** | ✅ |
| 0.3.4 | **Thử ngẫu nhiên trên toàn danh mục khi 3 gói liền bị chặn:** trước khi kết luận là đang nghỉ sau 3 lần `HTTP 500` liên tiếp, thử tối đa 2 gói ngẫu nhiên mới từ toàn danh mục; không còn bị kẹt kể cả khi 10+ game khóa vùng nằm ngay đầu (các lần thử khi đang nghỉ cũng ngẫu nhiên) | ✅ |
| 0.3.5 | **Dọn các lần thử ngẫu nhiên thất bại và màu bảng rõ hơn:** gói thử không thành trở ngay về `"waiting"` ở vị trí cũ (không còn dòng xanh bị kẹt); màu hổ phách cho yêu cầu đang chạy, màu xanh lá chỉ dành cho gói đã thêm | ✅ |
| 0.3.6 | **Thứ tự thành tựu chọn được (7 chế độ + xáo lại trực tiếp):** danh sách chọn trong **🏆 Thành tựu** và Cài đặt (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`), hàng đợi được xếp lại ngay | ✅ |
| 0.3.7 | **Bảng thành tựu khớp 1:1 với hàng đợi và nhấp chuột phải để xếp lại:** game đã kiểm tra có thành tựu được máy chủ bảo vệ nằm ở `✔ checked (protected)` bên dưới các game thật sự còn lại (không nhảy khi bắt đầu/dừng), nhấp chuột phải có **↻ Kiểm tra lại thành tựu** | ✅ |
| 0.3.8 | **Bản ổn định đa nền tảng (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 và ARM64):** Steamworks đầy đủ cho macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 và `libsteam_api.so` ELF64), thư mục Steam (kể cả Flatpak/Snap), giao diện macOS/Linux được trau chuốt, gói `.dmg` / `.tar.gz` / `.deb` và quy trình CI/phát hành cho 4 hệ điều hành | ✅ |
| 0.3.9 | **Thanh tiêu đề Windows tối cả khi mất tiêu điểm, danh sách chọn gọn gàng, nhấp chuột phải để chạy/nhận từng mục:** thanh tiêu đề gốc của Windows 10/11 luôn tối, không còn chữ bị bôi xanh trong ô chọn, và chạy/nhận từng game hoặc gói trong cả 3 chế độ (**⏱ Thời gian chơi**, **🏆 Thành tựu**, **🎁 Free Packages**) | ✅ |
| 0.4.0 | Free Packages đẩy game mới trực tiếp vào Thời gian chơi và Thành tựu | ✅ |
| 0.4.1 | Sửa lỗi: đóng một cửa sổ phóng to không còn bấm xuyên sang cửa sổ phía sau | ✅ |
| 0.4.2 | Ấn bản mới: ứng dụng máy tính gốc bằng Flutter/Dart | ✅ |
| 0.4.3 | Ấn bản Flutter: mọi tính năng của ứng dụng Python, cộng thêm kiểm thử hồi quy | ✅ |
| 0.4.4 | Ấn bản Flutter: mọi cài đặt, bộ nhớ đệm ảnh bìa, nhật ký gỡ lỗi đầy đủ và bộ cài Windows | ✅ |
| 0.4.5 | Free Packages: thống kê trực tiếp, cài đặt quét ngay tại chỗ, 8 cách sắp xếp | ✅ |
| 0.4.6 | Sửa danh sách Free Packages: thành tựu, sắp xếp, lý do tạm dừng, tên, AppID và lựa chọn | ✅ |
| 0.4.7 | Flutter: những cài đặt trước đây chỉ được lưu giờ thật sự có tác dụng, câu hỏi an toàn, "Hiện danh sách" và "Thử phiên" | ✅ |
| 0.4.8 | Flutter: menu chuột phải, danh sách bỏ qua đầy đủ, lời giải thích, thư mục dữ liệu riêng, thứ tự quét cửa hàng | ✅ |
| 0.4.9 | Ứng dụng Flutter bằng tiếng Anh và tiếng Đức, có nút đổi ngôn ngữ | ✅ |
| 0.5.0 | Ứng dụng Python: thứ tự danh sách Free Packages, tab trạng thái và các ô bấm được | ✅ |
| 0.5.1 | Những game Steam từ chối được bỏ qua khi chạy Thành tựu | ✅ |
| 0.5.2 | Bộ cài riêng cho Python và Flutter, nhãn phiên bản đúng | ✅ |
| 0.5.3 | Python/Tkinter và Flutter/Dart trở thành hai chương trình riêng | ✅ |
| 0.5.4 | Lại tìm thấy toàn bộ thư viện (bộ nhớ đệm appinfo mới bị chia nhỏ của Steam) | ✅ |
| 0.5.5 | Thứ tự Thời gian chơi (còn ít giờ nhất trước) và dừng đúng ở mục tiêu | ✅ |
| 0.5.6 | Một danh sách theo thứ tự chạy, các tab Thành tựu, Flutter Portable trong một EXE duy nhất | ✅ |
| 0.5.7 | 📱 Điều khiển từ điện thoại cho cả hai chương trình | ✅ |
| 0.5.8 | Bộ cài kết hợp cho cả hai chương trình; mỗi bộ cài cũng là trình cập nhật | ✅ |
| 0.5.9 | Một ô tìm kiếm trong mỗi cột của bảng | ✅ |
| 0.6.0 | Giới hạn giấy phép miễn phí thật của Steam, sửa lỗi HTTP 403, đủ 84 mã kết quả | ✅ |
| 0.6.1 | Bản portable cho Linux (AppImage) và macOS (ZIP) | ✅ |
| 0.6.2 | Game đã có lấy từ tài khoản Steam, kiểm tra trước khi nhận, bộ lọc bỏ qua/danh sách ước | ✅ |
| 0.6.3 | Bỏ qua thành tựu được bảo vệ, bảo vệ hoàn tiền | ✅ |
| 0.6.4 | Cookie đăng nhập Steam được giữ trong Windows Credential Manager | ✅ |
| 0.6.5 | 📱 Ứng dụng điện thoại cho Android và iPhone | ✅ |
| 0.6.6 | Free Packages: chỉ các đợt tặng, demo thật sự bị tắt | ✅ |
| 0.6.7 | Xem thành tựu của từng game: mở khóa hoặc khóa lại từng thành tựu | ✅ |
| 0.6.8 | Mở khóa thành tựu tự nhiên: cái phổ biến nhất trước, quãng nghỉ ngẫu nhiên | ✅ |
| 0.6.9 | Chế độ lính canh: tự nhận các đợt tặng có thời hạn | ✅ |
| 0.7.0 | Dọn giấy phép miễn phí | ✅ |
| 0.7.1 | Gom thẻ bài | ✅ |
| 0.7.2 | Việc treo tạm dừng khi bạn tự chơi | ✅ |
| 0.7.3 | Dùng chính steamclient64.dll của Steam | ✅ |
| 0.7.4 | Kích hoạt nhiều khóa Steam cùng lúc | ✅ |
| 0.7.5 | Danh sách ước và báo giảm giá | ✅ |
| 0.7.6 | Dung lượng ổ đĩa và cài đặt game | ✅ |
| 0.7.7 | Điều khiển từ điện thoại được mã hóa (TLS có ghim chứng chỉ) | ✅ |
| 0.7.8 | Trình quản lý bản lưu | ✅ |
| 0.7.9 | Game đang chạy không còn hiện lần chạy hiện tại hai lần | ✅ |
| 0.8.0 | Dọn thư viện tùy chọn, dọn giấy phép miễn phí thông minh hơn | ✅ |
| 0.8.1 | Ước tính thời gian còn lại nhiều bậc, thông minh hơn và học theo nhịp của bạn | ✅ |
| 0.8.2 | Chứng chỉ từ các thư viện đã được kiểm chứng (không tự chế mật mã) | ✅ |
| 0.8.3 | Mục tiêu treo "giá mỗi giờ" | ✅ |
| 0.8.4 | Cập nhật được xác minh, điều khiển từ điện thoại an toàn hơn, đã xem xét kết quả quét mã | ✅ |
| 0.8.5 | Bảng thống kê có giá trị tài khoản | ✅ |
| 0.8.6 | Tiêu chuẩn cộng đồng, mẫu và wiki bằng 17 ngôn ngữ | ✅ |
| 0.8.7 | Wiki đầy đủ: 12 trang bằng 17 ngôn ngữ | ✅ |
| 0.8.8 | Tạm thời rút lại wiki | ✅ |
| 0.8.9 | Free Packages chạy tiếp sau khi mất mạng | ✅ |
| 0.9.0 | Wiki đầy đủ: 12 trang bằng 17 ngôn ngữ | ✅ |
| 0.9.1 | Tự khởi động cùng PC, chạy tiếp sau khi khởi động lại, báo động mất kết nối trên điện thoại | ✅ |
| 0.9.2 | Nhận ra DLC và mod không có game gốc | ✅ |
| 0.9.3 | Game gốc miễn phí trước, bỏ qua game trả phí, sửa "Thử lại mục bỏ qua" | ✅ |
| 0.9.4 | Thử lại thành tựu được bảo vệ, hộp thoại tải lại Free Packages | ✅ |
| 0.9.5 | Bộ nhớ đệm Free Packages được lưu dễ đọc (mỗi dòng một mục) | ✅ |
| 0.9.6 | Thử lại thành tựu được bảo vệ từ một menu ngay trong tab của nó | ✅ |
| 0.9.7 | Bộ đếm trung thực khi tìm kiếm, hộp thoại mở phía trên cửa sổ ứng dụng | ✅ |
| 0.9.8 | Lý do rõ ràng cho mỗi trang cửa hàng không có giấy phép miễn phí | ✅ |
| 0.9.9 | Bộ cài đóng chương trình đang chạy trước, giữ lối tắt trên màn hình, diện mạo Design Alpha | ✅ |
| 1.0.0 | Nhận ra Early Access, Steam quyết định giới hạn kích hoạt | ✅ |
| 1.0.1 | Bộ cài Design Alpha hiện danh sách trực tiếp các tệp được chép | ✅ |
| 1.0.2 | Lưu an toàn khi bị sập trong cả hai ứng dụng, chốt chặn phát hành | ✅ |
| 1.0.3 | Các gói được nhận đúng theo thứ tự trong danh sách | ✅ |
| 1.0.4 | Mỗi bản phát hành dựng đúng commit đã khởi động nó | ✅ |
| 1.0.5 | Không còn báo nhầm "phiên đã hết hạn" khi chạm giới hạn của Steam | ✅ |
| 1.0.6 | Trang Cài đặt có đến ba cột trên màn hình rộng | ✅ |
| 1.0.7 | Tổng thời gian còn lại cho cả ba chế độ | ✅ |
| 1.0.8 | Mục tiêu kết hợp, đổi mục tiêu ngay khi đang chạy | ✅ |
| 1.0.9 | Đếm thành tựu như hồ sơ Steam (tắt được) | ✅ |
| 1.1.0 | 🤖 Trợ lý AI (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … có thể đọc và (tùy chọn) điều khiển chương trình | ✅ |
| 1.1.1 | "Kết nối Claude Desktop" tìm thấy thư mục dữ liệu Claude mới | ✅ |
| 1.1.2 | Chạy tiếp cạnh đồng hồ (biểu tượng khay có tổng quan), ghi nhớ cửa sổ | ✅ |
| 1.1.3 | Kiểm tra hồ sơ Steam được giải thích trong Cài đặt và có thể làm lại từ đầu; sửa con số của hồ sơ | ✅ |
| 1.1.4 | Lộ trình đầy đủ trở lại, mỗi bản phát hành thành một deployment trên GitHub | ✅ |
| 1.1.5 | Tệp .exe Windows có bootloader và thông tin tệp riêng (nhà phát hành Rheinwolf), ít báo động giả của Defender hơn | ✅ |
| 1.1.6 | Mỗi bản phát hành cũng có package của nó; các bản cũ được ghi bổ sung thành deployment | ✅ |
| 1.1.7 | Mọi tệp JSON đều dễ đọc và xếp theo A–Z / 0–∞, mục mới vào đúng chỗ | ✅ |
| 1.1.8 | Bản tải gốc cho Windows ARM64 của cả hai chương trình (tiến trình Steam vẫn là x64) | ✅ |
| 1.1.9 | Lưu toàn bộ danh mục Steam vào bộ nhớ đệm (cập nhật / dựng lại) và một thư mục riêng cho bộ nhớ đệm | ✅ |
| 1.2.0 | Danh mục ghi nhận mọi ứng dụng (demo, DLC, mod …) với thông tin cửa hàng và một cửa sổ thống kê | ✅ |
| 1.2.1 | Một nhật ký thay đổi chung: thay đổi chung chỉ viết một lần | ✅ |
| 1.2.2 | Ghép đôi điện thoại được mã hóa bằng Windows, mã dùng một lần, tìm lại được PC, mật khẩu TOTP riêng, màn hình khởi động ứng dụng | ✅ |
| 1.2.3 | Sửa lỗi Flutter: việc mã hóa cài đặt cũ không còn chặn config.json | ✅ |
| 1.2.4 | Một bộ cài Windows có hoạt ảnh cho cả hai chương trình (x64/ARM64), các tệp lẻ trong một ZIP | ✅ |
| 1.2.5 | Cập nhật trong vài giây không cần bộ cài: tải ở chế độ nền, một cú bấm, game đang chạy vẫn chạy tiếp | ✅ |
| 1.2.6 | Chương trình Flutter trên Linux và macOS, mỗi bên một bộ cài cho Linux (.run) và macOS (.dmg) | ✅ |
| 1.2.7 | Đăng nhập Steam vẫn còn sau khi cập nhật, đóng cửa sổ đăng nhập không còn làm kẹt nút | ✅ |
| 1.2.8 | Kiểm tra hồ sơ Steam lại bao trùm toàn danh mục (con số trước, 429 làm chậm lại) | ✅ |
| 1.2.9 | steamclient64.dll của chính Steam là mặc định ở mọi nơi (DLL của game = tùy chọn gỡ lỗi) | ✅ |
| 1.3.0 | Mỗi deployment nêu phiên bản của nó, không còn chỗ trống | ✅ |
| 1.3.1 | Mọi bộ nhớ đệm trong một tệp SQLite (steam_cache.db), quản lý bộ nhớ đệm trong Cài đặt | ✅ |
| 1.3.2 | Bản phát hành Windows đầy đủ của 1.3.1 (kiểm thử Flutter cả trên Windows) | ✅ |
| 1.3.3 | Luôn dùng SQLite mới nhất trong cả hai chương trình, phiên bản hiện trong phần quản lý bộ nhớ đệm | ✅ |
| 1.3.4 | Quản lý bộ nhớ đệm trực tiếp và chính xác, bộ nhớ đệm Free Packages với mọi loại | ✅ |
| 1.3.5 | Bộ cài Windows xem trước cho mỗi pull request (thử trước khi phát hành) | ✅ |
| 1.3.6 | Mã hóa AES-256 cho mọi thông tin bí mật trên mọi hệ thống + gói chuyển nhà (Argon2id) | ✅ |
| 1.3.7 | Trình sửa thống kê và thành tựu (sửa giá trị như SAM/SGI, bản sao lưu, 20 tùy chọn) | ✅ |
| 1.3.8 | Lịch treo: khi nào mỗi chức năng được chạy (quy tắc, theo từng chức năng, khoảng ngày) | ✅ |
| 1.3.9 | Các nơi chứa bản lưu ngoài Steam Cloud lấy từ cơ sở dữ liệu Ludusavi | ✅ |
| 1.4.0 | Giao diện Python bằng 17 ngôn ngữ, theo ngôn ngữ hệ thống | ✅ |
| 1.4.1 | Trình sửa bản lưu (JSON/INI/XML/plist/SQLite/registry/hex, sao lưu trước mỗi thay đổi, 22 tùy chọn) | ✅ |
| 1.4.2 | Ứng dụng iPhone gốc với Liquid Glass (iOS 26), biểu tượng ứng dụng mới, 26 tùy chọn giao diện | ✅ |
| 1.4.3 | Giao diện Flutter bằng 17 ngôn ngữ, theo ngôn ngữ hệ thống | ✅ |
| 1.4.4 | Sửa lỗi: cửa sổ Python bị đơ khi bấm "Tìm bản cập nhật" | ✅ |
| 1.4.5 | Sửa lỗi: Free Packages không còn liệt kê game chưa phát hành ("Sắp ra mắt") | ✅ |
| 1.4.6 | Bộ nhớ đệm và danh mục Steam ở cùng một chỗ, kiểm tra hồ sơ không còn bắt đầu lại từ thư viện | ✅ |
| 1.4.7 | Tab Bản lưu riêng: tìm trong cả thư viện, sửa, sao lưu hoặc mở bản lưu bằng một cú bấm; nhấp chuột phải → Sửa bản lưu | ✅ |
| 1.4.8 | Sửa lỗi: con lăn chuột cuộn cả cửa sổ phía sau hộp thoại | ✅ |
| 1.4.9 | Tab Tìm kiếm cửa hàng: toàn bộ danh mục Steam, bộ lọc, mẫu có sẵn, ẩn game đã có | ✅ |
| 1.5.0 | Cửa sổ cập nhật hiện các thay đổi chung; cập nhật một cú bấm cho bản cài dành cho mọi người dùng | ✅ |
| 1.5.1 | Free Packages: lọc kỹ theo đánh giá, thẻ nhãn và ngôn ngữ, playtest, tạm dừng khi bạn chơi | ✅ |
| 1.5.2 | Việc treo tạm dừng khi bạn chơi trên thiết bị khác (ví dụ Steam Deck) | ✅ |
| 1.5.3 | Bộ sưu tập tự đầy theo quy tắc (demo, 100%, thể loại, thẻ nhãn, đánh giá …), có xem trước và sao lưu | ✅ |
| 1.5.4 | Nhịp mở khóa như chơi thật: thứ tự và quãng nghỉ theo tỷ lệ toàn cầu hoặc hồ sơ công khai của một người bạn | ✅ |
| 1.5.5 | Dòng lệnh và chế độ máy chủ không cần cửa sổ, cộng thêm một ảnh Docker có sẵn Steam | ✅ |
| 1.5.6 | Trợ lý AI có cả trong chương trình Flutter; plugin Claude thật trong mỗi bản phát hành; cửa sổ kết nối có đèn báo | ✅ |
| 1.5.7 | Bản lưu bằng lời dễ hiểu, menu cheat cho 20 game, mod từ kho GitHub riêng (chỉ game ngoại tuyến) | ✅ |
| 1.5.8 | Cửa sổ Python mới (Qt) với các giao diện, đèn chạy vòng và cuộn mượt; cửa sổ cổ điển vẫn dùng được | ✅ |
| 1.5.9 | Chuyển giữa các tài khoản Steam của chính bạn không cần mật khẩu; mỗi tài khoản có danh sách và cài đặt riêng | ✅ |
| 1.6.0 | Một bộ cài đặt có hoạt ảnh cho Linux: cả hai chương trình, x86_64 và ARM64 trong một tệp duy nhất | ✅ |
| 1.6.1 | Thẻ bài, kho đồ và Chợ Cộng đồng trong một cửa sổ: giá, giá trị đá quý, thẻ còn thiếu, chỉ bán sau khi bạn đồng ý | ✅ |
| 1.6.2 | Trợ thủ cho sự kiện Steam: đợt giảm giá tặng gì, còn gì chưa lấy, ngày giờ và lời nhắc; lượt khám phá khi bạn muốn | ✅ |
| 1.6.3 | Quản lý ảnh chụp màn hình (sao lưu, khôi phục, xuất, thêm) và tệp Workshop, kể cả phần còn sót của game đã gỡ | ✅ |
| 1.6.4 | Mục tiêu treo “lâu bằng thời gian người ta cần để phá đảo” (IGDB hoặc số giờ của riêng bạn), kèm một cột trong thư viện | ✅ |
| 1.6.5 | 100% nhanh nhất trong thư viện của bạn, tìm hướng dẫn cho từng thành tựu, biểu đồ các lần mở khóa theo thời gian | ✅ |
| 1.6.6 | Dùng chỗ thành tựu còn trống cho thời gian chơi | ✅ |
| 1.6.7 | Chương trình Flutter: dùng được ngay sau khi cập nhật, game đang chạy vẫn hiện, cửa sổ mở đúng màn hình | ✅ |
| 1.6.8 | Ảnh game còn thiếu được bổ sung từ Steam và SteamGridDB, có ảnh trong danh sách thư viện Python | ✅ |
| 1.6.9 | Gia đình Steam: game mượn kèm tên chủ sở hữu và quy tắc thận trọng khi treo chúng | ✅ |
| 1.7.0 | Mọi chức năng mới được thử cùng nhau: đã sửa phần dùng chung chỗ, cửa sổ nhỏ và chữ tiếng Đức còn sót | ✅ |
| 1.7.1 | Cửa sổ cập nhật có toàn bộ nhật ký thay đổi bằng ngôn ngữ của bạn; bản phát hành chưa hoàn tất bị bỏ qua | ✅ |
| 1.7.2 | Cửa sổ mới: cuộn mượt, lọc không phải chờ, ảnh được tải trước; game vẫn chạy khi bạn đổi cửa sổ | ✅ |
| 1.7.3 | Bộ cài đặt cập nhật được trong khi game đang chạy | ✅ |
| 1.7.4 | Tải trước ảnh của cả cửa hàng Steam nếu bạn muốn: đo dung lượng trước, tạm dừng rồi tiếp tục được | ✅ |
| 1.7.5 | Game không có giấy phép được tính là đã kiểm tra, thay vì mãi mãi nằm ở mục còn mở | ✅ |
| 1.7.6 | Số dòng ở mép trái của mọi danh sách game, chỉ để định hướng khi cuộn | ✅ |
| 1.7.7 | Cập nhật tự động: tắt, chỉ tải xuống hoặc tự cài, với giờ tìm riêng của bạn và không có câu hỏi của Windows | ✅ |
| 1.7.8 | Ảnh cửa hàng lại tải được sau khi Steam dời máy chủ ảnh, và lỗi nêu đúng nguyên nhân thật | ✅ |
| 1.7.9 | Cửa sổ mới gọn gàng, ngăn nắp: mục menu riêng, cài đặt nằm giữa, thu phóng cho danh sách và cửa sổ | ✅ |
| 1.8.0 | Cập nhật tự động không còn chờ Free Packages; sau đó Free Packages chạy tiếp từ chỗ đã dừng | ✅ |
| 1.8.1 | Free Packages chạy tiếp sau khi cập nhật cả khi đăng nhập Steam không được lưu | ✅ |
| 1.8.2 | Thời gian chơi chỉ được đếm một lần: số giờ đúng sau khi cập nhật, dừng hoặc tạm dừng | ✅ |
| 1.8.3 | Mọi thư mục trong một bảng tổng quan: chuyển từng thư mục đến chỗ riêng, được chép và so sánh an toàn | ✅ |
| 1.8.4 | Gói miễn phí mới đến trực tiếp từ danh sách thay đổi của Steam và được xếp lên đầu hàng đợi | ✅ |
| 1.8.5 | Bản cập nhật có thể được báo bằng thông báo đẩy thay vì phải đi tìm; giờ tìm cố định không còn nữa | ✅ |
| 1.8.6 | Sau khi cập nhật, cửa sổ trở lại ở dạng phóng to và đúng màn hình của nó, kể cả khi trước đó đang thu nhỏ | ✅ |
| 1.8.7 | Biểu tượng cạnh đồng hồ luôn ở đó chừng nào chương trình còn chạy | ✅ |
| 1.8.8 | Thông báo đẩy tới điện thoại, kể cả khi ứng dụng điện thoại đã đóng, thêm báo động khi PC im tiếng | ✅ |
| 1.8.9 | Chợ thẻ: lệnh mua cao nhất, giá mới cho các món bạn đang rao bán, tạo và mở gói thẻ, đã sửa đăng nhập cộng đồng | ✅ |
| 1.9.0 | Thời gian phá đảo, Steam Deck và ProtonDB trong tìm kiếm cửa hàng và quy tắc bộ sưu tập, mẫu “Đã làm chủ” và “Bỏ dở” | ✅ |
| 1.9.1 | Huy hiệu cho biết bot của SteamCardExchange đang có sẵn những thẻ còn thiếu nào, kèm liên kết (không gửi đề nghị trao đổi nào) | ✅ |
| 1.9.2 | Steam Deck: một plugin Decky hiện trạng thái treo game trong Chế độ chơi game và cho PC chạy hoặc dừng | ✅ |
| 1.9.3 | Kho đồ thành một trang chính: lọc, bảo vệ và bán mọi thứ bạn chẳng bao giờ dùng | ✅ |
| 1.9.4 | Dây bẫy: ứng dụng tự nhận ra khi Steam không cộng thời gian chơi hoặc hiện số giờ khác | ✅ |
| 1.9.5 | Thợ săn hạng trên trang thống kê: tổng thời gian chơi, đếm ngược trực tiếp tới mốc tiếp theo, danh hiệu hạng riêng | ✅ |
| 1.9.6 | Mỗi sáng một bản báo cáo trên điện thoại: số giờ, game miễn phí mới, thành tựu và lỗi kể từ hôm qua | ✅ |
| 1.9.7 | Một nút dừng tất cả, nút thứ hai còn đóng hẳn chương trình | ✅ |
| 1.9.8 | Nhìn lại cả năm: hồ sơ nhân sự của PC với số giờ, ca làm và giấy nhận xét công việc, chỉ từ dữ liệu đã ghi lại | ✅ |
| 1.9.9 | Thông báo khi chính bạn mở game thứ 33; một game đang treo có thể nhường chỗ | ✅ |
| 2.0.0 | Đăng nhập Steam tự gia hạn kịp lúc; nếu vẫn hết hạn thì chỉ Free Packages phải chờ | ✅ |
| 2.0.1 | Thợ săn hạng cũng có trong cửa sổ cổ điển, tổng thời gian chơi giống nhau ở mọi nơi, giới hạn của Steam được giải thích bằng ngôn ngữ của bạn | ✅ |
| 2.0.2 | Tốn ít bộ nhớ hơn nhiều: danh mục Steam chỉ nằm trong RAM một lần, hoặc chỉ phần đang dùng nếu bạn muốn | ✅ |
| 2.0.3 | Đăng nhập Steam từ điện thoại: chạm một lần là mở ứng dụng Steam, Free Packages chạy tiếp | ✅ |
| 2.0.4 | Chương trình Python khởi động nhanh hơn: cửa sổ, tổng quan và game đang chạy trước, phần còn lại lần lượt theo sau | ✅ |
| 2.0.5 | Ứng dụng iPhone: mỗi thẻ và mỗi game mở ra một trang, giao diện iOS 27, Live Activity, widget, Siri; các trang giống hệt trên Android | ✅ |
| 2.0.6 | Ứng dụng iPhone giờ có tên *Idle Remote*, bản demo không cần PC, chuẩn bị sẵn cho TestFlight và AltStore PAL | ✅ |
| 2.0.7 | Cửa sổ mới mượt mà của chương trình Python: giao diện, trang và danh sách phản hồi ngay, game đang chạy có màu xanh lá | ✅ |
| 2.0.8 | Playlist tới 32 game yêu thích, chạy đến khi bạn dừng, và một chế độ chỉ dành cho game trả phí | ✅ |
| 2.0.9 | Đèn của PC (RGB): bàn phím, chuột và quạt hiện đèn chạy vòng của cửa sổ | ✅ |
| 2.1.0 | Danh sách thời gian chơi với các thẻ Tất cả, Còn lại, Xong và Bỏ qua, luôn trực tiếp | ✅ |
| 2.1.1 | Tìm trong cửa hàng các gói game giá rẻ kèm giá cho mỗi game mới, và game đã đánh dấu cùng vào giỏ hàng Steam | ✅ |
| 2.1.2 | Steam Ladder trong Thợ săn hạng: vị trí của bạn trên thế giới, trong khu vực và trong nước, và ai là người bạn sắp vượt qua | ✅ |
| 2.1.3 | Di chuyển thư mục: thanh tiến độ chạy liên tục; cửa sổ bật lên mở ở nơi có chương trình; toàn bộ nhật ký thay đổi được giữ ngoại tuyến | ✅ |
| 2.1.4 | Một kho ảnh cho mọi cửa sổ; danh sách game, danh sách ước, kho đồ và giá có ngay sau khi khởi động; mọi bộ nhớ đệm trong một bảng | ✅ |
| 2.1.5 | Kết nối thư mục dữ liệu cũ sau khi cài Windows mới: được nhận ra và gộp lại, không gì bị ghi đè | ✅ |
| 2.1.6 | Điều khiển từ điện thoại khi ra ngoài mà không cần VPN: qua hộp thư trong tài khoản Cloudflare miễn phí của chính bạn; Tailscale vẫn là một lựa chọn, có hướng dẫn từng bước | ✅ |
| 2.1.7 | Game đang treo tự nhường chỗ khi bạn mở một game, nên vẫn là 32; không còn 33 game sau khi cập nhật | ✅ |
| 2.1.8 | Thành tựu chỉ được đếm một lần trong một lượt chạy; thời gian chơi và dòng trạng thái theo đúng phần đang mở; cửa sổ cổ điển vẽ lại không giật | ✅ |
| 2.1.9 | Danh mục gói: mọi gói trên Steam trong cơ sở dữ liệu bộ nhớ đệm, luôn mới nhờ danh sách thay đổi của Steam | ✅ |
| 2.2.0 | Cửa sổ nhật ký thay đổi: phiên bản chưa hoàn tất được đánh dấu, và có thể quay về mọi phiên bản cũ | ✅ |
| 2.2.1 | Bảng trong thẻ Thành tựu: thư viện, gói miễn phí và mọi game trên Steam, mỗi mục kèm những gì hồ sơ Steam tính | ✅ |
| 2.2.2 | Điều khiển từ điện thoại: danh sách địa chỉ cho biết Cloudflare đóng vai trò gì và đã được thiết lập chưa | ✅ |
| 2.2.3 | Điều khiển từ điện thoại: một thẻ cho ở nhà và khi ra ngoài, một địa chỉ cố định, và đang đi theo đường nào | ✅ |
| 2.2.4 | Ứng dụng điện thoại: mở thẳng vào PC chính, có thể tắt trang tổng quan, đường kết nối được hiện ra | ✅ |
| 2.2.5 | README mới: huy hiệu, biểu tượng ứng dụng và hình ảnh | ✅ |
| 2.2.6 | Ứng dụng điện thoại: nút ping với số mili giây tới PC và ngược lại, chạm vào phiên bản ứng dụng để xem nhật ký thay đổi | ✅ |
| 2.2.7 | Dùng chung chỗ: game còn xa mục tiêu nhất tạm dừng, game sắp xong không còn phải chờ sau khi khởi động lại | ✅ |
| 2.2.8 | Một cửa sổ cho chương trình PC, là cửa sổ Qt; cửa sổ cổ điển và chương trình Flutter cho PC có một bản phát hành chia tay | ✅ |
| 2.2.9 | Một chương trình cho PC, phần 1: Chương trình Flutter không còn được dựng nữa | ✅ |
| 2.3.0 | Một chương trình cho PC, phần 2: Đã gỡ mã nguồn | ✅ |
| 2.3.1 | Một chương trình cho PC, phần 3: Phần còn lại đã được gỡ | ✅ |
| 2.3.2 | Một chương trình cho PC: chương trình Flutter không còn đi kèm, ứng dụng điện thoại vẫn ở lại | ✅ |
| 2.3.3 | Lịch sử ping: mọi lần đo được giữ trên PC, theo cả hai chiều, và hiện trong ứng dụng điện thoại | ✅ |
| 2.3.4 | Ảnh mới trong README: Một chương trình cho PC | ✅ |
| 2.3.5 | Cập nhật dễ thấy: nút trên thanh tiêu đề, thông báo Windows có đếm ngược, và một thẻ trong lúc cửa sổ vắng mặt | ✅ |
| 2.3.6 | Lỗi từ việc dùng hằng ngày: tệp đang được sử dụng, game bị Steam từ chối, và đăng nhập vào chợ | ✅ |
| 2.3.7 | Thông báo thẳng từ ứng dụng điện thoại, không cần ntfy: có ngay trên Android, đã chuẩn bị cho iPhone | ✅ |
| 2.3.8 | Kho đồ được lưu lâu dài: nội dung, giá, lịch sử giá, và cả chợ Steam nếu bạn muốn | ✅ |
| 2.3.9 | Cửa sổ không còn đứng hình khi bạn mở nhật ký thay đổi | ✅ |
| 2.4.0 | Lịch sử của từng vật phẩm trong kho đồ: bạn có bao nhiêu, giá bao nhiêu và khi nào | ✅ |
| 2.4.1 | Chỉ còn hai cái tên: ứng dụng máy tính và ứng dụng điện thoại | ✅ |
| 2.4.2 | Cửa sổ không còn đứng hình khi tải kho đồ; chợ Steam cho biết nó đang chờ gì | ✅ |
| 2.4.3 | Mọi cài đặt bộ nhớ đệm của cả ứng dụng được sắp xếp ở một chỗ trong phần cài đặt | ✅ |
| 2.4.4 | Lịch sử giá của mọi vật phẩm trên chợ Steam nếu bạn muốn, và khoảng cách làm mới riêng cho vật phẩm của bạn và cho cả chợ | ✅ |
| 2.4.5 | Thành tựu của một DLC còn thiếu không còn chặn lượt chạy, và chương trình cho biết phần còn lại nằm trong DLC nào và giá bao nhiêu | ✅ |
| 2.4.6 | Free Packages tìm DLC miễn phí của từng game và thêm chúng ngay sau game đó | ✅ |
| 2.4.7 | Free Packages lại đếm đúng: không còn gói “chưa tải” nào thực ra đã có trong danh sách | ✅ |
| 2.4.8 | Ứng dụng điện thoại: nhật ký dưới dạng terminal thu nhỏ | ✅ |
| 2.4.9 | Thợ săn hạng: chỉ so sánh game trả phí, số giờ trực tiếp trên iPhone | ✅ |
| 2.5.0 | Ứng dụng Android: làm lại từ đầu theo phong cách Pixel | ✅ |
| 2.5.1 | Mất internet: game vẫn chạy, sau đó ứng dụng so sánh với Steam, và một bảng thông tin trên điện thoại hiện kết quả | ✅ |
| 2.5.2 | Ứng dụng Android tự cập nhật, ngay cạnh nhật ký thay đổi; ứng dụng iPhone báo khi có phiên bản mới | ✅ |
| 2.5.3 | Ít đứng hình hơn: Free Packages, kho đồ và thống kê không còn làm cửa sổ phải chờ | ✅ |
| 2.5.4 | Nhịp độ mở khóa theo hồ sơ thật: nhiều hồ sơ, xem trước cho từng game, hồ sơ riêng cho từng game, ban đêm yên tĩnh | ✅ |
| 2.5.5 | Bản lưu của game không đến từ Steam, và sao lưu an toàn hơn cho bản lưu trong registry của Windows | ✅ |
| 2.5.6 | Khởi động nhanh: cửa sổ mở ngay khi trang tổng quan sẵn sàng, các trang khác theo sau vào lúc rảnh | ✅ |
| 2.5.7 | Quản lý điện thoại: danh sách mọi điện thoại đã ghép đôi, quyền cho từng máy (chỉ xem, điều khiển, quản trị), hủy ghép đôi từng máy | ✅ |
| 2.5.8 | Trình nhắn tin giữa PC và các điện thoại: trò chuyện riêng và nhóm, mã hóa đầu cuối | ✅ |
| 2.5.9 | Bộ thành tựu có thanh tiến độ và mục tiêu riêng; mở khóa bằng tay bỏ qua những gì không thể đạt được | ✅ |
| 2.6.0 | Tin báo tới Discord, Telegram, Home Assistant hoặc một địa chỉ của riêng bạn, mỗi nơi tự chọn loại thông báo và có nút thử | ✅ |
| 2.6.1 | Danh sách theo dõi vật phẩm trên chợ Steam, có báo giá trên PC và điện thoại | ✅ |
| 2.6.2 | Không còn lỗi sập hiếm gặp khi cửa sổ đang mở hoặc đóng | ✅ |
| 2.6.3 | Ứng dụng iPhone: trình nhắn tin hoạt động trong bản demo, và báo cho bạn biết khi Chuỗi khóa đang đóng | ✅ |
| 2.6.4 | Hiện và báo game miễn phí ở Epic, GOG và Prime Gaming, kèm ngày hết hạn và liên kết tới trang cửa hàng | ✅ |
| 2.6.5 | Đổi thẻ bài thừa một đổi một với bạn bè | ✅ |
| 2.6.6 | Chế độ tự hủy: cả thư viện cùng một lúc | ✅ |
| 2.6.7 | Đã sửa: Tiêu đề sai trong phần cài đặt | ✅ |
| 2.6.8 | Nhìn lại cả năm có trang Steam Replay: số liệu của chính Steam bên cạnh số liệu của ứng dụng | ✅ |
| 2.6.9 | Đã sửa: Chế độ tự hủy trên máy Mac | ✅ |
| 2.7.0 | Đã sửa: Một mục duy nhất trên thanh tác vụ và menu Start của Windows | ✅ |
| 2.7.1 | Đã sửa: Bộ cài đặt không còn bỏ cuộc vì một chương trình đã kết thúc từ lâu | ✅ |
| 2.7.2 | Ghép đôi điện thoại từ bất cứ đâu, qua dữ liệu di động và cả khi bật VPN | ✅ |
| 2.7.3 | iPhone hiện tên riêng của nó, và số chữ số thập phân bạn chọn có hiệu lực ở mọi nơi | ✅ |
| 2.7.4 | Nhật ký trên điện thoại chạy trực tiếp và dài tùy ý bạn | ✅ |
| 2.7.5 | Ứng dụng Android: quay về phiên bản cũ hơn, và một cái tên mới | ✅ |
| 2.7.6 | Tổng thời gian chơi với tối đa 20 chữ số thập phân, chia nhỏ tới tận atto giây | ✅ |
| 2.7.7 | Phần nhìn lại cả năm giờ cũng có trên điện thoại | ✅ |
| 2.7.8 | Một tiện ích trình duyệt cho thấy ngay trên trang của Steam rằng game đã đi được bao xa ở đây | ✅ |
| 2.7.9 | PC thức trong lúc treo game và có thể đi ngủ khi mọi thứ đã xong | ✅ |
| 2.8.0 | Một viên xúc xắc chọn từ thư viện của bạn xem hôm nay bạn chơi gì | ✅ |
| 2.8.1 | Lịch phát hành cho biết khi nào các game trong danh sách ước của bạn ra mắt | ✅ |
| 2.8.2 | Ứng dụng điện thoại: Android 7.0 lại kết nối được với GitHub | ✅ |
| 2.8.3 | Ứng dụng điện thoại: Nhật ký không còn bị ngắt giữa chừng khi tải | ✅ |
| 2.8.4 | Thợ săn hạng: đếm ngược đơn giản, mốc thứ hai và tổng thời gian tính bằng ngày | ✅ |
| 2.8.5 | Đánh dấu đã xem các lần mất internet, tra lại sau, và xem mọi địa chỉ IP | ✅ |
| 2.8.6 | Dây bẫy: thiếu bao nhiêu, vì sao, và cách khắc phục | ✅ |
| 2.8.7 | Ứng dụng điện thoại: Điện thoại Android hiện tên mẫu máy | ✅ |
| 2.8.8 | Một điện thoại có thể đưa thêm điện thoại khác vào | ✅ |
| 2.8.9 | Điều khiển từ điện thoại: mọi thứ trên một trang rõ ràng, với một mã QR | ✅ |
| 2.9.0 | Ứng dụng Android: bản demo không cần PC, sẵn sàng cho Google Play | ✅ |
| 2.9.1 | Trợ lý thiết lập: từng bước qua những cài đặt quan trọng nhất | ✅ |
| 2.9.2 | Thợ săn hạng: mọi vị trí kế tiếp, kể cả khi còn nằm rất xa dưới top 100 | ✅ |
| 2.9.3 | Ứng dụng điện thoại: Giá trị dài không còn ép bẹp phần chữ | ✅ |
| 2.9.4 | Danh sách điện thoại: bản cập nhật bảo mật Android đã cũ bao lâu? | ✅ |
| 2.9.5 | Trình nhắn tin: cài đặt giống nhau trên mọi thiết bị | ✅ |
| 2.9.6 | Thông báo: một tin thay vì 29, và phần cài đặt gọn gàng hơn | ✅ |
| 2.9.7 | Cài đặt giống nhau trên mọi thiết bị, không chỉ trong trình nhắn tin | ✅ |
| 2.9.8 | Cài đặt của chương trình ngay trên điện thoại | ✅ |
| 2.9.9 | Ứng dụng điện thoại: bản demo không còn lẫn với PC thật của bạn | ✅ |
| 3.0.0 | Hỏi lại Steam Ladder bằng một lần chạm, trên điện thoại và trên PC | ✅ |
| 3.0.1 | Thợ săn hạng: vị trí và số giờ trong một danh sách, các thẻ số liệu nằm trên cùng | ✅ |
| 3.0.2 | Chế độ tự hủy: chạy thật các game đã cài, và không điện thoại nào được khởi động nó | ✅ |
| 3.0.3 | Game miễn phí và game trả phí được treo lần lượt, và bạn chọn danh sách đầu tiên | ✅ |
| 3.0.4 | Gom mọi thẻ bài còn lại trong một lượt, có thông báo khi một thẻ đã về | ✅ |
| 3.0.5 | Danh sách có kích thước như nhau ở mọi chế độ, và chỉ hiện dòng trọn vẹn | ✅ |
| 3.0.6 | Mỗi thay đổi một số hiệu, và một trang để được trợ giúp và liên hệ | ✅ |
| 3.0.7 | Một bữa tiệc nhỏ khi tổng thời gian chơi của bạn đạt một mốc, trên PC và trên điện thoại | ✅ |
| 3.0.8 | Máy tính đuổi kịp cho bảng xếp hạng thời gian chơi của một game | ✅ |
| 3.0.9 | Treo game tốn bao nhiêu tiền điện | ✅ |
| 3.1.0 | Android: một widget cho màn hình chính | ✅ |
| 3.1.1 | Bảo PC của bạn phải làm gì: lệnh thoại trong ứng dụng điện thoại | ✅ |
| 3.1.2 | So sánh thời gian chơi của bạn với bạn bè trên Steam | ✅ |
| 3.1.3 | iPhone: widget bắt kịp Android | ✅ |
| 3.1.4 | Ứng dụng Android và iPhone ngang hàng nhau | ✅ |
| 3.1.5 | Cài đặt điện thoại theo thứ tự mới, ngay từ đầu giống nhau ở mọi nơi | ✅ |
| 3.1.6 | Một nút Lưu thay vì đổi mọi thứ ngay lập tức | ✅ |
| 3.1.7 | Thời gian chơi được ghép từ các khối, trên trang riêng của nó | ✅ |
| 3.1.8 | Đã kiểm tra các cảnh báo bảo mật và bịt các lỗ hổng | ✅ |
| 3.1.9 | Sửa lỗi cho các kế hoạch Thời gian chơi và ứng dụng điện thoại | ✅ |
| 3.2.0 | Mất 100%: game đã hoàn thành nay có thêm thành tựu mới | ✅ |
| 3.2.1 | So sánh thời gian chơi với bạn bè cả trên điện thoại | ✅ |
| 3.2.2 | Ẩn từng game trong mọi danh sách | ✅ |
| 3.2.3 | Tiện ích trình duyệt: giá và giá thấp nhất trên trang cửa hàng | ✅ |
| 3.2.4 | Tin tức và ghi chú bản vá của các game bạn có | ✅ |
| 3.2.5 | Bán cả kho đồ theo tốc độ của riêng bạn | ✅ |
| 3.2.6 | So sánh thành tựu của bạn với bạn bè trên Steam | ✅ |
| 3.2.7 | Mua các thẻ bài còn thiếu trong một gói | ✅ |
| 3.2.8 | Sửa lỗi cho phần bán, bạn bè, tin tức và game đã ẩn | ✅ |
| 3.2.9 | Vô hình với bạn bè | ✅ |
| 3.3.0 | Giá đã trả | ✅ |
| 3.3.1 | Lính canh thẻ | ✅ |
| 3.3.2 | Sửa lỗi cho Lính canh thẻ, việc dừng và việc đổi tài khoản | ✅ |
| 3.3.3 | Giá mong muốn cho danh sách ước của bạn | ✅ |
| 3.3.4 | Bản lưu tự động được sao lưu | ✅ |
| 3.3.5 | Cấp độ Steam của bạn và cách lên cấp rẻ nhất | ✅ |
| 3.3.6 | Sao lưu bản lưu an toàn hơn, sửa lỗi cho giá mong muốn và cấp độ Steam | ✅ |
| 3.3.7 | Phần Kiểm tra Steam nhận ra khi Steam thay đổi điều gì đó | ✅ |
| 3.3.8 | Ảnh chụp màn hình tự được chép vào thư mục của riêng bạn | ✅ |
| 3.3.9 | Bản chép ảnh chụp màn hình an toàn hơn và phần Kiểm tra Steam nhẹ nhàng hơn | ✅ |
| 3.4.0 | Những game nào có thể xóa khi ổ đĩa đầy | ✅ |
| 3.4.1 | Nhật ký về những gì bạn thật sự đã chơi | ✅ |
| 3.4.2 | “Dọn chỗ trống” và “Nhật ký chơi” nói giống nhau, và không gì bị xóa mà không hỏi trước | ✅ |
| 3.4.3 | Tủ cúp với những thành tựu hiếm nhất của bạn | ✅ |
| 3.4.4 | Giải quyết dần chồng game đáng xấu hổ của bạn | ✅ |
| 3.4.5 | “Tủ cúp” tự đầy lên mà không cần chế độ thành tựu, và “Chồng game đáng xấu hổ” biết nhịp độ thật của bạn | ✅ |
| 3.4.6 | Các lượt tải của Steam trong tầm mắt | ✅ |
| 3.4.7 | Xem game nào của bạn không còn mua được nữa | ✅ |
| 3.4.8 | Việc treo game luôn trở lại sau một lượt tải, và “Dừng tất cả” chạm tới mọi yêu cầu gửi đến Steam | ✅ |
| 3.4.9 | Xem game của bạn còn thiếu DLC nào và giá bao nhiêu | ✅ |
| 3.5.0 | Xem, thay đổi và khôi phục tùy chọn khởi chạy của mọi game | ✅ |
| 3.5.1 | Tùy chọn khởi chạy giữ nguyên vẹn, mật khẩu luôn được giấu, và không DLC nào bị bỏ sót | ✅ |
| 3.5.2 | Bao nhiêu người đang chơi game của bạn ngay lúc này | ✅ |
| 3.5.3 | Xem các bản lưu trong Steam Cloud của bạn và chép chúng về PC | ✅ |
| 3.5.4 | Steam Cloud thật sự được chép, và số người chơi biết mức nào là bình thường | ✅ |
| 3.5.5 | Ghi chú, điểm và trạng thái của riêng bạn cho từng game | ✅ |
| 3.5.6 | Game của bạn từ các cửa hàng khác, so sánh với Steam | ✅ |
| 3.5.7 | Ghi chú không bao giờ bị ghi đè, và không trình khởi chạy nào mất game | ✅ |
| 3.5.8 | Chương trình khởi động và kết thúc cùng game của bạn | ✅ |
| 3.5.9 | Theo dõi và sao lưu mod Workshop của bạn | ✅ |
| 3.6.0 | Mỗi ngôn ngữ là một tệp riêng | ✅ |
| 3.6.1 | Chọn phông chữ của bạn: 60 phông đi kèm, hơn 1.800 phông nữa khi cần | ✅ |
| 3.6.2 | Ngôn ngữ được giữ lại, mod trên ổ đĩa đã rút không bị coi là mất, chương trình khởi động đáng tin cậy | ✅ |
| 3.6.3 | Năm ngôn ngữ mới: tiếng Indonesia, tiếng Việt, tiếng Thái, tiếng Bengal và tiếng Urdu | ✅ |
| 3.6.4 | Tiện ích trình duyệt: giá thị trường trên các trang Steam | ✅ |
| 3.6.5 | Ngôn ngữ và phông chữ chỉ còn phụ thuộc vào thư mục của chúng | ✅ |
| 3.6.6 | Xúc xắc phông chữ: cứ vài phút, giờ, ngày, tuần hoặc tháng lại một phông khác | ✅ |
| 3.6.7 | Tối chơi game cùng bạn bè trên Steam | ✅ |
| 3.6.8 | Cập nhật im lặng giữ lại lối tắt trên màn hình nền, bộ cài đặt thất bại sẽ báo rõ | ✅ |
| 3.6.9 | Ba phương ngữ: tiếng Bayern, tiếng Hạ Đức và tiếng Đức Thụy Sĩ | ✅ |
| 3.7.0 | Tối chơi game nhận ra bạn mới, trình duyệt hỏi từ tốn, hệ thống dùng phương ngữ nhận tiếng Đức | ✅ |
| 3.7.1 | Toàn bộ ứng dụng điện thoại theo thời gian thực | ✅ |
| 3.7.2 | Cả hai thời gian trên điện thoại: cho trò chơi hiện có, và gồm mọi gói miễn phí | ✅ |
| 3.7.3 | Đăng nhập Steam bằng điện thoại hoạt động trở lại, có báo trước khi hết hạn | ✅ |

## Dành cho nhà phát triển

```bat
set PYTHONPATH=src
python -m steam_idle.worker --appid 480 --minutes 2 [--achievements] [--dll PATH] [--stop-file PATH] [--parent-pid PID]
python -m steam_idle.app          # the GUI (same as start.bat)
python -m unittest discover -s tests
python packaging\build.py         # builds Portable .exe and Setup.exe (requires PyInstaller + Inno Setup)
```

Các mô-đun: `library` (Web API + bộ nhớ đệm Steam trên máy), `freepackages` (tìm đồ miễn phí trong cửa hàng Steam, bộ đọc SubID từ SteamDB & bộ nhận có giới hạn nhịp), `steam_login` (đăng nhập qua CDP bằng trình duyệt mini & gia hạn âm thầm mỗi 24h), `debug_log` (bộ ghi nhật ký liên tục 3 mức, che bí mật & bắt lỗi sập), `config` (config.json / done.json / claimed_free.json), `cleanup` (dọn đồ còn sót an toàn & khởi động lại Steam), `scheduler` (chọn game và các tiến trình song song), `worker` + `steamworks` (một game), `app` + `i18n` (giao diện Tkinter, tiếng Anh/tiếng Đức).

Tiến trình worker in ra các dòng `STATUS starting|achievements|running|finished|stopped|error`; mã thoát: `0` xong/đã dừng, `2` lỗi DLL, `3` khởi tạo Steam thất bại. Các bài kiểm thử dùng một thư viện Steam giả được biên dịch bằng gcc (Linux/macOS).

## Cộng đồng

[Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Đóng góp](CONTRIBUTING.md) · [Chính sách bảo mật](SECURITY.md) · [Chính sách ký mã](CODE_SIGNING.md) · [Trợ năng](ACCESSIBILITY.md) · [Hỗ trợ](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/vi-Home)

## Tuyên bố miễn trừ trách nhiệm

Dự án này chỉ dành để dùng với tài khoản Steam **của chính bạn**. Treo thời gian chơi và mở khóa thành tựu có thể đi ngược tinh thần của Thỏa thuận người đăng ký Steam và quy định của từng game. Đừng bao giờ dùng nó với game có bảo vệ chống gian lận. Bạn tự chịu rủi ro khi dùng. Dự án này không liên kết với Valve Corporation. Steam và logo Steam là nhãn hiệu của Valve Corporation.

## Giấy phép

[MIT](../../../LICENSE) – các bản dịch của README này được cung cấp cho tiện; bản tiếng Anh là bản có giá trị.

Chương trình Python đóng gói còn chứa PySide6 (LGPLv3) và PySide6-Fluent-Widgets (GPLv3), vì vậy được phân phối theo các điều khoản của GPLv3. Mã nguồn trong kho mã này vẫn là MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
