# Yapay zekâ asistanları (MCP) 🤖

Listelerde gezinmek yerine bir yapay zekâya sorun: *“Kütüphanem ne durumda?”*, *“Bitmeye en yakın 10 oyun hangisi?”*, *“Free Packages neden duraklatıldı?”*, *“Fiyat hedefi nasıl çalışır?”* – ve izin verirseniz *“Oyun süresini durdur”*.

Program **MCP** (Model Context Protocol) konuşur; Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio ve daha birçoğunun anladığı açık standart. Her yapay zekâ için tek arayüz – hiçbirinin kendine ait bir arayüze ihtiyacı yok.

MCP'yi evrensel bir priz gibi düşünün: program priz, her yapay zekâ uygulaması aynı fişi getirir.

> Python sürümü (3.5.3'ten beri). Flutter sürümü daha sonra gelecek.

## Açmak (2 tık)

1. *Ayarlar → Yapay zekâ asistanları (MCP) → Yapay zekâ asistanlarına izin ver.*
2. **Claude Desktop'ı bağla**'ya tıklayın – ya da **Diğer yapay zekâ uygulamaları…**, uygulamanızı seçin ve gösterilen metni kopyalayın.
3. Yapay zekâ uygulamasını tamamen kapatıp yeniden başlatın. Sorun: *“Steam Idle Automation ne durumda?”*

Programı açık bırakın: yapay zekâ, program açıkken onunla konuşur. Kapalıysa yapay zekâ net bir “lütfen programı başlatın” yanıtı alır.

3.5.4'ten beri düğme, ayarlarını `%APPDATA%\Claude\` yerine `%LOCALAPPDATA%\Claude-Data\claude_<id>\` içinde tutan yeni Claude Desktop sürümlerini de bulur.

## Hangi uygulama, hangi yol?

| YZ uygulaması | Nasıl | Nerede |
|---|---|---|
| Claude Desktop | *Claude Desktop'ı bağla* düğmesi | sizin için yazılır |
| Claude Code | terminalde tek satır (`claude mcp add …`) | *Diğer yapay zekâ uygulamaları…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | JSON'u `mcp.json`/`settings.json` dosyalarına yapıştırın | *Diğer yapay zekâ uygulamaları…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *Diğer yapay zekâ uygulamaları…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *Diğer yapay zekâ uygulamaları…* |
| yalnızca URL alan uygulamalar | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *Diğer yapay zekâ uygulamaları…* |

Buluttaki siteler (chatgpt.com, gemini.google.com) bilgisayarınıza doğrudan ulaşamaz. Yukarıdaki masaüstü veya komut satırı uygulamalarını kullanın.

## Yapay zekâ neler yapabilir

**Her zaman (salt okunur):** üç modun durumu ve kalan süre · büyük listelerde (binlerce oyun) ada, duruma, ilerlemeye, saate veya açık başarımlara göre arama · bir listenin istatistikleri · bir oyunu her yerde bulma · günlük (gizli bilgiler filtrelenir) · olaylar (tur bitti, hedefe ulaşıldı, paket eklendi) · 17 dilde bu kılavuz.

**Yalnızca *Kontrole izin ver* ile:** Oyun süresi, Başarımlar ve Free Packages başlat/durdur · kütüphaneyi yenile · aynı anda oyun sayısı · tek bir oyunu başlat/durdur. Başarımlar ayrıca sohbette sizin *evet* demenizi ister: yapay zekâ önce sormak zorundadır.

## Güvenlik

- **Varsayılan olarak kapalı.** Kontrol ikinci, ayrı bir anahtardır (bir kez sorar).
- **Yalnızca 127.0.0.1** üzerinde dinler – ağınızdaki veya internetteki hiçbir şey ona ulaşamaz.
- **Kendi anahtarını** ister (telefon kodu değil). 10 yanlış anahtar bir dakika kilitler. *Yeni anahtar*, URL kullanan uygulamaların bağlantısını keser; `--mcp` ile bağlananlar anahtarı kendileri okur.
- Steam Web API anahtarını, oturum çerezlerini, telefon kodunu veya sırrını asla vermez. Günlük satırları filtrelenir.
- Web sayfaları onu kötüye kullanamaz (yabancı kaynaklı istekler reddedilir).

## Merak edenler için

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude skill | `integrations/claude-skill/` |

Geliştiriciler için ayrıntılar: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
