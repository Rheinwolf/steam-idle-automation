# Trợ lý AI (MCP) 🤖

Hãy hỏi AI về việc treo game thay vì bấm qua các danh sách: *"Thư viện của tôi đến đâu rồi?"*, *"10 game nào gần xong nhất?"*, *"Vì sao Free Packages tạm dừng?"*, *"Mục tiêu giá hoạt động thế nào?"* – và, nếu bạn cho phép, *"Dừng Thời gian chơi"*.

Chương trình nói **MCP** (Model Context Protocol), chuẩn mở mà Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio và nhiều ứng dụng khác hiểu được. Một giao diện cho mọi AI – không cái nào cần giao diện riêng.

Hãy hình dung MCP như một ổ điện vạn năng: chương trình là ổ cắm, mọi ứng dụng AI đều mang đến cùng một loại phích.

> Có từ 1.1.0.

## Bật lên (2 cú bấm)

1. *Cài đặt → Trợ lý AI (MCP) → Cho phép trợ lý AI.*
2. Bấm **Kết nối Claude** → **Mở tiện ích trong Claude** và xác nhận *Cài đặt* trong Claude. Ứng dụng AI khác: **Ứng dụng AI khác…**, chọn nó và chép văn bản được hiện.
3. Cửa sổ hiện ba đèn; đèn thứ ba chuyển xanh ngay khi Claude đã ghé qua. Hãy hỏi Claude: *"Thư viện Steam của tôi đến đâu rồi?"*

Hãy để chương trình chạy: AI nói chuyện với nó khi nó đang mở. Nếu nó đã đóng, AI nhận câu trả lời rõ ràng "vui lòng mở chương trình".

Từ 1.5.6, Claude kết nối qua một tiện ích nhỏ của riêng nó. Tiện ích không bao giờ tự mở hay khóa chương trình, nên không thể chặn bản cập nhật. Tệp mới nhất có trong mỗi bản phát hành (*Claude extension*, `.mcpb`).

**Cách khác: dưới dạng plugin (Claude Code, thẻ Code):** Trong Claude: + → Plugins → Add marketplace, dán `Rheinwolf/steam-idle-automation`, rồi Install. Hoặc trong terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Dòng trạng thái và `/sia-reload`

- **Dòng trạng thái** (Claude Code và thẻ *Code* của ứng dụng Claude): phía trên ô nhập bạn đọc được *Steam Idle Automation đã tải và đang chạy* cùng một phần tổng quan nhỏ, bằng ngôn ngữ của chương trình. `/sia-bar` liệt kê mọi tùy chọn: gọn hay đầy đủ, những con số nào, bao lâu xem một lần, ngôn ngữ. Cửa sổ chat thường của Claude không hiện được dòng như vậy.
- **`/sia-reload`** ping chương trình, và Claude cho bạn biết ngay, bằng ngôn ngữ của bạn, cái gì hoạt động và cái gì không. Trong chat thường, chỉ cần hỏi: *"Kiểm tra kết nối tới Steam Idle Automation."*
- **Cập nhật:** plugin và tiện ích vẫn chạy khi chương trình đang đóng hoặc đang được cập nhật, rồi tự tìm lại nó. Một Claude chưa từng nghe về chương trình sẽ nhận một bản giới thiệu ngắn, kể cả khi chương trình đang đóng.

## Ứng dụng AI nào, cách nào?

| Ứng dụng AI | Cách làm | Ở đâu |
|---|---|---|
| Claude Desktop | nút *Kết nối Claude* | tiện ích, không phải gõ gì |
| Claude Code | một dòng trong terminal (`claude mcp add …`) | *Ứng dụng AI khác…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | dán JSON vào `mcp.json`/`settings.json` của chúng | *Ứng dụng AI khác…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Ứng dụng AI khác…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Ứng dụng AI khác…* |
| ứng dụng chỉ nhận một URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Ứng dụng AI khác… → Ứng dụng khác* |

Các trang web trên đám mây (chatgpt.com, gemini.google.com) không với tới PC của bạn trực tiếp được. Hãy dùng các ứng dụng trên máy hoặc dòng lệnh ở trên.

## AI làm được gì

**Luôn luôn (chỉ đọc):** trạng thái của cả ba chế độ kèm thời gian còn lại · tìm trong các danh sách lớn (hàng nghìn game) theo tên, trạng thái, tiến độ, giờ hoặc thành tựu còn lại · thống kê của một danh sách · tìm một game ở mọi nơi · nhật ký (đã lọc bí mật) · sự kiện (lượt chạy xong, đạt mục tiêu, gói được thêm) · hướng dẫn này bằng 34 ngôn ngữ.

**Chỉ khi có *Cho phép điều khiển*:** chạy/dừng Thời gian chơi, Thành tựu và Free Packages · tải lại thư viện · số game cùng lúc · chạy/dừng một game. Riêng thành tựu còn cần bạn nói *có* trong chat: AI phải hỏi trước.

## Bảo mật

- **Mặc định tắt.** Quyền điều khiển là một công tắc thứ hai, riêng biệt (hỏi một lần).
- Chỉ lắng nghe trên **127.0.0.1** – không gì trong mạng của bạn hay internet với tới được.
- Cần **khóa riêng** của nó (không phải mã điện thoại). 10 khóa sai thì bị khóa một phút. *Khóa mới* ngắt các ứng dụng dùng URL; ứng dụng kết nối qua `--mcp` tự đọc khóa từ chương trình.
- Không bao giờ đưa ra khóa Steam Web API, cookie đăng nhập, mã điện thoại hay bí mật của nó. Các dòng nhật ký được lọc.
- Trang web không thể lợi dụng nó (yêu cầu từ nguồn lạ bị từ chối).

## Dành cho người tò mò

| | |
|---|---|
| Điểm cuối | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, trả lời bằng JSON), cổng nằm trong *Cài đặt* |
| stdio | `SteamIdleAutomation.exe --mcp` (từ mã nguồn: `python -m steam_idle.mcp_stdio`) |
| Công cụ | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · điều khiển: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Tài nguyên | `sia://status`, `sia://help/<lang>/<page>` |
| Lời nhắc | `status_report`, `what_next` |
| Plugin Claude | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Chi tiết cho nhà phát triển: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
