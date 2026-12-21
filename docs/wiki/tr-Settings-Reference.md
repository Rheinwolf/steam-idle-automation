# Ayarlar başvurusu

Tüm ayarlar veri klasöründeki `config.json` içinde saklanır ve iki program tarafından paylaşılır. `code` içindeki ad dosyadaki anahtardır.

Geniş bir ekranda Ayarlar sayfası gruplarını en fazla üç sütunda gösterir: Python/Tkinter yaklaşık 2100 px pencere genişliğinden itibaren (1300 px'ten itibaren iki), Flutter/Dart yaklaşık 1900 px sayfa genişliğinden itibaren (1150 px'ten itibaren iki). Daha dar pencereler tek sütunda kalır.

## Genel
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `api_key` | boş | Steam Web API anahtarı (isteğe bağlı, 32 karakter) |
| `steam_id` | otomatik | 17 haneli SteamID64'ünüz |
| `language` | otomatik | program dili |
| `steam_path` | otomatik | Steam klasörü |
| `steam_library` | `steamclient` | `steamclient` = Steam'in kendi `steamclient64.dll` dosyası (önerilen); `game` = hata ayıklama: bir oyunun `steam_api64.dll` dosyası, yoksa Steam'inki. Eski `auto` değeri `steamclient` olur |
| `check_updates` | açık | başlarken yeni sürüm ara |
| `update_auto_download` | açık | güncellemeyi arka planda indir; ⟳ Update now saniyeler içinde uygular (3.6.8) |
| `autostart` | kapalı | bilgisayarla birlikte başlat (sürüm başına bir oturum açma kaydı) |
| `autostart_resume` | açık | yeniden başlatmadan sonra çalışan modlara devam et |
| `autostart_minimized` | açık | bilgisayarla başlarken simge durumunda başlat |
| `autostart_delay` | 60 | devam etmeden önce oturum açtıktan sonra beklenecek saniye (0–900); Steam'i de bekler |
| `close_action` | sor | pencerenin X'i ne yapar: `ask` (sor), `tray` (saatin yanında çalışmaya devam) veya `quit` (çık) |
| `minimize_to_tray` | kapalı | Simge durumuna küçült düğmesi de pencereyi saatin yanına gizler |
| `remember_window` | açık | son seferki gibi aynı monitörde, aynı yerde ve boyutta, büyütülmüş/tam ekran açılır |
| `test_appid` | 480 | test düğmesi için oyun |

## Kütüphane
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_extra` | açık | kütüphane sayılanlar |
| `extra_appids` | boş | elle eklenen AppID'ler |
| `excluded` | hile korumalı oyunlar | asla başlatılmaz |
| `auto_refresh_minutes` | 3 | çalışırken kütüphaneyi yeniden yükle, 0 = kapalı |
| `watch_for_new_games` | açık | bitirmek yerine bekleme modu |

## Oyun süresi
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `skip_above_hours` | 100 | hedef oyun süresi, 0 = hedef yok |
| `hours_per_game` | 12 | çalışma başına üst sınır, 0 = yok |
| `max_parallel` | 30 | aynı anda oyun (1–32) |
| `playtime_order` | `least_left` | sıra |
| `target_mode` | `hours` | `hours` veya `price` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / boş | saat başına fiyat hedefi |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | açık / 14 / 2.0 | iade koruması |
| `pause_when_playing` / `pause_ignore` | açık / boş | siz oynarken duraklat |

## Başarımlar
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `achievements_max_parallel` | 1 | aynı anda oyun |
| `achievements_max` | 0 | oyun başına en fazla, 0 = hepsi |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | başarımlar arası duraklama |
| `achievements_natural` | kapalı | önce yaygın olanlar |
| `ach_count_library` | açık | kütüphanedeki tüm başarımları say |
| `ach_count_steam` | açık | Steam profili gibi say (3.5.2) |
| `catalog_cache` | kapalı | yalnızca kütüphanen için değil, Steam'deki her uygulama için yanıtları önbelleğe alır (3.6.2) |
| `cache_dir` | boş | tüm önbellekler için ayrı klasör; boş = `<veri klasörü>\cache` (3.6.2) |
| `achievements_order` | `progress` | sıra |

## Free Packages
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | açık/kapalı/açık/açık/kapalı/kapalı | türler |
| `free_only_achievements` / `free_only_trading_cards` | açık / kapalı | özellikler |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | açık | almadan önce kontroller |
| `free_only_wishlist` / `free_only_promos` | kapalı | daraltma |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | açık / açık / açık / kapalı | 🔄 Yeniden yükle penceresi: neyin silineceği (son seçim hatırlanır) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steam'in aktivasyon sınırı |
| `free_max_item_rejections` | 3 | N retten sonra otomatik atla, 0 = asla |
| `free_request_delay` | 1.5 | istekler arası saniye |
| `free_watch_hours` / `free_watch_claim` | 0 / açık | gözcü |
| `pipeline_loop` | açık | sürekli döngü: beklemeden sonra sıradaki paketler (diğer ardışık düzen adımları 3.4.8’de kaldırıldı) |

## Araçlar
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | koleksiyon kartları |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / otomatik | indirim alarmı |
| `savegame_dir` / `savegame_keep` | veri klasörü / 10 | oyun kayıtları |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | koleksiyonları düzenleme |
| `cleanup_steam_leftovers` | açık | Steam artıkları |

## Telefon kumandası
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `remote_enabled` | kapalı | aç/kapat |
| `remote_port` | 8765 | port |
| `remote_tls` | açık | şifreleme |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | sertifika yenileme |

## Yapay zekâ asistanları (MCP)
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `ai_enabled` | kapalı | yapay zekâ asistanları açık/kapalı |
| `ai_control` | kapalı | kontrole izin ver (kapalı = salt okunur) |
| `ai_port` | 8766 | port (yalnızca 127.0.0.1) |
| `ai_key` | – | arayüz anahtarı |

## Önbellekler
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = yalnızca bellek, her başlangıçta yeniden kurulur (3.7.4) |
| `cache_refresh` | `{}` | önbellek başına yenileme kuralı: `auto`, `never` ya da tamamlanınca her N `minutes`/`hours`/`days`; alt sınır 60 dk (katalog, profil denetimi, Free Packages) veya 15 dk (3.7.4) |
| `catalog_prices` | `false` | katalogdaki her ücretli uygulamanın güncel ve tarihsel en düşük fiyatını saklamak, günde en fazla bir kez (3.7.4) |

## Idle zamanlamaları
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `schedule_enabled` | `false` | zamanlamalar açık/kapalı (3.8.1) |
| `schedule_rules` | `[]` | en fazla 50 kural: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = pazartesi), `start`/`end` (`HH:MM`, bitiş başlangıçtan önce = gece yarısını aşar, eşit = tüm gün), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-AA-GG[ SS:DD]`), `max_parallel` (0 = değişmez) |
| `schedule_modes` | `{}` | işlev başına: `outside` (`pause`, `stop`, `ignore`) ve `auto_start` |
| `schedule_log` | `true` | her geçişi günlüğe yaz |
| `schedule_apply_parallel` | `true` | kurallar aynı andaki oyun sayısını düşürebilir |

## Günlük
| Anahtar | Varsayılan | Anlamı |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | günlüğü bu boyutta böl, 0 = asla |
| `log_keep_files` | 3 | saklanan eski parça sayısı, 0 = hepsi |
