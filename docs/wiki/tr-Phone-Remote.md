# Telefon kumandası 📱

PC programını telefonunuzdan kontrol edin – bulut yok, hesap yok. Telefon doğrudan PC'nizle konuşur.

## İki yol

| | Tarayıcı sayfası | Telefon uygulaması |
|---|---|---|
| Kurulum | hiçbir şey – sayfayı açın, *Ana Ekrana Ekle* | sürümden Android `.apk` / iPhone `.ipa` |
| Birden çok PC | hayır | evet |
| Arka planda bildirim | sınırlı | evet |

## Açın (PC)

*Ayarlar → Telefon kumandası* (2.8.9)

**1. Aç**

Bu programı telefonunuzdan izleyin ve yönetin. Üç adımda hazır.

**2. Telefonunuzu nerede kullanmak istiyorsunuz?**

- **Yalnızca evde:** Telefon ve bilgisayar aynı Wi-Fi ağında. Başka bir şey kurmanız gerekmez.
- **Evde ve dışarıda:** Evde her şey Wi-Fi üzerinden çalışmaya devam eder. Dışarıda buna kendi ücretsiz Cloudflare posta kutunuz eklenir. Telefonu yalnızca bir kez eşleştirirsiniz, sonra yolu kendisi değiştirir.

## Eşleştirin (telefon)

### Yalnızca evde

1. Telefon bu bilgisayarla aynı Wi-Fi ağında olmalıdır.  
2. Telefon uygulamasını açın, “Bilgisayar ekle”ye dokunun ve bu QR kodunu tarayın. Uygulama olmadan: kamerayla tarayın ve bağlantıyı tarayıcıda açın.  
3. Windows güvenlik duvarını sorarsa “Erişime izin ver”e tıklayın.  
Bunu her telefon için yalnızca bir kez yaparsınız.  

### Evde ve dışarıda

1. Telefon uygulamasını açın. Nerede olduğunuz önemli değil, mobil veri ve VPN sorun olmaz.  
2. “Bilgisayar ekle”ye dokunun ve bu QR kodunu tarayın.  
Her telefon için bir kez yeterlidir. Sonra yolu kendisi değiştirir: evde Wi-Fi, dışarıda posta kutunuz.  
Kodu başka kimseye göstermeyin, çünkü bir telefonu içeri alır.  

## Uygulamayı kurun

- **Android:** `SteamIdleAutomation-vX.Y.Z-Android.apk` dosyasını indirin, açın, bir kez *Bilinmeyen uygulamaları yükle*'ye izin verin. Güncellemeler eski sürümün üzerine kurulur.
- **iPhone:** `…-iOS-unsigned.ipa` dosyasını indirin, [Sideloadly](https://sideloadly.io/) ve ücretsiz Apple Kimliğinizle kurun. Apple bu tür uygulamaların 7 gün çalışmasına izin verir; Sideloadly PC'de çalıştığı sürece onları yeniler.

## Neler yapabilirsiniz

İlerleme ve kalan süreyle genel bakış; Oyun süresi, Başarımlar ve Free Packages'ı başlat/durdur; aramalı listeler; tek oyun başlatma; oyunları anında değiştirme; günlüğü okuma; bildirimler (hedefe ulaşıldı, paketler eklendi, çalışma bitti). Başarımlar yalnızca telefonda onaydan sonra başlar.

**Çevrimdışı alarmı:** bir bilgisayara 30 dakika ulaşılamazsa (15–240, bilgisayar başına ayarlanır) telefon bir kez, geri geldiğinde de bir kez bildirir.

## Güvenlik

- **Varsayılan olarak kapalı.**
- Her istek eşleştirme kodu ister; 10 yanlış kod o adresi bir dakika kilitler. *Yeni kod* tüm telefonların bağlantısını keser.
- **Şifreli (0.7.7):** PC'nin kendi oluşturduğu bir sertifikayla HTTPS. QR kod parmak izini taşır, böylece uygulama yalnızca *sizin* PC'nizi kabul eder (pinning) – aynı Wi-Fi'daki kimse dinleyemez. 0.8.2'dan beri sertifika kanıtlanmış `cryptography`/OpenSSL kütüphanesiyle oluşturulur.
- **Yeni sertifika:** asla / her başlatmada (varsayılan) / her X günde veya haftada. Eşleşmiş telefonlar onu kendiliğinden devralır.
- Tarayıcı her sertifika için bir kez uyarır (kendi yapımı) – bu beklenen bir durumdur.

## Eşleşme kalır (1.2.2)

- Eşleştirme kodu, eşleştirme parolası, Steam API anahtarı, IsThereAnyDeal anahtarı ve yapay zekâ anahtarı `config.json` içinde **şifreli** saklanır (Windows DPAPI – yalnızca bu bilgisayardaki Windows hesabınız açabilir). Eski sürümlerin düz metin değerleri ilk açılışta şifrelenir. Uygulama veya bilgisayar yeniden başlatıldıktan sonra telefon kendiliğinden yeniden bağlanır.
- Telefon uygulaması eşleşmeleri telefonun güvenli deposunda tutar (Keystore / Keychain).
- **Yeni IP adresi mi?** Uygulama ev ağında bilgisayarını arar (eşleştirme parolasından türetilen bir kimlikle) ve yeni adresi kendisi alır. iPhone: sideloading ile kurulan uygulamalar bu aramayı gönderemeyebilir – yeni adresi bir kez yazın.

## Tek kullanımlık kodlar (1.2.2)

- Uygulama artık sabit kodu değil, her 30 saniyede değişen ve eşleştirme parolasından üretilen **8 haneli tek kullanımlık bir kod** (TOTP, RFC 6238, HMAC-SHA256) gönderir. Yakalanan bir kod yarım dakika sonra işe yaramaz.
- Yeni bir eşleştirme rastgele **128 karakterlik bir parola** alır. *🔑 Tek kullanımlık kod parolası …* yenisini üretir veya kendi parolanızı alır (16–128 görünür karakter). Değiştirmek tüm telefonların bağlantısını keser – QR kodunu yeniden tarayın.
- Telefon ve bilgisayar saatleri biraz farklı olabilir; uygulama bunu kendisi düzeltir. Tarayıcı sayfası eşleştirme kodunu kullanmaya devam eder.

## Uygulama ayarları (1.2.2)

Uygulamadaki dişli simgesi: **Başlangıç ekranı** – otomatik (yalnızca biri gösteriliyorsa doğrudan o bilgisayara), her zaman genel bakış, son açılan bilgisayar veya sabit bir bilgisayar. **Gösterilen bilgisayarlar** – kullanmadığınız bilgisayarları gizleyin; eşleşmeleri kalır.

## Telefon uygulaması: doğrudan ana PC'ye (2.2.4)

- **PC listesi kapatılabilir:** Kapatıldığında uygulama her zaman ana PC'nle açılır ve sol üstteki ok kaybolur. Diğer PC'lerin ve PC ekleme seçeneği o zaman ayarlar sekmesindedir. Seçenek, uygulama ayarlarının en üstünde, başlangıç ekranı bölümündedir; ana PC de orada seçilir.
- **Bağlantı yolu görünür:** PC adının altında artık telefonun nasıl bağlandığı yazıyor: ev ağı, Tailscale veya Cloudflare.

## Telefon uygulaması: ping ve yenilikler (2.2.6)

- **Ping düğmesi:** Genel bakışta, kartların altında. Dokunun, bekleyin; telefondan PC'ye ve geri giden tüm yolun milisaniyesi, kullanılan yolla birlikte görünür. Karta dokununca son ölçümler, neyin ölçüldüğü ve seçenekler açılır.
- **Uygulamada yenilikler:** Ayarlarda uygulama sürümüne dokunun: tüm sürümler, en yenisi üstte, kendi dilinizde, arama ve telefondaki ile PC'deki sürüm için işaretlerle. Bir kopya telefonda kalır, internet olmadan da okunabilir.

## Telefon uygulaması: ping geçmişi (2.3.3)

- **Her ping saklanır:** PC her ölçümü önbellek veritabanına yazar, telefon da geçmişi oradan yükler: bir gün, bir hafta ya da tümü. Yeni bir telefon veya yeniden kurulan uygulama eski ölçümleri hemen gösterir. PC'de bunu kapatabilir veya ping'lerin ne kadar kalacağını ayarlayabilirsiniz.
- **İki yön:** Telefondan PC'ye olanı telefon, PC'den telefona olanı PC ölçer. İkisi de gidiş dönüştür, çünkü tek yön için milisaniyesine kadar aynı iki saat gerekir.

## Telefon uygulaması: mini terminal olarak günlük (2.4.8)

- **Hacker filmi gibi yükleme:** *Günlük* sayfasını aç, bilgisayarın gerçek günlüğü satır satır akıp geçsin. Her durum satırı ölçülmüştür: bilgisayara giden yol, şifreleme, bilgisayarın ne kadar hızlı yanıt verdiği ve kaç satırın geldiği, sayı ve yüzde olarak.
- **Canlı kalır:** Yeni satırlar altta kendiliğinden belirir. Rahatça okumak için yukarı kaydır, bir dokunuş seni en yeni satıra geri götürür. Günlüğün tamamı kopyalanabilir. Program yeniden başladıktan sonra bilgisayar önceki son satırları da gösterir.
- **Yanlışlıkla “boş” demek yok:** Sayfa, hâlâ yüklenirken veya bilgisayar yanıt vermezken bile “Günlük boş” diyordu. Artık ne olduğunu ve nedenini söylüyor. iPhone'da arka plan da yeniden tüm genişliği dolduruyor.
- **Her şey ayarlanabilir:** Hız (ya da hiç gösteri yok), ziyaret başına bir kez veya her seferinde, yeşil, kehribar, beyaz ya da uygulamanın rengi, satır sayısı, yazı boyutu ve satır kaydırma.

### Telefondaki günlük canlı ve istediğiniz kadar uzun (2.7.4)

- **Gerçek zamanlı:** yeni bir satır, PC onu yazdığı anda telefonda görünür, yoldayken Cloudflare posta kutunuz üzerinden de. Şimdiye kadar birkaç saniyede bir toplu hâlde satırlar geliyordu.
- **İstediğiniz kadar satır:** günlük sayfasının üstünden 100, 200, 500, 1000, 2000, 5000 ya da günlük dosyasının tamamını seçin. Hepsi ekrandan akıp geçer, dev bir dosya bile hızla görünür.
- **Günlük dosyasının tamamı:** telefon artık yalnızca program penceresindeki satırları değil, PC’nin günlük dosyasına yazdıklarını gösterir. Eskisine dönebilir ve canlı, 3, 5 ya da 15 saniyede bir veya yalnızca elle seçebilirsiniz.
- **Gerekenler:** bu sürümden itibaren PC ve telefon uygulaması. Daha eski bir PC’de sayfa yeni satırlara 3 saniyede bir bakar.

### Günlük artık yükleme sırasında kesilmiyor (2.8.3)

- **Gerçekten her şey geliyor:** “Tümü” seçiliyken günlük birkaç bin satırdan sonra durabiliyordu, çünkü kaybolan tek bir yanıt bütün yüklemeyi bitiriyordu. Mobil veride, VPN üzerinden ya da Cloudflare posta kutunuzla bu kolayca olur. Artık uygulama kendiliğinden yeniden soruyor ve tam aynı satırdan, eksiksiz ve tekrarsız devam ediyor.
- **Bağlantıya uyum sağlıyor:** parçalar hızlı bağlantıda büyür, kötü bağlantıda küçülür. Bağlantı daha uzun süre gelmezse yüklenen her şey kalır ve bağlantı döner dönmez ya da “Yüklemeye devam et” ile sürer. Bunun için yalnızca telefon uygulamasının yeni olması gerekir.

## Bilgisayarına ne yapacağını söyle: telefon uygulamasında sesli komutlar (3.1.1)

- **Söyle veya yaz:** genel bakıştaki mikrofon düğmesi sayfayı açar. “Portal 2 başlat”, “Her şeyi durdur” ve “Aynı anda 12 oyun” çalışır; ad yarım anlaşılsa bile PC oyunu bulur.
- **Önce göster, sonra uygula:** ne duyulduğunu ve PC'nin ne yapacağını görürsün, yalnızca senin dokunuşun uygular. İstersen 3 saniye sonra çalışır ya da yalnızca emin değilse sorar. Başarım açmak her zaman ayrı bir dokunuş ister.
- **Yeni hizmet yok, masraf yok:** telefonun konuşma tanıması dinler, cümleyi PC'n anlar, 34 dilde. Android uygulaması mikrofona erişmez; iPhone bir kez sorar.
- **iPhone: Siri ve Kestirmeler ile de:** “GAMING-PC için komut” cümleyi sorar, ne anladığını tekrarlar ve sonra uygular.

## Android uygulaması: Pixel görünümüyle sıfırdan yapıldı (2.5.0)

- **Google'ın kendi yapı taşları:** Android uygulaması artık Google'ın en yeni tasarımı Material 3 Expressive'i kullanıyor: duvar kâğıdının renkleri, büyük rakamlar, hareketli ilerleme dalgaları ve gerçek oyun görselleri. Bir Pixel'deki uygulamalar gibi görünüyor ve hareket ediyor.
- **Her şey yine yerinde:** Her sayfa, bildirim ve ayar taşındı; ayrıca iki ondalıkla canlı toplam saat ve hızlı ayarlar için bir kutucuk geldi. İndirme 58 MB'tan 4 MB'ın altına iniyor.
- **Bir kez daha eşleştir:** Eski uygulamanın üzerine kur ve bilgisayarının QR kodunu yeniden tara. Uygulama bunu hatırlatır. Bilgisayarda hiçbir şey değişmez. Android 17 ayrıca uygulamanın ev ağındaki cihazlarla konuşup konuşamayacağını sorar.
- **İki gerçek uygulama:** Her iki telefon uygulaması da artık kendi telefonunun dilinde yazıldı, ortak Flutter kodu kalktı. Bu yüzden iOS 17'den eski iPhone'lar için ek dosya v2.4.9 ile sona eriyor.

## Yılın özeti artık telefonda da var (2.7.7)

- **PC’nizin personel dosyası, parmakla çevirmek için:** kapak, puantaj kartı, vardiyalar, görevler, ödüller ve referans mektubu, masaüstü uygulamasındaki sayılarla aynı. Damga burada da iner ve onu hissedersiniz.
- **Steam Replay ile:** Steam’in kendi sayıları PC’nizinkilerin yanında durur. Steam’e PC sorar, yani oturumunuz PC’de kalır.
- **Nerede bulunur:** yıl boyunca “Kütüphane” sayfasında, yılbaşı civarında ise telefon uygulamasının ilk sayfasında. Önceki yıllara da bakabilirsiniz.
- **PC’deki seçimleriniz burada da geçerli:** gizli adlar, sade mektup ve Steam Replay sayfası aynen alınır. PC ve telefon uygulaması bu sürümü veya daha yenisini gerektirir.

## İnternet kesintisinden sonra bilgi panosu (2.5.1)

- **Telefonda bilgi panosu:** Telefon uygulamasını bir sonraki açışında bir kez bir pano görünür: bilgisayar ne kadar yoktu, ne çalışmaya devam etti ve ne ulaştı. Bir bildirim, bilgisayarın ne zaman döndüğünü ve karşılaştırmanın nasıl bittiğini söyler.

### İnternet kesintilerini işaretleme, geçmişine bakma ve tüm IP adresleri (2.8.5)

- **İşaretle, kaybolsun:** kesinti bildiriminde bir “Okundu olarak işaretle” düğmesi var. Ardından bildirim genel bakıştan kaybolur, bilgisayarda ve her telefonda. Önceden bütün bir gün duruyordu.
- **Kesintilerin geçmişi:** bilgisayar internetin ne zaman, ne kadar süre kesildiğini ve sonrasında her şeyin Steam’e ulaşıp ulaşmadığını yazar. Bilgisayar ve telefon bunu “İnternet ve IP adresleri” altında gösterir: sayı, toplam süre ve en uzunu. Ne kadar saklanacağına, kısa kesintilerin sayılıp sayılmayacağına ve kayıt tutulup tutulmayacağına siz karar verirsiniz (*Ayarlar → Önbellek*).
- **Hangi cihazda hangi IP var:** aynı sayfa bilgisayarın ve telefonlarınızın adreslerini gösterir: ev ağı, mobil ağ, VPN ve internetin gördüğü adres, ülkesiyle. Dokununca kopyalanır. İnternetteki adres Cloudflare’den gelir; bu kapatılabilir.
- **Cloudflare, Cloudflare olarak kalır:** telefon uygulaması Cloudflare üzerinden bağlıyken bazen “ev ağı” yazıyordu. “Henüz bilinmiyor”u “evde” sanıyordu. Artık son yanıtın gerçekten geldiği yolu gösterir, yanıt yoksa hiçbir şey göstermez.

### Tuzak teli: ne kadar eksik, neden ve nasıl düzelir (2.8.6)

- **Artık “bir şeyler yanlış” yok:** tuzak teli, etkilenen her oyunu uygulamadaki saatleri, Steam'deki saatleri, aradaki farkı ve Steam'in ne zamandan beri saymadığını göstererek söyler. Altında olası neden yazar, örneğin saatleriyle birlikte bir internet kesintisi, hem PC'de hem telefonda.
- **Tek dokunuşla onarım:** “Oyunu yeniden başlat” oyunu kapatır, yeniden başlatır ve eksik süreyi telafi eder. “Kendiliğinden onar” ile uygulama bunu kendisi yapar, oyun başına en çok iki kez; sonra başka neyin yardımcı olacağını söyler. İkisi de kapatılabilir; sayfa neyin onarıldığını ve Steam'in yeniden sayıp saymadığını gösterir.
- **Daha erken alarm:** uygulamanın güncellenmesi beklemeyi artık baştan başlatmaz. Kapanmış bir oyunda uyarı için üç saat yerine 30 eksik dakika yeterlidir. Her iki sınır da ayarlardadır.

## Android uygulaması kendini günceller (2.5.2)

- **Kendiliğinden güncelleme (Android):** Uygulama GitHub'da yeni sürüm arar, indirir ve yükler. Ona bir kez uygulama yükleme izni ver; Android 12'den itibaren sonrasında sormaz. Eski telefonlarda Android her seferinde sorar. Hemen yapma düğmesi yenilikler sayfasının en üstündedir.
- **İstediğin gibi:** Kendiliğinden yükle, indir ve sor, yalnızca haber ver ya da kapalı. “Gelişmiş” altında: ne sıklıkta baktığı, yalnızca Wi-Fi, ne zaman yükleyebileceği, yalnızca şarj olurken.
- **Yüklemeden önce denetlenir:** Uygulama dosyanın sağlama toplamını GitHub'dakiyle, imzasını da kendi imzasıyla karşılaştırır. Uymayan dosya silinir.
- **iPhone:** Apple, bilgisayardan yüklenen bir uygulamanın kendini değiştirmesine izin vermez. Uygulama yeni sürümü haber verir ve dosyaya götürür.

## Android uygulaması: eski bir sürüme dönüş ve yeni ad (2.7.5)

- **Eski bir sürüme dönüş:** Android uygulamasının değişiklik listesinde eski bir sürümü aç ve geri dönüş düğmesine dokun. Bir uyarı neyin ters gidebileceğini ve neyi kaybedeceğini söyler. “Devam” 10 saniye kilitli kalır. Uygulama GitHub'daki dosyayı kullanmadan önce denetler.
- **v2.7.5 sürümünden itibaren her şey kalır:** bu sürümler eşlenen bilgisayarlar, ayarlar ve mesajlarla birlikte iki yönde de birbirinin yerine geçer. Uygulama önce ayarlarını not eder, döndüğünde eski sürümün unuttuklarını tamamlar.
- **v2.7.5 öncesi:** Android buna yalnızca kaldırdıktan sonra izin verir; bu da telefondaki eşlenen bilgisayarları, ayarları ve mesajları siler. Uygulama denetlenen dosyayı “İndirilenler”e koyar ve kalan üç adımı gösterir. Bilgisayarda hiçbir şey değişmez.
- **Sonrasında otomatik güncellemeler:** varsayılan olarak uygulama yeni sürümleri yalnızca bildirir ve kendiliğinden yeniden yükselmez. Bunu uygulama güncellemelerinin gelişmiş ayarlarında seçersin.
- **Yeni ad:** telefon uygulamasının adı artık Android ve iPhone'da *SIA: Remote Control*, simgenin altında kısaca *SIA Remote*. SIA, Steam Idle Automation demektir. Eşlenen bilgisayarların kalır. iPhone'da geri dönüş yoktur, çünkü Apple izin vermiyor.

## Android: ana ekran için widget (3.1.0)

- **Bilgisayarın ana ekranda:** widget ilerlemeyi, kalan süreyi ve çalışan oyunları kapaklarıyla gösterir; kapaklar hedefe yaklaştıkça renkle dolar. İnce bir şeritten tam bir listeye kadar boyutuna uyum sağlar. Dokununca ilgili sayfa ya da oyun açılır, bir düğme yeniden sorar, bir diğeri başlatır veya durdurur. Widget başarımları yalnızca durdurabilir, çünkü uygulama açmadan önce onay ister.
- **Her widget'ın kendi ayarları var:** hangi bilgisayar, oyun süresi, başarımlar, ücretsiz paketler ya da hepsi bir arada, açık veya koyu, saydamlık, yazı boyutu, oyunların sayısı ve sırası ve çok daha fazlası. Uygulama ayarlarından ya da ana ekranda boş bir yere basılı tutarak ekleyebilirsin; Android 12'den itibaren değiştirmek için widget'a basılı tut.
- **Pili korur, dışarıdayken de:** 30 dakikada bir sorar (ayarlanabilir ya da yalnızca dokununca), pil azaldığında ara verir ve Cloudflare posta kutun üzerinden de çalışır. Uygulama ya da “Hemen haber ver” açıkken yalnızca dinler. Bilgisayara ulaşılamazsa son sayılar saatleriyle birlikte kalır. Demoda yalnızca uydurma bilgisayarı gösterir.
- **Android: “Oyun kapaklarını göster” kapatılabilir:** o zaman ne uygulama ne de widget Steam'den resim yükler. Gizlilik politikası bu anahtarı zaten vaat ediyordu, ama şimdiye kadar yalnızca iPhone uygulamasında vardı.

## iPhone: widget Android'e yetişiyor (3.1.3)

- **Büyük sürüm, kalan süre ve düğmeler:** widget artık büyük boyda, iPad'de ise ekstra büyük boyda da var; çalışan oyunların listesinde kapaklar renkle dolar. Kalan süreyi gösterir. Bir düğme yeniden sorar, diğeri başlatır ya da durdurur; uygulama açılmaz. Başarımlar orada yalnızca durdurulabilir, çünkü uygulama açmadan önce sorar.
- **Her widget'ın kendi ayarları:** basılı tutun ve “Araç Takımını Düzenle”yi seçin. Hangi bilgisayar, hangi alan ya da her şey bir bakışta, açık veya koyu, renk, yazı boyutu, oyunların sayısı ve sırası, ne sıklıkla sorduğu ve daha fazlası.
- **Bilgisayara kendisi sorar:** 30 dakikada bir ya da seçtiğiniz gibi, Cloudflare posta kutunuz üzerinden de. Düşük Güç Modunda ara verir. Bilgisayara ulaşılamazsa son sayılar saatleriyle birlikte kalır.
- **Boş widget nedenini söyler:** dokununca uygulamada nedeni, yönergeyi ve önizlemeyi gösteren yeni bir sayfa açılır. iPhone dosyası artık uygulama ile widget'ların ortak alanını belirtir; böylece AltStore ve SideStore onu oluşturabilir. Sideloadly ve ücretsiz Apple kimliğiyle widget büyük olasılıkla yine boş kalır.

## Telefon ayarları yeniden düzenlendi, baştan beri her yerde aynı (3.1.5)

- **Tüm bilgisayar ayarları tek yerde:** uygulamada bilgisayar sayfasının en altında artık “Tüm bilgisayar ayarları” girişi var. Bilgisayarın tasarım sayfası da orada ve birçok düğme oradan da çalışıyor, örneğin yeni bir denetim ya da deneme mesajı. Anahtar girme, oturum açma ve silme gibi yalnızca bilgisayarda yapılabilenler eksik kalmak yerine orada adıyla yazıyor.
- **Her yerde aynı ayarlar, baştan açık:** hemen üstünde paylaşılıp paylaşılmayacağını ve neyin paylaşılacağını seçersin. Bilgisayarın ve telefonları artık kendiliğinden anlaşıyor. Telefon bunu bir kez söyler, tek dokunuş geri alır ve kendi ayarlarını geri getirir. Daha önce hayır diyen rahat bırakılır.
- **Bilgisayarda yeni anahtar:** uzaktan kumanda ayarlarında “Telefonları da eşitle”, baştan açık. Ayar değiştiremeyen telefonlar dışarıda kalır.
- **Yine hiç paylaşılmayanlar:** tasarım, renkler ve gizli olan her şey. Bir telefonun kendini dışarıda bırakabileceği ayarlar yine yalnızca bilgisayarda değişir.

## Android ve iPhone uygulamaları aynı seviyede (3.1.4)

- **Android, uygulamayı açmadan:** canlı ilerleme oynama süresi, başarımlar veya ücretsiz paketlerle sınırlanabilir, tek düğmeyle her şeyi durdurur ve bir sonraki biten oyuna kadar geri sayım gösterir. Uygulama simgesine basılı tutunca durum, oynama süresi, ücretsiz paketler ve durdurma çıkar.
- **Android, uygulamada:** bir oyunu doğrudan listeden başlatıp durdurun, mağaza sayfasını paylaşın, başarımlarını süzün ve ne zaman açtığınızı görün. Yeni ayarlar: sayıların ne sıklıkla yenileneceği, durdurmadan önce soru, titreşim ve uygulama geçişinde gizli önizleme (Android 13 ve sonrası).
- **iPhone:** listeler sona gelince kendiliğinden yüklenmeye devam eder. iOS kamerayı veya bildirimleri engellerse uygulama artık bunu söyler ve siyah bir görüntü ya da hiçbir şey göstermek yerine doğru ayara götürür.
- **Aynı adımda:** bu ayarlar artık Android ile iPhone arasında dolaşır, sıralamada hangi saatlerin sayıldığı da. Renkler ve tasarım her cihazda ayrı kalır. Yalnızca bir sistemin izin verdiği şeyler orada kalır, örneğin Android'de kendini güncelleme.

## Her şeyi anında değiştirmek yerine bir Kaydet düğmesi (3.1.6)

- **Kaydet düğmesi:** çalışan listeyi yeniden kuran ayarlar (oyun başına dakika, hedef, sıra, hariç tutulanlar ve daha fazlası) artık “Kaydet”e basana kadar bekler. Kaydetmek çalışan tüm oyunları durdurur ve yeni ayarlarla baştan başlar. Geçen süre sayılır.
- **Android ve iPhone:** aynı ayarların orada da aynı düğmesi var. Birden çok değişiklik PC'ye birlikte gider.

## Başarımları karşılaştır (3.2.6)

- **Android ve iPhone'da da:** uygulamanın istatistik sayfasında ve her oyunun sayfasında “Başarımları karşılaştır”: sıralama, tek bir arkadaş ve bir oyunun her başarımı tarihiyle birlikte. Hangi telefonların görebileceğine PC'de sen karar verirsin (`remote_friend_achievements`): saatlerdeki gibi, hepsi, “Kontrol” yetkisi olanlar, yalnızca yönetici telefonları veya hiçbiri. Yolda şifrelidir ve telefon hiçbirini kaydetmez.

## Telefon uygulamasının tamamı gerçek zamanlı (3.7.1)

- **PC'de olan biten hemen telefonda:** PC'nizden bir şey gösteren her sayfa kendiliğinden güncellenir, saniyede bir keze kadar. Bu, genel bakış, listeler, istatistikler, indirmeler ve diğer tüm sayfalar için geçerlidir. Şimdiye kadar her sayfa birkaç saniyede bir yeniden soruyordu.
- **Yalnızca değişenler gönderilir:** PC bir şey değişene kadar bekler, sonra yalnızca o kısmı gönderir. Hiçbir şey olmadığı sürece neredeyse hiçbir şey gönderilmez.
- **Yolda da ücretsiz:** uygulama, siz ona baktığınız sürece Cloudflare posta kutunuz üzerinden artık bir hattı açık tutar. Cloudflare bu hattaki yirmi mesajı bir istek sayar. PC de sayar: bir gün içinde uzun saatlerden sonra daha seyrek gönderir, 5 saniyede bir, sonra 30 saniyede bir; böylece ücretsiz sınır yeter.
- **Posta kutunuzu bir kez daha kurun:** açık hat, kutunun yeni sürümünü gerektirir. PC size haber verir, birkaç tıklama yeter ve hiçbir telefonun yeniden eşleştirilmesi gerekmez. O zamana kadar uygulama yolda eskisi gibi birkaç saniyede bir sorar.
- **Android ve iPhone:** iki uygulama da bunu yapabilir. Uygulamanın ayarlarında “Gerçek zamanlı güncelleme” için “Her zaman”, “Yalnızca doğrudan yolda” ve “Kapalı” seçenekleri vardır. Gerçek bir iPhone'da henüz denenmedi.

## Steam arkadaşlarınla oyun gecesi (3.6.7)

- **Android ve iPhone'da:** aynı gruplar, filtreler ve kura, demoda da var. Hangi telefonların görebileceğine PC'de sen karar verirsin (`remote_night`): saatlerdeki gibi, hepsi, “Kontrol” yetkisi olanlar, yalnızca yönetici telefonları veya hiçbiri. Adlar şifreli gider ve telefon hiçbirini kaydetmez.
- O zaman arkadaşlarının adları ve sahip oldukları oyunlar bu bilgisayardan telefona, her zaman şifreli hattan gider. Steam ikisini de zaten herkese gösterir ve telefon hiçbirini saklamaz.

## Oyun süreni telefonda da arkadaşlarınla karşılaştır (3.2.1)

- **Android ve iPhone:** Steam arkadaşlarınla karşılaştırma artık uygulamanın istatistik sayfasından açılıyor: sıran, hemen üstünde ve altında kim olduğu, sırayla herkes ve her oyunun yanında onu en çok oynayan arkadaşın. Tüm saatler ya da son iki hafta, arama ile.
- **Tek arkadaş:** Bir ada dokun, ikinizde de olan her oyunu yan yana gör: hepsini ya da yalnızca birinizin önde olduklarını. “Yeniden oku”, PC üzerinden Steam'e yeniden sorar.
- **Adlar senin elinde kalır:** Yalnızca eşleştirilmiş telefonlara ve yalnızca şifreli hat üzerinden gider, telefon hiçbirini kaydetmez. Hangi telefonların görebileceğini PC'de seçersin: hepsi, kontrol edebilenler, yalnızca yönetici telefonları ya da hiçbiri (`remote_friends`).

## Telefonda iki süre birden: şu anki oyunlar için ve tüm ücretsiz paketlerle (3.7.2)

- **Yarı yol, ama dürüstçe:** Free Packages çalıştığı sürece telefondaki oynama süresi sayfası, Android ve iPhone’da aynı şekilde, her biri kendi yüzdesiyle iki süre gösterir: şu anki oyunlar bitene kadar ve Free Packages’in daha getireceği her şey de bitene kadar. Altında kaç paketin daha geleceği ve hepsinin ne zaman bitmesi beklendiği yazar. Tarayıcı sayfası da bunu gösterir.
- **Herkes için tek tahmin:** masaüstü uygulaması, telefonlar ve tarayıcı sayfası artık aynı sayılarla hesaplar. Şimdiye kadar telefonlar, Free Packages’in sürekli oyun eklediğini ve başarımların oynama süresinden yer aldığını bilmiyordu.

## Telefonla Steam girişi yeniden çalışıyor, sona ermeden önce uyarıyla (3.7.3)

- **Steam kendi gözleriyle görmek istiyor:** Steam uygulaması artık başka bir uygulamanın açtığı giriş bağlantısını kabul etmiyor, taramakta ısrar ediyor. Bu yüzden bilgisayar QR kodunu artık her şeyin önünde büyük gösteriyor, telefon uygulaması da Steam’in tarayıcısına götürüyor; Android ve iPhone’da aynı şekilde. Steam uygulaması ikinci bir cihazdaysa telefon kodu kendisi de gösterebilir.
- **Işıklar sönmeden önce uyarı:** giriş artık kendiliğinden yenilenemiyorsa, örneğin yeni bir Windows’tan sonra, bilgisayar ve telefon bunu giriş hâlâ geçerliyken, kalan saatlerle birlikte söyler. Şimdiye kadar bir gün sonra öylece duruyordu. İkisi de kapatılabilir.

## Oynama süresi kendi sayfasında bloklardan kurulur (3.1.7)

- **Uzun ayar listesi yerine bloklar:** neyin, ne kadar ve hangi sırayla çalışacağını artık doğrudan Oynama süresi sayfasında belirlersiniz. Bir plan art arda çalışan bloklardan oluşur, örneğin: önce ücretli oyunlar 36 ile 384 saat arasına, sonra tüm ücretsiz oyunlar 10 saate kadar. Birden çok plan saklayabilir ve aralarında geçiş yapabilirsiniz.
- **Android ve iPhone:** aynı bloklar uygulamanın Oynama süresi sayfasından açılır.

## Kart nöbetçisi (3.3.1)

- **Android ve iPhone'da da:** Kart sayfası PC'nin en son ne zaman baktığını, ne zaman yeniden bakacağını ve neyi beklediğini gösterir. Tüm ayarlar orada da var.

## Atölye modlarını izle ve sakla (3.5.9)

- **Android ve iPhone'da:** arama ve filtrelerle aynı liste, demoda da. Oradan yeni bir kontrol ya da kopyalama başlatabilirsin; dosyalar her zaman bilgisayarda kalır, klasörler asla gönderilmez.
- Telefonlar modları durumu ve boyutuyla görür, bu bilgisayarın klasörlerini asla görmez. Kopyalar her zaman bilgisayarda kalır. Gizli oyunlar gizli kalır.

## Oyunlarınla başlayan ve biten programlar (3.5.8)

- **Android ve iPhone'da:** hangi programların açık olduğunu ve en son ne olduğunu görürsün, demoda da; her birini etkinleştirip devre dışı bırakabilirsin. Telefon program ekleyemez ya da başlatamaz, dosya ve klasörleri asla görmez.
- Telefon programların adlarını, açık olup olmadıklarını ve son olanları görür, asla dosya ya da klasör görmez. Kontrol izni olan telefonlar bir programı açıp kapatabilir (ayar olarak), ekleyemez ve başlatamaz.

## Diğer mağazalardaki oyunların, Steam ile karşılaştırılmış (3.5.6)

- **Android ve iPhone'da:** aynı liste, arama ve süzgeçlerle, demoda da var. Klasörler asla gönderilmez, gizli oyunlar dışarıda kalır ve hangi telefonların göreceğine sen karar verirsin.
- Telefon adları, mağazaları, oyunun kurulu olup olmadığını, saatlerini ve Steam eşleşmesini alır. Asla klasör almaz. Gizli oyunlar dışarıda kalır.

## Her oyun için kendi notların, puanların ve durumun (3.5.5)

- **Android ve iPhone'da:** kanepeden okumak, yazmak, puanlamak ve sabitlemek, demoda da. Not bu arada bilgisayarda değiştirildiyse hiçbir şeyin üzerine yazılmaz, sana haber verilir. Telefon kopya saklamaz ve notları hangi telefonların göreceğine sen karar verirsin.
- Telefon yazdığın her şeyi, puanlarını, durumları ve saatlerini her zaman şifreli olarak alır. Hiçbirini saklamaz. Kontrol izni olan telefonlar yazabilir de. Gizli oyunlar dışarıda kalır.

## Steam Cloud'undaki kayıtları gör ve bilgisayarına kopyala (3.5.3)

- **Android ve iPhone'da:** arama ve filtreyle aynı liste, demoda da var, ayrıca bilgisayarın bir oyunu veya hepsini kopyalamasını sağlayan bir düğme. Kopyalar her zaman bilgisayara gider ve telefon dosya adlarını görmez.
- Telefonlar oyunları dosya sayısı ve boyutuyla görür, dosya adlarını veya içeriğini asla görmez. Kopyalar her zaman bilgisayara gider. Gizli oyunlar gönderilmez.

## Şu anda oyunlarını kaç kişi oynuyor (3.5.2)

- **Android ve iPhone'da:** arama ve filtreyle aynı liste, demoda da var. Gizli oyunlar dışarıda kalır.
- Telefon oyunlarının adlarını, kaç kişinin oynadığını ve kendi saatlerini alır. Gizli oyunlar dışarıda kalır.

## Tüm oyunlarının başlatma seçeneklerini gör, değiştir ve geri getir (3.5.0)

- **Android ve iPhone'da yalnızca okumak için:** bir başlatma seçeneği herhangi bir programı açabilir, bu yüzden hiçbir telefon onu değiştiremez. Bilgisayar, parolaları ve anahtarları göndermeden önce karartır.
- Yalnızca okumak için: bir başlatma seçeneği her programı çalıştırabilir, bu yüzden yalnızca bilgisayarda değiştirilir. Parolalar ve anahtarlar karartılır, gizli oyunlar gönderilmez.

## Oyunlarında hangi DLC'lerin eksik olduğunu ve kaça mal olduklarını gör (3.4.9)

- **Android ve iPhone'da da:** kitaplıktaki “Oyunlarının DLC'leri” sayfası aynı listeleri gösterir. Telefon bunların hiçbirini saklamaz.
- Telefon eksik DLC'lerin adlarını ve fiyatlarını, ayrıca her oyunda kaç DLC'n olduğunu alır. Gizli oyunlar gönderilmez.

## Hangi oyunlarının artık satın alınamadığını gör (3.4.7)

- **Android ve iPhone'da da:** kütüphanedeki “Artık satılmıyor” sayfası aynı listeyi gösterir. Telefon bunların hiçbirini kaydetmez.
- Telefon bu oyunların adlarını, ne zamandan beri olmadıklarını ve senin saatlerini alır; istersen istek listendekileri de. Gizli oyunlar gönderilmez.

## Steam'in indirmeleri bir bakışta (3.4.6)

- **Android ve iPhone'da da:** kütüphanedeki “Steam indirmeleri” sayfası aynısını gösterir. Kontrol yetkisi olan bir telefon idle'ın yol vermesini ya da devam etmesini sağlayabilir. Telefon bunların hiçbirini saklamaz.
- Telefon, Steam'in indirdiği ve indirmiş olduğu şeylerin adını ve boyutunu, hızı ve idle'ın yol verip vermediğini alır. Klasör yok. Kontrol izni olan bir telefon idle'a yol verdirebilir veya devam ettirebilir.

## Utanç yığınını eritmek (3.4.4)

- **Android ve iPhone'da da:** kütüphanedeki “Utanç yığını” sayfası aynı listeleri gösterir. Kontrol yetkisi olan bir telefon bir oyunun durumunu da ayarlayabilir. Telefon bunların hiçbirini saklamaz.
- Telefon oyunlarının adlarını durumlarıyla, kendi saatlerini, bitirme süresini ve en son ne zaman gerçekten oynadığını alır. Bir oyunun durumunu da ayarlayabilir.

## En nadir başarımların için bir kupa dolabı (3.4.3)

- **Android ve iPhone'da da:** kütüphanedeki “Kupa dolabı” sayfası aynı listeleri ve anahtarı gösterir. Telefon bunların hiçbirini saklamaz.
- Telefon en nadir başarımlarının adlarını oyunlarıyla, puanları ve toplamları alır. Gizlenen oyunlar dışarıda kalır.

## Gerçekten oynadıklarının günlüğü (3.4.1)

- **Android ve iPhone'da da:** kütüphanedeki “Oyun günlüğü” sayfası aynı listeleri gösterir. Telefon bunlardan hiçbirini saklamaz ve hiçbir şeyi silemez.
- Telefon, hangi oyunu ne zaman ve ne kadar oynadığını ve kütüphanenin gerçek saatlerini alır. Telefondan hiçbir şey değiştirilemez veya silinemez.

## Sürücü dolunca hangi oyunlar gidebilir (3.4.0)

- **Android ve iPhone'da da:** kitaplıktaki “Yer aç” sayfası her sürücüyü ve aynı listeyi gösterir. Bilgisayarı yönetebilen telefonlar bir oyunu koruyabilir. Telefondan hiçbir şey kaldırılamaz.
- Telefon her sürücünün kısa adını, boş alanı ve her oyun için adı, boyutu, kendi saatlerinizi, son oynamayı ve kayıt yedeğinin yaşını alır. Klasör yok. Telefondan hiçbir şey kaldırılamaz.

## Ekran görüntüleri kendiliğinden kendi klasörünüze gelir (3.3.8)

- **Android ve iPhone'da da:** kitaplıktaki “Ekran görüntüleri” sayfası her oyunun kaç resmi olduğunu ve kaçının kopyalandığını gösterir. PC'yi kontrol edebilen telefonlar yenilerini kopyalatabilir. Telefondaki küçük önizlemeler siz PC'de izin verene kadar kapalıdır, çünkü ekran görüntülerinde sohbetler veya adlar görünebilir.
- Bu telefonlara yalnızca oyun adları, sayılar, tarihler ve boyutlar gider. Kontrol edebilen bir telefon yeni resimleri kopyalatabilir de.
- Siz açana kadar kapalıdır, çünkü ekran görüntülerinde sohbetler veya adlar görünebilir. Yalnızca Steam'in yaklaşık 200 piksel genişliğindeki küçük önizlemesi, şifreli bağlantıyla ve ancak uygulamada bir oyunu açtığınızda gönderilir. Telefon bunu saklamaz.

## Steam denetimi, Steam bir şeyi değiştirince fark eder (3.3.7)

- **Android ve iPhone'da da:** Kitaplıktaki “Steam kontrolü” sayfası her satırı gösterir, ilgi isteyenler en üsttedir. Bilgisayarı yönetebilen telefonlar bir denetim başlatabilir. Hangi telefonların göreceğini bilgisayarda seçersin.
- Sayfa yalnızca hangi yanıtların beklendiği gibi olduğunu gösterir, içeriklerini asla göstermez.

## Steam seviyen ve yukarı çıkmanın en ucuz yolu (3.3.5)

- **Android ve iPhone'da da:** Kitaplıktaki “Steam seviyesi” sayfası seviyeyi, hedefi ve listeyi gösterir. Bilgisayarı yönetebilen telefonlar onun Steam'e yeniden sormasını ve daha ucuz set aramasını sağlayabilir. Hangi telefonların göreceğini bilgisayarda seçersin.
- Bu telefonlara seviyen, XP'n ve en ucuz yolun rozetleri gider. Kontrol edebilen bir telefon PC'nin Steam'e yeniden sormasını da sağlayabilir.

## Oyun kayıtları kendiliğinden yedeklenir (3.3.4)

- **Android ve iPhone'da da:** Kitaplıktaki “Kayıtlar” sayfası hangi oyunların yedeği olduğunu, tarihini ve boyutunu gösterir. Bilgisayarı yönetebilen telefonlar oradan yedek başlatabilir. Telefona hiçbir zaman dosya gitmez, geri yükleme yalnızca bilgisayarda yapılır.
- Bu telefonlara yalnızca oyunların adları ile yedeklerin tarihi ve boyutu gider, asla bir dosya gitmez. Kontrol edebilen bir telefon yedekleme de başlatabilir.

## İstek listen için istek fiyatları (3.3.3)

- **Android ve iPhone'da da:** Kütüphanedeki “İstek listesi ve indirim alarmı” sayfası fiyatları, en düşük fiyatları ve fırsatların bitişini arama ve filtrelerle gösterir. PC'yi yönetebilen telefonlar orada istek fiyatı belirleyebilir. Listeyi hangi telefonların göreceğini PC'de seçersin ve telefon hiçbir şey saklamaz.
- Liste, fiyatlar ve istekleriniz bu PC'den o telefonlara yalnızca şifreli hat üzerinden gider. Bir isteği yalnızca kontrol edebilen telefon değiştirebilir.

## Eksik kartları satın al (3.2.7)

- **Android ve iPhone'da da:** istatistiklerde ve kart sayfasında “Eksik kartları satın al”. Hesabı PC yapar, telefon Steam'in sayfasını kendi tarayıcısında açar; orada oturum açmış olman gerekir.
- Steam'de fiyatları kontrol edin ve oradaki düğmeye basın. Steam satın alma emirleri oluşturur ve Steam Cüzdanınızda yeterli bakiye gerekir. Aldığınız kartlar bir hafta satılamaz veya takas edilemez. Hâlâ açık satın alma emirleri burada sayılmaz.
- **Yalnızca ilk on değil, hepsi:** bilgisayar artık telefon açık olsun olmasın, uygun tüm setlerin fiyatlarını azar azar okuyor. Steam’e yeterince yavaş soruyor, bu yüzden uzun bir liste birkaç saat sürüyor. Yeniden başlatmadan sonra kaldığı yerden devam ediyor. (3.9.8)
- **Eski fiyat tarihiyle birlikte görünür kalıyor:** eskiden altı saat sonra kayboluyor ve yine “fiyat bilinmiyor” oluyordu. Sepet hâlâ asla eski fiyatlara göre doldurulmaz; bilgisayar önce Steam’e yeniden sorar. (3.9.8)
- **Ne kadar ilerlediğini görüyorsun:** bilgisayar ve telefon örneğin “507 setten 120’si” gibi gösteriyor ve bir fiyatın neden hâlâ eksik olduğunu söylüyor. (3.9.8)
- **Önce başlananı bitirmek:** liste artık yalnızca her setin sıradaki rozeti için eksik olanı gösteriyor, böylece set başına 22 kart bir avuca iniyor. Seçilen rozet seviyesine kadar olan hesap tek dokunuş uzakta. (4.0.1)
- **İstediğiniz gibi sıralayın:** en az eksik kart, en ucuz, en çok oynanan veya ada göre, artık telefonda da. (4.0.1)
- **Ne kazandırır:** sayfa, sonraki Steam seviyesi için kaç rozet ve yaklaşık ne kadar para gerektiğini ve tüm açık setlerin birlikte kaç XP verdiğini söyler. Tamamlanmış setler ve hâlâ ücretsiz düşebilecek kartlar ayrı sayılır. (4.0.1)

## Arkadaşlara görünmez (3.2.9)

- **Android ve iPhone'da da:** oynama süresi ve başarım sayfaları gizli olup olmadığını gösterir; “Beni şimdi göster” veya “Beni yeniden gizle” bunu bu oturum için değiştirir. Tüm ayarlar telefonda da var.
- Oyunlar çalışırken Steam sizi arkadaşlarınıza çevrimdışı gösterir. Sonra eski durumunuz geri gelir. Profiliniz değişmez: saatler ve son oynanan oyunlar, gizlilik ayarlarınızın izin verdiği kadar orada görünür kalır.

## Ödenen fiyatlar (3.3.0)

- **Android ve iPhone'da da:** Kütüphanedeki “Ödenen fiyatlar” sayfası toplamları, alışverişleri ve süreleri arama ve filtrelerle gösterir. PC'de başka bir şey seçmedikçe yalnızca yönetici telefonlar görür ve telefon hiçbir şey saklamaz.
- Ne aldığınız ve ne ödediğiniz bu PC'den o telefonlara yalnızca şifreli hat üzerinden gider. Ödeme bilgileri okunmaz ve gönderilmez.

## Tüm envanteri kendi hızında sat (3.2.5)

- **Android ve iPhone:** bilgisayar satış yaparken ana sayfa aynısını duraklatma, durdurma ve hız ile gösterir. Telefon asla satış başlatmaz ve onaylamaz.
- **Steam Guard yetişebilsin diye:** istersen belirli sayıda eşyadan sonra daha uzun bir mola, çok fazla ilan onaysızken bekleme ve sıra seçimi (listedeki gibi, önce en pahalı veya en ucuz, oyun oyun). Onaylamak yine sana kalır, Steam uygulamasında.

## Tek tek oyunları tüm listelerde gizleme (3.2.2)

- **Android ve iPhone:** bir oyuna, sonra “Oyunu gizle”ye dokunun. *Listeler* sayfası kaçının gizli olduğunu gösterir ve birini ya da hepsini geri getirir.
- **Çalışmaya devam eder:** gizli bir oyun yine saat kazanır ve toplamlarda yine sayılır. Hariç tutma listesinden farkı budur: o liste oyunu durdurur ama göstermeye devam eder.

## Android uygulaması: PC olmadan deneyin (2.9.0)

- **Demo:** Boş başlangıç sayfasındaki (ya da uygulama ayarlarının en altındaki) *Demoyu dene*, uydurma oyunlarla uydurma bir PC açar. Her sayfa açılıp kullanılabilir, hiçbir şey gönderilmez. iPhone uygulamasında bu bir süredir var.
- **Uygulamanın ne yaptığı tek yerde:** Uygulama ayarlarının en altında artık uygulamanın ne işe yaradığı, Steam kurallarının ne dediği, gizlilik politikası ve kaynak kodu var.
- **Google Play'e hazır:** Her sürüm artık mağaza dosyasını da içeriyor (`Google-Play.aab`). İçindeki uygulamanın kendi güncelleyicisi yoktur, çünkü orada bunu Google Play yapar. GitHub'daki uygulama kendini güncellemeye devam eder.
- **Demoda yalnızca demoyu görürsün:** demo açıkken bildirimler, kalıcı mesaj, kutucuk ve widget'lar yalnızca uydurma bilgisayarla ilgilidir. Gerçek bilgisayarın çalışmaya devam eder, ama telefon onun hakkında bir şey bildirmez. Demodan çıkınca kendiliğinden geri gelir ve demoda geçen süre kesinti sayılmaz. Demoyu açık bırakıp telefonu kenara koyarsan bilgisayarın yaklaşık bir saat sonra yeniden haber verir. (2.9.9)
- **Android: “Canlı ilerleme” hemen kapanır:** durum çubuğundaki ilerleme, kapattıktan sonra dört dakikaya kadar kalıyordu, çünkü telefon hâlâ bilgisayarın yanıtını bekliyordu. Artık hemen kayboluyor ve bildirimleri kapatıp açsan da geri gelmiyor. Küçük sessiz mesaj “Hemen haber ver” seçeneğine aittir; hat açık olduğu sürece Android bunu zorunlu tutar. (2.9.9)

## Telefonları yönet: her telefonun kendi anahtarı ve yetkileri var (2.5.7)

- **Her telefon ayrı ayrı:** *Ayarlar → Telefon kumandası* eşleştirilmiş tüm telefonları adı, cihazı, en son ne zaman ve hangi yoldan görüldüğüyle listeler. Her biri tek başına yeniden adlandırılabilir ve çıkarılabilir; diğerleri eşleştirilmiş kalır.
- **Yetkiler:** Her telefon için Yalnızca bakma, Kumanda veya Yönetici. Diğerlerini yalnızca yönetici telefon yönetebilir. Bilgisayar yetkileri her istekte denetler; uygulama yalnızca izin verilmeyeni gizler.
- **Çıkarılan dışarıdadır, yolda da:** Her telefonun artık bilgisayar ve Cloudflare posta kutusu için kendi anahtarı var. Şimdiye kadar yeni bir kod, posta kutusunu eski telefonlara kapatmıyordu. Bilgisayar eski bir posta kutusunu bir kez daha kurmanı ister; telefonlar bunu fark etmez.
- **Yeniden eşleştirme yok:** Zaten eşleştirilmiş telefonlar çalışmaya devam eder ve yeni uygulamayla anahtarlarını kendileri alır. Çıkarılan bir telefon bunu nazikçe söyler ve yeniden eşleştirmeyi önerir.
- **Pencere olmadan da:** `steam-idle phones` aynısını komut satırında, yönetici telefon ise uygulamada yapar.

## Programın ayarları telefonda (2.9.8)

- **PC programının neredeyse her anahtarı, sayısı ve seçimi artık telefonda:** *Ayarlar → Program ayarları* altında, penceredekiyle aynı sayfalarla. Değiştirdiğiniz şey PC’de hemen geçerli olur, evde de yolda da.
- **Kaydırmak yerine arayın:** tek arama tüm sayfaları tarar. Her ayar ne yaptığını ve neyin önerildiğini söyler, bir dokunuş öneriyi geri getirir.
- **Kimin yapabileceğine siz karar verirsiniz:** salt okunur telefonlar yalnızca bakar. *“Kumanda” hakkı olan telefonlar programın ayarlarını değiştirebilir* kapatılabilir. Erişim, oturum açma ve diğer hizmetlerle ilgili sayfalar her zaman yönetici telefonu ister.
- **Şimdilik yalnızca PC’de:** tablolar, oturum açma, düğmeler, görünüm ve sizi dışarıda bırakabilecek birkaç şey. Parolalar ve anahtarlar asla taşınmaz, telefon yalnızca birinin kayıtlı olup olmadığını görür. Kalanı adım adım gelecek.

## Bu cihazın adı (2.7.3)

- **Adsız “iPhone” dönemi bitti:** bilgisayar artık tam modeli kendiliğinden gösterir, örneğin “iPhone 17 Pro”. Zaten eşleştirilmiş telefonlar bunu bilgisayara bir sonraki ulaşmalarında bildirir, yeniden eşleştirme gerekmez.
- **iPhone ayarlarındaki ad:** Apple bunu uygulamalardan gizler. Kestirmeler uygulaması adı okuyup aktarabilir: telefon uygulamasındaki *Ayarlar → Bu cihazın adı* dört adımı gösterir. Bir otomasyonla ad kendiliğinden güncel kalır.
- **Ya da kendi seçtiğiniz bir ad:** aynı yerde bir ad yazabilir veya her zaman modeli gösterebilirsiniz. Bilgisayarda verilen ad önceliklidir.

### Android telefonlar modelini gösteriyor (2.8.7)

- **“SM-S928B” yerine “Galaxy S24 Ultra”:** telefon listesinde bir Android telefon artık kendiliğinden satıldığı model adıyla görünür. Uygulama bunun için Google'ın herkese açık listesinden 12.000'den fazla telefon ve tablet içerir, internette hiçbir şey aranmaz.
- **Karar sizin:** *Uygulama ayarları → Bu cihazın adı* modeli (önerilir), Android ayarlarındaki adı ya da kendi adınızı sunar. Bilgisayarda verilen ad önceliklidir.
- **İsterseniz üreticiyle:** yeni bir anahtar “Pixel 8” adını “Google Pixel 8”, “iPhone 17 Pro” adını “Apple iPhone 17 Pro” yapar. Android'de ve iPhone'da vardır, başlangıçta kapalıdır.
- **Yeniden eşleştirme yok:** eşleştirilmiş telefonlar bilgisayara bir sonraki ulaştıklarında bunu bildirir. Artık yeni bir adı ya da yeni bir Android sürümünü de bildirirler.
- **iPhone: üretici anahtarı göz önünde:** “Modelden önce üreticiyi göster” artık yalnızca “Bu cihazın adı” arkasında değil, doğrudan *Uygulama ayarları* içinde. Telefonun kendi adı varsa anahtar şu anda bir şey değiştirmediğini söyler. Android de bunu söyler. (2.9.3)

## PC ile telefonlar arasında uçtan uca şifreli mesajlaşma (2.5.8)

- **Birbirinize yazın:** Yeni *Mesajlaşma* sayfası PC'den telefona ve telefondan PC'ye mesaj gönderir. Birden fazla telefon varsa tekli sohbetler ve gruplar olur, telefondan telefona da. Evde Wi-Fi ile, dışarıda kendi Cloudflare posta kutunuz üzerinden.
- **Uçtan uca şifreli:** Gönderen cihaz her mesajı mühürler ve yalnızca alıcılar açabilir. Ne Cloudflare ne de iki telefon arasında ortadaki PC okuyabilir. Eski anahtarlar düzenli olarak atılır ve oturumu kapatılan telefon yeni mesaj almaz.
- **Çok gizli:** Mesajları biri dokunana kadar örtün, okunduktan sonra kendilerini yok etmelerini sağlayın, 60 haneli güvenlik numarasını karşılaştırın veya her şeyi tek düğmeyle yok edin.
- **Siz karar verirsiniz:** Bir bildirimin ne kadarını ele verdiği, okuduğunuzu başkalarının görüp görmediği, mesajların ne kadar kaldığı ve anahtarların ne sıklıkla değiştiği. Uygulamadaki “Neler korunuyor” neyin güvenli olup neyin olmadığını söyler.

**Neler korunuyor**

- Her mesaj gönderen cihazda mühürlenir ve yalnızca alıcıda açılır (X25519 ve AES-256 ile HPKE, Ed25519 imzalı). Ne Cloudflare ne de iki telefonun arasındaki PC okuyabilir.
- PC kimin kime ne zaman ve yaklaşık ne kadar yazdığını görür. Cloudflare yalnızca bir şeyin geçtiğini görür.
- Mektup anahtarları düzenli olarak değiştirilir ve atılır. Bugün kaydedilen şey birkaç hafta sonra çalınmış bir cihazla bile açılamaz.
- Korunmayan: kilidi açık ya da virüslü bir cihaz, ekran görüntüleri, omzunuzun üstünden bakanlar. Güvenlik numarasını karşılaştırana kadar ilk anahtara güvenilir. Geleceğin kuantum bilgisayarları kaydedilmiş mektupları açabilir.
- Tüm cihazlarda aynı ayarlar kullanıldığında katılan cihazlar ayarlarını birbirine, her mesaj gibi mühürlü olarak bildirir. Cihazın kendisinde onay verilmeden hiçbiri katılmaz. Katılan bir cihaz diğerlerinin ayarlarını da değiştirebilir, örneğin eski mesajların ne zaman silineceğini.
- Bu mesajlaşmayı dışarıdan hiçbir uzman incelemedi. Gerçek fırlatma kodları için lütfen kırmızı telefonu kullanmaya devam edin.

**Mesajlaşma: tüm cihazlarda aynı ayarlar (2.9.5)**

- **Tek anahtar, bütün cihazlar aynı fikirde:** mesajlaşma ayarlarında “Tüm cihazlarda aynı ayarlar” seçeneğini aç. Bir cihazda bir şeyi değiştirdiğinde, örneğin mesajların ne kadar kalacağını, bilgisayarda ve katılan her telefonda da değişir; ikili sohbetlerde de gruplarda da.
- **Bir kez sorulur, bir daha asla:** diğer her cihaz soruyu bir kez gösterir ve sen evet demeden orada hiçbir şey değişmez. Sonrası kendiliğinden yürür, dışarıdayken de. Kapalı kalan bir cihaz yeniden çevrimiçi olduğunda her şeyi yakalar.
- **Gruplar da:** bir grubun adını ve üyelerini yalnızca onu kuran cihazdan değil, katılan her cihazdan değiştirebilirsin.
- **Neyin paylaşılacağına sen karar verirsin:** “Bu cihazın diğerleriyle paylaştıkları” altında her cihaz bazı ayarları kendine saklayabilir ya da istediği an ayrılabilir. Ayarlar her mesaj gibi mühürlü yolculuk eder. Bütün cihazlarda bu sürüm gerekir.

**Yalnızca mesajlaşmada değil, tüm cihazlarda aynı ayarlar (2.9.7)**

- **Bir kez değiştir, her yerde geçerli olsun:** “Tüm cihazlarda aynı ayarlar” artık bilgisayarın ve telefonların ayarlarında kendi sayfasına sahip. Mesajlaşmanın yanında hangi konularda bildirim alacağın, günlük, ping, değişiklik geçmişi, güncellemeler, bilgisayara giden yol ve daha fazlası da dahil. Bilgisayar, telefonlarla ortak olan ayarlarıyla katılır.
- **Her cihazda kalanlar:** görünüm, renkler, yazı boyutu, oturumlar, anahtarlar ve klasörler hiçbir zaman paylaşılmaz. “Diğer ayarlardan paylaşılanlar” altında her cihaz bütün konuları da dışarıda bırakabilir.
- **Zaten açık mıydı?** O zaman her cihaz diğer ayarların da katılıp katılamayacağını bir kez daha sorar. Sen evet diyene kadar yalnızca mesajlaşma paylaşılır. Bütün cihazlarda bu sürüm gerekir.

## Liquid Glass'lı iPhone uygulaması (1.4.2)

- 1.4.2'ten beri iPhone uygulaması yerel (SwiftUI). **iOS 26**'da Apple'ın *Liquid Glass*'ı ile, iOS 17–18'de buzlu camla görünür. `…-iOS-unsigned.ipa` dosyasını önceki gibi Sideloadly ile kurun – eşleşmiş PC'leriniz kalır.
- **Ayarlar → Tasarım** görünümü (otomatik, Liquid Glass, buzlu cam, düz kartlar), şeffaf ya da normal camı, vurgu rengini, arka planı (kutup ışığı, geçiş, oyun kapağı, düz), koyu/açık modu ve titreşimi seçer. **Gelişmiş** köşe yarıçapını, boşluğu, birleşmeyi, sekme ve durum çubuğunu (iOS 26), kapakları, halka ya da çubuğu, yenilemeyi, günlük boyutunu ve *durdurmadan önce sor*u açar. Önerilen değerler işaretlidir.
- Simge ana ekrana uyar: açık, koyu, renklendirilmiş ve iOS 26'da şeffaf ya da renkli cam. iOS 17'den eski iPhone'lar klasik Flutter sürümünü kullanabilir (All-Files ZIP'indeki `…-iOS-Flutter-classic.ipa`, v2.4.9 sürümünde, sonuncusu).

## Tüm ayrıntılar ve yeni tasarımla iPhone uygulaması (2.0.5)

- **Her kart açılıyor:** Oynama süresi, başarımlar, Free Packages, kütüphane, toplam saat, tuzak teli ve Steam etkinliklerinin artık kendi sayfaları var. Her oyunun da: fiyat, bitirme süresi, ProtonDB ve başarımlar. Gizli olanlar siz dokunana kadar kapalı kalır. Android uygulamasında da aynı sayfalar var.
- **iOS 27 için yeni görünüm:** Kapaklar hedefe kadar alttan renkle dolar, büyük sayılar neler olduğunu bir bakışta gösterir, kartlar ve düğmeler Liquid Glass'tır. iOS 17'den itibaren eski iPhone'lar buzlu cam alır.
- **Uygulamanın dışında da:** Kilit ekranında ve Dynamic Island'da canlı etkinlik, araç takımları, Denetim Merkezi'nde düğmeler, Siri ve Kestirmeler, titreşim. Hepsi ayarlardan kapatılabilir veya değiştirilebilir.
- **Dürüst olmak gerekirse:** Sideloadly ile kurulunca araç takımları muhtemelen sayılar yerine yalnızca bir ipucu gösterecek, çünkü imzasız dosyada Apple'ın ortak klasör izni yok. Ekler şimdiye kadar yalnızca Apple'ın simülatöründe çalıştı, gerçek bir iPhone'da değil.

## iPhone uygulaması: ad, demo ve AltStore (2.0.6)

- **iPhone'da yeni ad:** uygulamanın adı artık *Idle Remote*. Valve'ın resmî bir ürünü değildir. PC programı ve Android uygulaması adlarını korur, eşleştirilmiş PC'leriniz kalır.
- **PC olmadan deneyin:** başlangıç ekranındaki veya *Hakkında* bölümündeki demo, tüm sayfaları uydurma bir PC ve oyunlarla açar. Bir şerit bunu belirtir, Steam'e hiçbir şey gitmez ve bir saniye bir dakika sayılır.
- **TestFlight ve AltStore PAL hazırlandı ama henüz açık değil.** Ücretli bir Apple hesabı ve her sürümün Apple tarafından denetlenmesi gerekir. O zamana kadar önceki gibi Sideloadly ile kurun. AltStore PAL yalnızca AB, Japonya ve Brezilya'da vardır.

## Bildirimler – doğrudan telefon uygulamasından (2.3.7)

- **Android: anında, ikinci uygulama olmadan:** Telefon uygulaması PC ile kendi hattını açık tutar; evde doğrudan, dışarıda kendi posta kutunuz üzerinden. Android bunun için gizleyebileceğiniz küçük sessiz bir bildirim gösterir. Neyin bildirileceğini siz seçersiniz.
- **iPhone: hazırlandı, henüz bitmedi:** Gerçek anlık bildirim için ücretli bir Apple geliştirici hesabı ve kendi Cloudflare posta kutunuzda bir anahtar gerekir. O zamana kadar uygulamanın ne zaman bakabileceğine iOS karar verir, bu yüzden bir bildirim geç gelebilir.
- **Test düğmesi:** PC'de ve telefon uygulamasında. ntfy uygulaması başka bir yol olarak kalır, ama artık gerekli değildir.
- **Posta kutusunu kullanıyorsanız:** PC'de bir kez daha kurun; bildirimler dışarıda da anında gelir. Telefonlar eşleşmiş kalır.

**Telefon uygulaması yeni sürümleri bildiriyor (4.0.2)**

- **Yeni bir sürüm çıktığında telefonunuz haber verir:** bildirim sürümü belirtir ve neyin yeni olduğunu uygulamanın dilinde tek satırda söyler. Dokununca değişiklik listesi açılır.
- **Yeni bir bildirim seli yok:** ilk sürüm hemen bildirilir, sonraki altı saat içinde gelen her şey tek bir bildirimde toplanır. Günde bir kez, her biri ayrı ayrı ya da hiç de olabilir.
- **Android ve iPhone:** iki uygulama da bunu yapar. Apple'ın push hizmeti olmadan bir iPhone'un ne zaman bakabileceğine iOS karar verir, bu yüzden bildirim orada saatler sonra gelebilir. Uygulama bunu anahtarın yanında söyler.
- **Sürümü bilgisayarınız bulur:** masaüstü uygulaması, kendisi az önce güncellenmiş olsa bile, dosyalar hazır olur olmaz sürümü iletir. Bunun için orada güncelleme aramasının açık olması gerekir.

**Bildirimler: 29 yerine tek ileti ve daha derli toplu ayarlar (2.9.6)**

- **29 yerine tek ileti:** yeni ücretsiz paketler ve biten oyunlar toplanır ve birlikte gelir; örneğin “29 yeni ücretsiz paket 💸”, altında da ilk adlar. Programın ortaya çıkar çıkmaz kendiliğinden eklediği paketler artık sayılıyor.
- **Önce ne, sonra ne zaman:** telefon uygulamasının bildirim sayfası artık sırayla neyi duymak istediğini ve ne zaman istediğini sorar: ortalık sakinleşince, sabit aralıklarla, günde bir kez ya da hemen. “Ne zaman” bu PC’nin bütün telefonları için geçerlidir ve hem telefonda hem PC’de değiştirilebilir.
- **Spam sevenler için:** her paket için ayrı ileti hâlâ var: “Hemen, her biri ayrı (çok sayıda ileti)”. Yalnızca artık varsayılan değil.
- **ntfy arka plana geçti:** ek uygulama katlandı ve daha iyi açıklandı. Android’de kimsenin ona ihtiyacı yok, telefon uygulaması kendisi bildirir. Yalnızca iPhone’da, iletilerin hemen gelmesi gerekiyorsa işe yarar.

## Telefona anlık bildirim (1.8.8)

Telefon uygulaması kapalıyken veya dışarıdayken de ulaşır. İletileri ücretsiz ntfy uygulaması gösterir. İletiler onun sunucusundan geçer; sunucu bunları okuyabilir ve bu bilgisayarın internet adresini görür.

1. Telefona ücretsiz ntfy uygulamasını kurun (App Store veya Google Play).
2. Orada + simgesine dokunup aşağıdaki kanal adını girin.
3. Bir deneme gönderin.

- **Nasıl çalışır:** Apple, Sideloadly ile kurulan uygulamalara anlık bildirim izni vermez; bu yüzden mesajları ücretsiz *ntfy* uygulaması (iPhone ve Android) alır. Açın, özel kanalı ntfy'ye bir kez girin, bir deneme gönderin.
- **PC sustuğunda alarm:** PC donarsa ya da elektriği veya interneti kesilirse telefon 30 dakika sonra uyarır (ayarlanabilir). Alarm sunucuda hazır bekler, PC çalıştığı sürece onu hep ileri atar.
- **Telefondan da:** telefon uygulamalarında bildirimleri açan, kanalı gösterip kopyalayan ve deneme gönderen yeni bir bölüm var.
- **Karar sizin:** mesajlar ntfy sunucusundan geçtiği için varsayılan olarak kapalıdır. Nelerin bildirileceği, sessiz saatler, toplama, önem, günlük sınır, kendi sunucunuz ve daha fazlası ayarlanabilir, penceresiz sunucu modunda da.
- ntfy.sh, internet adresi ve gün başına sınırlı sayıda iletiye izin verir. VPN arkasında bunu yabancılarla paylaşırsınız. Ücretsiz bir ntfy hesabı ve anahtarıyla kendi hakkınız olur.

## Günaydın raporu (1.9.6)

Her sabah kısa bir mesaj: son rapordan beri eklenen saatler, yeni ücretsiz oyunlar, başarımlar ve hatalar. Yabancı bir push sunucusundan geçenler, orada oyun adlarına izin vermediğin sürece yalnızca sayı içerir.

- **Her sabah telefonunda:** son rapordan beri kaç saat eklendiği ve hangi oyunlarda, yeni ücretsiz oyunlar, başarımlar, hatalar ve şu anda ne çalıştığı. Rapor telefon uygulamasına gelir; push mesajları açıksa ntfy üzerinden de gelir.
- **Hiçbir şey iki kez sayılmaz:** program kütüphanenin bir görüntüsünü hatırlar ve ertesi sabah karşılaştırır. Aradaki durdurmalar, duraklatmalar ve güncellemeler hiçbir şeyi değiştirmez.
- **Evinden çok az şey çıkar:** ntfy sunucusundan geçenler yalnızca sayı içerir. Oyun adları oraya yalnızca sen açarsan gider.
- **Sen karar verirsin:** saat ve günler, içerik, kaç ad, PC kapalıysa ne kadar geç gelebileceği, hiçbir şey olmadıysa mesaj gelmemesi. Bir düğme raporu istediğin an gösterir.

## Telefonla Steam girişi (2.0.3)

Free Packages yeni bir giriş istediğinde telefon uygulamasında tek dokunuş bunu başlatır. Bilgisayar bir QR kodu gösterir, resmi Steam uygulamasıyla tarar ve orada onaylarsınız. Bu programdan hiçbir parola geçmez. Şifreli telefon kumandası gerekir.

- **Telefonda başlat, bilgisayarda tara:** Steam girişinin süresi dolduğunda telefon uygulaması hangi bilgisayarın istediğini gösterir. Tek dokunuşla o bilgisayar bir QR kodu gösterir, resmi Steam uygulamasında tarayıp onaylarsınız ve Free Packages kaldığı yerden devam eder.
- **Parolanız Steam'de kalır:** Bu programdan asla geçmez. Bağlantı telefona yalnızca şifreli bağlantıyla gider, asla ntfy üzerinden veya günlüğe gitmez. Yalnızca az önce kendiniz dokunduysanız onaylayın.
- **Kendini yeniler:** Bilgisayar onaylanan girişi AES-256 ile şifreli saklar ve tarayıcı olmadan yeniler. Bu kapatılabilir. Telefona bildirim, bekleme süresi ve Steam'in gösterdiği ad da ayarlanabilir.
- **Dürüst olmak gerekirse:** Steam'den bağlantı alma gerçekten test edildi. Onaydan sonraki her şey şimdiye kadar yalnızca taklit bir Steam ile test edildi.

## Steam Deck (1.9.2)

[Decky Loader](https://decky.xyz/) için bir eklenti, idle durumunu Oyun Modunda gösterir. Deck yalnızca bakar ve komut verir; idle hâlâ bilgisayarda çalışır.

1. **Decky'yi edin:** henüz yoksa Decky Loader'ı Masaüstü Modunda kur.
2. **Eklentiyi indir:** yine Masaüstü Modunda, sürümden `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` dosyasını indir. Arşivi açma.
3. **Kur:** Oyun Moduna dön, **…** düğmesi → Decky (fiş simgesi) → dişli. Genel ayarlarda geliştirici modunu aç, sonra *Developer → Install Plugin from ZIP File → Browse*.
4. **Eşleştir:** bilgisayarda telefon kumandasını aç. Eklentide *Ev ağında ara* seçeneğini kullan ya da adresi yaz, parmak izini bilgisayardakiyle karşılaştır ve 8 karakterlik kodu yaz.

- **Gösterir:** ilerleme ve kalan süreyle oynama süresi, başarımlar ve ücretsiz paketler, çalışan oyunlar ve duraklatma nedeni. Simgedeki nokta her şeyi bir bakışta anlatır: yeşil = çalışıyor, sarı = bekliyor, gri = kapalı, kırmızı = bilgisayara ulaşılamıyor.
- **Bildirimler:** hedefe ulaşıldı, her şey bitti, paketler eklendi, durduruldu; fazlası *Ayarlar*'da, diğer seçenekler *Gelişmiş* altında.
- **Güvenlik:** telefon uygulamasıyla aynı şifreleme, sertifika denetimi ve tek kullanımlık kodlar. Eşleştirme, Deck'te yalnızca Deck kullanıcısının okuyabildiği bir dosyada durur; dosyanın kendisi şifreli değildir. Bilgisayarda *Yeni kod* ya da yeni bir parola, kaybolan Deck'i dışarıda bırakır.
- **Güncellemeler:** Decky, ZIP'ten kurulan eklentileri kendiliğinden güncellemez. Yeni ZIP'i aynı şekilde kur; eşleştirme kalır.
- **Dürüstçe:** şimdiye kadar gerçek bir Steam Deck olmadan test edildi. Kontrolcüyle kullanım, ekran klavyesi ve uyku modu sürpriz çıkması en olası yerlerdir.

## Yolda

### Dışarıdayken telefon kumandası (VPN olmadan) (2.1.6)

Bu bilgisayara her yerden ulaşın. Telefon ve bilgisayar, kendi ücretsiz Cloudflare hesabınızdaki bir posta kutusunda buluşur. Cloudflare yalnızca mühürlü mektuplar taşır: şifrelidirler ve anahtar yalnızca bu bilgisayarda ve eşleştirilmiş telefonlarınızdadır.

1. Cloudflare'de ücretsiz bir hesap açın (ya da mevcut hesabınızı kullanın).
2. Belirteç sayfasını açın. Her şey zaten doldurulmuştur: "Continue to summary", ardından "Create Token" ve kopyalayın.
3. Buraya yapıştırıp kurun. Program belirteci bir kez kullanır ve saklamaz.
4. Ardından telefonunuzu QR koduyla eşleştirin. Ev ve dışarısı için bir kez yeterlidir.

- **Bilgisayarına her yerden ulaş:** telefon ve bilgisayar, kendi ücretsiz Cloudflare hesabındaki küçük bir posta kutusunda buluşur. Ayarlarda, telefon kumandası grubunda birkaç tıklamayla bir kez kurulur. Uygulamalar, evde bir sonraki açılışta yolu kendiliğinden öğrenir; yeni QR kodu gerekmez. Evdeyken bilgisayarla yine doğrudan konuşurlar.
- **Kimse okuyamaz:** her mesaj, bilgisayardan veya telefondan çıkmadan önce AES-256 ile mühürlenir. Cloudflare yalnızca kapalı zarflar taşır. Yönlendiricinde port açılmaz ve dışarıdayken telefonun kumanda edip edemeyeceğine, Steam'e giriş yapıp günlüğü görüp göremeyeceğine ya da yalnızca bakacağına sen karar verirsin.
- **Gerçek bir iPhone ile denendi:** Cloudflare yolu mobil veride çalışıyor, bilgisayar ve telefonun her biri kendi VPN'indeyken bile (Proton VPN). VPN her iki cihazda da açık kalabilir.
- **İki yerine tek kart:** evdeki Wi-Fi ile dışarıdaki Cloudflare artık bir arada ve açıklamalar daha basit. Posta kutusu kurulduktan sonra kurulum adımları kaybolur.
- **Adres kalıcı:** program QR kodundaki adresi hatırlar. Başka bir adres ancak siz onaylayınca geçerli olur. Zaten eşleştirilmiş telefonlar etkilenmez.
- **Şu anda hangi yol kullanılıyor?** Kart, telefonun Wi-Fi, Tailscale veya Cloudflare üzerinden bağlı olup olmadığını ya da en son ne zaman bağlandığını gösterir. Üç PC penceresinde de.
- Normalde bunu olduğu gibi bırakırsınız. Başka bir adres yalnızca Tailscale veya ikinci bir ağ için gerekir ve program değiştirmeden önce sorar. Cloudflare listede yoktur, çünkü telefon o yolu kendiliğinden bulur. (2.2.3)

### Telefonu her yerden eşleştir (2.7.2)

- **Ev ağı gerekmez:** *Ayarlar → Telefon kumandası → Evde ve dışarıda* bir QR kodu gösterir. Uygulamayla tarayın: mobil veriyle, başka bir Wi-Fi ağında veya VPN açıkken. Şimdiye kadar telefonun bir kez aynı Wi-Fi ağında olması gerekiyordu.
- **Maymuncuk değil, davetiye:** QR kodu 10 dakika boyunca bir telefonu içeri alır ve başka hiçbir işe yaramaz. İki sayı da ayarlanabilir. Ortak eşleştirme kodu içinde yoktur. Telefon hemen kendi anahtarını alır; ona diğerleri gibi yetki verebilir ve oturumunu kapatabilirsiniz.
- **VPN adıyla söyleniyor:** bilgisayar yanıt vermiyorsa ve VPN açıksa uygulama artık yalnızca “ulaşılamıyor” demek yerine bunu söyler ve neyin işe yarayacağını açıklar.
- **Gereken:** kendi Cloudflare hesabınızdaki posta kutusu. Sizinki çok eskiyse ve bir kez daha kurulması gerekiyorsa bilgisayar bunu söyler.

### Bir telefon başka bir telefonu eşleyebilir (2.8.8)

- **PC başında kimsenin olması gerekmez:** yönetici olan bir telefon *Telefonları yönet → Başka bir telefon eşleştir* altında bir QR kodu gösterir. Diğer telefon onu tarar ya da ona bağlantı olarak gönderirsin. Kendi Cloudflare posta kutun üzerinden her yerden çalışır.
- **Yeni telefonun ne yapabileceğine sen karar verirsin:** yalnızca bakmak mı yönetmek mi, QR kodunun ne kadar geçerli olduğu ve kaç telefonu içeri aldığı. Kimseyi yönetici yapmaz; bunu sonra listeden yaparsın. Davet eden telefon yönetici haklarını kaybederse QR kodu hemen geçersiz olur.
- **Gerekenler:** PC’de ve yönetici telefonda bu sürüm, ayrıca posta kutusu. Yeni telefonda 2.7.2 veya daha yeni bir sürüm gerekir.

### Telefon listesi: Android güvenlik güncellemesi ne kadar eski? (2.9.4)

- **Bir Android telefonun gerçek yaşı:** Pixel, büyük güncellemelerden sonra bile yalnızca “Android 17” der. Bilgisayardaki eşleştirilmiş telefonlar listesi artık güvenlik güncellemesinin tarihini de gösteriyor. Telefon uygulaması bunu yalnızca sizin bilgisayarınıza, her güncellemeden sonra yeniden gönderir.
- **Geride kalanlar göze çarpar:** güncelleme 90 günden eskiyse bir ⚠ görünür. Gün sayısını ayarlayabilir (“Bu kadar günden eski güvenlik güncellemelerini işaretle”) veya tarihi kapatabilirsiniz (“Android telefonlarda güvenlik güncellemesinin tarihini göster”); ikisi de uzaktan kumanda ayarlarının gelişmiş bölümünde. Telefondaki uygulamanın da bu sürüme ihtiyacı var.

### Diğer yol: Tailscale (VPN)

PC ve telefona [Tailscale](https://tailscale.com/) kurun ve *Tailscale* işaretli adresi (100.x.x.x) kullanın. Modeminizde port açmayın.

**Proton VPN ve benzerleri burada işe yaramaz:** telefonu kendi cihazlarınıza değil internete götürürler ve Android aynı anda yalnızca bir VPN çalıştırır. Tailscale (kişisel kullanım için ücretsiz) kendi cihazlarınızı doğrudan ve şifreli bağlar.

Geliştiriciler: API [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md) içinde açıklanmıştır.

## Toplam oyun süren bir hedefe ulaşınca küçük bir kutlama, PC'de ve telefonda (3.0.7)

- **20.000 saat yalnızca bir kez olur:** toplam oyun süren bir hedefe ulaşınca PC ve telefon uygulaması haber verir. Her hedef, yeniden başlatmadan sonra bile tam bir kez kutlanır. Hedefi bu güncellemeden en fazla 7 gün önce geçtiysen kutlama sonradan yapılır.
- **Rahatsız etmez:** “Resmi göster” düğmesi olan küçük bir bildirim, o kadar. Sen oynarken bekler, geceleri de sabaha kadar bekler.
- **Paylaşılacak bir resim:** saatlerin, aralıksız gün sayısı, tarih ve oyun sayısı; geniş, kare veya dikey. PC'de kaydeder ya da kopyalarsın, telefonda paylaşırsın. O zamana kadar cihazında kalır. Ulaşılan tüm hedefler *Ulaşılan hedefler* altında durur.
