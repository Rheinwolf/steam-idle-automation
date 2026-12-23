# SSS ve sorun giderme

## Sorular

**Ban yiyebilir miyim?**
Idle, Steam için arka planda çalışan bir oyunla aynı şeydir. Valve'ın VAC'ı çok oyunculu oyunlarda hile içindir – bu yüzden hile korumalı oyunlar varsayılan olarak hariç tutulur. Başarımların kilidini açmak bazı oyunların kurallarını çiğneyebilir. Yalnızca kendi hesabınızla, kendi sorumluluğunuzda kullanın.

**Oyunun kurulu olması gerekir mi?**
Hayır. Yalnızca *bir* kurulu oyun işe yarar, çünkü onun `steam_api64.dll` dosyası ödünç alınır – 3.1.7'den beri bu bile gerekmez (Steam'in kendi `steamclient64.dll` dosyası).

**Bu arada normal oynayabilir miyim?**
Evet. 3.1.6'dan beri siz oynarken idle duraklar. Steam idle edilen oyunu arkadaşlarınıza "oynuyor" gösterebilir. 3.9.5'ten beri başka bir cihazda, örneğin Steam Deck'te oynarken de duraklar.

**Birden fazla Steam hesabı kullanabilir miyim?**
Evet, 4.0.2'den beri: *Ayarlar → Steam hesapları*, Steam'in zaten hatırladığı hesaplar arasında parolasız geçiş yapar. Aynı anda yalnızca bir hesap açıktır, bu yüzden yalnızca biri idle yapar.

**Neden 30 oyun, daha fazla değil?**
Steam hesap başına aynı anda 32'ye izin verir. 30 size yer bırakır.

**PC'nin açık kalması gerekir mi?**
Evet, oyun süresi yalnızca program çalışırken sayılır. İstediğiniz zaman durdurup devam edin – ilerleme kaydedilir.

**Python mı Flutter mı?**
Aynı özellikler. Flutter daha modern görünür (yalnızca Windows); Python macOS ve Linux'ta da çalışır. Ayarlar paylaşılır, yani geçiş yapabilirsiniz.

**Kapattığımda program nereye gitti?**
*Pencere X düğmesi: saatin yanında çalışmaya devam* ile idle'a devam eder ve görev çubuğunun sağ altındaki bildirim alanında küçük bir simge olarak durur (belki ^ okunun arkasında). Genel bakış için tıklayın; menüden pencereyi yeniden açın veya *Çık*. *Ayarlar → Ekstralar* altında değiştirilir.

**Bir hata / güvenlik sorunu buldum.**
Hatalar: bir [issue](https://github.com/Rheinwolf/steam-idle-automation/issues/new/choose) aç. Güvenlik sorunlarını gizli olarak bildir, bkz. [güvenlik politikası](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/tr/SECURITY.md).

**Durumu Claude'a, ChatGPT'ye veya başka bir yapay zekâya sorabilir miyim?**
Evet: *Ayarlar → Yapay zekâ asistanları (MCP)*, bkz. [Yapay zekâ asistanları](tr-AI-Assistants).

**Program hangi dilleri konuşuyor?**
Python programı 17 dil konuşur: İngilizce, Almanca, Fransızca, İspanyolca, İtalyanca, Portekizce (Brezilya), Felemenkçe, Lehçe, Rusça, Ukraynaca, Türkçe, Japonca, Çince (Basitleştirilmiş ve Geleneksel), Korece, Arapça ve Hintçe (3.8.3). *Ayarlar → Dil: Auto / System* ile Windows'un görüntüleme dilini izler, o dil yoksa İngilizce kullanır. Değişiklik yeniden başlatmadan sonra geçerli olur. 3.8.6 sürümünden beri Flutter programı da aynı 17 dili konuşur; orada değişiklik hemen geçerli olur ve *Gelişmiş* bölümünde henüz çevrilmemiş metinler için yedek dili, metin yönünü, sayı biçimini ve Steam mağaza verilerinin dilini ayarlarsın.

## Sorunlar

| Sorun | Çözüm |
|---|---|
| Test Steam'de hiçbir şey göstermiyor | Steam açık ve oturum açılmış mı? Aynı Windows kullanıcısı mı? 📜 Günlük sekmesine bakın. |
| "Steam init failed" (çıkış kodu 3) | Steam çalışmıyor veya bu oyun reddediyor (bazı oyunlar). Atlanır. |
| "DLL sorunu" (çıkış kodu 2) | Steam'in `steamclient64.dll` dosyası bulunamadı → ayarlardaki Steam klasörünü kontrol edin ya da `steam_library` ayarını `game` yapıp küçük bir Steam oyunu kurun. |
| Tümü yerine yalnızca ~600 oyun | 2.8.1+ sürümüne güncelleyin (Steam'in yeni appinfo parçaları). Tam doğruluk için API anahtarı ekleyin. |
| Oyun süreleri çok yüksek görünüyor | Yalnızca görüntüleme – 3.2.3'te düzeltildi. Steam'in kendi sayısı doğrudur. |
| Free Packages: "rate limited" | Steam'in sınırı (≈90 dakikada 30). Program kendiliğinden bekler. |
| Free Packages: HTTP 403 | Paket hesabınız/bölgeniz için engelli; atlanır. *Hepsi* başarısızsa: yeniden giriş yapın. |
| Giriş penceresi hemen kapanıyor | Edge/Chrome güncellemesi; tekrar deneyin veya başka bir tarayıcı. |
| Pencere *Güncellemeleri denetle*de donuyor (Python, 3.6.8–3.8.6) | 3.8.7'de düzeltildi. 3.8.7'yi bir kez sürüm sayfasındaki Windows Setup ile kurun (güncelleme penceresiyle değil). |
| Steam profil kontrolü tekrar tekrar kütüphanemden başlıyor | 3.8.9'da düzeltildi: yanıtlar en az 7 gün taze kalır. *Temalar ve Ayarlar → Önbellek ve Steam kataloğu* ③ iki aşamayı da gösterir. |
| Çalışma sırasında başarım sayısı fazla yüksek (Python, 4.6.0’a kadar) | 4.6.1’de düzeltildi. Yalnızca gösterilen sayı yanlıştı, fazladan hiçbir şey açılmadı. |
| "Uygulama ayrıntıları" önbelleğinde yalnızca birkaç düzine kayıt var | Normal: yalnızca ücretsiz paket alırken gerektiğinde, Steam kataloğunun yanıtlayamadığı uygulamalar için dolar. |
| Telefon bağlanamıyor | Aynı Wi-Fi mı? Güvenlik duvarına izin verildi mi? Kumanda açık mı? Doğru adres mi (127.0.0.1 değil)? Yolda: *Dışarıdayken telefon kumandası (VPN olmadan)* / Tailscale. |
| Tarayıcı sertifika hakkında uyarıyor | Beklenen durum (kendi yapımı sertifika). Bir kez devam edin. |
| Defender / SmartScreen / antivirüs uyarıyor ("Trojan", "Wacatac") | Yanlış alarm: program kod imzalı değil ve PyInstaller ile paketlendi. Yalnızca resmî Releases sayfasından indirin ve orada gösterilen SHA-256'yı karşılaştırın. Sonra Windows Güvenliği'nde *İzin ver* deyin ve [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) adresinde bildirin (*Incorrectly detected*). |
| macOS: "uygulama hasarlı" | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Günlükler

📜 Günlük sekmesi → *Günlük dosyasını aç*. Her adımı görmek için seviyeyi *Her şey* (`debug_log_level: all`) yapın. Gizli bilgiler otomatik gizlenir, böylece günlük alıntılarını bir [issue](https://github.com/Rheinwolf/steam-idle-automation/issues) içinde paylaşabilirsiniz.
