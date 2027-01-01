# Pembantu AI (MCP) 🤖

Tanyakan tentang idle anda kepada AI, daripada mengklik senarai satu demi satu: *"Sejauh mana pustaka saya?"*, *"10 permainan mana yang paling hampir selesai?"*, *"Kenapa Free Packages dijeda?"*, *"Bagaimana cara kerja sasaran harga?"* – dan, jika anda membenarkannya, *"Hentikan Masa bermain"*.

Program ini bercakap **MCP** (Model Context Protocol), standard terbuka yang difahami Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio, dan banyak lagi. Satu antara muka untuk setiap AI – tiada yang perlu antara muka sendiri.

Bayangkan MCP sebagai soket elektrik universal: program ini soket elektriknya, dan setiap aplikasi AI membawa palam yang sama.

> Sejak 1.1.0.

## Mengaktifkannya (2 klik)

1. *Tetapan → Pembantu AI (MCP) → Benarkan pembantu AI.*
2. Klik **Sambungkan Claude** → **Buka pelanjutan di Claude** dan pengesahan *Install* di Claude. Aplikasi AI lain: **Aplikasi AI lain…**, pilih aplikasinya, kemudian salin teks yang dipaparkan.
3. Tetingkapnya memaparkan tiga lampu; yang ketiga menjadi hijau sebaik sahaja Claude pernah tersambung. Tanya Claude: *"Sejauh mana pustaka Steam saya?"*

Biarkan program tetap berjalan: AI bercakap dengannya selama program terbuka. Jika program tertutup, AI mendapat jawapan yang jelas: "tolong mula programnya".

Sejak 1.5.6 Claude bersambung melalui pelanjutan kecilnya sendiri. Pelanjutan itu tidak pernah memulakan atau mengunci program, jadi tidak dapat menghalangi kemas kini. Fail terbarunya ada di setiap keluaran (*pelanjutan Claude*, `.mcpb`).

**Cara lain: sebagai plugin (Claude Code, tab Code):** Di Claude: + → Plugins → Add marketplace, tampal `Rheinwolf/steam-idle-automation`, kemudian Install. Atau di terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Baris status dan `/sia-reload`

- **Baris status** (Claude Code dan tab *Code* dalam aplikasi Claude): di atas lajur input anda membaca *Steam Idle Automation dimuatkan dan berjalan* dan ringkasan kecil, dalam bahasa program. `/sia-bar` memaparkan semua pilihan: ringkas atau lengkap, angka mana sahaja, sekerap mana menyemak, bahasa. Tetingkap sembang Claude yang biasa tidak dapat memaparkan baris seperti itu.
- **`/sia-reload`** menghantar ping ke program, dan Claude memberitahu anda terus, dalam bahasa anda, apa yang berfungsi dan apa yang tidak. Di sembang biasa cukup tanya: *"Semak sambungan ke Steam Idle Automation."*
- **Kemas kini:** plugin dan pelanjutan tetap berjalan apabila program tertutup atau sedang dikemas kini, kemudian menemuinya lagi sendiri. Claude yang belum pernah mendengar tentang program ini mendapat profil pendeknya, malah apabila program tertutup.

## Aplikasi AI mana, cara yang mana?

| Aplikasi AI | Cara | Asal |
|---|---|---|
| Claude Desktop | butang *Sambungkan Claude* | pelanjutan, tiada yang perlu ditaip |
| Claude Code | satu baris di terminal (`claude mcp add …`) | *Aplikasi AI lain…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | tampal JSON ke `mcp.json`/`settings.json` miliknya | *Aplikasi AI lain…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Aplikasi AI lain…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Aplikasi AI lain…* |
| aplikasi yang hanya menerima URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Aplikasi AI lain… → Aplikasi lain* |

Laman web di awan (chatgpt.com, gemini.google.com) tidak dapat mencapai PC anda secara terus. Guna aplikasi desktop atau baris arahan di atas.

## Yang boleh dilakukan AI

**Selalu (baca sahaja):** status ketiga mod dengan baki masa · carian dalam senarai besar (ribuan permainan) menurut nama, status, kemajuan, jam, atau pencapaian yang berbaki · statistik sebuah senarai · mencari satu permainan di mana sahaja · log (rahsia ditapis) · peristiwa (pusingan selesai, sasaran tercapai, pakej ditambah) · buku panduan ini dalam 34 bahasa.

**Hanya dengan *Benarkan kawalan*:** mula/hentikan Masa bermain, Pencapaian, dan Free Packages · muat semula pustaka · permainan sekali gus · mula/hentikan satu permainan. Untuk pencapaian, AI juga perlu *ya* daripada anda di sembang: AI perlu bertanya dahulu.

## Keselamatan

- **Mati secara lalai.** Kawalan adalah suis kedua yang berasingan (bertanya sekali).
- **Hanya mendengarkan di 127.0.0.1** – tiada apa pun di rangkaian anda atau di internet yang boleh mencapainya.
- Perlu **kuncinya sendiri** (bukan kod telefon). 10 kunci salah menguncinya selama satu minit. *Kunci baru* memutus aplikasi yang menggunakan URL; aplikasi yang bersambung melalui `--mcp` membaca kuncinya sendiri daripada program.
- Tidak pernah memberikan kunci Steam Web API, cookie daftar masuk, kod telefon, atau rahsianya. Baris log ditapis.
- Halaman web tidak dapat menyalahgunakannya (permintaan daripada asal lain ditolak).

## Untuk yang ingin tahu

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, jawapan JSON), port di *Tetapan* |
| stdio | `SteamIdleAutomation.exe --mcp` (daripada kod sumber: `python -m steam_idle.mcp_stdio`) |
| Alat | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · kawalan: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resource | `sia://status`, `sia://help/<lang>/<page>` |
| Prompt | `status_report`, `what_next` |
| Plugin Claude | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Perincian untuk pembangun: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
