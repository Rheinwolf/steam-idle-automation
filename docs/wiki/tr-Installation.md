# Kurulum

## 1. Doğru dosyayı seçin

[Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) sayfasını açın ve sisteminize uygun dosyayı indirin (`X.Y.Z` sürümdür):

| Sistem | Dosya | Nedir |
|---|---|---|
| Windows – iki program | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | iki program ve iki mimari (x64/ARM64) için tek animasyonlu kurulum, istediğinizi işaretleyin |
| Linux – iki program | `…-Linux-Setup.run` | iki program için tek Setup: `sh <dosya>`, Python, Flutter veya ikisini seçin; yeni kurulum ya da güncellemeyi gösterir; animasyonlu, x86_64 veya ARM64'ü kendisi seçer |
| macOS – iki program | `…-macOS-Setup.dmg` | iki uygulama tek disk görüntüsünde: istediğinizi *Uygulamalar*'a sürükleyin |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | kurulum / tek dosya, kurulumsuz |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | kurulum / tek dosya, kurulumsuz |
| Windows ARM64 (ör. Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | yerel ARM64 pencere; Steam kısmı Windows'un x64 öykünmesinde çalışır |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | *Uygulamalar*'a sürükleyin / açın ve başlatın |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | paket / `install.sh` içeren arşiv / tek dosya |
| Linux arm64 | aynısı `arm64` ile | |
| Android | `…-Android.apk` | telefon uygulaması, bkz. [Telefon kumandası](tr-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | Sideloadly ile kurun |
| Kaynak kod | `steam-idle-automation-….zip` | `start.bat` / `./start.sh` ile başlatın |
| Steam Deck | `…-Steam-Deck.zip` | Decky Loader eklentisi, açmadan kullan, bkz. [Steam Deck](tr-Phone-Remote#steam-deck-435) |

**Setup mı Portable mı?** Setup = her program gibi kurulur, Başlat menüsü kaydı ve kaldırıcı ile. Portable = istediğiniz yere (USB belleğe de) koyabileceğiniz tek dosya; silerseniz gider.

## 2. Kurun

- **Windows Setup:** çift tıklayın, Windows sorusunu (UAC) onaylayın, *Son*'a kadar *İleri*'ye tıklayın. Daha yeni bir Setup sonradan programı basitçe günceller: lisans ve klasör sayfalarını atlar ve yalnızca *Masaüstü kısayolunu koru* seçeneğini gösterir (kısayol şu an masaüstündeyse işaretli – kaldırmak için işareti kaldırın). Program çalışıyorsa Setup önce sorar ve kapatır (nazikçe, 6 saniye sonra zorla).
- **Windows kurulumu (animasyonlu):** `…-Windows-Setup.exe` her program için yeni mi kurulacağını yoksa güncelleneceğini mi gösterir, çalışan bir programı önce kapatır ve canlı bir dosya listesiyle kopyalar. Animasyon açılamazsa (ya da `/VERYSILENT` ile) klasik sihirbaz çalışır. Tablodaki diğer tüm dosyalar – ayrı kurulumlar, Portable'lar, macOS, Linux – sürüm sayfasındaki `…-All-Files.zip` içindedir.
- **Daha düzenli sürüm sayfası (3.9.4):** her platformun bir Setup ve bir Portable kutusu olan tek bir satırı var. Yeni: her platform için iki programı da içeren bir `…-Portable.zip`. Mac ve iPhone dosyaları sürümden sonra eklenir.
- **Linux Setup (.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`. 4.0.3'ten beri x86_64 ve ARM64 için, Windows'taki animasyonlu pencereyle tek dosya. Masaüstü yoksa veya pencere açılamazsa basit bir menü sorar (`--classic` her zaman onu kullanır). Her program için yeni kurulum ya da güncellemeyi gösterir, hangisini istediğinizi sorar (pencere veya metin menüsü), çalışan programı önce kapatır ve ev klasörünüze kurar (`sudo` gerekmez). Sorusuz: `--yes --all` (veya `--python` / `--flutter`).
- **Windows Portable:** `.exe`'ye çift tıklayın. SmartScreen uyarabilir ("bilinmeyen yayımcı") – *Daha fazla bilgi → Yine de çalıştır*.
- **macOS:** `.dmg`'yi açın, uygulamayı *Uygulamalar*'a sürükleyin. İlk başlatma: sağ tık → **Aç** (uygulama Apple tarafından imzalı değil). Ya da Terminal'de: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** açın, sonra `./install.sh` (`sudo` gerekmez).
- **Linux AppImage:** dosyaya `chmod +x` (veya *Özellikler → Çalıştırmaya izin ver*), sonra çift tıklayın.

## 3. Bunun dışında gerekenler

- **Steam istemcisi**, açık ve oturum açılmış (idle ve başarımlar için).
- İsteğe bağlı: buluttaki kesin oyun süreleri için bir **Steam Web API anahtarı** – bkz. [Başlarken](tr-Getting-Started).
- Program Steam'in kendi `steamclient64.dll` dosyasını (`steamclient.so` / `steamclient.dylib`) **otomatik olarak** kullanır – hiçbir oyunun kurulu olması gerekmez. Bir oyunun `steam_api64.dll` dosyası artık yalnızca ayarlardaki bir hata ayıklama seçeneğidir.

## Güncellemeler

Her program başlarken yeni bir sürüm arar (kapatılabilir: `check_updates`). Önce iki programın ortak değişikliklerini, sonra kendininkileri gösterir ve yalnızca kendi dosyalarını indirir.

**3.6.8'den beri – yükleyici olmadan saniyeler içinde güncelleme:** bulunan bir güncelleme arka planda indirilir (`…-Update.zip`, ayar `update_mode`). Ardından **⟳ Update now** görünür; tek tık program dosyalarını değiştirir ve uygulamayı birkaç saniyede yeniden başlatır. Çalışan Oyun süresi ve Başarım oyunları devam eder ve yeni sürüm tarafından devralınır. Taşınabilir bir kopya ilk güncellemede yanındaki `Steam Idle Automation (Python)` / `(Flutter)` klasörüne taşınır.

**3.9.3'ten beri – tüm kullanıcılar için kurulduğunda da (Program Files):** Windows bir kez programın değişiklik yapıp yapamayacağını sorar; *Evet* dendikten sonra güncelleme aynı şekilde, Setup olmadan ve oyunlar sürerken yapılır. Verileri programın hemen yanında olan bir kopya ve kaynak koddan çalıştırılan bir kopya Setup'ı veya indirme sayfasını kullanmaya devam eder.

**4.2.0 – Telefondaki gibi otomatik güncellemeler:** **Üç düzey:** kapalı, yalnızca indirip haber ver (önceki gibi) veya kendiliğinden kur. Çalışan oyunlar devam eder; pencere birkaç saniye kaybolur ve aynı yere geri gelir, gizliyse gizli kalır. **Uygun bir an:** kendiliğinden kurulum, programı bir süre kullanmamanı bekler. Şunları da seçebilirsin: bilgisayar başında kimse yokken, hiçbir oyun çalışmıyorken, yalnızca açılıştan hemen sonra veya hemen; ayrıca yalnızca belirli saatlerde. Önce *Sonra* düğmeli bir bildirim gelir ve başarısız olan bir sürüm asla kendiliğinden yeniden denenmez. **Ne zaman ve ne sıklıkla arar:** her dakikadan birkaç ayda bire kadar ya da sabit bir gün ve saatte. Kısa aralıklarda yalnızca en yeni sürümün numarası okunur, böylece GitHub sınırına ulaşılmaz. **Artık Windows sorusu yok:** program tüm kullanıcılar için kuruluysa güncellemelere ayarlardan bir kez izin verebilirsin. Windows Görev Zamanlayıcı'daki bir görev o zaman tek bir şey yapar: bu programın en yeni tamamlanmış sürümünü GitHub'dan indirir, denetler ve yerine koyar. İzni istediğin an geri alabilirsin; programın kendisi yine yönetici hakları olmadan çalışır. **Son bir tıklama:** 4.2.0 adımı için hâlâ sana ihtiyaç var. Tüm seçenekler `config.json` içinde (`update_mode`, `update_check_*`, `update_install_when` ve diğerleri).

**4.2.3 – Otomatik güncellemeler ve Free Packages:** **Free Packages artık güncellemeleri bekletmiyor:** çalışan Free Packages, yalnızca Steam'in molasının bitmesini beklerken bile meşgul sayılıyordu ve bu çoğu zaman saatler sürer. Bu yüzden otomatik güncellemeye hiç sıra gelmiyordu. Artık bu mola sırasında kurulur; o anda paket alınıyorsa en fazla on dakika bekler. **Kaldığı yerden devam eder:** güncellemeden sonra Free Packages, molanın kalanı ve daha önce alınan paket sayısıyla kendiliğinden sürer.

**4.2.4 – Güncellemeden sonra Free Packages:** **Kayıtlı oturum olmadan da devam eder:** Steam oturumunu hatırlama kapalıysa Free Packages güncellemeden sonra kapalı kalabiliyordu, çünkü programın iki bölümü oturumu mini tarayıcıdan aynı anda okuyup birbirini engelliyordu. Artık biri diğerini bekliyor. **Yavaş başlangıç sorun değil:** Flutter uygulaması Free Packages'ı sessizce atlamak yerine kütüphaneyi ve oturumu bekler.

**4.2.5 – Oynama süresi bir kez sayılıyor:** **Güncellemeden sonra:** güncelleme sırasında çalışmaya devam eden oyunlar yeniden doğru saatleri gösteriyor. Önceden oynanmış süre iki kez sayılabiliyordu; bir oyun yalnızca 22 saati varken 29,5 saat gösteriyordu. Oyunlar her zaman doğru anda bitti, yalnızca gösterim yanlıştı. Flutter uygulamasında bu yalnızca 0 saatte başlatılan oyunlarda oluyordu. **Durdurma veya duraklatmadan sonra:** bir oturum artık Steam'in zaten güncellediği saatlere eklenmiyor. Önceden bu oyunlar bitmiş sayılıyor ve program yeniden başlatılana kadar sonraki başlatmada atlanıyordu.

**4.3.7 – Uygulama kendi oyun süresini izliyor:** **Kendisi fark eder:** uygulama her 10 dakikada bir Steam'e kendi saatlerini sorar. Oyunlar çalıştığı hâlde iki saat boyunca süre eklenmezse, tek tek oyunlar süre almazsa veya Steam ile fark 3 saati aşarsa haber verir. Mesaj günlüğe, bilgisayara ve telefona gelir, ardından her şeyin düzeldiği bildirilir. **Neredeyse hiç yanlış alarm yok:** Steam çoğu zaman geç bildirir. Bu yüzden yalnızca gerçek çalışma süresi sayılır, uyarı için art arda birkaç şüpheli kontrol gerekir, duraklama, uyuyan bilgisayar veya Steam'den gelmeyen yanıtlar beklemeyi baştan başlatır ve uygulama Steam'in olağan gecikmesini öğrenir. **Seçim sizin:** tüm sınırlar ayarlarda “Tuzak teli” altındadır. İsterseniz uygulama sessiz kalan bir oyunu bir kez yeniden başlatır. Steam Web API anahtarı gerekir; aileden ödünç alınan oyunlar kontrol edilemez.

**4.3.9 – Günaydın raporu:** **Her sabah telefonunda:** son rapordan beri kaç saat eklendiği ve hangi oyunlarda, yeni ücretsiz oyunlar, başarımlar, hatalar ve şu anda ne çalıştığı. Rapor telefon uygulamasına gelir; push mesajları açıksa ntfy üzerinden de gelir. **Hiçbir şey iki kez sayılmaz:** program kütüphanenin bir görüntüsünü hatırlar ve ertesi sabah karşılaştırır. Aradaki durdurmalar, duraklatmalar ve güncellemeler hiçbir şeyi değiştirmez. **Evinden çok az şey çıkar:** ntfy sunucusundan geçenler yalnızca sayı içerir. Oyun adları oraya yalnızca sen açarsan gider. **Sen karar verirsin:** saat ve günler, içerik, kaç ad, PC kapalıysa ne kadar geç gelebileceği, hiçbir şey olmadıysa mesaj gelmemesi. Bir düğme raporu istediğin an gösterir.

**4.2.6 – Tüm klasörler için tek yer:** **Her klasör kendi yerinde:** ayarlar ve ilerleme, önbellekler, mağaza resimleri, kayıt yedekleri, ekran görüntüleri ve günlükler tek bir genel bakışta durur. Her birinin kendi yeri olabilir ya da hepsi tek klasöre gider. *Varsayılan* her birini istediğiniz an geri getirir. **Kopyala, karşılaştır, ancak ondan sonra sil:** yeni yerleri seçip onaylayın. Program her dosyayı kopyalar, kopyayı asılla karşılaştırır ve aslı ancak ondan sonra siler. Bir sorun çıkarsa her şey olduğu yerde kalır. Ayarlar ve önbellekler için program bir kez yeniden başlar; çalışan oyunlar devam eder. **Yeni kuruluma hazır:** seçilen klasörde programın ayarları veya önbellekleri zaten varsa bunları kullanmayı mı yoksa kenara ayırmayı mı istediğinizi sorar. Böylece başka bir sürücüdeki önbellekler Windows yeniden kurulduktan sonra da kullanılabilir.

**4.1.6 – Kurulum, oyunlar çalışırken günceller:** **Oyunlar sürer:** oyunlar çalışırken yeni bir Windows veya Linux kurulumu başlatabilirsiniz. Program oyunlarını devreder ve yalnızca penceresini kapatır, kurulum dosyaları değiştirir, program yeni sürümde kendiliğinden geri gelir ve oyunları yeniden devralır. **Güvenli geri dönüş:** program yanıt vermezse veya iki pencere açıksa kurulum eskisi gibi sorar ve önce programı kapatır. Kurulum iptal edilir veya çökerse program yine de geri gelir. **Bir sonraki güncellemeden itibaren:** bunun için çalışan program 4.1.6 veya daha yeni olmalıdır. Kurulumla 4.1.6 sürümüne geçiş onu son bir kez kapatır.

**4.1.4 – Tüm değişiklik günlüğünü gösteren güncelleme penceresi:** Artık boş güncelleme yok: yeni bir sürüm, Windows dosyalarından 10 ila 30 dakika önce GitHub'da görünür. Bu sürede program yalnızca indirme sayfasını sunabiliyordu. Artık en yeni tamamlanmış sürümü alıyor, daha yenisinin hazırlandığını söylüyor ve kendiliğinden yeniden bakıyor. Tüm sürümlerle büyük pencere: önce sizinkinden sonraki tüm sürümler, altında eskileri, aramayla birlikte. Güncelleme olmadan da açılır (Ayarlar, "Değişiklik günlüğü"). Kendi dilinizde: metin GitHub'daki çevrilmiş günlüklerden gelir, çevirisi olmayan yerler İngilizcedir. Önbellek klasöründe saklanır ve çevrimdışı okunabilir.

**4.2.8 – Güncellemeler kendini bildirir (push):** **Sormak yerine haber almak:** *Ayarlar → Güncellemeler → Çalışırken* altında yeni seçenek: “Yeni sürüm çıkar çıkmaz (push)”. Program, ücretsiz ntfy.sh hizmetine bir hat açık tutar ve bir sürüm hazır olunca haber alır. Bakma, indirme ve denetleme yine GitHub'da yapılır; bir ileti kaybolursa diye günde bir kez kendisi de bakar. ntfy.sh IP adresinizi gördüğü için siz seçene kadar kapalıdır. **5 dakikada bir, 5 dakikada bir demektir:** gün, saat ve dakikalı sabit zaman kaldırıldı. Onu seçtiyseniz artık yanındaki aralık geçerlidir. **Yalnızca işe yarayanlar:** klasik pencere, seçiminizle etkisi olmayan güncelleme seçeneklerini gizler.

**4.2.9 – Pencere eski hâliyle geri geliyor:** **Simge durumundayken yapılan güncellemeden sonra:** bir güncelleme kurulurken pencere simge durumundaysa, ekranı kaplamak yerine küçük geri geliyordu. Program artık pencerenin simge durumuna küçültülmeden önceki hâlini hatırlıyor. **Taşınan veya gizlenen:** Win + Shift + ok tuşuyla başka bir monitöre taşınan, ekranı kaplayan pencere bir sonraki sefer orada açılır; saatin yanına gizlenen pencere de son yerini korur.

**4.3.1 – Telefona anlık bildirimler:** **Telefon uygulaması kapalıyken bile ulaşır:** bir oyun hedefine ulaştı, her şey bitti, bir şey durdu, yeni ücretsiz paketler eklendi. Mesaj artık dışarıdayken de, telefon uygulaması çalışmadan size ulaşır. **Nasıl çalışır:** Apple, Sideloadly ile kurulan uygulamalara anlık bildirim izni vermez; bu yüzden mesajları ücretsiz *ntfy* uygulaması (iPhone ve Android) alır. Açın, özel kanalı ntfy'ye bir kez girin, bir deneme gönderin. **PC sustuğunda alarm:** PC donarsa ya da elektriği veya interneti kesilirse telefon 30 dakika sonra uyarır (ayarlanabilir). Alarm sunucuda hazır bekler, PC çalıştığı sürece onu hep ileri atar. **Telefondan da:** telefon uygulamalarında bildirimleri açan, kanalı gösterip kopyalayan ve deneme gönderen yeni bir bölüm var. **Karar sizin:** mesajlar ntfy sunucusundan geçtiği için varsayılan olarak kapalıdır. Nelerin bildirileceği, sessiz saatler, toplama, önem, günlük sınır, kendi sunucunuz ve daha fazlası ayarlanabilir, penceresiz sunucu modunda da.

**4.3.5 – Steam Deck'te idle durumu:** **Doğrudan Oyun Modunda:** Decky Loader için bir eklenti, hızlı erişim menüsünde (… düğmesi) bilgisayarın ne yaptığını gösterir: oynama süresi, başarımlar, ücretsiz paketler, kalan süre ve çalışan oyunlar. Bunları başlatıp durdurabilir ve bir şey bittiğinde haber verir. **Telefon uygulaması gibi şifreli:** bilgisayarın sertifikası aynı şekilde denetlenir, aynı tek kullanımlık kodlar kullanılır. Parmak izini bir kez karşılaştırıp 8 karakterlik kodu yazarsın. **İstediğin gibi:** neyin gösterileceği, hangi bildirimlerin geleceği, ne sıklıkla bakılacağı ve dil, önerilen değerlerle ayarlanabilir. **Henüz gerçek bir Steam Deck'te denenmedi:** bilgisayar programının gerçek parçası ve taklit bir Steam ekranıyla test edildi. Deck'inde yanlış görünenleri lütfen bildir.

## Kaldırma

Windows: *Ayarlar → Uygulamalar → Steam Idle Automation (…) → Kaldır*. `Belgeler/Steam Idle Automation` içindeki ayarlarınız ve ilerlemeniz kalır; her şeyin gitmesini istiyorsanız o klasörü elle silin.
