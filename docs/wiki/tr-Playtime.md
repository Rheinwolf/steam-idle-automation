# Oyun süresi ⏱

## Oynama süresi kendi sayfasında bloklardan kurulur (3.1.7)

Bir plan, art arda çalışan bloklardan oluşur. Her blok hangi oyunların, ne kadar ve hangi sırayla çalışacağını söyler.

- **Hangi oyunlar?** Tüm oyunlar / Ücretli oyunlar / Ücretsiz oyunlar
- **Ne kadar?** Sabit: her oyun … saate ulaşana kadar / Rastgele: her oyuna … ile … arası kendi saati / Her oyun … saat, ne kadar oynanmış olursa olsun / Saat başına fiyat yeterince düşene kadar / Saat başına fiyat, fiyatsız oyunlar sabit / Oyunu bitirmek kadar / Birkaç dakika, hiçbiri “hiç oynanmadı” kalmasın / Ben durdurana kadar
- **Peki sonra?** Sonraki blok ancak hepsi bitince / Sonraki blok boş yerleri hemen kullanır

- **Uzun ayar listesi yerine bloklar:** neyin, ne kadar ve hangi sırayla çalışacağını artık doğrudan Oynama süresi sayfasında belirlersiniz. Bir plan art arda çalışan bloklardan oluşur, örneğin: önce ücretli oyunlar 36 ile 384 saat arasına, sonra tüm ücretsiz oyunlar 10 saate kadar. Birden çok plan saklayabilir ve aralarında geçiş yapabilirsiniz.
- **Gerçek görünen rastgele saatler:** her oyun, seçtiğiniz iki sayı arasında kendi hedefini alır, 1 dakikadan 1 milyon saate kadar. Zarı, gerçek oynama sürelerinden öğrenmiş küçük bir sinir ağı atar: çoğu oyun alt sınıra yakın kalır, birkaçı favori olur. Ayrıca 4.623 oyunun olağan oynama süresini bilir. Her şey programın içindedir, internette hiçbir şey sorulmaz.
- **Yeni sıra:** önce en çok ilerleyen, hedefin yüzdesi olarak.
- **Ayarlarınız kendiliğinden taşınır:** ilk başlatma onları eskisiyle aynı şeyi yapan bir plana dönüştürür. Eski dosya `config.before-plans.json` adıyla yanında kalır. Her Steam hesabının kendi zarı vardır.
- **Android ve iPhone:** aynı bloklar uygulamanın Oynama süresi sayfasından açılır.

## Tek tek oyunları tüm listelerde gizleme (3.2.2)

- **Gözden uzak:** bir oyuna sağ tıklayıp “Oyunu gizle”yi seçin. Oyun listelerden kaybolur ve birkaç saniye boyunca tek tıkla geri gelir. Listenin altındaki satır kaç oyunun gizli olduğunu söyler ve birçok oyunu birden gizleyip gösterebileceğiniz bir sayfa açar.
- **Çalışmaya devam eder:** gizli bir oyun yine saat kazanır ve toplamlarda yine sayılır. Hariç tutma listesinden farkı budur: o liste oyunu durdurur ama göstermeye devam eder.
- **Seçim sizin:** yalnızca bazı yerlerde gizleyin (oynama süresi ve başarımlar; istatistikler, raporlar ve araçlar; kayıtlar, ekran görüntüleri ve Atölye; telefon, ses ve yapay zekâ), gizli bir oyunu çalıştığı sürece gösterin, gizli oyunlara hiç dokunmayın ya da onları toplamlardan çıkarın. Her Steam hesabının kendi gizli oyunları vardır.
- **Android ve iPhone:** bir oyuna, sonra “Oyunu gizle”ye dokunun. *Listeler* sayfası kaçının gizli olduğunu gösterir ve birini ya da hepsini geri getirir.

## Nasıl çalışır

Program her oyun için küçük, görünmez bir yardımcı süreç başlatır. Yardımcı, Steam'in kendi kütüphanesi üzerinden Steam'e "ben 12345 numaralı oyunum" der – Steam oyunu *çalışıyor* gösterir ve süreyi sayar. Gerçek oyun asla başlatılmaz, hiçbir şey indirilmez, oyunun kurulu olması bile gerekmez.

Kafede sandalyeye bırakılan bir mont gibi: kimse yemek yemese de yer dolu sayılır.

## Hangi oyunlar çalışır?

Kuyruk tüm kütüphanenizi içerir – satın alınan oyunlar, ücretsiz lisanslar, kurulu uygulamalar/araçlar ve elle eklediğiniz AppID'ler – **şunlar hariç**:

- zaten **hedef oyun süresine** ulaşmış oyunlar,
- **hariç tutma listesindeki** oyunlar (varsayılan olarak hile koruması/çok oyunculu),
- hâlâ **iade edilebilecek** oyunlar (iade koruması, aşağıya bakın),
- sağ tıkla atladığınız oyunlar.

- **Oynama süresi listesinin üstünde sekmeler:** *Tümü*, *Açık*, *Biten* ve *Atlanan*, her birinde oyun sayısıyla, tıpkı Başarımlar ve Free Packages gibi.
- **Her zaman canlı:** hedefine ulaşan oyun *Açık* sekmesinden *Biten* sekmesine kendiliğinden geçer. Seçilen sıra korunur; oynama süresi ve başarımlar kendi sekmesini ayrı ayrı hatırlar.

## Hedef ve sınırlar

| Ayar | Anlamı |
|---|---|
| Hedef oyun süresi (`skip_above_hours`) | her oyun bu kadar saate ulaşana kadar (artı ~6 dakika güvenlik payı) çalışır, sonra durur. `0` = hedef yok |
| Oyun başına saat (`hours_per_game`) | tek çalışma için üst sınır, `0` = sınır yok |
| Aynı anda oyun (`max_parallel`) | 1–32, varsayılan 30 |
| Sıra (`playtime_order`) | önce en az saat kalan (varsayılan), en çok kalan, ad A–Z / Z–A, rastgele |
| Hedef modu (`target_mode`) | `hours` = tek sabit hedef, `price` = oyun başına, **saat başına fiyatı** bir hedefe ulaşana kadar (0.8.3'den beri) |

**Saat başına fiyat (0.8.3):** 0,49 €'ya alınan bir oyun, 0,49 € ÷ saat 0,00 €'ya yuvarlanana kadar çalışır → 98 sa. Bir üst sınır (`price_max_hours`) pahalı oyunların binlerce saate ihtiyaç duymasını önler. Fiyat kaynakları: normal Steam fiyatı, güncel fiyat, tüm zamanların en düşük fiyatı (IsThereAnyDeal, kendi ücretsiz anahtarınız) veya kendi fiyatlarınız (sağ tık › *Kendi fiyatımı belirle* ya da CSV içe aktarma).

**Birleşik (1.0.8):** `target_mode` = `combo`, fiyatı olan oyunları saat başına fiyat hedefine, fiyatı olmayan her şeyi (ücretsiz oyunlar, uygulamalar, araçlar) sabit hedef oynama süresine kadar çalıştırır. Hedef süre 0 ise yalnızca fiyatı olan oyunlar çalışır.

**Oyunu bitirmek için gereken süre kadar idle (1.6.4, `target_mode` = `beat`):** Her oyun, bitirmek için gereken süreye ulaşana kadar çalışır: hikâye, ekstralarla hikâye veya %100. Yüzde, ek saat, alt ve üst sınır ile ayarlanır. Twitch'in oyun veritabanı IGDB'den, kendi ücretsiz anahtarınla, ya da senden: oyuna sağ tıkla veya CSV içe aktar. Kendi sürelerin her zaman önceliklidir. HowLongToBeat, programların sürelerini okumasına izin vermiyor; bu yüzden sağ tık menüsü yalnızca aramasını tarayıcıda açar.

**Canlı değişiklik (1.0.8):** dört hedef türü (sabit süre, iki değer de 0 iken sonsuz, saat başına fiyat, birleşik) Playtime çalışırken değiştirilebilir; program önce sorar ve yalnızca kalan süresi değişen çalışan oyunları yeniden başlatır.

## Ortak yerler (oyun süresi + başarımlar) (1.6.6)

Oyun süresi tüm yerleri doldurur. Yeni başarımlı oyunlar beklediğinde gereken sayıda oyun duraklatılır, başarımlar açılır ve yer geri verilir. Her iki mod da çalışıyor olmalıdır.

- **Varsayılan olarak kapalı, her şey ayarlanabilir:** yer sayısı, hangi oyunun yer açacağı (varsayılan: hedefinden en uzak olan), kaç bekleyen oyundan itibaren, bitmek üzere olan oyunların korunması, yerin ne zaman geri verileceği ve yavaş açmalar için ayrı bir sınır. Aynı anda birden çok başarım oyunu o kadar yer ödünç alır. Duraklatılan oyunlar önce devam eder (`config.json` içinde `slot_share*`).
- Bekleyen oyun zaten çalışıyorsa kendi yerini kullanır.
- 32 yerin tamamı dolu: kendi başlattığın oyun süre kaydetmez. Sayıyı düşür ya da sen oynarken duraklatmayı aç.

### Başarımlara doğru oyun yer açıyor (2.2.7)

- **Neredeyse biten oyun artık beklemiyor:** Oynama süresi başarımlara yer ödünç verdiği sürece artık her zaman hedefine en uzak oyun duraklar. Örneğin bir güncelleme için yeniden başlatıldıktan sonra, birkaç dakikası kalan bir oyun beklerken saatlerce süresi kalan bir oyun çalışmaya devam edebiliyordu. Şimdi ikisi yer değiştirir ve duraklatılan oyun, bir yer boşalır boşalmaz ilk olarak devam eder. Elle başlattığın oyunlar yerini korur.
- **Herkes için varsayılan:** Yer açan oyun için varsayılan, yeni kurulumlarda da *Hedefine en uzak olan* seçeneğidir. Ayarlarda başka bir oyun ya da başka bir sıra seçtiysen öyle kalır ve hiçbir şey yer değiştirmez.

## Oynatma listeleri ve yalnızca ücretli oyunlar (2.0.8)

Bir listeye en fazla 32 favori oyun sığar. Tek düğme hepsini başlatır ve siz durdurana kadar çalışırlar. Steam aynı anda 32 oyundan fazlasını saymaz.

- **Oynatma listeleri:** en fazla 32 favori oyununu adını senin verdiğin bir listeye koy, tek düğmeye bas, sen durdurana kadar çalışsınlar. İstediğin kadar liste olabilir; bir oyuna sağ tıklayınca listeye eklenir.
- **Yalnızca ücretli oyunlar:** oynama süresi o zaman yalnızca Steam'de veya senin girdiğin bir fiyatı olan oyunları alır. Ücretsiz oyunlar, fiyatı olmayan başlıklar ve aileden ödünç alınan oyunlar dışarıda kalır.
- **Karar senin:** bir liste, sen durdurana kadar çalışmak yerine oyun başına belirli bir saate kadar da gidebilir. Sıra, aynı anda çalışan oyun sayısı ve hariç tutma listesi her liste için ayarlanır. Oyunlar çalışırken de geçiş yapabilirsin.
- **Ne çalışsın:** *Tüm kütüphane* / *Yalnızca ücretli oyunlar* / *Oynatma listeleri* → *Listeleri düzenle …* → *Şimdi başlat*
- **Ne kadar süre:**
  - siz durdurana kadar
  - her oyun X saate ulaşana kadar
  - oyun başına X saat, sonra dur
  - ayarlardaki hedef
- **Hariç tutulan oyunları da çalıştır:** Dikkat: O listede Counter-Strike 2 gibi hile korumalı çevrimiçi oyunlar var. Siz istemedikçe dışarıda kalırlar.

## Ücretsiz ve ücretli oyunlar art arda, ilk listeyi de sen seçersin (3.0.3)

- **Üst üste iki tablo:** “Ne çalışsın” altında artık “Önce ücretsiz, sonra ücretli oyunlar” ve “Önce ücretli, sonra ücretsiz oyunlar” var. Her türün kendi tablosu vardır, asla karışmazlar. Alttaki ancak üstteki bitince başlar. Seçtiğin sıra, örneğin hedefe en yakın olan önce, her tablonun içinde geçerlidir.
- **Yalnızca tek tür:** “Yalnızca ücretsiz oyunlar” yeni, “Yalnızca ücretli oyunlar” seçeneğinin yanında.
- **Her oyunu birkaç dakika oyna:** hiçbir oyun “hiç oynanmadı” olarak kalmaz. Her oyun 5 dakikaya ulaşana kadar çalışır, sonra sıradaki başlar. Dakikaları Ayarlar → Oynama süresi altında kendin belirlersin (1-600); yalnızca ücretsiz ya da ücretli oyunlar için veya türler art arda da çalışır.
- **Hemen doğru liste:** Ayarlar → Genel → “Bir görünümün ilk listesi”, oynama süresine, başarımlara veya ücretsiz paketlere geçince hangi sekmenin seçili olduğunu belirler. Başlangıçta “Tümü”; “Açık” seçersen bir daha değiştirmen gerekmez. Her görünüm farklı olabilir, telefon uygulaması da uyar.
- **Kendi kuralların:** fiyatı olmayan ve aileden ödünç alınan oyunların nereye ait olduğunu ve alttaki tablonun üsttekinin boş bıraktığı yerleri kullanıp kullanamayacağını seç. Tablolar arasındaki çizgi sürüklenebilir.

## Bugün ne oynasam? (2.8.0)

Zar kendi kütüphanenizden bir oyun seçer; böylece yalnızca saat biriktirmek yerine bir kez de oynarsınız. Neyin çıkabileceğine siz karar verirsiniz.

- **Zar karar verir:** Oyun süresi sayfasındaki yeni düğme rastgele bir ila altı oyun çeker; resmi, saatlerinizi, bitirme süresini ve incelemeleri gösterir. Oradan oynar veya yükler, mağaza sayfasını açar, oyunu idle eder ya da listeye eklersiniz. “Bir daha asla” oyunu kalıcı olarak dışarıda tutar.
- **Yalnızca gerçek oynama sayılır:** bu programın biriktirdiği süre düşülür. Hiç görmediğiniz, 100 saat idle edilmiş bir oyun “hiç doğru dürüst oynanmamış” sayılmaya devam eder.
- **Zarı siz hileli yaparsınız:** yeni, başlanmış veya unutulmuş oyunlar, tek başına veya birlikte, tür, bitirme süresi, incelemeler, yüklü olup olmadığı. Gelişmiş bölümünde neyin daha sık çıkacağı, bir önerinin ne kadar tekrarlanmayacağı ve koleksiyon kurallarındaki gibi kendi koşullarınız vardır.
- **Bilmekte fayda var:** bitirme süreleri için kendi ücretsiz IGDB anahtarınız gerekir. Bilgisi eksik oyunlar yalnızca isterseniz katılır. Yalnızca bu programın kaydettiği çalışmalar düşülebilir, başka araçlarınki değil.

## Kendini imha modu (2.6.6)

- **Tüm kütüphane bir seferde, hem de gerçekten:** *Oyun süresi → Ne çalışsın → Kendini imha modu* ya da telefon uygulamasının ilk sayfasındaki kırmızı düğme. Ateş kırmızısı bir uyarı sizde kaç oyun olduğunu gösterir ve “Başlat” hem bilgisayarda hem telefonda en az 120 saniye kilitli kalır. Süreyi bilgisayarın kendisi ölçer.
- **Çökmeden sağ çıkan günlük:** her satır hemen diske yazılır: başlayan her oyun ve her saniye bellek, işlemci ve tanıtıcılar. Bir çökmeden sonra uygulama bilgisayarın ne kadar dayandığını, kaç oyunun çalıştığını ve sonuncusunun hangisi olduğunu gösterir.
- **Güvenlik ağı:** başlamadan önce uygulama ayarları, listeleri ve veritabanlarını kopyalar. “Her şeyi durdur” telefondan da her zaman çalışır. Mod bir çökme, yeniden başlatma veya güncellemeden sonra asla kendiliğinden başlamaz ya da devam etmez ve başarım açmaz.
- Bu bir simülasyon değil. Oyun süreniz belki kaydedilir, ama bilgisayar donabilir veya mavi ekranla çökebilir. Başlamadan ÖNCE her şeyi kaydedin ve diğer programları kapatın. Steam'in aynı anda 32 oyun saydığı biliniyor. Daha fazlasını saydığı kanıtlanmadı. Hariç tutulan, ödünç alınan ve hâlâ iade edilebilen oyunlar dışarıda kalır.

### Kendini imha modu: yüklü oyunlar gerçekten açılır ve hiçbir telefon başlatamaz (3.0.2)

- **Artık gerçekten de:** “İmha türü” altında neyin başlayacağını seçersin: “Tüm kütüphane boşta çalışır” (eskisi gibi), “Yüklü tüm oyunlar, gerçekten” veya “İkisi de: yüklüler gerçekten, kalanı boşta”. Gerçek oyunlar pencere, grafik ve sesle açılır. Durdurunca kapatılırlar, gerekirse zorla: kaydedilmemiş ilerleme kaybolur.
- **Hiçbir telefon başlatamaz, yönetici telefonu bile:** varsayılan böyledir. Telefon kırmızı uyarı yerine yeşil bir sayfa gösterir: “Oh be, şanslısın! Bu modu uzaktan başlatamazsınız. Bilgisayarınız yaşamaya devam ediyor.” Yalnızca PC izin verebilir, “Telefonlar bu modu başlatabilir” ile. Durdurmak her zaman çalışır.
- **İzin verirsen ikisi de uyarır:** telefondaki kırmızı uyarı olduğu gibi kalır. PC de onu telefonun adı, sayaç ve “Etkisizleştir” düğmesiyle gösterir.
- "Gerçekten" şu demek: Steam oyunu, Oyna'ya tıklamışsınız gibi başlatır. Programlar, araçlar, güncelleme bekleyen oyunlar ve korumaların dışladığı her şey dışarıda kalır. Başka bir başlatıcıyla çalışan oyunları kendiniz kapatmanız gerekebilir.

## 33. oyunu kendin başlatıyorsun (1.9.9)

- **33. oyunu kendin başlatıyorsun:** Steam aynı anda en fazla 32 oyun sayar. Bekleyen oyunlar hepsini kullanıyorken bir oyun daha başlatırsan artık bir Windows bildirimi, telefon uygulaması ve günlük bunu söyler, çünkü kendi oyunun oyun süresi almayabilir.
- **Yer açma (isteğe bağlı):** istersen hedefine en uzak olan bekleyen oyun yer açar. Saatlerini korur ve sen oyununu kapatınca devam eder. Hangi oyunun çekileceği, kaç oyundan sonra, ne kadar çabuk ve ne sıklıkta bildirileceği ayarlanabilir.
- Steam aynı anda en fazla 32 oyun sayar, bu yüzden kendi oyunun oyun süresi almayabilir. Tam ekran oyunlarda Windows iletileri bekletebilir; onları bildirim merkezinde bulursun.
- “Ben oynarken duraklat” açık: o zaman bekleyen tüm oyunlar zaten duraklar.

### Kendin bir oyun başlatınca da 32 oyun kalır (2.1.7)

- **Yer kendiliğinden açılır:** 32 yerin tümü doluyken bir oyun başlatırsan hedefine en uzak bekleyen oyun artık kendiliğinden yer açar, genellikle birkaç saniye içinde. Senin oyunun ve bekleyen oyunlar birlikte yine 32 eder ve liste bunu gösterir. Oyununu kapatınca bekleyen oyun saatleriyle devam eder. “Ben oynarken duraklat” açıksa eskisi gibi bekleyen tüm oyunlar duraklar.
- **Ayarın da taşınır:** şimdiye kadar program, sen değiştirmediysen yalnızca bildiriyordu. İlk açılışta her kurulum bir kez yer açmaya geçirilir. Yalnızca bildirimi istersen ayarlarda *Yalnızca bildir* seç; bu seçim sonra kalır.
- **Güncellemeden sonra 33 yok:** güncelleme için yeniden başlatınca oyun süresi, hâlâ çalışan bir başarım oyununun yerini başka bir oyuna veriyordu ve bir süre 33 oyun çalışıyordu. Güncelleme boyunca çalışmaya devam eden oyunlar artık yerlerini korur.

## Steam ailesinden oyunlar (1.6.9)

- **Oyunun kime ait olduğu görünüyor:** Steam ailenin ödünç verdiği oyunlar artık sahipleriyle birlikte kütüphanede yer alıyor. Bir tablo kimin ne kadar oyuna sahip olduğunu, paylaştığını ve ödünç aldığını, ayrıca ailenin hangi oyunlarını neden oynayamadığını gösteriyor.
- **Ödünç oyunlarda idle varsayılan olarak kapalı:** çalışan bir ödünç oyun ailenin bir kopyasını meşgul eder. Açıldığında program, boşta bir kopya yoksa başkalarının son 14 günde oynadığı oyunlara dokunmaz. Gün, kopya, aynı anda çalışan oyun sayısı ve hariç tutulan üyeler ayarlanabilir; başarımların kendi anahtarı vardır (`config.json` içinde `family_*`).
- **Değişen davranış:** yüklü ödünç oyunlar şimdiye kadar fark edilmeden çalışıyordu. Artık sen izin verene kadar bekliyorlar. Tek bir oyunu elle başlatmak her zaman mümkün.
- **Yalnızca okur:** program kimseyi davet etmez, kimseyi çıkarmaz ve hiçbir şeyi onaylamaz. Steam girişi gerekir ve Steam şu anda kimin oynadığını söylemez. Şimdilik yalnızca taklit yanıtlarla denendi, gerçek bir aileyle değil.
- Başarımlar ve oyun süresi sahibine değil sizin hesabınıza sayılır. Hile korumalı çok oyunculu oyunlardan uzak durun: yasaklama oyunun sahibini de etkiler.
- Kopyalar sayılır: ailede, başkalarının son zamanlarda kullandığından fazla kopya varsa biri boştadır ve oyun çalışabilir.

## Çalışırken

- Liste her oyunu *şimdiki saat / hedef*, kalan süre ve durumla (çalışıyor, bekliyor, bitti) gösterir.
- **Otomatik yenileme** (varsayılan her 3 dakikada) kütüphaneyi yeniden yükler, böylece yeni alınan oyunlar otomatik katılır.
- **Bekleme modu:** her şey bittiğinde program bitmek yerine yeni oyunları bekler (`watch_for_new_games`).
- **Siz oynarken duraklat** (0.7.2): kendiniz gerçek bir oyun başlatırsanız idle duraklar ve sonra devam eder.
- **Başka bir cihazda oynama** (1.5.2): Steam Deck, dizüstü veya ikinci bilgisayarınızda bir oyun çalışınca idle duraklar ve oyunu kapattıktan iki dakika sonra devam eder. Bu programın idle ettiği oyunlar, Steam onları da "oynuyor" gösterse bile asla sayılmaz.
- Bir oyuna **sağ tık**: yalnızca bunu başlat, atla, mağaza sayfasını aç, AppID'yi kopyala, kendi fiyatını belirle.

## Tuzak teli: oyun süresini izle (1.9.4)

- **Kendisi fark eder:** uygulama her 10 dakikada bir Steam'e kendi saatlerini sorar. Oyunlar çalıştığı hâlde iki saat boyunca süre eklenmezse, tek tek oyunlar süre almazsa veya Steam ile fark 3 saati aşarsa haber verir. Mesaj günlüğe, bilgisayara ve telefona gelir, ardından her şeyin düzeldiği bildirilir.
- **Neredeyse hiç yanlış alarm yok:** Steam çoğu zaman geç bildirir. Bu yüzden yalnızca gerçek çalışma süresi sayılır, uyarı için art arda birkaç şüpheli kontrol gerekir, duraklama, uyuyan bilgisayar veya Steam'den gelmeyen yanıtlar beklemeyi baştan başlatır ve uygulama Steam'in olağan gecikmesini öğrenir.
- **Seçim sizin:** tüm sınırlar ayarlarda “Tuzak teli” altındadır. Steam Web API anahtarı gerekir; aileden ödünç alınan oyunlar kontrol edilemez.

### Tuzak teli: ne kadar eksik, neden ve nasıl düzelir (2.8.6)

- **Artık “bir şeyler yanlış” yok:** tuzak teli, etkilenen her oyunu uygulamadaki saatleri, Steam'deki saatleri, aradaki farkı ve Steam'in ne zamandan beri saymadığını göstererek söyler. Altında olası neden yazar, örneğin saatleriyle birlikte bir internet kesintisi, hem PC'de hem telefonda.
- **Tek dokunuşla onarım:** “Oyunu yeniden başlat” oyunu kapatır, yeniden başlatır ve eksik süreyi telafi eder. “Kendiliğinden onar” ile uygulama bunu kendisi yapar, oyun başına en çok iki kez; sonra başka neyin yardımcı olacağını söyler. İkisi de kapatılabilir; sayfa neyin onarıldığını ve Steam'in yeniden sayıp saymadığını gösterir.
- **Daha erken alarm:** uygulamanın güncellenmesi beklemeyi artık baştan başlatmaz. Kapanmış bir oyunda uyarı için üç saat yerine 30 eksik dakika yeterlidir. Her iki sınır da ayarlardadır.

## İnternet kesintisi: çalışmaya devam et, sonra karşılaştır (2.5.1)

- **Sakin kalır:** İnternet kesilince uygulama yakınmak yerine bunu fark eder. Oyunlar ve başarımlar devam eder, yalnızca Free Packages bekler. Dakikada bir (ayarlanabilir, 1–60) internetin geri gelip gelmediğine bakar.
- **Sonrasında kontrol listesi:** Bilgisayar yeniden çevrimiçi olunca uygulama, oyun süresinin ve başarımların ulaşıp ulaşmadığını Steam ile karşılaştırır ve eksikleri telafi eder. Söz vermek yerine ölçer: Valve başarımların sonradan gönderildiğini belgeler, ancak oyun süresi hakkında bir şey söylemez.
- **Telefonda bilgi panosu:** Telefon uygulamasını bir sonraki açışında bir kez bir pano görünür: bilgisayar ne kadar yoktu, ne çalışmaya devam etti ve ne ulaştı. Bir bildirim, bilgisayarın ne zaman döndüğünü ve karşılaştırmanın nasıl bittiğini söyler.
- **Yanlış alarm yok:** Kesinti sırasında uygulama kendi deneme bağlantısını senin başlattığın bir oyun (“Spacewar”) sanıyor ve her dakika başka bir oyunu yeniden başlatıyordu.

### İnternet kesintilerini işaretleme, geçmişine bakma ve tüm IP adresleri (2.8.5)

- **İşaretle, kaybolsun:** kesinti bildiriminde bir “Okundu olarak işaretle” düğmesi var. Ardından bildirim genel bakıştan kaybolur, bilgisayarda ve her telefonda. Önceden bütün bir gün duruyordu.
- **Kesintilerin geçmişi:** bilgisayar internetin ne zaman, ne kadar süre kesildiğini ve sonrasında her şeyin Steam’e ulaşıp ulaşmadığını yazar. Bilgisayar ve telefon bunu “İnternet ve IP adresleri” altında gösterir: sayı, toplam süre ve en uzunu. Ne kadar saklanacağına, kısa kesintilerin sayılıp sayılmayacağına ve kayıt tutulup tutulmayacağına siz karar verirsiniz (*Ayarlar → Önbellek*).
- **Hangi cihazda hangi IP var:** aynı sayfa bilgisayarın ve telefonlarınızın adreslerini gösterir: ev ağı, mobil ağ, VPN ve internetin gördüğü adres, ülkesiyle. Dokununca kopyalanır. İnternetteki adres Cloudflare’den gelir; bu kapatılabilir.

## Koruma

- **İade koruması** (0.6.3): 14 günden kısa süre önce satın alınan **ve** 2 saatten az oynanan oyunlara dokunulmaz, böylece idle size asla iade hakkınızı kaybettirmez.
- **Hariç tutma listesi:** hile korumalı oyunlar asla başlatılmaz.
- Steam hesap başına aynı anda 32 oyuna izin verir; program bunu asla aşmaz.

## Bilgisayar uykusu (2.7.9)

Bir şey çalıştığı sürece bilgisayar kendiliğinden uyumaz. Her şey bitince isterseniz uykuya geçer.

- **Artık uyuklamak yok:** oyun süresi, başarımlar, ücretsiz paketler veya kartlar çalıştığı sürece bilgisayar kendiliğinden uyumaz. Ekran yine kapanabilir; iş biter bitmez bilgisayar her zamanki gibi uyuyabilir. Pilde bu kapalıdır.
- **Satış da sayılır (3.2.8):** envanterin pazarda satışa çıkarılırken bilgisayar yine uyumaz ve kapanmaz.
- **Sonra isterseniz ışıklar sönsün:** her şey bitince bilgisayar uyuyabilir, hazırda bekleyebilir veya kapanabilir. Varsayılan olarak kapalı (*Ayarlar → Bilgisayar uykusu*); her seferinde istemediğiniz sürece bir kez çalıştıktan sonra kendini kapatır.
- **Hiçbir şey kaybolmaz:** önce 10 dakika kimse fareye ve klavyeye dokunmamalı, sonra her şeyin önündeki bir pencere 2 dakika geri sayar: iptal, sonra veya şimdi. Hiçbir program zorla kapatılmaz; kaydedilmemiş iş varsa Windows sorar ve bilgisayar açık kalır.
- **Düşünceli:** siz oynarken, başka bir program bilgisayarı uyanık tutarken (film, indirme) ve isterseniz belirli saatlere kadar bekler. Kendiniz durdurduklarınız bitmiş sayılmaz. Telefondaki “Her şeyi durdur” da iptal eder.
- **Bilmekte fayda var:** kapağı kapatmak veya elle uykuya almak her zaman çalışır. Linux'ta kapatma yalnızca GNOME ve KDE'de çalışır, çünkü diğer masaüstleri açık programlara önce sormaz; macOS'ta hazırda bekletme yoktur.

## Arkadaşlara görünmez (3.2.9)

- Oyunlar çalışırken Steam sizi arkadaşlarınıza çevrimdışı gösterir. Sonra eski durumunuz geri gelir. Profiliniz değişmez: saatler ve son oynanan oyunlar, gizlilik ayarlarınızın izin verdiği kadar orada görünür kalır.
- **İlk oyun başlamadan gizlenir:** önce durumun değişir, oyunlar ardından gelir. Son oyundan sonra eski durumun geri gelir; program arada çökse veya kapatılsa bile.
- **Sen açana kadar kapalı:** *Ayarlar → Arkadaşlara görünmez*. Görünmez veya çevrimdışı olmayı, sonraki durumu, hangi modlarda ve hangi saatler arasında çalışacağını sen seçersin. Kendi değiştirdiğin durum öyle kalır.
- “Önceki gibi” yalnızca Steam programa durumunuzu söylerse çalışır. Söylemezse hiçbir şey gizlenmez ve günlük bunu yazar. Sabit bir durum her zaman çalışır.
- **Android ve iPhone'da da:** oynama süresi ve başarım sayfaları gizli olup olmadığını gösterir; “Beni şimdi göster” veya “Beni yeniden gizle” bunu bu oturum için değiştirir. Tüm ayarlar telefonda da var.
- Aksi hâlde ilk oyun en fazla 12 saniye bekler ve Steam uymasa bile başlar. (*Oyunları yalnızca gizlendiğimde başlat*)

## Ödenen fiyatlar (3.3.0)

- Steam'deki kendi satın alma geçmişinizi okur; böylece saat başına fiyat gerçekten ödediğinizle hesaplanır. Web girişi gerekir (sessionid ve steamLoginSecure). Program yalnızca okur: hiçbir şey satın almaz veya iade etmez, liste bu PC'de kalır.
- **Saat başına fiyat sonunda senin paranla hesaplanıyor:** Fiyat kaynağı olarak “Gerçekten ödediğim (satın alma geçmişi)” seç; hedef ve istatistikler tam fiyat yerine indirimde ödediğini kullanır. Program bir adı tanımazsa hangi oyun olduğunu bir kez söylersin.
- Steam bir sepetin yalnızca toplamını gösterir. Program bunu bölüştürür ve bu fiyatları tahmin (≈) olarak işaretler.
- **İadeler göz önünde:** Steam bir oyunu 14 gün içinde ve 2 saatten az oynandıysa geri alır. Liste son günü gösterir; program süre dolmadan ya da böyle bir oyun epey ucuzladığında haber verir. Kararı sen verir, Steam'de kendin tıklarsın.
- **Android ve iPhone'da da:** Kütüphanedeki “Ödenen fiyatlar” sayfası toplamları, alışverişleri ve süreleri arama ve filtrelerle gösterir. PC'de başka bir şey seçmedikçe yalnızca yönetici telefonlar görür ve telefon hiçbir şey saklamaz.

## Idle'ın elektrik maliyeti (3.0.9)

- **Tahmin yürütmek yerine sade bir tutar:** PC'deki istatistik sayfası ve telefondaki oynama süresi sayfası, idle'ın bugün, 7 günde, bu ay, bu yıl ve toplamda ne kadara mal olduğunu gösterir. Önceden kaydedilen saatler de sayılır. Aynı anda birçok oyun yine tek bir PC'dir, bu yüzden elektriği yalnızca bir kez sayılır.
- **Bu bir tahmindir ve öyle de yazılır:** program tüketimi ölçemez. Tipik değerlerle başlar (60 W, kWh başına 0,373 €) ve siz kendi değerlerinizi girene kadar bunu belirtir. Bir değeri değiştirirseniz geçmiş yeniden hesaplanır.
- **PC zaten açıksa:** o zaman yalnızca idle'ın birkaç ek wattı sayılır, her zaman ya da seçtiğiniz saat ve günlerde. Gece tarifesi için ikinci bir fiyat girilebilir ve 30 para birimi vardır.

## Tek düğme her şeyi durdurur (1.9.7)

- **Her şeyi durdur:** çalışan her şeyi tek tıkla bitirir: oyunlar, başarımlar, Free Packages, koleksiyon kartları, aramalar ve indirmeler. Program açık kalır ve sen bir şey başlatana kadar otomatik başlatmalar bekler.
- **Her şeyi durdur ve çık:** her şeyi düzgünce bitirir, kaydeder ve ardından arka plandakilerle birlikte programı gerçekten kapatır. X'in aksine asla yalnızca saatin yanına gizlenmez.
- **Seçim senin:** neyin durdurulacağı, önce sorulup sorulmayacağı, otomatik başlatmaların ne kadar bekleyeceği ve oyunların kapanmak için ne kadar süresi olduğu. Her iki düğme de saatin yanındaki simgenin menüsünde bulunur.

## 🏆 Sıralama avcısı (1.9.5)

- **Canlı geri sayımla toplam oynama süresi:** istatistik sayfası tüm kütüphanenin saatlerini çevrimdışı toplar ve sonraki hedefe kalan süreyi saniyesine kadar sayar: 10.000, 20.000, 50.000 … ya da istersen her 2.000 saatte bir. Geri sayım yalnızca oyunlar çalışırken ilerler.
- **Gerçek tempon:** program 32 oyunun gece gündüz çalıştığını varsaymak yerine günde gerçekten kaç saat biriktiğini ölçer. Oynama süresi hedefin sonraki dönüm noktasından önce doluyorsa bunu söyler. Yanında bir unvan da var: “Çaylak” ile “Saatlerin efendisi” arasında.
- **Steam Ladder'daki yerin (2.1.2):** kendi Steam Ladder anahtarınla dünyadaki, bölgedeki ve ülkedeki sıranı, ayrıca sırada kimi ne zaman geçeceğini de görürsün. Anahtar olmadan geri kalan her şey aynı şekilde çalışır. Anahtar steamladder.com hesabından gelir, şifreli saklanır ve başka hiçbir yere gitmez. Program kendiliğinden her 10 dakikada bir sorar (ayarlanabilir, 3.0.0), daha sık yalnızca düğmeyle; sayıların yanında steamladder.com bağlantısı bulunur.
- **Sıralama avcısı: ilk 100’ün çok altında bile bir sonraki her sıra (2.9.2):** Her gün ilerleme: uygulama her bakışta Steam Ladder’daki sıranı aklında tutar. Ülke, bölge ve dünyanın yanında bir önceki günden (ya da bir haftadan, bir aydan, ilk bakıştan) beri kaç sıra kazandığını görürsün. Sonraki sıralar: bir tablo hemen üstündeki sıraları, kaç saat gerektirdiklerini ve oraya yaklaşık ne zaman varacağını gösterir. Adımlar, satır sayısı ve karşılaştırma ayarlanabilir, tek tek her sıraya kadar. İsim yerine numara: Steam Ladder uygulamaya yalnızca en iyi 100 kişinin adını verir. Alttaki sıraların saatleri önce tahmindir, yaklaşık bir gün sonra gerçek yükselişine göre hesaplanır. Sıranın gerçekten değişmesi için uygulama bakmadan önce Steam Ladder’dan profilini yeniden okumasını ister, en fazla 4 saatte bir; bu kapatılabilir.
- **Toplam oyun süren bir hedefe ulaşınca küçük bir kutlama, PC'de ve telefonda (3.0.7):** 20.000 saat yalnızca bir kez olur: toplam oyun süren bir hedefe ulaşınca PC ve telefon uygulaması haber verir. Her hedef, yeniden başlatmadan sonra bile tam bir kez kutlanır. Hedefi bu güncellemeden en fazla 7 gün önce geçtiysen kutlama sonradan yapılır. Rahatsız etmez: “Resmi göster” düğmesi olan küçük bir bildirim, o kadar. Sen oynarken bekler, geceleri de sabaha kadar bekler. Paylaşılacak bir resim: saatlerin, aralıksız gün sayısı, tarih ve oyun sayısı; geniş, kare veya dikey. PC'de kaydeder ya da kopyalarsın, telefonda paylaşırsın. O zamana kadar cihazında kalır. Ulaşılan tüm hedefler Ulaşılan hedefler altında durur. Kendi hedeflerin: 20.000 saat yalnızca başlangıç. Ayarlar → Sıralama avcısı → Hedef kutlaması altında istediğin kadar hedef girebilir, onlara ad verebilir ya da geri sayımın etaplarını kutlayabilirsin. Konfeti, sessiz saatler, renkler ve resmin içeriği de ayarlanabilir.
- **Steam Ladder'ı tek dokunuşla yeniden sorgulama, telefonda ve PC'de (3.0.0):** Sayıların hemen yanında bir düğme: “Steam Ladder'a yeniden sor” telefonda toplam saatler sayfasında, PC penceresinde ise sıralarının altında. Telefon isteği PC'ye iletir, anahtar orada kalır. Ülke, bölge ve dünya bir arada: PC her 10 dakikada bir üçünü de yükler. Sonraki sıralarda yeni bir istek olmadan aralarında geçiş yaparsın. Sabit saatlerde yeni saatler: saat 0, 4, 8, 12, 16 ve 20'de uygulama Steam Ladder'dan profilini yeniden okumasını ister. Reddedilirse her dakika yeniden dener. İlk sefer bu saatlerin bir sonrakini bekler. İki aralık da ayarlanabilir. Sınır göz önünde: altta, saatlik 1.000 istekten kaçını bu uygulamanın kullandığını ve Steam Ladder'ın yeni saatleri ne zamandan itibaren okuyabileceğini görürsün. Steam Ladder bunu söylemediği için uygulama kendi isteklerini sayar. “Çok fazla istek” yanıtından sonra bir saat ara verir.
- **Bir oyunun oynama süresi sıralaması için yetişme hesaplayıcısı (3.0.8):** Kimi ne zaman geçersin: diğer oyuncuların saatlerini yaz, istersen birkaçını birden. Uygulama ne kadar süreceğini ve hangi gün öne geçeceğini gösterir: diğeri durursa, böyle devam ederse ve 7/24 çalıştırırsa. Kendi saatlerin zaten yazılı. Yazmak yerine bağlantı: herkese açık bir Steam profilinin bağlantısını yapıştır, PC saatleri ve son iki haftanın temposunu doğrudan Steam'den alır. Elle yazılan saatlerde uygulama, bir gün sonra yeniden yazdığında tempoyu hesaplar. “Asla” da der: bir oyun günde en fazla 24 saat sayar, bu yüzden durmadan çalıştırana yetişilemez. Hedef oynama süren oyunu daha önce durduracaksa uygulama seni uyarır. Nerede: oynama süresi listesinde bir oyuna sağ tıkla → “Sıralamada yakala …” ya da istatistik sayfasındaki “Yakalama hesaplayıcısı” düğmesi. Telefon sonucu oyunun sayfasında gösterir. Uygulama steamladder.com'daki tek tek oyun sıralamalarını okumaz; bir bağlantı onları açar.
- **Sıralama avcısı: sıralar ve saatler tek listede, sayı kartları en üstte (3.0.1):** İki yerine tek liste: sonraki sıralar ve saat hedefleri, saate göre dizilmiş tek bir listede. Her satır sırayı ve saati yan yana gösterir. 20.000 h gibi bir hedefte seni hangi sıraya götürdüğünü de görürsün (≈ = tahmini). Sağa kadar okumak daha kolay: iki satırda bir renklidir ve farenin altındaki satır öne çıkar. Ayarlar → Sıralama avcısı → Sıra ve hedef listesini dönüşümlü renklendir satır, sütun, ikisi veya hiçbiri seçeneklerini sunar. Önce genel bakış: oyun sayısı, toplam süre, hesap değeri ve başarım kartları artık sıralama avcısının üstünde. Bu kapatılabilir (Sayı kartlarını sıralama avcısının üstünde göster). Daha iyi tahmin: hızlı veya yavaş bir yükseliş artık ilk 100'e yakın sıraları bozmaz ve her satır listenin üstünde yazan hızla hesaplar.

### Yalnızca ücretli oyunları karşılaştır, iPhone'da canlı saatler (2.4.9)

- **Alt alta iki toplam:** Sıralama avcısı artık tüm kütüphaneyi ve yalnızca ücretli oyunları gösteren bir tablo sunuyor: saat, oyunlar, şu an çalışanlar, tempo ve sıradaki hedef. İkisi de her saniye ilerliyor.
- **Her şey için tek anahtar:** Büyük sayı, geri sayım ve hedef tablosu *Tümü* ile *Yalnızca ücretli oyunlar* arasında geçiş yapıyor. Artık satılmayan oyunların ücretli sayılıp sayılmayacağına sen karar veriyorsun.
- **(2.7.3) Toplam oyun süresi için yeni görünüm: “Steam'in saydığı”.** Steam'in henüz tanımakta olduğu oyunları bilgisayarda ve telefon uygulamalarında dışarıda bırakır, kendi geri sayımı ve hedefleri vardır. Telefonda bir satıra dokunarak geçiş yapılır.
- **(2.7.6) 20 ondalık basamağa kadar toplam oyun süresi:** dördüncü basamaktan itibaren saat, dakika, saniye, milisaniye ve attosaniyeye kadar bölünür. Bilgisayarda ve telefon uygulamalarında canlı sayar.
- **Dürüst bir şaka:** Steam yalnızca dakikaları sayar, gerisini program sayar. Saati nanosaniyede biter. Altındaki üç basamak tamamen gösteridir ve ayar bunu söyler.
- **(2.8.4) Kutusuz geri sayım:** sonraki aşamaya kalan süre artık toplam oynama süresi gibi tek bir sade satırda yazıyor: 3 gün · 21 h · 47 min · 49 s. Bütün alan daha derli toplu.
- **(2.8.4) Aynı anda iki hedef:** sonraki aşamanın yanında uzak bir hedefe ikinci bir geri sayım işler, değiştirmezseniz 100.000 saat (*Ayarlar → Sıralama avcısı → Yanında ikinci hedef, saat olarak*, 0 = kapalı). Dar pencerede ikisi alt alta durur.
- **(2.8.4) Gün olarak toplam:** toplam oynama süresinin altında “= toplam 730,4 gün” yazar. Bu aynı sürenin çevrilmiş hâlidir, eklenecek bir şey yoktur. İsterseniz gün, saat, dakika ve saniyeye bölünür ya da kapatılır (*Toplam oynama süresini altında güne çevir*).
- **iPhone uygulaması:** Toplam saat iki ondalık basamakla canlı ilerliyor, ücretli oyunlar için aynı anahtar da var.

## Tahmini süre (ETA)

Program gerçekte ne kadar hızlı çalıştığını ve PC'nizin genellikle ne zaman açık olduğunu öğrenir. Bitiş zamanı gerçek bir tarihtir. Nasıl hesaplandığını görmek için imleci ETA kartının üzerine getirin.

**Toplam kalan süre (tüm modlar)** (1.0.7): Genel Bakış'ın üstündeki şerit Free Packages, Başarımlar ve Oynama süresini birleştirir. Yan yana çalıştıkları için toplam, en yavaş modun – *darboğazın* – bittiği andır, toplam değil. Alınan oyunlar önce açılır, sonra idle edilir; Başarımlar ve Oynama süresi Steam'in 32 yerini paylaşır. Hiçbir şey çalışmıyorsa işaretli Free Packages adımlarının önizlemesini gösterir.
