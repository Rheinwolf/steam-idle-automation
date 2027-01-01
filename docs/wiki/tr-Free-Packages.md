# Free Packages 🎁

Steam düzenli olarak oyunları, DLC'leri ve araçları ücretsiz verir ("ücretsiz lisanslar"). Program bunları bulur ve hesabınıza ekler – mağazada dolaşıp her ücretsiz numuneyi toplayan bir koleksiyoncu gibi.

## Oturum açma

Almak için Steam mağazası oturumu gerekir (çerezler `sessionid` + `steamLoginSecure`).

1. Sekme 🎁 → **🌐 Steam Girişi**. Küçük bir tarayıcı penceresi (Edge/Chrome/Brave) açılır.
2. Her zamanki gibi giriş yapın (Steam Guard dahil). Pencere kendiliğinden kapanır.
3. Çerezler `config.json` içinde, her sistemde AES-256-GCM ile şifrelenmiş olarak saklanır (1.3.6'dan beri; önce Windows bunları Kimlik Bilgileri Yöneticisi'nde tutuyordu), asla düz metin olarak değil. *Beni hatırla* onları arka planda her 24 saatte yeniler.
4. **1.2.7'dan beri** giriş güncellemelerden ve yeniden başlatmalardan sonra da kalır: program çerezsiz başlarsa onları arka planda mini tarayıcıdan okur (kendi Steam girişini saklar). Pencereyi kapatmak *iptal* sayılır.
5. **Zamanında yenilenir:** Steam girişinin süresi dolmadan en fazla üç saat önce program, Free Packages'ı kesmeden arka planda yenisini alır. Bunun için giriş yaparken bir kez *Beni hatırla* seçeneğini işaretleyin. Küçük tarayıcı penceresi artık düzgün kapatılıyor, böylece giriş gerçekten korunuyor. **Yalnızca Free Packages bekler:** yine de yeniden giriş yapmanız gerekirse oyun süresi ve başarımlar devam eder. Girişten sonra Free Packages aynı paketten sürer. Artık hiçbir mesaj programın tamamını durdurmuyor. (2.0.0)

## Arama ve filtreler

- Türler: oyunlar, demolar (varsayılan kapalı), DLC, yazılım, film müzikleri, modlar.
- Yalnızca başarımlı (açık), yalnızca koleksiyon kartlı, arama terimi.
- **Yalnızca çekilişler** (`free_only_promos`): yalnızca süreli -%100 teklifler, free-to-play yok.
- **Yalnızca istek listesi**, yok sayılan uygulamaları atla, sahip olduklarını atla.
- **SteamDB**'den bir SubID listesi yapıştırın.

### Free Packages için ince filtre (1.5.1)

- **Puana, etiketlere ve dile göre filtreleme:** Free Packages en düşük puana (olumlu inceleme oranı, en az inceleme sayısı), istenen ve istenmeyen etiketlere ve dillere göre daraltılabilir, istenirse yalnızca tam seslendirmeli olanlar. Kendi incelemesi olmayan DLC ve demolarda ana oyunun puanı geçerlidir. Hiçbir şey atılmaz: filtreyi gevşetin, oyunlar hemen geri gelir.
- **Playtestler ayrı bir tür:** varsayılan olarak kapalı. Program açık playtestlere doğrudan katılır, kapalı olanlara yalnızca izin verirseniz erişim ister. Steam'in etkinleştirme sınırına sayılmazlar.
- **Siz oynarken alma duraklar:** programın başlatmadığı bir oyun çalışıyorsa alma bekler ve oyunu kapattığınızda sürer, istenirse birkaç ek dakika sonra. Varsayılan olarak açık.
- **Güncellemeden sonra:** katalog tüm oyunların dillerini Steam'e bir kez sorar (arka planda yaklaşık 25 dakika). Tüm seçenekler `config.json` içindedir (`free_*`).

### Yeni ücretsiz paketler Steam'den canlı (1.8.4)

- **Bir sonraki arama yerine dakikalar:** Steam, mağazasında değişen her şeyin herkese açık bir listesini tutar. Program artık bu listeyi beş dakikada bir okur ve yeni bir ücretsiz paket, Free Packages'ta bekleyen binlercesinin önüne, sıranın başına geçer. Şimdiye kadar ancak bütün liste yeniden arandığında ortaya çıkıyordu.
- **Giriş gerekmez:** liste anonim olarak, hesabın, adın veya şifren olmadan okunur. Steam girişi eskisi gibi yalnızca paketleri almak için gerekir.
- **Ücretsiz ama henüz çıkmamış:** bu tür paketler hatırlanır ve çıkar çıkmaz eklenir. Program kapalıyken olanlar bir sonraki açılışta telafi edilir.
- **Steam kataloğu da güncel kalır:** aynı liste az önce değişen her oyunu, DLC'yi ve demoyu bildirir. Steam kataloğu açıksa program bunlara mağazadan bakar ve yanıtları doğrudan önbelleğe yazar: fiyat, indirim, çıkış tarihi, incelemeler, yeni oyunlar. Normal katalog güncellemesi, Steam listesinin artık kapsamadıkları için çalışmaya devam eder.
- **Karar senin:** Free Packages'taki yeni *Steam'den canlı* kutusunda dokuz seçenek: ne sıklıkta bakılacağı, neyin başa geçeceği, neyin bildirileceği, Free Packages çalışmıyorken bile bulguların hemen alınıp alınmayacağı (varsayılan olarak kapalı) ve her şeyin ne kadar süre hatırlanacağı.

### Her oyun ücretsiz DLC'lerini de getirir (2.4.6)

- **Önce oyun, hemen ardından DLC'leri:** bir oyun eklendiğinde program Steam'e hangi DLC'lerinin ücretsiz olduğunu sorar ve onları sıradaki yapar. Ana oyun zaten vardır, bu yüzden “ana oyun gerekli” artık onlarda olmaz.
- **Zaten sahip olduğun oyunlar:** arka planda taranır ve 14 gün sonra yeniden bakılır. Bulunanlar listede başarım sayısıyla durur. Ücretli olanlar elenir.
- **Ücretsiz ama yalnızca Steam üzerinden:** bazı ücretsiz DLC'lerin web'de paketi yoktur, onları yalnızca Steam ekleyebilir. Atlananlar arasında kalırlar, sağ tık onları Steam'de açar ve istersen program bunu kendisi yapar.
- **Karar senin:** yeni *Oyunlarının ücretsiz DLC'leri* kutusunda dokuz seçenek: hangi oyunlar, neyin öne geçeceği, neyin başlatmadan ekleneceği, bildirimler ve ne sıklıkla yeniden bakılacağı.

### Her şey yerindeyken “19 henüz yüklenmedi” (2.4.7)

- **Doğru sayım:** Canlı akıştan gelen paketler ve ücretsiz DLC'ler listedeydi ama *yüklenen* sayısında yoktu. Sayfa bu yüzden hiçbir tıklamanın yükleyemeyeceği paketler istiyordu. Artık listedeki her şey sayılıyor; yalnızca arama gerçekten bitmemişse eksik görünüyor.
- ***HEPSİNİ yükle* yanıt veriyor:** Paketler eklenirken veya program Steam'i beklerken tıklamak hiçbir şey göstermiyordu. Şimdi kısa bir mesaj sonucu bildiriyor.

### Yalnızca arka plan çalışırken pencere donuyordu (2.5.3)

- **Free Packages:** Sayfa, Steam'in uzun paket listesini pencerenin içinde tekrar tekrar okuyordu. Bu artık arka planda ve yalnızca Steam listeyi değiştirdiğinde yapılıyor.
- **Envanter ve istatistikler:** Kesintiler sonrası fiyatlar satır başına değil, fiyat başına bir kez hesaplanıyor. İstatistikler pencerenin yanında sayılıyor.
- **Güncellemede oyun kaybolmaz:** Windows veya bir temizlik programı geçici klasörü boşaltmışsa bazı oyunlar yeni sürüme devredilemiyordu. Klasör artık yeniden oluşturuluyor.
- **Günlük suçluyu söylüyor:** Pencere 1,5 saniyeden uzun süre yanıt vermezse günlük, programın başka hangi bölümünün meşgul olduğunu da yazar.

## Almadan önce kontroller (0.6.2)

Program Steam'e neye zaten sahip olduğunuzu, istek ve yok sayma listenizde ne olduğunu sorar ve Steam'in zaten reddedeceği paketleri atlar (temel oyunsuz DLC, mağaza sayfası olmayanlar). Zaman ve aktivasyon kazandırır.

**DLC, film müzikleri ve modlar (0.9.2):** ana oyun Steam mağaza verilerinden ya da topluluk modlarında mağaza sayfasından gelir. Steam, böyle bir paketi ana oyunu olmadan boş bir HTTP 500 ile reddeder; program o zaman mağazayı kontrol eder, paketi kalıcı olarak atlar (*needs the base game …*) ve bunu bekleme süresi işareti saymaz.

**Katalogdan** (1.2.0): *Tüm Steam kataloğunu önbelleğe al* açıkken ana oyun ve ücretli/ücretsiz denetimi önce katalogdan gelir, katalogdaki henüz sahip olmadığın ücretsiz uygulamalar (paketli 0 €, free to play) da listeye eklenir.

**Free Packages: ücretsiz ana oyunlar, ücretli oyunlar, Yeniden dene düğmesi (0.9.3):**

- **Önce ücretsiz ana oyun:** Bir DLC kendisi ücretsiz olan bir ana oyun gerektiriyorsa (free-to-play ya da %100 indirimli hediye), program DLC'yi kalıcı olarak atlamak yerine önce ana oyunu, sonra DLC'yi ekler. Bazı free-to-play oyunlar (ör. *Simutrans*) yalnızca Steam istemcisinde eklenebilir – o zaman DLC bunu belirtir ve sağ tık › *Ana oyunu Steam'de ekle (istemci)* Steam'in kurulum penceresini açar (kapatmanız yeterli, oyun kütüphanede kalır).
- **Atlananlar kendiliğinden geri gelir:** Ana oyun bekleyen DLC'ler, ana oyuna sahip olur olmaz yeniden *Açık* listesine döner.
- **Ücretli oyunlar artık denenmiyor:** Steam'in "ücretsiz" araması ücretsiz hafta sonu ya da deneme sürümündeki oyunları da listeler (ör. 17,49 € fiyatlı *Battlefield 6*). Bunlar artık lisans aranmadan önce *Ücretli* olarak atlanır.
- **Yeniden dene düğmesi onarıldı:** *Atlananları yeniden dene ▾* bir menü açar: tüm atlanan paketler (zaten sahip olunanlar ve elle atlananlar hariç) ya da tek bir atlama türü, her biri sayısıyla. Önceden yalnızca "reddedilen" paketleri geri alıyor, hiçbir şey yapmıyor gibi görünüyordu. "Ücretli" olanlar bir hafta sonra yeniden kontrol edilir.

**Korumalı başarımları yeniden dene, Free Packages için gerçek yeniden yükleme, vurgu (0.9.4):**

- **🔄 Yeniden yükle gerçekten sıfırdan başlar:** kısa bir pencere neyin silineceğini sorar: arama önbelleği (liste, toplam, başarım sayıları), uygulama ayrıntıları önbelleği (fiyatlar, ana oyunlar), otomatik atlananlar (ücretli, ana oyun eksik, ücretsiz paket yok …) ve isterseniz kendi atladıklarınız. Seçim hatırlanır. Zaten eklenen oyunlar her zaman kalır. Sayaçlar 0'dan başlar ve tüm Mağaza taranırken yeniden artar. *⚡ HEPSİNİ yükle* ise her şeyi korur ve yalnızca son aramanın kaldığı yerden devam eder.
- **Vurgu kaybolur:** bir listenin dışında herhangi bir yere (üstüne, bir düğmeye, başka bir listeye) veya listenin boş bir yerine tıklamak artık vurgulanan satırı kaldırır. Sağ tık menüsünden bir öğe seçmek onu korur.

**Arama sırasında sayaçlar, pencereler doğru monitörde (0.9.7):**

- **Arama sırasında sayaçlar:** *Yüklenen / Toplam*, tüm sayfalar yüklenene kadar Steam'in toplamını *~* ile gösterir (Steam bunu yalnızca tahmin eder), *açık* ise yalnızca yüklenmiş oyunları sayar – *Açık* sekmesiyle aynı sayı, ör. *10.530 açık · ~13.104 henüz yüklenmedi*. Önceden henüz yüklenmemiş oyunlar açık sayılıyordu (10.530 yerine 23.634). İlerleme satırı *Yüklenen: 11.600 / ~24.704* şeklinde.
- **Pencereler doğru monitörde açılır:** ek pencereler (Yeniden yükle penceresi, geçmiş, lisans temizliği …) ve mesajlar programın penceresinin ortasında, aynı monitörde açılır. Önceden Windows bunları ana monitörün sol üst köşesine koyuyordu – program ikinci monitörde tam ekrandayken bu bir çökme gibi görünüyordu.

**"Ücretsiz SubID yok" yerine açık bir neden (0.9.8):**

- **"Ücretsiz SubID yok" yerine açık nedenler:** bir mağaza sayfasında eklenecek bir şey yoksa liste artık nedenini söyler: yalnızca indirimde olan veya ücretsiz hafta sonu sunan oyunlar için *ücretli (17,49€, -75%)*, *satın alma seçeneği olmayan Erken Erişim – artık yeni oyunculara satılmıyor*, *satıştan kaldırıldı*, *henüz çıkmadı (yakında)*, *yalnızca Steam istemcisiyle ücretsiz oynanır* ya da *sayfada satın alma seçeneği yok – kaldırılmış veya bölgende satılmıyor*. Ücretli oyunlar *ücretli* grubuna girer ve bir hafta sonra yeniden kontrol edilir.
- Daha önce atlanan girişler, *Atlananları yeniden dene* kullanılana kadar eski metinlerini korur.

**Erken Erişim, kapalı oyun testleri, limite Steam karar verir (1.0.0):**

- **Erken Erişim artık tanınıyor:** 0.9.8, Idle Medieval Tavern için hâlâ "ücretsiz SubID yok" yazıyordu. Nedeni: her Steam mağaza sayfasında, sayfada hiç satın alma kutusu olmasa bile satın alma kutusundan bahseden bir stil kuralı var ve kontrol bunu bir kutu sanıyordu. Artık yalnızca gerçek bir satın alma kutusu sayılır; liste *satın alma seçeneği olmayan Erken Erişim – artık yeni oyunculara satılmıyor* der. `/api/appdetails` bir uygulama hakkında bir şey bilmiyorsa (mağazadan kaldırılan oyunlar), "hesabın için mağaza sayfası yok" yerine mağaza sayfasının kendisi de okunur.
- **Kapalı oyun testleri:** Gridiron, NightSpawn ve benzeri sayfalar yalnızca *Erişim iste* sunar – liste artık *kapalı oyun testi – yalnızca mağaza sayfasındaki "Erişim iste" ile* der.
- **Limite sayacımız değil Steam karar verir:** kendi sayacımız (90 dakikada yaklaşık 30) Steam'in limitini yalnızca tahmin eder; elle ekleme ve diğer uygulama onu öne geçirebilir (elle ekleme hâlâ çalışırken 32/30 gösteriyordu). "Dolu" dediğinde bir sonraki paket yine de denenir: Steam kabul ederse, limiti kendisi bildirene kadar bundan sonra Steam karar verir – bekleme süresi ancak o zaman başlar.

**Ekleme sırası = liste sırası (1.0.3):**

- **Önce görünen üst kısım:** *Mağaza araması: en yeni* ve başarımlara göre sıralı listeyle uygulama en yeni oyunları (çoğu zaman başarım sayısı bilinmeyen, yani listenin çok altındaki) alıyordu, listenin üstü ise hiç kıpırdamıyordu. Artık paketleri tam olarak listenin sırasıyla alıyor: en üstteki oyun kontrol edilip eklenir ve *Açık* listesinden çıkar, sonra sıradaki yukarı kayar.

**Giriş yapılıyken giriş sayfası = etkinleştirme sınırı (1.0.5):**

- **Artık sahte “oturum süresi doldu” yok:** birkaç dakikada yaklaşık 30 paketten sonra Steam sonrakileri giriş sayfasına yönlendirdi, oysa giriş sorunsuzdu (kontrol her seferinde *giriş yapıldı* dedi). Uygulama bunu süresi dolmuş oturum sandı, oturumu tekrar tekrar yeniledi ve sonunda yeni çerezler istedi. Artık girişi kontrol ediyor: giriş yapılmış ama yine de giriş sayfasına gönderilmiş = Steam’in etkinleştirme sınırı, böylece normal bekleme başlar ve oturuma dokunulmaz.

## Steam'in sınırı

Steam yaklaşık **90 dakikada 30 aktivasyona** izin verir (kayan pencere). Program bunları kendisi sayar (`free_window_limit` / `free_window_minutes`, ayarlanabilir) ve Steam'i yüklenmek yerine bekleme süresinde (varsayılan 91 dakika) bekler.

## Hatalar açıklandı

Her Steam yanıtı (84 satın alma sonuç kodunun tamamı) sade sözcüklerle, gruplanmış olarak gösterilir (sınır, zaten sahip, bölge kilidi, …). **Geçerli oturumla HTTP 403** = bu paket engelli, atlanır. Bir paket reddedilirse rastgele başkaları karar verir (`free_random_checks`, varsayılan 2): biri geçerse reddedilen atlanır, geçmezse program ara verir. Elle sağ tık › *Atla* / *Yeniden dene*.

**İnternet yok (0.8.9):** Steam'e hiç ulaşılamıyorsa bu bir ret sayılmaz. Program *İnternet yok* gösterir, bağlantı geri gelene kadar bekler ve aynı paketi yeniden dener. Bu yüzden kesintiler asla bekleme süresi ya da otomatik atlama başlatmaz.

## Yalnızca paket ekleme (1.0.5’den beri)

*Başlat* yalnızca paket ekler. Sürekli döngü (`pipeline_loop`) açıksa sıradaki paketler beklemeden sonra otomatik alınır. Başarımlar ve Oynama süresi kendi sekmelerinde ayrı başlatılır; eski otomatik zincir (kütüphaneyi yenile → başarımlar → oynama süresi) 1.0.5’de kaldırıldı.

## Gözcü (0.6.9)

Her N saatte yeni çekilişleri kontrol eder (`free_watch_hours`, 0 = kapalı) ve onları alır (veya yalnızca bildirir).

## Ücretsiz lisansları temizleme (0.7.0)

Hesabınızdaki ücretsiz lisansları tür (oyun, demo, DLC, yazılım) ve başarımlarla listeler. İstemediklerinizi kaldırın (ör. tüm demolar). **Başarımlı oyunlar** varsayılan olarak **korunur**.

**Free Packages neden birden ~24.700 yerine ~29.000 kayıt gösterdi?** 1.4.4'ye kadar tüm Steam kataloğu, Steam'in ücretsiz dediği yaklaşık 4.600 duyurulmuş ama çıkmamış (*Çok yakında*) oyunu ekliyordu. Demo yoktu. 1.4.5'den beri önbellekte kalırlar ve ancak çıktıklarında görünürler.

## Diğer mağazalardaki ücretsiz oyunlar (2.6.4)

Epic, GOG ve Prime Gaming'in neleri ücretsiz verdiğine bakar ve size haber verir. Bu mağazalarda oturum açmak gerekmez ve sizin yerinize hiçbir şey alınmaz: düğme mağaza sayfasını açar, gerisi sizde. Prime için ücretli Amazon Prime üyeliği gerekir ve Amazon bitiş tarihi belirtmez.

- **Üç mağaza için tek liste:** *Ücretsiz paketler → Epic, GOG, Prime*, Epic, GOG ve Prime Gaming'in şu anda neleri, ne zamana kadar ücretsiz verdiğini ve nelerin duyurulduğunu gösterir. Tek tık mağaza sayfasını açar.
- **Zamanında haber verir:** yeni ücretsiz oyunlar bilgisayarda, telefonda ve isterseniz Discord gibi yerlerde bildirilir. “Gelişmiş” altında bitişten önce hatırlatma ve duyurulan oyunlar da eklenebilir. İşaretledikleriniz bir daha anılmaz.
- **Oturum açma yok, sizin yerinize alma yok:** uygulama yalnızca herkese açık sayfaları okur. Oyunu almak size kalır; o, “bedava pizza!” diye bağıran ama eve getirmeyen arkadaştır.
- **Prime konusunda dürüst:** Amazon yalnızca başlangıç gününü belirtir, bitişi asla; bu yüzden listede “bitiş belirtilmemiş” yazar. Prime oyunları ücretli Amazon Prime üyeliği gerektirir.
