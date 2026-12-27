# Komut satırı ve sunucu modu ⌨️

Her şeyi metin komutlarıyla başlatın, durdurun ve izleyin ya da programı penceresiz çalıştırın, örneğin bir ev sunucusunda. Steam orada çalışıyor ve oturum açık olmalıdır. Bunu yalnızca bu bilgisayar ve kullanıcı hesabınız kullanabilir.

Pencereyi bir arabanın gösterge paneli gibi düşünün. Komut satırı uzaktan kumandalı anahtardır, sunucu modu ise gösterge paneli olmayan aynı motordur.

> Yalnızca Python programı (1.5.5'den beri), Windows, macOS ve Linux. Ayarlar ve ilerleme penceredekiyle aynıdır.

## Komut nerede?

*Ayarlar → Komut satırı ve sunucu modu* bilgisayarınız için tam satırı gösterir. Genel olarak:

| | Komut |
|---|---|
| Windows (program klasöründe) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (kaynak koddan) | `python -m steam_idle.cli status` |

## Komutlar

| Komut | Ne yapar |
|---|---|
| `steam-idle status` | nelerin çalıştığını, ne kadar ilerlediğini ve ne zaman biteceğini gösterir |
| `steam-idle start playtime` | oyun süresini başlatır |
| `steam-idle start achievements --yes` | başarım açmayı başlatır, yalnızca `--yes` ile |
| `steam-idle stop` | bir işlevi veya her şeyi durdurur |
| `steam-idle game 220` | tek bir oyunu başlatır, çalışıyorsa durdurur |
| `steam-idle slots 10` | aynı anda 10 oyun |
| `steam-idle list` | oyunları listeler; ayrıca `running`, `open`, `done`, `checked` |
| `steam-idle log` | son günlük satırlarını gösterir |
| `steam-idle remote on` | telefon kumandasını açar; adresi, kodu ve QR kodunu gösterir |
| `steam-idle relay show` | dışarıdayken telefon kumandası: ayrıca `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | telefonu her yerden eşleştiren QR kodu (`--no-qr`: yalnızca bağlantı) |
| `steam-idle notify-test` | Discord, Telegram, Home Assistant veya kendi adresinize deneme iletisi (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | eşleştirilmiş telefonları listeler; tek bir telefon için `role`, `rename` ve `remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | ayarları listeler veya birini değiştirir |
| `steam-idle check` | Steam'i, oturumu ve veri klasörünü denetler |
| `steam-idle quit` | sunucu modunu bitirir ve oyunlarını düzgünce kapatır |

`--json` betikler için yanıt verir, `--help` her komutu açıklar.

## Betikler için çıkış kodları

| Kod | Anlamı |
|---|---|
| 0 | tamam |
| 1 | reddedildi veya bir hata oluştu |
| 2 | yanlış komut |
| 3 | ne pencere ne de sunucu modu çalışıyor |
| 4 | Steam yok veya kimse oturum açmamış |
| 5 | program zaten çalışıyor |

## Sunucu modu: hiç pencere yok

Steam bu bilgisayarda açık ve oturumu açık olmalı. Sonra:

```bash
steam-idle serve playtime
```

Geri kalan her şey ayarlardan gelir; `steam-idle serve --help` tek bir çalıştırma için seçenekleri listeler. Steam kapanırsa veya oturumu kapanırsa sunucu duraklar, sonra kendiliğinden devam eder. *Ctrl+C* veya `steam-idle quit` onu düzgünce bitirir.

`steam-idle serve playtime --playlist "Name"` bir listeyi adıyla başlatır. `paid` yalnızca ücretli oyunları, `library` tüm kütüphaneyi alır. (2.0.8) `free` yalnızca ücretsiz oyunları alır, `free-first` ve `paid-first` türleri art arda. `touch` her oyunu birkaç dakika çalıştırır. (3.0.3)

Linux'ta kendiliğinden başlatma: bunu `~/.config/systemd/user/steam-idle.service` olarak kaydedin, sonra `systemctl --user enable --now steam-idle` çalıştırın.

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

1. [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) dosyasını indirin ve `docker compose up -d` ile başlatın.
2. `docker compose logs` tarayıcı penceresinin parolasını gösterir.
3. `http://localhost:6080/vnc.html` adresini açın, Steam'in kurulumunu onaylayın ve “Beni hatırla” ile kendiniz oturum açın. Program bu adımları asla sizin yerinize yapmaz ve parolanızı asla görmez.
4. Bundan sonra kendi kendine çalışır. Bakmak için: `docker compose exec steam-idle steam-idle status`.
5. Güncelleme: `docker compose pull && docker compose up -d`. Steam, oturum ve ilerleme birimde kalır.

## Ne çalışmaz

- **Gerçek bir hesapla denenmedi:** başlatma, Steam penceresi, oturum açma sayfası ve düzgün kapanış kapsayıcıda denendi. Orada oturum açma ve süre biriktirme denenmedi, çünkü geliştiricilerin test makinesinde Steam hesabı yok.
- Steam olmadan hiçbir şey çalışmaz: Steam sunucuda da çalışıyor ve oturumu açık olmalı. Steam bazen yeniden oturum açmanızı ister; o zaman 3. adımı yineleyin.
- Free Packages ve takas kartları pencereye ihtiyaç duyar, çünkü tarayıcıda açılan bir oturum kullanırlar.
- İmaj x86-64 işlemci gerektirir. Raspberry Pi'de çalışmaz.
- Steam kendi korumalı alanını kurar, bu yüzden kapsayıcı `seccomp=unconfined` ister (Ubuntu 24.04'te ayrıca `apparmor=unconfined`). Bu, kapsayıcının duvarlarını biraz inceltir.

## Güvenlik

- Komut satırını yalnızca bu bilgisayar ve sizin kullanıcı hesabınız kullanabilir.
- Başarım açmak her seferinde `--yes` ister ve ayarlarda tamamen yasaklanabilir.
- 6080 numaralı bağlantı noktasını asla internete açmayın: içeri giren, Steam hesabınızın başına oturur. Başka bir bilgisayardan `ssh -L 6080:localhost:6080 user@server` kullanın.
- Anahtarlar ve parolalar asla gösterilmez. Bunları `steam-idle config set KEY --stdin` ile girin, böylece komut geçmişinde kalmazlar.
