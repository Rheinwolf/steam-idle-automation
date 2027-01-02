# SSS ve sorun giderme

## Sorular

**Ban yiyebilir miyim?**
Evet, bu olabilir. [Steam Abonelik Sözleşmesi](https://store.steampowered.com/subscriber_agreement/) 4. bölümde otomatik programları yasaklar ve sahte oynama süresini örnek olarak verir. Bu yüzden Valve bir hesabı uyarmadan bile kısıtlayabilir veya kapatabilir. Tek tek oyunların da kendi kuralları olabilir. Programı yalnızca **kendi** hesabınla kullan ve **hile koruması olan oyunlarla asla kullanma**: orada yasaklanmaya yol açabilir. Başarım açma başlangıçta kapalıdır.

**Oyunun kurulu olması gerekir mi?**
Hayır. Yalnızca *bir* kurulu oyun işe yarar, çünkü onun `steam_api64.dll` dosyası ödünç alınır – 0.7.3'den beri bu bile gerekmez (Steam'in kendi `steamclient64.dll` dosyası).

**Bu arada normal oynayabilir miyim?**
Evet. 0.7.2'dan beri siz oynarken idle duraklar. Steam idle edilen oyunu arkadaşlarınıza "oynuyor" gösterebilir. 1.5.2'ten beri başka bir cihazda, örneğin Steam Deck'te oynarken de duraklar.

**Birden fazla Steam hesabı kullanabilir miyim?**
Evet, 1.5.9'den beri: *Ayarlar → Steam hesapları*, Steam'in zaten hatırladığı hesaplar arasında parolasız geçiş yapar. Aynı anda yalnızca bir hesap açıktır, bu yüzden yalnızca biri idle yapar.

**Neden 30 oyun, daha fazla değil?**
Steam hesap başına aynı anda 32'ye izin verir. 30 size yer bırakır.

**PC'nin açık kalması gerekir mi?**
Evet, oyun süresi yalnızca program çalışırken sayılır. İstediğiniz zaman durdurup devam edin – ilerleme kaydedilir.

**PC için Flutter programı sona erdi**
Son sürümü v2.2.8'dır ve [kendi sayfasında](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8) kalır. Kurulu bir kopya çalışmaya devam eder, ama artık güncelleme almaz. Ayarlar ve ilerleme ortaktır: bu sürümdeki programı kur ve devam et. Telefon uygulamaları kalır ve her sürümle birlikte gelir.

**Kapattığımda program nereye gitti?**
*Pencere X düğmesi: saatin yanında çalışmaya devam* ile idle'a devam eder ve görev çubuğunun sağ altındaki bildirim alanında küçük bir simge olarak durur (belki ^ okunun arkasında). Genel bakış için tıklayın; menüden pencereyi yeniden açın veya *Çık*. *Ayarlar → Ekstralar* altında değiştirilir.

**Bir hata / güvenlik sorunu buldum.**
Hatalar: bize yaz, bkz. [Yardım ve iletişim](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/tr/SUPPORT.md). Güvenlik sorunlarını gizli olarak bildir, bkz. [güvenlik politikası](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/tr/SECURITY.md).

**Durumu Claude'a, ChatGPT'ye veya başka bir yapay zekâya sorabilir miyim?**
Evet: *Ayarlar → Yapay zekâ asistanları (MCP)*, bkz. [Yapay zekâ asistanları](tr-AI-Assistants).

**Program hangi dilleri konuşuyor?**
Python programı 17 dil konuşur: İngilizce, Almanca, Fransızca, İspanyolca, İtalyanca, Portekizce (Brezilya), Felemenkçe, Lehçe, Rusça, Ukraynaca, Türkçe, Japonca, Çince (Basitleştirilmiş ve Geleneksel), Korece, Arapça ve Hintçe (1.4.0). *Ayarlar → Dil: Auto / System* ile Windows'un görüntüleme dilini izler, o dil yoksa İngilizce kullanır. Değişiklik yeniden başlatmadan sonra geçerli olur. **İstediğin zaman fikrini değiştir:** "Ayarlar → Diller → Dilleri yönet" altında tek tıkla başka diller indirir ya da gerekmeyenleri kaldırırsın; yeni kurulum ve yönetici gerekmez. Seçilen ama eksik olan bir dil kendiliğinden indirilir; bu kapatılabilir. (3.6.0) **17 yerine 35 dil:** Program artık şu dilleri de konuşuyor: Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Android ve iPhone uygulamaları ile tarayıcı eklentisi de öyle, ayrıca her dilin kendi README dosyası var. (3.6.3) **Koy, hazır:** `languages` klasörüne bir dil dosyası ya da `fonts` klasörüne bir yazı tipi koy, sonraki açılışta seçebilirsin. Sil, gitsin. Başka hiçbir şeyi değiştirmen gerekmez. (3.6.5)

## Sorunlar

| Sorun | Çözüm |
|---|---|
| iPhone’da iki Canlı Etkinlik var ve biri donmuş | Uygulamayı bir kez açın, eskisi kaybolur. (3.9.9) |
| Eksik kartları satın al: fiyat bilinmiyor | Bilgisayar artık telefon açık olsun olmasın, uygun tüm setlerin fiyatlarını azar azar okuyor. Steam’e yeterince yavaş soruyor, bu yüzden uzun bir liste birkaç saat sürüyor. Yeniden başlatmadan sonra kaldığı yerden devam ediyor. (3.9.8) |
| Bir monitör açıldıktan sonra pencere taşınamıyor | Yaklaşık üç saniye sonra kendiliğinden geri gelir. Gelmezse: Esc, ardından Windows + sol ok. (3.9.4) |
| Pencere tüm ekranı kaplıyor | **Tam ekrandan çık** – Pencereye dön: bu düğme, F11, Esc, başlık çubuğuna çift tıklama veya başlık çubuğunu sürükleme. (3.7.7) |
| Test Steam'de hiçbir şey göstermiyor | Steam açık ve oturum açılmış mı? Aynı Windows kullanıcısı mı? 📜 Günlük sekmesine bakın. |
| "Steam init failed" (çıkış kodu 3) | Steam çalışmıyor veya bu oyun reddediyor (bazı oyunlar). Atlanır. |
| "DLL sorunu" (çıkış kodu 2) | Steam'in `steamclient64.dll` dosyası bulunamadı → ayarlardaki Steam klasörünü kontrol edin ya da `steam_library` ayarını `game` yapıp küçük bir Steam oyunu kurun. |
| Tümü yerine yalnızca ~600 oyun | 0.5.4+ sürümüne güncelleyin (Steam'in yeni appinfo parçaları). Tam doğruluk için API anahtarı ekleyin. |
| Oyun süreleri çok yüksek görünüyor | Yalnızca görüntüleme – 0.7.9'te düzeltildi. Steam'in kendi sayısı doğrudur. |
| Free Packages: "rate limited" | Steam'in sınırı (≈90 dakikada 30). Program kendiliğinden bekler. |
| Free Packages: HTTP 403 | Paket hesabınız/bölgeniz için engelli; atlanır. *Hepsi* başarısızsa: yeniden giriş yapın. |
| Giriş penceresi hemen kapanıyor | Edge/Chrome güncellemesi; tekrar deneyin veya başka bir tarayıcı. |
| Pencere *Güncellemeleri denetle*de donuyor (Python, 1.2.5–1.4.3) | 1.4.4'de düzeltildi. 1.4.4'yi bir kez sürüm sayfasındaki Windows Setup ile kurun (güncelleme penceresiyle değil). |
| Steam profil kontrolü tekrar tekrar kütüphanemden başlıyor | 1.4.6'da düzeltildi: yanıtlar en az 7 gün taze kalır. *Temalar ve Ayarlar → Önbellek ve Steam kataloğu* ③ iki aşamayı da gösterir. |
| Çalışma sırasında başarım sayısı fazla yüksek (Python, 2.1.7’a kadar) | 2.1.8’de düzeltildi. Yalnızca gösterilen sayı yanlıştı, fazladan hiçbir şey açılmadı. |
| "Uygulama ayrıntıları" önbelleğinde yalnızca birkaç düzine kayıt var | Normal: yalnızca ücretsiz paket alırken gerektiğinde, Steam kataloğunun yanıtlayamadığı uygulamalar için dolar. |
| Telefon bağlanamıyor | Aynı Wi-Fi mı? Güvenlik duvarına izin verildi mi? Kumanda açık mı? Doğru adres mi (127.0.0.1 değil)? Yolda: *Dışarıda: Cloudflare üzerinden (VPN olmadan)* / Tailscale. |
| Tarayıcı sertifika hakkında uyarıyor | Beklenen durum (kendi yapımı sertifika). Bir kez devam edin. |
| Defender / SmartScreen / antivirüs uyarıyor ("Trojan", "Wacatac") | Yanlış alarm: program kod imzalı değil ve PyInstaller ile paketlendi. Yalnızca resmî Releases sayfasından indirin ve orada gösterilen SHA-256'yı karşılaştırın. Sonra Windows Güvenliği'nde *İzin ver* deyin ve [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) adresinde bildirin (*Incorrectly detected*). |
| macOS: "uygulama hasarlı" | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Günlükler

📜 Günlük sekmesi → *Günlük dosyasını aç*. Her adımı görmek için seviyeyi *Her şey* (`debug_log_level: all`) yapın. Gizli bilgiler otomatik gizlenir, böylece günlük alıntılarını gönderebilirsiniz, bkz. [Yardım ve iletişim](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/tr/SUPPORT.md).
