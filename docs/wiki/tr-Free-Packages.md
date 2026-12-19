# Free Packages 🎁

Steam düzenli olarak oyunları, DLC'leri ve araçları ücretsiz verir ("ücretsiz lisanslar"). Program bunları bulur ve hesabınıza ekler – mağazada dolaşıp her ücretsiz numuneyi toplayan bir koleksiyoncu gibi.

## Oturum açma

Almak için Steam mağazası oturumu gerekir (çerezler `sessionid` + `steamLoginSecure`).

1. Sekme 🎁 → **🌐 Steam Girişi**. Küçük bir tarayıcı penceresi (Edge/Chrome/Brave) açılır.
2. Her zamanki gibi giriş yapın (Steam Guard dahil). Pencere kendiliğinden kapanır.
3. Windows'ta çerezler düz metin olarak değil, **Windows Kimlik Bilgileri Yöneticisi**'nde saklanır (kayıt `SteamIdleAutomation/FreePackagesCookies`). *Beni hatırla* onları arka planda her 24 saatte yeniler.

## Arama ve filtreler

- Türler: oyunlar, demolar (varsayılan kapalı), DLC, yazılım, film müzikleri, modlar.
- Yalnızca başarımlı (açık), yalnızca koleksiyon kartlı, arama terimi.
- **Yalnızca çekilişler** (`free_only_promos`): yalnızca süreli -%100 teklifler, free-to-play yok.
- **Yalnızca istek listesi**, yok sayılan uygulamaları atla, sahip olduklarını atla.
- **SteamDB**'den bir SubID listesi yapıştırın.

## Almadan önce kontroller (3.0.5)

Program Steam'e neye zaten sahip olduğunuzu, istek ve yok sayma listenizde ne olduğunu sorar ve Steam'in zaten reddedeceği paketleri atlar (temel oyunsuz DLC, mağaza sayfası olmayanlar). Zaman ve aktivasyon kazandırır.

**DLC, film müzikleri ve modlar (3.3.5):** ana oyun Steam mağaza verilerinden ya da topluluk modlarında mağaza sayfasından gelir. Steam, böyle bir paketi ana oyunu olmadan boş bir HTTP 500 ile reddeder; program o zaman mağazayı kontrol eder, paketi kalıcı olarak atlar (*needs the base game …*) ve bunu bekleme süresi işareti saymaz.

## Steam'in sınırı

Steam yaklaşık **90 dakikada 30 aktivasyona** izin verir (kayan pencere). Program bunları kendisi sayar (`free_window_limit` / `free_window_minutes`, ayarlanabilir) ve Steam'i yüklenmek yerine bekleme süresinde (varsayılan 91 dakika) bekler.

## Hatalar açıklandı

Her Steam yanıtı (84 satın alma sonuç kodunun tamamı) sade sözcüklerle, gruplanmış olarak gösterilir (sınır, zaten sahip, bölge kilidi, …). **Geçerli oturumla HTTP 403** = bu paket engelli, atlanır. 3 onaylı retten sonra tek bir paket otomatik atlanır (`free_max_item_rejections`). Elle sağ tık › *Atla* / *Yeniden dene*.

**İnternet yok (3.3.1):** Steam'e hiç ulaşılamıyorsa bu bir ret sayılmaz. Program *İnternet yok* gösterir, bağlantı geri gelene kadar bekler ve aynı paketi yeniden dener. Bu yüzden kesintiler asla bekleme süresi ya da otomatik atlama başlatmaz.

## Otomatik işlem hattı

Aldıktan sonra isteğe bağlı: kütüphaneyi yeniden yükle → başarımların kilidini aç → oyun süresi biriktir → baştan başla (`pipeline_*`). Her şey arka planda çalışır.

## Gözcü (3.1.2)

Her N saatte yeni çekilişleri kontrol eder (`free_watch_hours`, 0 = kapalı) ve onları alır (veya yalnızca bildirir).

## Ücretsiz lisansları temizleme (3.1.3)

Hesabınızdaki ücretsiz lisansları tür (oyun, demo, DLC, yazılım) ve başarımlarla listeler. İstemediklerinizi kaldırın (ör. tüm demolar). **Başarımlı oyunlar** varsayılan olarak **korunur**.
