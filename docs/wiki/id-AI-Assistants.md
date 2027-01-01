# Asisten AI (MCP) 🤖

Tanyakan soal idle-mu kepada AI, daripada mengeklik daftar satu per satu: *"Sejauh mana pustakaku?"*, *"10 game mana yang paling hampir selesai?"*, *"Kenapa Free Packages dijeda?"*, *"Bagaimana cara kerja target harga?"* – dan, kalau kamu mengizinkannya, *"Hentikan Waktu bermain"*.

Program ini berbicara **MCP** (Model Context Protocol), standar terbuka yang dimengerti Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio, dan banyak lagi. Satu antarmuka untuk setiap AI – tidak ada yang butuh antarmuka sendiri.

Bayangkan MCP sebagai stopkontak universal: program ini stopkontaknya, dan setiap aplikasi AI membawa steker yang sama.

> Sejak 1.1.0.

## Mengaktifkannya (2 klik)

1. *Pengaturan → Asisten AI (MCP) → Izinkan asisten AI.*
2. Klik **Hubungkan Claude** → **Buka ekstensi di Claude** dan konfirmasi *Install* di Claude. Aplikasi AI lain: **Aplikasi AI lain…**, pilih aplikasinya, lalu salin teks yang ditampilkan.
3. Jendelanya menampilkan tiga lampu; yang ketiga menjadi hijau begitu Claude pernah tersambung. Tanya Claude: *"Sejauh mana pustaka Steam-ku?"*

Biarkan program tetap berjalan: AI berbicara dengannya selama program terbuka. Kalau program tertutup, AI mendapat jawaban yang jelas: "tolong mulai programnya".

Sejak 1.5.6 Claude terhubung lewat ekstensi kecilnya sendiri. Ekstensi itu tidak pernah memulai atau mengunci program, jadi tidak bisa menghalangi pembaruan. File terbarunya ada di setiap rilis (*ekstensi Claude*, `.mcpb`).

**Cara lain: sebagai plugin (Claude Code, tab Code):** Di Claude: + → Plugins → Add marketplace, tempel `Rheinwolf/steam-idle-automation`, lalu Install. Atau di terminal: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

### Baris status dan `/sia-reload`

- **Baris status** (Claude Code dan tab *Code* di aplikasi Claude): di atas kolom input kamu membaca *Steam Idle Automation dimuat dan berjalan* dan ringkasan kecil, dalam bahasa program. `/sia-bar` menampilkan semua opsi: ringkas atau lengkap, angka mana saja, seberapa sering memeriksa, bahasa. Jendela obrolan Claude yang biasa tidak bisa menampilkan baris seperti itu.
- **`/sia-reload`** mengirim ping ke program, dan Claude memberitahumu langsung, dalam bahasamu, apa yang berfungsi dan apa yang tidak. Di obrolan biasa cukup tanya: *"Periksa koneksi ke Steam Idle Automation."*
- **Pembaruan:** plugin dan ekstensi tetap berjalan saat program tertutup atau sedang diperbarui, lalu menemukannya lagi sendiri. Claude yang belum pernah mendengar tentang program ini mendapat profil singkatnya, bahkan saat program tertutup.

## Aplikasi AI mana, cara yang mana?

| Aplikasi AI | Cara | Di mana |
|---|---|---|
| Claude Desktop | tombol *Hubungkan Claude* | ekstensi, tidak ada yang perlu diketik |
| Claude Code | satu baris di terminal (`claude mcp add …`) | *Aplikasi AI lain…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | tempel JSON ke `mcp.json`/`settings.json` miliknya | *Aplikasi AI lain…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Aplikasi AI lain…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Aplikasi AI lain…* |
| aplikasi yang hanya menerima URL | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Aplikasi AI lain… → Aplikasi lain* |

Situs web di cloud (chatgpt.com, gemini.google.com) tidak bisa menjangkau PC-mu secara langsung. Pakai aplikasi desktop atau baris perintah di atas.

## Yang bisa dilakukan AI

**Selalu (hanya baca):** status ketiga mode dengan sisa waktu · pencarian di daftar besar (ribuan game) menurut nama, status, kemajuan, jam, atau pencapaian yang tersisa · statistik sebuah daftar · mencari satu game di mana saja · log (rahasia disaring) · peristiwa (putaran selesai, target tercapai, paket ditambahkan) · buku panduan ini dalam 27 bahasa.

**Hanya dengan *Izinkan kendali*:** mulai/hentikan Waktu bermain, Pencapaian, dan Free Packages · muat ulang pustaka · game sekaligus · mulai/hentikan satu game. Untuk pencapaian, AI juga butuh *ya* darimu di obrolan: AI harus bertanya dulu.

## Keamanan

- **Mati secara bawaan.** Kendali adalah sakelar kedua yang terpisah (bertanya sekali).
- **Hanya mendengarkan di 127.0.0.1** – tidak ada apa pun di jaringanmu atau di internet yang bisa menjangkaunya.
- Butuh **kuncinya sendiri** (bukan kode HP). 10 kunci salah menguncinya selama satu menit. *Kunci baru* memutus aplikasi yang memakai URL; aplikasi yang terhubung lewat `--mcp` membaca kuncinya sendiri dari program.
- Tidak pernah memberikan kunci Steam Web API, cookie login, kode HP, atau rahasianya. Baris log disaring.
- Halaman web tidak bisa menyalahgunakannya (permintaan dari asal lain ditolak).

## Untuk yang penasaran

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, jawaban JSON), port di *Pengaturan* |
| stdio | `SteamIdleAutomation.exe --mcp` (dari kode sumber: `python -m steam_idle.mcp_stdio`) |
| Alat | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · kendali: `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resource | `sia://status`, `sia://help/<lang>/<page>` |
| Prompt | `status_report`, `what_next` |
| Plugin Claude | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

Rincian untuk pengembang: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
