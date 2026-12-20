# Veri ve gizlilik

## Verilerim nerede?

Varsayılan olarak **`Belgeler/Steam Idle Automation`** içinde – iki program ve tüm sürümler tarafından paylaşılır. *Ayarlar → Veri klasörü* şunlara geçebilir: programın yanı (taşınabilir), sistemin uygulama verisi klasörü veya seçtiğiniz herhangi bir klasör. Mevcut dosyalar kopyalanır, hiçbir şey silinmez.

## Dosyalar

| Dosya | İçerik |
|---|---|
| `config.json` | tüm ayarlar |
| `done.json` / `achievements_done.json` | biten oyunlar (durdurup devam edebilmeniz için) |
| `claimed_free.json` | alınan ve atlanan ücretsiz paketler, aktivasyon sayacı |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Steam mağaza verisi önbellekleri; `free_cache.json` ve `appdetails_cache.json` okunabilir biçimde, satır başına bir kayıt olarak kaydedilir (3.3.8) |
| `steam_catalog.json` (3.6.2) | tüm önbellekler, kendi klasöründe (varsayılan `<veri klasörü>\cache`, ayarlardan değiştirilebilir); 3.6.2'de yeni: `steam_catalog.json` = Steam'deki her uygulama ve başarım sayısı |
| `eta_stats.json` | süre tahmininin öğrendikleri |
| `window_python.json`, `window_flutter.json` | pencerenin son konumu (monitör, konum, boyut, büyütülmüş/tam ekran) |
| `first_seen.json` | bir oyunun ilk göründüğü zaman (iade koruması) |
| `own_prices.json` | kendi fiyatlarınız (saat başına fiyat hedefi) |
| `free_watch.json`, `wishlist_alerts.json` | gözcü ve indirim alarmı belleği |
| `keys_redeemed.json` | etkinleştirilen anahtarlar, **maskelenmiş** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | telefon kumandası sertifikası |
| `steam_idle.log` (+ parçalar) | günlük dosyası |
| `savegames/`, `collections_backup/` | yedekler |
| `location.json` (kullanıcı başına) | hangi veri klasörünün etkin olduğu |

## Okunabilir, sıralı dosyalar (3.6.0)

Tüm JSON dosyaları okunabilir biçimde, satır başına bir girdiyle ve A'dan Z'ye, 0'dan sonsuza sıralı kaydedilir (AppID'ler değere göre: 9, 10, 100). Yeni bir girdi, örneğin yeni kontrol edilen bir oyun, sona değil yerine yerleşir. Sırası önemli olan listeler (koleksiyon kuralları, arama sonuçları, zaman çizelgeleri) sıralarını korur. Günlük dosyası değiştirilmez.

## Güvenli kaydetme ve kurtarma (3.4.5)

- Her dosya önce benzersiz adlı geçici bir dosyaya yazılır, kontrol edilir ve ancak ondan sonra değiştirilir. Çökme, elektrik kesintisi veya dolu disk önceki sürüme dokunmaz.
- Her kaydetmeden önce son sağlam sürüm `<dosya>.bak` olarak saklanır (dosya başına bir kopya). Başlangıçta bir dosya bozuksa program onu `.bak` dosyasından otomatik olarak geri yükler, bozuk olanı `<dosya>.corrupt` olarak saklar ve size bildirir.
- İki program aynı anda çalışabilir: kaydetme yalnızca gerçekten değiştirdiğiniz ayarları yazar ve diğer programın değişikliklerini korur (aynı ayar için sonraki kayıt geçerli olur). Bitmiş oyun listeleri birleştirilir, hiçbir şey kaybolmaz.
- Kaydetme başarısız olursa (disk dolu, yazma izni yok) açık bir mesaj görürsünüz – asla kaydedilmiş gibi gösterilmez.

## Ne nereye gider

- Program **yalnızca** Steam (mağaza, topluluk, Web API) ve – kullanıyorsanız – IsThereAnyDeal ve GitHub (güncelleme kontrolü) ile konuşur.
- Telemetri yok, bizde hesap yok, bulut yok.
- Telefon kumandası: telefon ↔ PC doğrudan, şifreli.

## Gizli bilgiler

- **Steam şifresi:** asla gerekmez, asla saklanmaz.
- **Mağaza çerezleri:** Windows'ta Kimlik Bilgileri Yöneticisi'nde; başka yerlerde yalnızca *Beni hatırla* açıksa `config.json` içinde.
- **API anahtarı:** `config.json` içinde. Günlük anahtarları, çerezleri ve kodları otomatik gizler.
- `config.json` dosyasını veya ayarların ekran görüntülerini paylaşmayın.

## Her şeyi silin

Programı kaldırın, ardından `Belgeler/Steam Idle Automation` klasörünü silin. Windows'ta Kimlik Bilgileri Yöneticisi'ndeki `SteamIdleAutomation/FreePackagesCookies` kaydını kaldırın.
