# Ek araçlar

Idle dışında programda küçük bir alet çantası var – çoğunlukla **⚙ Ayarlar**'da veya **🎁 Free Packages** sekmesinde.

## 🃏 Koleksiyon kartları (0.7.1)
Hâlâ kart düşüren oyunları idle eder ve rozet sayfasını her 20 dakikada kontrol eder (`cards_check_minutes`). Varsayılan aynı anda 4 oyun (`cards_parallel`). Free Packages oturumu gerekir.

1.6.1: **Kartları istediğin sırayla topla:** yedi sıralama (en az kart kalan, en az oynanan, rastgele …) ve isteğe bağlı ısınma: önce birçok oyun, kartları düşebilene kadar yan yana çalışır.

### Kalan tüm kartlar tek seferde, kart gelince de bildirim (3.0.4)

- **Biri bitince diğeri:** oynama süresi listesinin yanındaki “Koleksiyon kartları” düğmesi, hâlâ kartı olan tüm oyunları sırayla bitirir. 3 saatin altındaki oyunlar önce birlikte ısınır, sonra her biri son kartına kadar tek başına çalışır, kapatılır ve sıradaki başlar. Aynı anda birkaç oyun çalışınca Steam neredeyse hiç kart vermez.
- **Kartın geldiğini görürsün:** her oyun kaç kartın kaldığını ve sıradakinin yaklaşık ne zaman geleceğini gösterir. Bir liste gelenleri adı ve saatiyle saklar, telefonuna da bildirim gelir: her kartta, biten her oyunda, yalnızca en sonda ya da hiç. Telefon uygulamasında bunun için bir sayfa var, oradan başlatıp durdurabilirsin.
- **Oynama süresi ve başarımlar bu sırada bekler**, sonra kendiliğinden devam eder; yani o sürede saat toplamazlar. Bunu istemiyorsan “Bu sırada Oynama süresi ve Başarımları duraklat” seçeneğini kapat; kartlar o zaman daha yavaş gelir.
- **Kendi sayıların kalır:** oyun sayısını ya da ısınmayı önceden değiştirdiysen “Kendi değerlerim” seçilidir. Diğer herkes aynı anda dört oyun yerine “Tek seferde (önerilen)” alır.

### Kart nöbetçisi (3.3.1)

- Yeni bir oyun çoğu zaman koleksiyon kartı getirir ve biri başlata basana kadar kimse toplamaz. Kart nöbetçisi birkaç saatte bir rozet sayfanızı okur ve toplamayı kendisi başlatır. Web girişi gerekir (sessionid ve steamLoginSecure). Elle durdurursanız yeni kart gelene kadar o oyunlara dokunmaz.
- **Sen isteyene kadar kapalı:** Ne sıklıkta bakacağını, toplayıp toplamayacağını ya da yalnızca haber vereceğini, tüm kartların mı yoksa yalnızca yenilerin mi sayılacağını, en az kaç kart gerektiğini ve süren oynama süresinin öne geçip geçmeyeceğini seçersin.
- Kartlar çoğu zaman iki saatten fazla oyun süresi ister ve bu iade hakkını bitirir. İade koruması açıkken nöbetçi bekler; elle başlatma her zaman tüm oyunları alır.
- **Android ve iPhone'da da:** Kart sayfası PC'nin en son ne zaman baktığını, ne zaman yeniden bakacağını ve neyi beklediğini gösterir. Tüm ayarlar orada da var.

## 🛒 Envanter ve pazar (1.6.1)
- **Envanter ve pazar** (koleksiyon kartlarının yanında): tüm Steam eşyaların; en ucuz teklif, Steam kesintilerinden sonra eline geçen tutar, mücevher değeri ve satmanın mı yoksa mücevhere çevirmenin mi daha çok getirdiği. Rozetlerde hangi kartların eksik olduğu ve fiyatları görünür. Kendi ilanların en ucuz teklifle karşılaştırılır.
- **Takas botundaki eksik kartlar:** rozet listesi, SteamCardExchange botunun eksik kartlardan hangilerini stokta tuttuğunu gösterir. Bir seti açınca her eksik kartın stoğu ve kredi olarak fiyatı görünür. Yalnızca gösterilir ve bağlantı verilir, program asla takas teklifi göndermez. tek bir istek tüm oyunlar için yeter ve 6 saat geçerlidir. Yalnızca sen isteyince, giriş ve hesap bilgisi olmadan yapılır. Filtre, sınırlar ve otomatik bakma ayarlanabilir (`market_trade_*`). (1.9.1)
- **Yalnızca sen evet dersen satar:** sen izin verene kadar kapalıdır. Sonra fiyatlarıyla birlikte tam listeyi görüp onaylarsın, Steam de kendi telefon uygulamasında bir kez daha sorar. Her eşyadan bir tane ve tüm parlak kartlar kalır, pahalı eşyalar yalnızca tek tek sunulur, günlük sınır vardır ve yanıtı kaybolan bir satış asla tekrarlanmaz.
- **Ayarlanabilir:** fiyat kuralı, en düşük fiyat, molalar, sınırlar ve daha fazlası (`config.json` içinde `market_*`, `cards_order`, `cards_warmup_*`). Örnek verilerle denendi, Steam'de gerçek bir satışla henüz denenmedi.

### Kartlar ve pazar için daha fazlası (1.8.9)
- **En yüksek alım emri:** envanter, birinin bir eşyaya şu anda ne ödeyeceğini gösterir. *Alım emirlerine sat* hemen bu fiyattan satar, ama yalnızca en ucuz teklifin senin belirlediğin bir oranından itibaren (varsayılan %70).
- **Kendi ilanların için yeni fiyatlar:** program yeni fiyatları senin kuralına göre hesaplar, eskiyi ve yeniyi yan yana gösterir. Yalnızca onayladıkların değişir. Bir fiyatın ne kadar düşebileceğini, hangi yaştan ve hangi farktan itibaren değişeceğini sen belirlersin.
- **Deste paketleri:** yeni bir sekme hangi oyunlar için paket yapabileceğini, kaç mücevhere mal olduklarını ve buna değip değmediğini gösterir. Önizleme ve onayından sonra paketleri orada yapıp açabilirsin. İkisi de geri alınamadığı için sen izin verene kadar kapalıdır.
- **Yalnızca örnek verilerle denendi:** bunların hiçbiri henüz gerçek bir Steam hesabında denenmedi. Ucuz bir eşyayla başla.
- **Giriş yaptığın hâlde “giriş yapılmadı”:** Steam, topluluk sayfaları için ayrı bir giriş verir. Program bunu artık kendi giriş penceresiyle kendisi alıyor; önceden mağazanın girişini gönderiyordu, Steam ise onu orada reddediyor. Kart toplama ve etkinlik yardımcısındaki indirim eşyası sayımı da aynı nedenden etkileniyordu. Programın henüz kayıtlı bir giriş penceresi yoksa bir kez daha giriş yap.

### Envanterin artık kendi sayfası var (1.9.3)
- **Hepsi tek listede:** ana penceredeki yeni *Envanter* sayfası bütün Steam envanterlerini bir arada gösterir: kartlar, arka planlar, ifadeler, kart paketleri ve oyunlarının eşyaları. Steam kesintilerinden sonraki değeriyle, liste olarak ya da oyuna göre toplanmış; oyun, tür, durum ve fiyat filtreleriyle.
- **Hepsini elden çıkar:** *Gösterilen her şeyi sat* filtrenden geriye kalanları satışa koyar. Önce her eşyayı, adedi ve kesintilerden sonra eline geçeni görürsün; sen evet demeden hiçbir şey satılmaz. Hesaba göre Steam sonra her ilanın telefon uygulamasında onaylanmasını ister. Program bunu söyler ama senin yerine yapamaz.
- **Sevdiklerin kalır:** *Koru / korumayı kaldır* bir eşyanın satılmasını, mücevhere çevrilmesini ya da açılmasını önler. *Bu oyunun eşyalarını asla satma* bir oyunu tümüyle dışarıda bırakır. Belirlediğin fiyatın (varsayılan 2) üstündekiler yalnızca tek tek satışa konur.
- **Kendi kuralları:** en düşük fiyat, kalacak kopyalar, türler, günlük sınırlar, aralar, sütunlar ve çift tıklama doğrudan sayfada ayarlanır. Pazar penceresi kendi, daha temkinli kurallarını korur. Liste CSV dosyası olarak kaydedilebilir.
- **Yalnızca örnek verilerle denendi:** bunların hiçbiri henüz gerçek bir Steam hesabında denenmedi. Ucuz bir eşyayla başla.

### Tüm pazarın fiyat geçmişi (2.4.4)
- **“Tüm pazarın fiyat geçmişi” (varsayılan olarak kapalı):** Yaklaşık 460.000 eşyanın her birinin var olduğundan beri ne kadar tuttuğunu yüklüyor: önce seninkiler, yavaşça ve senin girişin olmadan. Bu kabaca altı ila yedi haftalık çalışma süresi ve yarım gigabayt demek; program ikisini de başlamadan önce hesaplıyor. Her yeniden başlatmadan sonra devam ediyor, duraklatılabiliyor ve envanterin ya da pazar listesi yüklenirken bekliyor. Kapsam, sıra, süre, hız ve boyut ayarlanabiliyor.
- **“Ne sıklıkla güncellensin”:** Kendi eşyaların (her gün) ve tüm pazar (7 günde bir, önceden 30) artık ayrı aralıklara sahip; her günden yılda bire ya da yalnızca elle. Tüm pazar her gün yüklenmeden önce program sayılarla uyarıyor: ayda yaklaşık 14 GB indirme.
- **Bir kez yüklenir, bedava sürer:** Sonrasında pazar listesinin her güncellemesi yeni fiyatı ekliyor. Pazar görünümünde 30 günlük bir sütun var ve grafik Steam'e yeniden sormadan açılıyor.

### Fazla kartları arkadaşlarla takas et (2.6.5)
- **Envanterde “Kart takası”:** program fazla kartlarını arkadaşlarının herkese açık envanterleriyle karşılaştırır ve bire bir takasları listeler, her zaman aynı oyun ve aynı tür. Başka kişileri takas bağlantılarıyla ekleyebilirsin.
- **Yalnızca bakar:** program asla teklif göndermez, kabul etmez ya da onaylamaz. Tam listeyi gösterir ve Steam'in takas sayfasını tarayıcında açar; teklifi kendin hazırlar, gönderir ve onaylarsın. Sohbet için bir mesaj kopyalanmaya hazırdır.
- **Ayarlarda “Kart takası”:** herkesin ne alabileceği, kaç kopyanın kalacağı, parlak kartlar, tamamlanmış rozetler, fiyat sınırı, atlanan oyunlar ve iki envanter arasındaki ara. Dar bir pencerede envanter artık kesik sekmeler yerine bir liste gösterir.

### Steam pazarı için fiyat alarmlı izleme listesi (2.6.1)
- **Envanterde “İzleme listesi”:** eşyaları envanterinden ya da tüm pazardan sağ tıkla veya bir pazar sayfasının bağlantısıyla ekle. Her biri için en düşük ve en yüksek istediğin fiyatı, yüzde olarak değişimi, süreyi ve kendi aralığını seçersin.
- **Yalnızca haber verir:** alarm asla bir şey almaz ya da satmaz ve Steam'e senin girişin olmadan sorar. Bir kez haber verir, fiyat geri dönünce yeniden hazır olur ve PC'ye ve telefona gelir. Sessiz saatlerde bitmelerini bekler.
- **Ayarlarda “Fiyat alarmı”:** ne sıklıkla denetlediği, hangi fiyatın geçerli olduğu, art arda kaç denetim gerektiği, hatırlatmalar, sessiz saatler ve iki soru arasındaki ara. Steam için fazla olursa kendiliğinden yavaşlar.

### Envanter her şeyi hatırlıyor (2.3.8)
- **İçerik ve fiyatlar kalıyor:** Envanter sayfası internet veya oturum olmadan bile son bilinen durumla hemen açılıyor. Eski fiyatlar kaybolmak yerine griye dönüyor. Eski bir fiyata göre asla satış yapılmıyor; önce Steam'e yeniden soruluyor.
- **“Fiyat geçmişi”:** Bir eşyaya sağ tıklamak, satılan adetlerle birlikte grafiğini gösteriyor; ayrıca 30 günlük eğilim sütunu ve CSV olarak dışa aktarma var. “Değerin seyri” envanterinin günden güne ne kadar ettiğini gösteriyor.
- **“Tüm pazar” (varsayılan olarak kapalı):** Yaklaşık 460.000 eşyayı fiyat ve teklifleriyle önbelleğe koyuyor ve aranabilir yapıyor. Yavaşça ve senin girişin olmadan soruyor, kaldığı yeri hatırlıyor ve duraklatılabiliyor. Tüm sınırlar ayarlanabilir.

### Envanter için bir seyir defteri (2.4.0)
- **Her eşyanın bir geçmişi var (varsayılan olarak kapalı):** Açıldığında envanterin her okunuşu neyin yeni, giden, artan, azalan, pahalanan ya da ucuzlayan olduğunu tarih ve saatle yazar. Steam bir oyunun envanterini vermezse o envanter gitmiş sayılmaz. Öncesi sonradan tamamlanamaz.
- **“Geçmiş”:** Yeni görünüm tüm değişiklikleri listeler; “Bir günde neler vardı” herhangi bir gün neyin olduğunu ve o zaman ne kadar ettiğini gösterir. Bir eşyaya sağ tıklayıp “Zaman içinde adet ve fiyat” seçmek grafiğini, listesini ve CSV olarak dışa aktarmayı gösterir.
- **Ne kadar süreceğini sen seçersin:** 3, 7, 14 veya 30 gün, 3 veya 6 ay, 1 yıl, tümü ya da kendi gün sayın; tüm eşyalar için veya tek bir eşya için. Daha kısa bir sürede eski kayıtlar silinmeden önce sorulur. Hiçbir gün eksik kalmasın diye envanter 24 saatte bir kendiliğinden okunabilir.
- **Grafikler** fiyat ve değer için artık 3, 7 ve 14 gün ile 6 ayı da sunuyor.

### Tüm envanteri kendi hızında sat (3.2.5)

- **Hızı sen belirlersin:** satış başlamadan önce önizleme, bir eşyanın ne sıklıkla satışa konacağını sorar: her 5, 10, 15, 30 veya 60 saniyede bir ya da 2 saniye ile 1 saat arasında herhangi bir sayı (varsayılan 10). Hepsinin ne kadar süreceğini ve ne zaman biteceğini hemen görürsün.
- **Steam Guard yetişebilsin diye:** istersen belirli sayıda eşyadan sonra daha uzun bir mola, çok fazla ilan onaysızken bekleme ve sıra seçimi (listedeki gibi, önce en pahalı veya en ucuz, oyun oyun). Onaylamak yine sana kalır, Steam uygulamasında.
- **İstediğin an duraklat:** bir çubuk neyin satışa konduğunu, sıradaki eşyanın ne zaman geleceğini ve ne kadar süre kaldığını gösterir. Ortasında duraklatabilir, sürdürebilir, durdurabilir veya hızı değiştirebilirsin. Satışa konmuş olan satışta kalır.
- **Android ve iPhone:** bilgisayar satış yaparken ana sayfa aynısını duraklatma, durdurma ve hız ile gösterir. Telefon asla satış başlatmaz ve onaylamaz.

## 🧩 Eksik kartları satın al (3.2.7)
Seçtiğiniz rozet seviyesine kadar her karttan kaç tane eksik olduğunu hesaplar ve Steam sayfasını doğru adetlerle açar. Oradaki düğmeye siz basarsınız; program asla bir şey satın almaz.

- **Her karttan doğru sayıda:** 5. seviye rozet için her karttan beş tane gerekir. 10 karttan 5'i sendeyse bu, eksik olanlardan beşer, sende olanlardan dörder tane demektir. Fazla kartlar ve rozetinin zaten ulaştığı seviyeler düşülür.
- **Tek set veya birçoğu birden:** setleri elle seç ya da öneriyi al; örneğin yalnızca başlanmış setler, yalnızca belli bir saatin üzerindeki oyunlar, yalnızca şu kadar set veya yalnızca bir bütçeye kadar. Çok pahalı bir kartı olan setleri atlayabilirsin.
- Steam'de fiyatları kontrol edin ve oradaki düğmeye basın. Steam satın alma emirleri oluşturur ve Steam Cüzdanınızda yeterli bakiye gerekir. Aldığınız kartlar bir hafta satılamaz veya takas edilemez. Hâlâ açık satın alma emirleri burada sayılmaz.
- **Nerede:** envanterde, ücretsiz araçların arasında ve *Envanter, rozetler ve pazar* penceresinde “Eksik kartları satın al” düğmesi. “Steam'de sepete” Steam'in sayfasını doldurulmuş olarak açar; hepsi tek sayfaya sığmazsa sayfalar art arda gelir.
- **Android ve iPhone'da da:** istatistiklerde ve kart sayfasında “Eksik kartları satın al”. Hesabı PC yapar, telefon Steam'in sayfasını kendi tarayıcısında açar; orada oturum açmış olman gerekir.
- **Yalnızca ilk on değil, hepsi:** bilgisayar artık telefon açık olsun olmasın, uygun tüm setlerin fiyatlarını azar azar okuyor. Steam’e yeterince yavaş soruyor, bu yüzden uzun bir liste birkaç saat sürüyor. Yeniden başlatmadan sonra kaldığı yerden devam ediyor. (3.9.8)
- **Eski fiyat tarihiyle birlikte görünür kalıyor:** eskiden altı saat sonra kayboluyor ve yine “fiyat bilinmiyor” oluyordu. Sepet hâlâ asla eski fiyatlara göre doldurulmaz; bilgisayar önce Steam’e yeniden sorar. (3.9.8)
- **Ne kadar ilerlediğini görüyorsun:** bilgisayar ve telefon örneğin “507 setten 120’si” gibi gösteriyor ve bir fiyatın neden hâlâ eksik olduğunu söylüyor. (3.9.8)
- **Önce başlananı bitirmek:** liste artık yalnızca her setin sıradaki rozeti için eksik olanı gösteriyor, böylece set başına 22 kart bir avuca iniyor. Seçilen rozet seviyesine kadar olan hesap tek dokunuş uzakta. (4.0.1)
- **İstediğiniz gibi sıralayın:** en az eksik kart, en ucuz, en çok oynanan veya ada göre, artık telefonda da. (4.0.1)
- **Ne kazandırır:** sayfa, sonraki Steam seviyesi için kaç rozet ve yaklaşık ne kadar para gerektiğini ve tüm açık setlerin birlikte kaç XP verdiğini söyler. Tamamlanmış setler ve hâlâ ücretsiz düşebilecek kartlar ayrı sayılır. (4.0.1)

## 🏅 Steam seviyen ve yukarı çıkmanın en ucuz yolu (3.3.5)

- **Neredesin:** Free Packages sekmesindeki “Steam seviyesi” penceresi seviyeni, XP'ni ve ne kadar eksik olduğunu gösterir. XP'nin nereden geldiğini ve daha yüksek bir seviyenin ne kazandırdığını da söyler: arkadaş listesinde daha çok yer, her on seviyede yeni bir vitrin ve daha sık takviye paketi.
- **En ucuz yol:** Bir sonraki seviyeyi, sonraki tam onluğu ya da kendi seçtiğin bir seviyeyi seç. Program eksik kartları en ucuz olan rozetleri seçer, elindeki kartlarla bedava yapabileceklerinden başlar ve fiyatı toplar.
- **Kurallar senin:** bir rozet seviyesi için ve hepsi için birer fiyat sınırı, bir rozetin en fazla kaçıncı seviyeye çıkacağı, parlak kartlarla ya da onlarsız. Sana hâlâ kart düşürecek oyunlar, sen istemedikçe dışarıda kalır.
- **Kendiliğinden hiçbir şey satın alınmaz:** Steam'in kendi sayfası eksik kartlarla açılır ve düğmeye orada sen basarsın. Bir sonraki alımdan önce o set yeniden okunur, böylece hiçbir şey iki kez alınmaz.
- **Android ve iPhone'da da:** Kitaplıktaki “Steam seviyesi” sayfası seviyeyi, hedefi ve listeyi gösterir. Bilgisayarı yönetebilen telefonlar onun Steam'e yeniden sormasını ve daha ucuz set aramasını sağlayabilir. Hangi telefonların göreceğini bilgisayarda seçersin.
- Bunun için Steam Web API anahtarın ve herkese açık bir profil gerekir; kartlı yol için Steam'in sitesinde oturum açman da gerekir. İstersen program düzenli olarak bakar ve her yeni seviyeyi haber verir; başlangıçta kapalıdır.
- **Tek söz etmeyen boş liste yok artık (3.7.5):** sonraki seviyeye giden yolda bir şey yoksa masaüstü uygulaması ve telefon uygulaması artık nedenini ve neyin işe yarayacağını söylüyor, örneğin rozetlerin tamamlandığı ya da oyunlar hâlâ ücretsiz kart verdiği için. Steam sayfayı yine değiştirirse bunu da söylüyorlar.

## 🩺 Steam denetimi, Steam bir şeyi değiştirince fark eder (3.3.7)

- **Ne yapar:** Steam bazen sayfalarını hiçbir şey söylemeden yeniler ve bu programda bir liste boş kalır. Free Packages sekmesindeki “Steam kontrolü” penceresi, programın normalde de sorduğu 26 soruyu Steam'e sorar ve her birinde yanıtın beklendiği gibi olup olmadığını ve kime gerektiğini gösterir.
- **Asıl sorunu söyler:** Steam bir şeyi mi değiştirdi, oturumunun süresi mi doldu, Web API anahtarın mı kabul edilmiyor, profilin mi gizli, yoksa Steam'de kısa bir arıza mı var? Her satırda sade bir açıklama ve ne yapabileceğin yazar.
- **Kopyalanacak bir rapor:** Tek düğme sonucu metin olarak kopyalar, böylece onarım doğru yerden başlar. İçinde anahtar, hesap adı ya da yanıtlarından herhangi bir şey yoktur.
- **İstersen kendiliğinden:** Program düzenli olarak bakar, Steam farklı yanıt verince ve yeniden çalışınca haber verir. Yalnızca ikinci bir bakış da aynı şeyi bulursa konuşur; kısa bir hıçkırık sessiz kalır. Başlangıçta kapalıdır.
- **Android ve iPhone'da da:** Kitaplıktaki “Steam kontrolü” sayfası her satırı gösterir, ilgi isteyenler en üsttedir. Bilgisayarı yönetebilen telefonlar bir denetim başlatabilir. Hangi telefonların göreceğini bilgisayarda seçersin.
- Yalnızca okur: hiçbir şey alınmaz, satılmaz ya da değiştirilmez. Anahtarını ya da oturumunu gerektiren sorular bunlar yoksa atlanır ve her soruyu tek tek kapatabilirsin.

## 💖 İstek listesi ve indirim alarmı (0.7.5)
Free Packages sekmesinde *İstek listesi …*: bugünkü fiyatlar, indirimler ve indirim bitişiyle listeniz. **İndirim alarmı** her N saatte kontrol eder (`wishlist_check_hours`) ve bir oyun minimum indiriminize (`wishlist_min_discount`, varsayılan %50) veya fiyat sınırınıza (`wishlist_max_price`) ulaştığında günlüğe bir satır yazar. Her fiyat bir kez bildirilir.

### İstek listen için istek fiyatları (3.3.3)

- **Ne kadara olsun, sen söyle:** İstek listendeki her oyunun kendi fiyatı, en az indirimi ya da “yalnızca en düşük fiyatında” koşulu olabilir. Koşul sağlanınca haberin olur. Diğer oyunlar genel kurallarına uyar, tek tek oyunları da susturabilirsin.
- **Gerçekten ucuz mu?** Liste bugünkü fiyatın yanında en düşük fiyatı gösterir. Kendi ücretsiz IsThereAnyDeal anahtarınla bu, Steam'de görülmüş en düşük fiyattır; anahtar yoksa program kendi gördüğü fiyatları kullanır.
- **Bir kez ve zamanında:** PC'de, telefonda ve istersen Discord gibi yerlerde bir mesaj, her fırsat için yalnızca bir kez. İstersen fırsat bitmeden birkaç saat önce de hatırlatır. Şimdiye kadar yalnızca günlükte bir satır vardı. Program asla bir şey satın almaz.
- **Android ve iPhone'da da:** Kütüphanedeki “İstek listesi ve indirim alarmı” sayfası fiyatları, en düşük fiyatları ve fırsatların bitişini arama ve filtrelerle gösterir. PC'yi yönetebilen telefonlar orada istek fiyatı belirleyebilir. Listeyi hangi telefonların göreceğini PC'de seçersin ve telefon hiçbir şey saklamaz.

## 📅 Çıkış takvimi (2.8.1)
Steam istek listenizdeki oyunların ne zaman çıkacağını gösterir ve önceden haber verir. Steam bazı oyunlar için kesin günü, bazıları için yalnızca ayı, çeyreği ya da yılı belirtir; bunlar ayın altında durur, çünkü takvim asla gün uydurmaz. Oturum açmak gerekmez, ancak liste herkese açık olmalı ya da bir Web API anahtarı girilmelidir.

- **Takvim olarak istek listen:** *Ücretsiz paketler → Çıkış takvimi* her oyunu resmiyle birlikte çıktığı günde gösterir; ay ay ya da geri sayımlı liste olarak. Tek tık mağaza sayfasını açar.
- **Zamanında haber verir:** bir gün önce, oyun çıktığında, tarih açıklandığında ve ertelendiğinde mesaj alırsın. Bilgisayarda, telefonda ve istersen Discord ve benzerlerinde. Tek tek oyunlar sessize alınabilir.
- **Asla gün uydurmaz:** Steam yalnızca ay, çeyrek ya da yıl söylüyorsa oyun uydurma bir günde değil, ayın altında durur.
- **Yanında götür:** bütün kesin günler Google Takvim, Outlook ya da telefon için takvim dosyası olarak kaydedilebilir. Giriş gerekmez, ama liste herkese açık olmalı ya da bir Web API anahtarı girilmeli.

## 📰 Oyunlarının haberleri (3.2.4)
Oyunlarının yapımcılarından yama notları ve haberler, Steam'in yayımladığı gibi. Oturum açmak ve anahtar gerekmez. Steam'e oyun oyun sorulur: oynadıkların için sık, geri kalanı için seyrek.

- **Tüm oyunların için tek liste:** *İstatistikler* sayfasındaki “Oyunlarının haberleri” düğmesi, sahip olduğun oyunların yama notlarını ve duyurularını en yenisi başta olacak şekilde gösterir. Yalnızca yama notları, yalnızca okunmamışlar, yalnızca yıldızlı oyunlar ya da arama. Metni doğrudan uygulamada okursun, yapımcılar çevirdiyse kendi dilinde. Çalışan bir oyuna sağ tıklamak onun kendi haberlerini açar.
- **İstersen haber verir:** Sevdiğin oyunlara yıldız ver, yeni bir şey çıkınca mesaj al: PC'de, telefonda ve istersen Discord gibi yerlerde. Birden çok yazı tek mesajda toplanır.
- **Steam'i yormaz:** Oturum açmadan ve anahtarsız. Uygulama oyunları tek tek sorar, saatte en çok 240 kez: oynadıkların için sık, geri kalanı için seyrek. Büyük bir kütüphanede her oyunun bir kez sorulması bir iki gün sürer. Ne sıklıkta ve hangi oyunlar için sorulacağı ayarlanabilir.
- **Android ve iPhone:** Aynı liste uygulamanın *Kütüphane* sayfasından açılır, her oyun sayfası da kendi haberlerine götürür. Bir cihazda okuduğun, hepsinde okunmuş sayılır.

## 🔑 Anahtar etkinleştirme (0.7.4)
Birçok Steam anahtarını aynı anda yapıştırın; program Steam'in sınırına uyarak sırayla etkinleştirir. Sonuç listesi (`keys_redeemed.json`) anahtarları yalnızca **maskelenmiş** saklar.

## 💾 Oyun kayıtları (0.7.8)
Bu PC'de Steam Cloud kaydı olan her oyunu gösterir. Seçili veya tüm oyunları ZIP olarak yedekleyin, oyun başına en yeni N tanesini tutun (`savegame_keep`), herhangi bir yedeği geri yükleyin. Her geri yüklemeden önce mevcut dosyalar önce yedeklenir. Başka bir PC'ye: yedek klasörünü kopyalayın, orada seçin ve geri yükleyin.

**Steam Cloud dışındaki kayıtlar (1.3.9):** Ludusavi veritabanı (açık manifest, gerektiğinde indirilir, önbellekte, ETag ile haftalık güncellenir) sayesinde pencere AppData, Belgeler, oyun klasörü ve kayıt defterindeki kayıtları da bulur. Her konum taşınabilir saklanır (`<winAppData>/…`). Seçenekler: oyunlar, konumlar, diğer sistemler, Proton, kayıt defteri, güvenlik frenleri – temel görünüm artı „Gelişmiş”. Lisans: Ludusavi Manifest MIT, veriler PCGamingWiki CC BY-NC-SA 3.0.

**Kayıt dosyası düzenleyici (1.4.1):** *✏ Kaydı düzenle…* seçilen oyunun kayıt dosyalarını açar ve tek tek değerleri değiştirir: JSON, INI/CFG, XML, plist, SQLite, kayıt defterindeki Unity PlayerPrefs ve gzip/zlib kayıtları kendi biçiminde, geri kalanı hex olarak (sayı ve metin arama, bayt değiştirme). Yalnızca değiştirilen değerler yazılır, geri kalanı bayt bayt aynı kalır. Her kaydetmeden önce dosya `savegames/editor/<AppID>/` klasörüne kopyalanır (*Geri al* onu geri getirir); oyun dosyayı bu arada değiştirdiyse hiçbir şey yazılmaz. Önce oyunu kapatın. 22 seçenek (`save_editor_*`).

**Yeni ana sekme *💾 Kayıtlar* (1.4.7):** kitaplığındaki her oyun tek listede, yanında bu bilgisayarda bulunan kayıtlar (Steam Cloud klasörleri ve Ludusavi konumları): kaynak, dosyalar, boyut, son değişiklik ve şimdiye kadarki yedekler. Ada veya AppID'ye göre ara, tüm oyunları, yalnızca kayıtlı ya da yalnızca kayıtsız olanları göster ve ada, son değişikliğe, boyuta veya AppID'ye göre sırala – o an ne idle'da olursa olsun. *✏ Kaydı düzenle…*, *💾 Şimdi yedekle*, *📂 Klasörü aç* ve *Konumları göster* seçili oyun için çalışır; *📄 Herhangi bir dosya aç…* aramanın bulamadığı bir kaydı açar. Önceden düzenleyici dört tık derinde, *Ayarlar → Ekstralar → Kayıtlar* altındaydı. *✏ Kaydı düzenle…* o oyunun düzenleyicisini hemen açar, *🗂 Kayıtlar …* yedek penceresini oyun seçili olarak açar. sekme açılınca otomatik ara, kitaplıkta olmayan oyunların kayıtlarını da listele, yedekleri göster ve çift tıkın ne yapacağı (düzenle, konumlar, klasör, yedek). `config.json` içinde saklanır (`savetab_*`).

**Anlaşılır oyun kayıtları, hile menüsü ve modlar (1.5.7):**
- **Anlamsız karakterler yerine para:** para, deneyim, kurabiye veya küreler sade değerler olarak görünür; hızlı düğmeler (+1.000.000, ×10, Maks.) ve “her şeyi onar” ya da “tüm beceriler” gibi hazır hileler vardır. İlk oyunlar: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Hileler ve düz metin:** kayıtlar sekmesindeki bu yeni düğme, oyunların kendi kodlarını, konsol komutlarını ve başlatma seçeneklerini de gösterir (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, toplam 20 oyun) ve tamamlanmış bir kaydı yerine koyar (Tomb Raider 2013, Just Cause 2).
- **Kendi GitHub deposundan modlar:** tek tıkla kurulur, güncellenir ve kaldırılır, ilki Buckshot Mod Menu. Bir kurulum yalnızca sağlama toplamı GitHub'ın bildirdiğiyle aynıysa başlatılır.
- **Yalnızca çevrimdışı:** çevrimiçi oyunlar ve hile korumalı oyunlar kilitli kalır. Her kayıt değişiklikten önce yedeklenir, sonra yeniden okunur. Kamyon değerleri gerçek kayıtlarla denendi, ama henüz çalışan oyunda denenmedi. Seçenekler: `config.json` içinde `cheats_*`, kendi oyun açıklamalarınız dahil.

**Steam dışı oyunların kayıtları, daha güvenli kayıt defteri (2.5.5):**
- **Steam dışı oyunlar:** Kayıtlar sekmesi artık Steam'e kendi eklediğin oyunların ve belirttiğin klasörlerdeki oyunların kayıtlarını da bulur. Onları Ludusavi veritabanında arar (Steam'de olmayan yaklaşık 2.700 oyun ve başka yerlerde de bulunanlar).
- **Kendi oyunların:** Hiçbir listenin bilmediği her şey için bir ad gir ve klasörleri ya da dosyaları seç. Yedekleme ve geri yükleme diğer oyunlardaki gibi çalışır. Tüm sürücüler ve Belgeler gibi klasörler kabul edilmez.
- **Kayıt defteri güvenle geri yüklenir:** Geri yüklemeden önce artık mevcut kayıt defteri anahtarları da yedeklenir ve soru bu anahtarları gösterir. Yalnızca veritabanının bu oyuna verdiği anahtarlar yazılır; yedekteki diğer her şey dışarıda kalır. Yedeğin bir parçası bozuksa hiçbir şey değiştirilmez.
- **Yarım değer yok:** Unity oyunları bazı sayıları, yedeklerin eskiden ortadan kestiği alışılmadık bir biçimde saklar. Artık bayt bayt korunurlar. Yeni seçenekler: tüm kullanıcıların anahtarları, yeni değerleri koruma ya da tam geri yükleme, boyut sınırı. Linux'ta Proton ile çalışan oyunların kayıt defterindeki kayıtları henüz kapsanmıyor.

### Oyun kayıtları kendiliğinden yedeklenir (3.3.4)

- **Oyna, bırak, güvende:** Bir oyunu kapattığında program onun kayıtlarını kopyalar. Önce son yedekle karşılaştırır, böylece hiçbir şey değişmediyse hiçbir şey iki kez kopyalanmaz.
- **Kendi arkasını toplar:** Oyun başına beş otomatik yedek kalır, ya da kaç tane istersen. En yüksek yaşı ve kaplayacağı alanın sınırını da belirleyebilirsin. En yenisi her zaman kalır; elle yaptığın yedekler bu sırada asla silinmez.
- **Kurallar senin:** tüm oyunlar, yalnızca bazıları ya da bazıları dışında hepsi. İstersen bir oyun başlarken veya oynarken birkaç dakikada bir de yedeklenir. “Değişenleri yedekle” düğmesi bunu tüm oyunlar için hemen yapar. Yalnızca bir şey ters gittiğinde, her yedekten sonra ya da hiç haber verilmez; seçim senin.
- **Android ve iPhone'da da:** Kitaplıktaki “Kayıtlar” sayfası hangi oyunların yedeği olduğunu, tarihini ve boyutunu gösterir. Bilgisayarı yönetebilen telefonlar oradan yedek başlatabilir. Telefona hiçbir zaman dosya gitmez, geri yükleme yalnızca bilgisayarda yapılır.
- Program çalıştığı sürece ve Steam üzerinden başlattığın oyunlarda işler. Mac'te Steam hangi oyunun çalıştığını söylemez, bu yüzden orada yalnızca düğme vardır. Başlangıçta kapalıdır; ayarlardan açabilirsin.

## 💽 Disk alanı ve kurulumlar (0.7.6)
Boş alanıyla her Steam kütüphane klasörü, boyuta ve son oynanmaya göre her kurulu oyun, *Klasörü aç*, *Steam'de kaldır*. **Artıklar** (gölgelendirici önbelleği, atölye dosyaları, artık olmayan oyunların yarım indirmeleri) yalnızca **çöp kutusuna** gider – asla kalıcı silinmez, oyun klasörüne asla dokunulmaz.

### Sürücü dolunca hangi oyunlar gidebilir (3.4.0)

- **Açık bırakmak oynamak değildir:** Steam, açık bırakılan her oyuna “son oynama: bugün” yazar. Program önce kendi açık bırakma sürelerini çıkarır ve gerçekten yıllardır dokunmadıklarını görürsün.
- **Yalnızca gerektiği kadar:** kaç GB boş kalması gerektiğini sen söylersin. Program buna yetecek kadar oyunu işaretler, önce uzun süredir oynamadığın büyükleri, ve ondan önce Steam'in silmeyi unuttuklarını sayar.
- **Kaldıran Steam'dir:** sen seçersin, Steam her oyun için bir kez daha sorar. Liste hangi oyunların kayıt yedeği olduğunu gösterir, bir düğme eksikleri önce oluşturur. Açık bırakmak için oyunun kurulu olması gerekmez.
- **Senin kuralların:** belirli bir GB'nin ya da sürücü payının altında uyar; önce en büyükler, en uzun süredir oynanmayanlar ya da en az oynananlar; yeni oynanan, yeni kurulan ve çok oynananlar kalır; tek tek oyunlar ve sürücüler tamamen dışarıda bırakılabilir.
- **Android ve iPhone'da da:** kitaplıktaki “Yer aç” sayfası her sürücüyü ve aynı listeyi gösterir. Bilgisayarı yönetebilen telefonlar bir oyunu koruyabilir. Telefondan hiçbir şey kaldırılamaz.
- Liste “Kurulum ve disk alanı” penceresindeki “Yer aç” sekmesindedir. Dolmak üzere olan sürücü mesajı, ayarlarda “Dolu sürücülerde yer aç” altında açana kadar kapalıdır. Yalnızca bu programın not ettiği süreler çıkarılabilir.

## 🗂 Koleksiyonları düzenleme (0.8.0, isteğe bağlı)
İşaretlenen kurallara göre ek Steam koleksiyonları oluşturur: tür, oyun süresi grupları, kurulu, ücretsiz lisanslar, %100 başarım. **Varsayılan olarak hiçbir şey olmaz.** Kendi koleksiyonlarınıza asla dokunulmaz – program yalnızca kendi önekiyle (`SIA · `) koleksiyon yazar. Steam kapalı olmalıdır; önce bir yedek oluşturulur, *Yedeği geri yükle* değişiklikleri geri alır.

### Kurallara göre kendiliğinden dolan koleksiyonlar (1.5.3)
- **“Tüm demolar”, “başarımları %100 olan tüm oyunlar”, “%90 ve üzeri puanlı her şey”:** *🏷 Koleksiyonları düzenle* bölümünde her kural bir Steam koleksiyonunu dolu tutar – ya da tür, ana etiket, değerlendirme, içerik türü, çıkış yılı veya geliştirici başına bir tane.
- **Şablonlar ve kural düzenleyici:** *Şablondan* altında 16 hazır kural ya da 28 koşuldan kendi kuralların (içerik türü, tür, etiketler, değerlendirme, başarımlar, oynama süresi, fiyat, Steam Deck, kendi koleksiyonların …); “hepsi” veya “en az biri” ile birleştirilir. En küçük boyut, “yalnızca en iyi 20” ve istisnalar *Gelişmiş* altındadır; uyan oyun sayısı anında görünür.
- **Önizleme ve yedek olmadan hiçbir şey yazılmaz:** önizleme giren (＋) ve çıkan (−) her oyunu gösterir, yalnızca değişen koleksiyonlar yazılır ve yedek önce aslıyla karşılaştırılır. Mağaza verileri eksik olduğu sürece yazma kilitlidir. Kendi koleksiyonlarına asla dokunulmaz.
- **Koleksiyon kurallarında (1.9.0):** bitirme süresi, bunun oynanan kısmı, son oynamadan bu yana geçen günler ve ProtonDB yeni koşullardır; böylece “Steam Deck onaylı ve 10 saatten kısa” tek bir kuraldır. Yeni şablonlar arasında *Ustalaşılan* (%100 başarım ve bitirme süresinden uzun oynanmış) ve *Yarım bırakılan* (başlanmış, bitmemiş ve aylardır dokunulmamış) var. ProtonDB'ye her seferinde tek oyun sorulur ve yalnızca diğer tüm koşulları sağlayan oyunlar için. Yanıtlar saklanır. Bir not eksik olduğu sürece koleksiyon yazma kilitli kalır, böylece hiçbir oyun yanlışlıkla çıkmaz. Bitirme süreleri kendi ücretsiz anahtarınla IGDB'den ya da elle girdiğin sürelerden gelir.

## 🧹 Steam artıkları
Boş `shadercache` klasörlerini ve kaldırılan oyunların sahipsiz kayıt defteri anahtarlarını siler (varsayılan açık, `cleanup_steam_leftovers`). *Steam artıklarını temizle* ve *Steam'i yeniden başlat* düğmeleri.

## 👥 Steam hesapları (1.5.9)
- **Giriş yapmak yerine tek tık:** *Ayarlar → Steam hesapları*, Steam'in bu bilgisayarda zaten hatırladığı hesapları gösterir. Program çalışanları durdurur, Steam'i kapatır, diğer hesabı ayarlar ve Steam'i yeniden başlatır. Parolalar asla okunmaz, sorulmaz veya kaydedilmez.
- **Her hesap kendi verilerini korur:** biten oyunlar, Free Packages geçmişi, oyun süresi ve başarım ayarları, hariç tutulanlar, Web API anahtarı ve mağaza girişi tek bir hesaba aittir ve onunla geri gelir. Neyin ayrı tutulacağını sen seçersin. Bir program hesap değiştirirse diğeri de onu izler.
- **Hiçbir şey kaybolmaz:** iki Steam ayarı her geçişten önce yedeklenir ve hata olursa geri konur, çökme yüzünden yarım kalan geçiş sonraki başlatmada tamamlanır, ardından program gerçekte kimin giriş yaptığını denetler.
- **Geçişten sonra** varsayılan olarak hiçbir şey başlamaz; istersen önceden çalışanlar ya da o hesapta en son çalışanlar başlar. *Gelişmiş* altında: bekleme süreleri, yedek sayısı, çevrimdışı mod, Steam'i küçültülmüş başlatma, giriş adlarını gösterme (`config.json` içinde `account_*`).
- Hesap ekleme: Steam'de “Hesap değiştir”i seçin (“Oturumu kapat” değil), bir kez giriş yapın ve “Beni hatırla”yı işaretleyin.

## 🎪 Steam etkinlikleri (1.6.2)
- **Ne var, ne kaldı:** *Ayarlar → Steam etkinlikleri* şu anki Steam indirimini, ücretsiz öğelerinden kaçına sahip olduğunu, bugün ne yapıldığını ve sonraki indirimlerin, festivallerin ve Next Fest'in tarihlerini gösterir.
- **Önce sadece hatırlatma:** varsayılan olarak program yalnızca haber verir, bu bilgisayarda ve telefonda, ve her mesaj bir kez gelir. İzin verirsen her gün keşif listeni gezer, ama yalnızca indirim bunun karşılığında bir şey verdiği sürece ve her oyundan sonra ara vererek. Varsa günün ücretsiz çıkartmasını da alır.
- **Asla para, puan ya da oy yok:** hiçbir şey satın alınmaz, puan harcanmaz ve Steam Ödülleri'ndeki oyun sana kalır. Listedeki oyunlar sonrasında görüntülenmiş sayılır. Steam bir şeyi değiştirirse program bunu söyler ve tahmin etmek yerine durur.
- **Çok sayıda seçenek** *Gelişmiş* altında: hangi liste, günde kaç tane, ara, saat, hangi mesajlar, kaç gün önce (`config.json` içinde `event_*`). İki program ilerlemeyi paylaşır, hiçbir şey iki kez yapılmaz. Taklit bir Steam ile denendi; giriş gerektiren adımlar henüz gerçek bir hesapta çalışmadı.
- Telefonda 1.6.2 sürümü gerekir ve mesaj bilgisayardaki programın dilinde görünür. Yardımcı iki programın pencerelerinde çalışır, sunucu modunda çalışmaz.

## 📸 Ekran görüntüleri ve Atölye dosyaları tek pencerede (1.6.3)
- **Bu bilgisayardaki tüm ekran görüntüleri:** oyuna göre sıralı, önizleme, arama, filtre ve boyutla. Oyun adları bilgisayarından gelir, yani çevrimdışı da çalışır.
- **Güvenlik ağıyla silme:** Steam kapalı olmalı, program önce sorar ve her resim bir yedek ZIP'e girer. Tek tık her şeyi geri getirir, Steam'in listesindeki kayıt dahil.
- **Dışa aktarma ve ekleme:** resimleri okunur adlarla ZIP veya klasör olarak kaydet ya da kendi PNG ve JPG resimlerini Steam'in ekran görüntüsü listesine koy. Program hiçbir şey yüklemez veya yayınlamaz, bunu Steam'de kendin yaparsın.
- **Atölye:** indirilen her öğe adı, boyutu ve durumuyla: güncel, yeni sürüm bekliyor, eksik, Atölye'den kaldırılmış. Artık yüklü olmayan oyunların kalıntıları sorulduktan sonra çöp kutusuna gider.
- **Seçenekler:** `config.json` içinde `shots_*` ve `workshop_*`. Şimdiye kadar yalnızca uydurma Steam klasörleriyle denendi, gerçek biriyle değil.

### Ekran görüntüleri kendiliğinden kendi klasörünüze gelir (3.3.8)

- **F12'ye basın, oynamaya devam edin, sonra kolayca bulun:** Steam, ekran görüntülerini adı yalnızca sayılardan oluşan klasörlerde saklar. Oyunu bitirdiğinizde program her yeni görüntünün bir kopyasını “Half-Life 2 2026-12-28 21-04-10.jpg” gibi okunur bir adla ve her oyun için ayrı klasörle klasörünüze koyar.
- **Üstelik bulutunuzda bir yedek:** Proton Drive, OneDrive veya başka bir hizmetin eşitlediği bir klasör seçin, resimler oraya da gider. Programın kendisi hiçbir şey yüklemez.
- **Asıl dosyalar olduğu gibi kalır:** Steam'in klasörü yalnızca okunur, sizin klasörünüzde hiçbir şey silinmez veya değiştirilmez. Zaten orada olan bir resim iki kez kopyalanmaz, attığınız bir kopya da geri gelmez.
- **Kurallar sizin:** tüm oyunlar, yalnızca bazıları veya bazıları dışında hepsi; oyuna, yıla ya da aya göre sıralama; elinizdeki resimler de ya da yalnızca yenileri. Program sürücüde yer bırakır (başka bir değer seçmezseniz 1000 MB) ve yalnızca bir şey ters gittiğinde haber verir.
- **Android ve iPhone'da da:** kitaplıktaki “Ekran görüntüleri” sayfası her oyunun kaç resmi olduğunu ve kaçının kopyalandığını gösterir. PC'yi kontrol edebilen telefonlar yenilerini kopyalatabilir. Telefondaki küçük önizlemeler siz PC'de izin verene kadar kapalıdır, çünkü ekran görüntülerinde sohbetler veya adlar görünebilir.
- Program çalıştığı sürece işler ve siz açana kadar kapalıdır: ayarlarda “Ekran görüntülerini otomatik kopyala” altında veya “Ekran görüntüleri ve Atölye” penceresinde. Gizli oyunların resimleri siz istemedikçe dışarıda kalır.

## 🖼️ Tüm Steam mağazasının resimleri önceden (1.7.4)
- **Bütün mağaza diskinizde:** ayarlardaki bir seçenek, tüm Steam mağaza sayfalarının resimlerini tek bir dosyaya yükler. Mağaza araması ve Free Packages resimlerini böylece hemen, internet olmadan da gösterir. Varsayılan olarak kapalıdır.
- **Boyutu başlamadan önce bilirsiniz:** program birkaç gerçek resim yükler ve geri kalanın ne kadar yer ve zaman istediğini söyler. Aralık 2026'da tüm mağaza için ölçüldü: normal boyutta yaklaşık 12 GB, küçükte 3 GB, büyükte 25 GB, arka planda birkaç saat.
- **Siz seçersiniz:** tüm mağaza, yalnızca kütüphaneniz veya yalnızca istek listeniz; oyunlar, DLC'ler, demolar ve daha fazlası; resim boyutu, klasör, GB sınırı, hız ve saat (`spic_*`). Siz oynarken ara verir.
- **Durdurun ve sürdürün:** istediğiniz an duraklatın, yeniden başlatınca kaldığı yerden devam eder. İki program aynı dosyayı kullanır ve hiçbir resmi iki kez yüklemez. Silmeden önce her zaman sorulur.
- **Resimler için daha fazla bellek:** 64 yerine 256 MB, en fazla 8 GB (`qt_pic_memory_mb`).

## 🗃️ Yılın özeti (1.9.8)
- **Bilgisayarının personel dosyası:** istatistik sayfasındaki *Yılın özeti* düğmesi beş sayfalık bir dosya açar: Puantaj, Vardiyalar, Görevler, Ödüller, Referans. Her sayfa resim olarak kaydedilebilir.
- **Yalnızca kanıtlananlar:** kaydedilen çalışmaları ve Steam'deki başarım zamanlarını sayar, hiçbir şeyi tahmin etmez ve verilerin hangi günden başladığını söyler. İlk açılışta programın kendi günlüğünden daha eski çalışmaları okur. Birden fazla Steam hesabı varsa bunu yapmaz, çünkü günlük çalışmanın kime ait olduğunu söylemez.
- **İki program da not tutar:** hangi oyunun ne zaman çalıştığı ve ücretsiz bir paketin ne zaman alındığı artık kalıcı olarak saklanır: veri klasöründe yıl başına küçük bir dosya (`play_history_2026.json`). Bilgisayarında kalır.
- **Altı seçenek:** örneğin listedeki oyun sayısı, oyun adlarını gizlemek ya da espri yerine sade cümleler.

**Steam Replay (2.6.8)**

- **Altıncı sayfa, “Steam Replay”:** yılın özeti artık Steam’in saydıklarını da gösteriyor: saatler, oyunlar, başarımlar, art arda günler, aylık saatler ve en çok oynanan oyunlar, uygulamanın kayıtlarının yanında.
- **Tahmin yok:** Steam 1 Ocak – 14 Aralık arasını tüm cihazlarında sayar, uygulama yalnızca bu bilgisayarda başlattıklarını. Sayfada bu yazar. Steam sayı vermezse nedeni görünür ve bir düğme Replay’i Steam’in sayfasında açar.
- **Dürüst not:** okuma, gerçek herkese açık Replay’lerle denendi. Gizli bir Replay için Steam oturumun veya Web API anahtarın gerekir; bu şimdilik yalnızca taklit bir Steam ile denendi.

## 🏆 En nadir başarımların için bir kupa dolabı (3.4.3)

- **Önce en nadirler:** Steam bir başarımın ne kadar nadir olduğunu yalnızca oyun oyun gösterir. “Kupa dolabı” tüm kütüphanendeki açılmış başarımları tek listede toplar ve her birine oyuncuların ne kadarının sahip olduğunu yazar.
- **Puanlar:** ne kadar nadirse o kadar çok: herkeste olan için 1 puan, %1 ise 100 puan, %0,1 ve altında 1000 puan. Ayrıca %1, %5, %10, %25 ve %100'e kadar kaç tane olduğunu görürsün.
- **Üç liste:** başarımlar, puanları ve en nadir başarımlarıyla oyunlar ve son eklenenler. İçlerinde arama yapabilir, CSV tablosu olarak kaydedebilirsin.
- **İstersen bu programın yardımı olmadan:** “Yalnızca bu programın yardımı olmayan oyunlar” anahtarı, başarım modunun çalıştığı her oyunu dışarıda bırakır. Geriye kalanı gerçekten sen kazandın.
- **İstersen nadir bir başarım için bildirim:** yüzde kaçtan itibaren olacağını ve tüm oyunlar için mi yoksa yalnızca yardımsız olanlar için mi olacağını sen seçersin. Sen açana kadar kapalıdır.
- **Android ve iPhone'da da:** kütüphanedeki “Kupa dolabı” sayfası aynı listeleri ve anahtarı gösterir. Telefon bunların hiçbirini saklamaz.
- “İstatistikler” sayfasındaki “Kupa dolabı” düğmesiyle açılır. Web API anahtarın gerekir ve Steam'de “Oyun ayrıntıları” herkese açık olmalıdır. Büyük bir kütüphane aralarla parça parça sorulur, sonra yalnızca yeni başarımı olan oyunlar sorulur. Tek tek oyunları ve binlerce başarımı olanları dışarıda bırakabilirsin.

## 📚 Utanç yığınını eritmek (3.4.4)

- **Hâlâ bekleyenler:** “Utanç yığını” tüm kütüphaneni şu gruplara ayırır: Hiç dokunulmamış, Oynuyorum, Yarım kalmış, Bitmiş, Ustalaşılmış, Vazgeçilmiş, Sonu yok.
- **Yalnızca gerçekten oynadığın sayılır:** idle süresi düşülür ve bu programın açtığı başarımlar sayılmaz. Kimsenin oynamadığı %100'lük bir oyun yığında kalır.
- **Sırada ne bitirilmeli:** oyunlar seçtiğin sırada, her biri kalan süresiyle. Tüm yığının kaç saat istediğini ve senin temponla ne zaman biteceğini de görürsün.
- **Senin sözün geçer:** bir oyunun durumunu ve bitirme süresini elle ayarlayabilir, tek tek oyunları dışarıda bırakabilir ve listeleri CSV tablosu olarak kaydedebilirsin.
- **Mesajlar yalnızca istersen:** bir oyunu bitirdiğinde ve haftada ya da ayda bir yığının durumu için. İkisi de sen açana kadar kapalıdır.
- **Android ve iPhone'da da:** kütüphanedeki “Utanç yığını” sayfası aynı listeleri gösterir. Kontrol yetkisi olan bir telefon bir oyunun durumunu da ayarlayabilir. Telefon bunların hiçbirini saklamaz.
- “İstatistikler” sayfasındaki “Utanç yığını” düğmesiyle açılır. Bunun için Steam'e hiçbir şey sorulmaz. Bitirme süreleri kendi ücretsiz anahtarınla IGDB'den ya da senden gelir; onlar olmadan da hiç dokunmadıklarını görürsün.

## 📥 Steam'in indirmeleri bir bakışta (3.4.6)

- **Ne iniyor, ne bekliyor ve neden:** “Steam indirmeleri”, güncel olmayan her oyunu ilerlemesi, hızı ve kalan süresiyle gösterir ve bitenlerin listesini tutar.
- **Idle artık güncellemelerini engellemez:** Steam'de izin vermedikçe bir oyun çalışırken indirme yapmaz ve Steam için idle'daki oyun çalışan bir oyundur. “Idle, indirmelere yol versin” ile oyun süresi, başarımlar ve kartlar her şey inene kadar durur, sonra kendiliğinden devam eder. Sen açana kadar kapalıdır; “Şimdi yol ver” düğmesi bunu bir kez yapar.
- **PC bunun için uyanık kalır:** Steam bitirmeden uyumaz. Sonrasında ne olacağına “Bilgisayar uykusu” altında sen karar verirsin; istersen tek başına indirmeler de onu kapatabilir.
- **Yalnızca istersen mesaj:** biten her oyun için ya da her şey indiğinde bir kez, bir de Steam bir indirmeyi beklettiğinde.
- **Android ve iPhone'da da:** kütüphanedeki “Steam indirmeleri” sayfası aynısını gösterir. Kontrol yetkisi olan bir telefon idle'ın yol vermesini ya da devam etmesini sağlayabilir. Telefon bunların hiçbirini saklamaz.
- “İstatistikler” sayfasındaki “Steam indirmeleri” düğmesiyle açılır. Steam'in dosyaları yalnızca okunur, ayarları asla değiştirilmez ve bunun için internette Steam'e hiçbir şey sorulmaz. Ne kadar yakından izlediği, Steam'in bu dosyaları ne sıklıkla yazdığına bağlıdır.

## 🪦 Hangi oyunlarının artık satın alınamadığını gör (3.4.7)

- **Mağazadan ne kayboldu:** “Artık satılmıyor”, kütüphanendeki Steam'in artık satmadığı oyunları üç grupta listeler: Satıştan kalktı, Mağaza sayfası yok, Ülkende yok. Oyunlar sende kalır ve oynamaya devam edebilirsin.
- **Ne zamandan beri:** Steam bir oyunun ne zaman kaybolduğunu söylemez. Bu yüzden program günde bir kez kendiliğinden bakar ve günü not eder. İlk bakıştan önce kaybolmuş her şey için listede o günden “önce” yazar.
- **Yanlış alarm yok:** bir oyun ancak 12 saat sonraki ikinci bakışta hâlâ yoksa sayılır. Mağaza oyunlarının çoğunun bir anda kaybolduğunu söylerse hiçbir şey not edilmez.
- **Mesajlar yalnızca istersen:** bir oyun kaybolduğunda ya da biri geri geldiğinde de. İstek listen de izlenebilir, çünkü oradan kaybolan bir şey artık Steam'den satın alınamaz. İkisi de sen açana kadar kapalıdır.
- **Android ve iPhone'da da:** kütüphanedeki “Artık satılmıyor” sayfası aynı listeyi gösterir. Telefon bunların hiçbirini kaydetmez.
- “İstatistikler” sayfasındaki “Artık satılmıyor” düğmesiyle açılır. Her 200 oyun için Steam'e bir soru gerekir, anahtar ve giriş olmadan. Demolar, test sürümleri ve araçlar sen görmek istemedikçe dışarıda kalır. Liste CSV tablosu olarak kaydedilebilir.

## 🧩 Oyunlarında hangi DLC'lerin eksik olduğunu ve kaça mal olduklarını gör (3.4.9)

- **Eksik olanlar:** “Oyunlarının DLC'leri”, oyunlarının hesabında olmayan DLC'lerini bugünkü fiyat, indirim ve indirimin bittiği günle birlikte listeler. Şunlar arasında geçiş yapabilirsin: Tüm eksikler, İndirimde, Ücretsiz, Yeni, Oyunlar.
- **Her oyun ne kadar tam:** oyunlarda DLC'lerin kaçına sahip olduğunu ve eksiklerin toplam fiyatını görürsün, bugünkü ve indirimsiz hâliyle.
- **Tahmin yok:** sahip oldukların, bu PC'deki Steam lisans listesinde yazar. Liste yoksa sayfa her şeyi eksik göstermek yerine bunu söyler.
- **Bildirimler yalnızca istersen:** oyunlarından birine yeni bir DLC çıktığında ya da biri indirime girdiğinde, seçtiğin indirimden itibaren ve seçtiğin fiyata kadar. Her teklif bir kez bildirilir. Sen açana kadar kapalıdır.
- **Android ve iPhone'da da:** kitaplıktaki “Oyunlarının DLC'leri” sayfası aynı listeleri gösterir. Telefon bunların hiçbirini saklamaz.
- “İstatistikler” sayfasındaki “Oyunlarının DLC'leri” düğmesiyle açılır. Her 200 oyun ve her 200 DLC için Steam'e bir soru yeter, anahtar ya da giriş gerekmez. Program asla bir şey satın almaz: çift tıklama yalnızca mağaza sayfasını açar. Listeler CSV tablosu olarak kaydedilebilir.

## 🚀 Tüm oyunlarının başlatma seçeneklerini gör, değiştir ve geri getir (3.5.0)

- **Hepsi tek listede:** Steam, `-novid` gibi başlatma seçeneklerini her oyunun kendi özelliklerinde saklar. “Başlatma seçenekleri” bunları tüm kitaplığın için gösterir, arama ile ve CSV tablosu olarak.
- **Yalnızca Steam kapalıyken değişir:** Steam kapanırken dosyasını kendisi yazar ve her değişikliği geri alırdı. Bu yüzden bir değişiklik bekler ve Steam kapanır kapanmaz yazılır. Program bunun için Steam'i asla kapatmaz ve önce dosyanın bir kopyasını alır.
- **Artık hiçbir şey kaybolmaz:** başlatma seçenekleri Steam Cloud'da durmaz. Bu bilgisayardan kaybolurlarsa, örneğin Steam yeniden kurulunca, “Kaybolanları geri getir” onları geri koyar. Program her değişikliği günüyle not eder.
- **Birçok oyun birden:** bir şey eklemek, bir şey çıkarmak ya da kendi şablonunu kullanmak için birkaç oyun seç. Dalgınlık gibi görünenler işaretlenir: açık kalan tırnak, iki kez yazılmış sözcük, eksik `%command%`.
- **Android ve iPhone'da yalnızca okumak için:** bir başlatma seçeneği herhangi bir programı açabilir, bu yüzden hiçbir telefon onu değiştiremez. Bilgisayar, parolaları ve anahtarları göndermeden önce karartır.
- “İstatistikler” sayfasındaki “Başlatma seçenekleri” düğmesiyle açılır. Steam'e hiçbir şey sorulmaz, her şey bu bilgisayardaki tek bir dosyada olur.

## 👥 Şu anda oyunlarını kaç kişi oynuyor (3.5.2)

- **Her lobiye bir bakış:** “Oyuncu sayıları”, bütün kütüphanen için her oyunu şu anda kaç kişinin açık tuttuğunu gösterir; arama, filtre ve CSV tablosuyla.
- **Kalabalıktan ıssıza:** her oyun ne kadar canlı olduğunu söyler. Tek bir kişinin bile olmadığı oyunlar işaretlidir, bilgisayarının tüm topluluğu oluşturduğu oyunlar da. Steam bir oyunu saymıyorsa sıfır yerine bu yazar.
- **Olağan olan:** Steam yalnızca o anki sayıyı söyler. Bu yüzden program her günün en iyi sayısını not eder ve üç gün sonra her zamankinden çok mu az mı kişinin oynadığını, ayrıca gördüğü en yüksek sayıyı gösterir.
- **Bir oyun uyandığında veya uykuya daldığında:** istersen bilgisayarda, telefonda veya Discord'da bir bildirim alırsın. Ancak saatler sonraki ikinci bakış da aynısını söylerse sayılır, çünkü sabahın dördünde her oyun sessizdir. Başlangıçta kapalıdır.
- **Android ve iPhone'da:** arama ve filtreyle aynı liste, demoda da var. Gizli oyunlar dışarıda kalır.
- “İstatistikler” sayfasındaki “Oyuncu sayıları” düğmesiyle açarsın. Ne anahtar ne de oturum gerekir. Steam her soruda tek bir oyun için yanıt verir, bu yüzden büyük bir kütüphane güne yayılan küçük parçalar hâlinde sorulur; ne sıklıkta ve ne hızda olacağına sen karar verirsin.

## ☁️ Steam Cloud'undaki kayıtları gör ve bilgisayarına kopyala (3.5.3)

- **Buluta bir bakış:** “Steam Cloud'daki kayıtlar”, Steam'in hangi oyunlar için senin dosyalarını sakladığını, kaç tane ve ne büyüklükte olduklarını gösterir; yüklü olmayan oyunlar için de. Arama, filtre ve CSV tablosuyla, her oyun için dosyalarının listesiyle.
- **Evde kopyalar:** tek bir düğme, kopyaları bilgisayarındaki bir klasöre koyar, her oyunu kendi klasörüne. Sonrasında yalnızca yeni ve değişen dosyalar alınır. İstersen program bunu kendiliğinden yapar; başlangıçta kapalıdır.
- **Eski sürümler kalır:** bir kayıt değiştiğinde önceki kopyaların saklanır, başlangıçta dosya başına üç tane. Buluttan kaybolan, bilgisayarında kalır.
- **Yalnızca okur:** bulutta hiçbir şey değiştirilmez, silinmez veya yüklenmez. Sürücü fazla dolarsa kopyalama zamanında durur ve sana haber verir.
- **Android ve iPhone'da:** arama ve filtreyle aynı liste, demoda da var, ayrıca bilgisayarın bir oyunu veya hepsini kopyalamasını sağlayan bir düğme. Kopyalar her zaman bilgisayara gider ve telefon dosya adlarını görmez.
- “İstatistikler” sayfasındaki “Steam Cloud'daki kayıtlar” düğmesiyle açarsın. Ücretsiz paketler için zaten kurduğun web oturumunu kullanır. Bakmak Steam'e bir soruya, kopyalamak yeni bir şey olan her oyun için bir soruya daha mal olur.

## 📌 Her oyun için kendi notların, puanların ve durumun (3.5.5)

- **Nerede kalmıştım?** “Oyun notları” her oyun için bir not saklar: nerede bıraktığın, sırada ne olduğu ve hangi kapıyı bir daha asla açmaman gerektiği. Adlarda ve metinlerde arama, filtreler, en üstte sabitlenmiş oyunlar ve CSV tablosu ile.
- **Senin puanın, senin kararın:** yarımlarla beş yıldız, 1–10 veya 1–100; ölçeği istediğin zaman değiştirebilirsin, hiçbir şey kaybolmaz. Aynı yerde oyunun bittiğini, beklemede olduğunu veya bırakıldığını söylersin, “Utanç yığını” bunu hemen bilir. Bir liste, bitirip hiç puanlamadıklarını gösterir.
- **Doğru anda hatırlatma:** istersen bir oyunu başlattığında notu görünür, sonunda da nerede kaldığın sorulur. Idle edilen oyunlar sayılmaz. Varsayılan olarak kapalı.
- **Özel:** notlar programın klasöründe kalır. Steam onları asla görmez, günlüğe yazılmaz ve telefondaki bildirimler yalnızca bir not olduğunu söyler, içeriğini değil.
- **Android ve iPhone'da:** kanepeden okumak, yazmak, puanlamak ve sabitlemek, demoda da. Not bu arada bilgisayarda değiştirildiyse hiçbir şeyin üzerine yazılmaz, sana haber verilir. Telefon kopya saklamaz ve notları hangi telefonların göreceğine sen karar verirsin.
- “İstatistikler” sayfasındaki “Oyun notları” düğmesiyle veya bir oyunun menüsündeki “Not ve puan” ile açılır. Hatırlatmalar için hangi oyunun çalıştığının bilinmesi gerekir; Steam bunu söylemediğinde notlar yine de çalışır.

## 🛍️ Diğer mağazalardaki oyunların, Steam ile karşılaştırılmış (3.5.6)

- **Neyim nerede?** “Diğer mağazalardaki oyunlar”, Epic, GOG ve Amazon'da sahip olduklarını listeler; bilgiler Epic Games Launcher, GOG Galaxy, Heroic ve Amazon Games'ten okunur. GOG Galaxy'de Xbox, Ubisoft veya başka hesaplar bağladıysan onların oyunları da listededir. Arama, süzgeçler, saatlerin ve CSV tablosu ile.
- **İki kez satın alma:** liste, Steam'de de sahip olduklarını ve başka yerde zaten senin olduğu hâlde Steam istek listende duranları gösterir.
- **Adlarda dürüst:** karşılaştırma ada göre yapılır. Yalnızca sürüm farklıysa, örneğin “Ultimate Edition”, yanında “muhtemelen” yazar; yenilenmiş sürümler ayrı oyun olarak kalır. İki oyunun adı yalnızca tesadüfen aynıysa sağ tık karşılaştırmayı bitirir.
- **İstersen bildirim:** bir oyuna iki kez sahip olduğunda veya istediğin oyun başka yerde zaten sendeyse. Başlangıçta kapalıdır.
- **Android ve iPhone'da:** aynı liste, arama ve süzgeçlerle, demoda da var. Klasörler asla gönderilmez, gizli oyunlar dışarıda kalır ve hangi telefonların göreceğine sen karar verirsin.
- “İstatistikler” sayfasındaki “Diğer mağazalardaki oyunlar” düğmesiyle açılır. Yalnızca başlatıcıların bu bilgisayarda tuttuğu dosyalar okunur: oturum açma yok, internet yok ve orada hiçbir şey değiştirilmez. Yüklü olmayan bir başlatıcı atlanır.

## 🤝 Oyunlarınla başlayan ve biten programlar (3.5.8)

- **Yardımcıların seninle gelir:** OBS, Discord, bir mod yöneticisi ya da kendi betiğin sen oynamaya başlayınca kendiliğinden açılır, bitirince kapanır. Oyundan sonra kısa bir bekleme vardır; böylece bir çökme her şeyi kapatmaz.
- **Her programa kendi planı:** tüm oyunlar, bazıları hariç tümü ya da yalnızca belirli oyunlar için; oyunla birlikte ya da oyundan sonra (yedekleme için iyi); gecikme, başlatma seçenekleri, kendi klasörü ve simge durumunda (Windows).
- **Kibarca kapatır:** açık bırak, kapanmasını iste ya da gerekirse zorla kapat. Önceden zaten açık olan bir program asla kapatılmaz.
- **Yalnızca gerçek oyun sayılır:** sadece idle edilen oyunlar hiçbir şey başlatmaz.
- **Android ve iPhone'da:** hangi programların açık olduğunu ve en son ne olduğunu görürsün, demoda da; her birini etkinleştirip devre dışı bırakabilirsin. Telefon program ekleyemez ya da başlatamaz, dosya ve klasörleri asla görmez.
- "İstatistikler" sayfasındaki "Oyunların için programlar" düğmesiyle açılır; bir oyunun menüsündeki "Bu oyunla başlat" hızlıca program atar. Yönetici hakkı isteyen bir program başlatılmaz; geçmişte yazar.

## 🧩 Atölye modlarını izle ve sakla (3.5.9)

- **Modlarının ne yaptığını gör:** "Atölye modları" bu bilgisayardaki her Steam Atölyesi modunu listeler: hangisinin güncellemesi var, hangisi son oynadığından beri değişti ve hangisi Atölye'den kayboldu. Arama, filtreler, boyut ve CSV tablosu ile.
- **Kaybolacak olanı sakla:** bir yapımcı modunu silerse Steam er ya da geç onu bilgisayarından da kaldırır. İstersen program modlarını önceden seçtiğin bir klasöre kopyalar: hepsini, yalnızca belirli oyunlarınkini ya da yalnızca yeni kaybolanları.
- **Kötü bir güncellemeden geri dönüş:** bir güncellemenin kayıtlı oyununu bozduğu gün için her modun 20'ye kadar eski sürümünü sakla.
- **Yanlış alarm yok:** kaybolan bir mod ancak ikinci bir kontrolden sonra bildirilir; Steam birkaç modun, yani sahip olduklarının tümünün bir anda kaybolduğunu söylerse program buna inanmaz. Kaybolan modlar ve güncellemeler hakkındaki bildirimler sen açana kadar kapalıdır.
- **Android ve iPhone'da:** arama ve filtrelerle aynı liste, demoda da. Oradan yeni bir kontrol ya da kopyalama başlatabilirsin; dosyalar her zaman bilgisayarda kalır, klasörler asla gönderilmez.
- "İstatistikler" sayfasındaki "Atölye modları" düğmesiyle açılır. Anahtar ya da oturum açma gerekmez. Program yalnızca Steam'in zaten indirdiğini kopyalar ve Steam klasörlerinde hiçbir şeyi değiştirmez.

## 📔 Gerçekten oynadıklarının günlüğü (3.4.1)

- **Idle olmadan:** Steam oynamayı ve idle süresini toplar, bu yüzden saatleri burada pek bir şey söylemez. Günlük, bu programın başlatmadığı her çalışan oyunu başlangıcı ve bitişiyle not eder.
- **İlk günden gerçek saatlerin:** “Kütüphanenin gerçek saatleri” listesi, programın bildiği idle süresini Steam'in saatlerinden düşer; her oyun için ve bütün kütüphanen için.
- **Dört liste ve bir grafik:** oyunlar, günler, oturumlar ve gerçek saatler; bugün, 7 gün, 30 gün, bir yıl ya da hepsi için, önceki aynı dönemle yan yana. İçlerinde arama yapabilir, CSV tablosu olarak kaydedebilirsin.
- **Kuralların:** çok kısa oturumlar ve oyunu kapatmayı unuttuğun belli olacak kadar uzun olanlar sayılmaz; kısa molalar oturuma dahildir; oyunla geçen bir gece önceki akşama ait olabilir; tek tek oyunlar dışarıda kalır. Oturumları silebilir ya da eskilerin unutulmasını sağlayabilirsin.
- **İstersen mesajlar:** mola hatırlatması, günlük sınırına ulaştığında bir uyarı ve her hafta ya da her ay bir özet. Sen açana kadar kapalıdırlar.
- **Android ve iPhone'da da:** kütüphanedeki “Oyun günlüğü” sayfası aynı listeleri gösterir. Telefon bunlardan hiçbirini saklamaz ve hiçbir şeyi silemez.
- “İstatistikler” sayfasındaki “Oyun günlüğü” düğmesiyle açılır; seçenekler ayarlarda “Oyun günlüğü” altındadır. Oturumlar Windows ve Linux'ta program çalıştığı sürece not edilir. Mac'te Steam hangi oyunun çalıştığını söylemez, orada yalnızca gerçek saatler çalışır. Program not tutmaya başlamadan önceki idle bilinmez ve oynanmış sayılır.

## 👥 Arkadaşlarla karşılaştır (3.1.2)
Oyun süren, Steam arkadaşlarınınkinin yanında: tüm saatler, son iki hafta ve ortak olan her oyun. Uygulama yalnızca Steam'in herkese gösterdiğini görür; kapalı profiller gizli olarak listelenir. Okuduğu her şey bu PC'de kalır.

- **Üç görünüm:** “Arkadaşlar” herkesi saatlere göre sıralar; senin sıranı ve hemen önündekiyle arkandakini gösterir. “Bir arkadaş” seni tek bir kişiyle oyun oyun yan yana koyar. “Oyun oyun” aynı oyuna sahip tüm arkadaşların arasındaki sıranı gösterir.
- **Herkes için aynı kural:** kendi saatlerin de arkadaşlarınınkiyle aynı şekilde sorulur, kimse önde başlamaz. Oyunlar çalıştıkça listedeki saatlerin artmaya devam eder.
- **Nerede:** *İstatistikler* sayfasındaki “Arkadaşlarla karşılaştır” düğmesi. Uygulama arkadaşları tek tek sorar; sen daha erken istemedikçe günde en fazla bir kez. Tek tek kişiler ve oyunlar dışarıda bırakılabilir.

## 🏅 Başarımları karşılaştır (3.2.6)
Başarımların, Steam arkadaşlarınınkinin yanında: hepsi birlikte, arkadaş arkadaş ve oyun oyun, tek tek başarımlara kadar. Uygulama yalnızca Steam'in herkese gösterdiğini görür. Okuduğu her şey bu PC'de kalır; onun dışında yalnızca eşleştirilmiş telefonların gösterebilir.

- **Üç görünüm:** “Arkadaşlar” herkesi açılan başarımlara, %100 olan oyunlara ya da ortalama ilerlemeye göre sıralar. “Bir arkadaş” seni oyun oyun tek bir kişinin yanına koyar ve istersen yalnızca birinizde daha fazla olan oyunları gösterir. “Oyun oyun” her oyundaki sıranı ve en çok kimde olduğunu gösterir.
- **Tek tek başarımlara kadar:** Bir oyuna çift tıkla; her başarımı, ne yapmak gerektiğini, dünyada ne kadar nadir olduğunu ve ne zamandan beri sizde olduğunu gör. Yalnızca arkadaşında olanlar en üstte durur. Gizli başarımların metni, sen görmek isteyene kadar gizli kalır.
- **Steam'i yormaz:** Tek istek 100 oyuna kadar kapsar; sonra yalnızca yeni oynama süresi olan oyunlar yeniden sorulur, daha erken istemezsen en çok üç günde bir. Ara, arkadaş sayısı ve verilerin yaşı ayarlanabilir.
- **Nerede:** *İstatistikler* sayfasındaki “Başarımları karşılaştır” düğmesi. Saat karşılaştırmasında dışarıda bıraktığın arkadaşlar ve oyunlar burada da yer almaz.
- **Android ve iPhone'da da:** uygulamanın istatistik sayfasında ve her oyunun sayfasında “Başarımları karşılaştır”: sıralama, tek bir arkadaş ve bir oyunun her başarımı tarihiyle birlikte. Hangi telefonların görebileceğine PC'de sen karar verirsin (`remote_friend_achievements`): saatlerdeki gibi, hepsi, “Kontrol” yetkisi olanlar, yalnızca yönetici telefonları veya hiçbiri. Yolda şifrelidir ve telefon hiçbirini kaydetmez.

## 🎲 Steam arkadaşlarınla oyun gecesi (3.6.7)

- **Bu gece hepimiz ne oynayabiliriz?** Kimlerin katıldığını işaretle; “Oyun gecesi” bütün grubun çok oyunculu oyunlarını gösterir: kimde var, birlikte kaç saatiniz var, incelemeler ve fiyat. Grubu kaydet, bir dahaki sefere tek tıklama yeter.
- **Yalnızca herkeste olanlar değil:** Remote Play Together ile hepiniz için tek kopya yeter. Ücretsiz oyunlar ve yalnızca birinizde eksik olanlar da ad ve fiyatla listededir. Program asla bir şey satın almaz.
- **Gecenize göre:** çevrimiçi, eşli, birbirinize karşı, aynı koltukta ya da yerel ağda; herkes için yeni ya da herkesin bildiği; saate, incelemelere, ada veya fiyata göre. Yine de anlaşamazsanız kura karar verir ve liste metin olarak sohbetinize gider.
- **Tahmin yok:** Steam'de oyunlarını gizleyenlerin adı yazılır ama sayılmaz. Mağazaya oyunlar sorulur, asla kişiler sorulmaz. Steam bir oyuna kaç kişinin sığdığını söylemez; herkes yüklemeden önce mağaza sayfasına bak.
- **Android ve iPhone'da:** aynı gruplar, filtreler ve kura, demoda da var. Hangi telefonların görebileceğine PC'de sen karar verirsin (`remote_night`): saatlerdeki gibi, hepsi, “Kontrol” yetkisi olanlar, yalnızca yönetici telefonları veya hiçbiri. Adlar şifreli gider ve telefon hiçbirini kaydetmez.
- “İstatistikler” sayfasındaki “Oyun gecesi” düğmesiyle açarsın. Ücretsiz Steam Web API anahtarını kullanır. Arkadaşlarla karşılaştırmada dışarıda bıraktığın kişiler ve oyunlar burada da yer almaz.

## 🔎 Mağaza araması (1.4.9)
**📊 İstatistikler**'den sonra kendi ana sekmesi: önbellekteki tüm Steam kataloğunu (~200.000 uygulama) çevrimdışı arar. Tür, fiyat, indirim, başarımlar, incelemeler, çıkış tarihi, platformlar, Steam Deck, etiketler, kategoriler, geliştirici ve yayıncıya göre filtre – ya da `kupa>=5000 fiyat<=2` gibi bir arama satırı. **Kütüphanedeki oyunları gizle** varsayılan olarak açık. Hazır ayarlar: *5000+ başarım*, *oyun sayısı için en ucuz oyunlar* (gerçek ücretli oyunlar, free-to-play yok, fiyata göre), *iyi puanlı ve ucuz* ve diğerleri; kendi ayarlarınızı kaydedin. Sütunlar, sıralama ve sınır *Görünüm seçenekleri*'nde; CSV dışa aktarma. İlk seferde katalog ek alanları bir kez getirir (arka planda yaklaşık 25 dakika).

**Mağaza aramasında (1.9.0):** iki yeni sütun: bitirme süresi ve *ProtonDB* (bir oyunun Linux'ta ve Steam Deck'te ne kadar iyi çalıştığı). İkisi de sıralanabilir, formda süzülebilir ve arama satırına yazılabilir, örneğin `deck:verified beat<=10` veya `proton:gold`. *Bitirme sürelerini ve ProtonDB'yi yükle* düğmesi geçerli aramadaki oyunları sorgular.

- **Mağaza aramasında Oyunlar yanında Paketler:** Steam'deki her bundle ve paket (yaklaşık 49.500), oyun sayısı, bunların kaçının senin için yeni olduğu ve yeni oyun başına fiyatıyla. *Oyun başına en ucuz* veya *1 € altındaki her şey* gibi hazır aramalar, filtreler ve sıralama da var. İlk yükleme yaklaşık on dakika sürer, sonra liste hemen gelir. (2.1.1)
- **İşaretle ve topla:** iki listede de oyunları ve paketleri işaretle, örneğin 49 sentlik olanların hepsini; *Sepete koy* hepsini birlikte Steam sepetine koyar. Önce bugünkü fiyatlarla listeyi görürsün. Zaten sahip oldukların, sepette olanlar veya işaretli bir paketin içindekiler atlanır.
- **Program asla ödeme yapmaz:** yalnızca sepeti doldurur. Satın almayı Steam'in sayfasında kendin tamamlarsın.
- **Dürüst not:** paketlerin ve fiyatların yüklenmesi gerçek Steam ile denendi. Oturum açılmış bir hesabın sepetini doldurmak şimdiye kadar yalnızca taklit bir Steam ile denendi.

- **Paket kataloğu:** önbellek seçeneklerinde Steam kataloğunun altında yeni bir blok var. *Tüm paket kataloğunu önbelleğe al* Steam'e var olan her paket numarasını sorar ve yanıtları `steam_cache.db` içinde saklar: mağazadaki her şeyin adı, fiyatı, içeriği ve indirimi, ayrıca Steam'in mağaza dışındaki paketler hakkında açıkladıkları. Bunların çoğu için Steam yalnızca var olduklarını söyler. (2.1.9)
- **Kendi hızında:** onu diğer her şeyden ayrı başlatır, duraklatır ve yenilersin. İlk geçiş yaklaşık beş altı saat sürer; bir aradan veya yeniden başlatmadan sonra aynı yerden devam eder. Sen açana kadar kapalıdır ve ne kadar yükleneceğini sen seçersin.
- **Kendiliğinden güncel kalır:** Steam'in değişiklik listesinde adı geçen paketler birkaç dakika içinde yeniden sorulur. Buna ek olarak önbellek tablosundaki kurala göre kısa geçişler ve her 30 günde bir tam geçiş vardır. Yenilemek hiçbir şeyi silmez.
- **Paket araması dahil:** katalog açık olduğu sürece paket araması onun listesini kullanır ve artık kendi listesini yüklemez.

## 🔎 Her sütunda arama (0.5.9)
Her tabloda her sütunda bir arama alanı vardır: metin, `!kelime` (hariç), `>20`, `<5`, `5..10`, `a | b` (veya).

## Discord, Telegram ve daha fazlasına bildirim (2.6.0)

Siz açana kadar her şey kapalıdır ve kendi erişimlerinizi kullanırsınız; arada ortak bir hizmet yoktur. Discord ve Telegram oraya gönderilenleri okuyabilir. Adresler ve belirteçler şifreli saklanır, günlükte asla görünmez.

- **Bildirimler için dört yeni yer:** Discord, Telegram, Home Assistant ve kendi webhook'larınız (n8n, Node-RED, Slack …). Biten oyunlar, duruşlar, ücretsiz paketler, Steam etkinlikleri, internet kesintileri ve sabah raporu oraya ulaşır, telefon olmadan da.
- **Herkes kendi erişimini kullanır:** arada ortak bir hizmet yoktur ve siz açana kadar her şey kapalıdır. Adresler ve belirteçler şifreli saklanır, günlükte karartılır.
- **Her yerin kendi kuralları var:** hangi bildirimler, oyun adlarıyla veya adsız, sessiz veya sesli. Sessiz saatler, toplama ve günlük sınır hepsi için geçerlidir. Home Assistant ve kendi adresiniz ayrıca düzenli yaşam belirtisi alabilir.
- **Önce dene, sonra güven:** her yerin bir deneme düğmesi vardır ve neyin yanlış olduğunu açıkça söyler. Telegram sohbeti tek düğmeyle bulunur. Bir hizmet takılırsa diğerleri ve oyunlar devam eder.

### Discord

1. Discord'da: kanalınıza sağ tıklayın → Kanalı Düzenle → Entegrasyonlar → Webhook'lar → Yeni Webhook.
2. Webhook URL'sini kopyalayıp yukarıya yapıştırın.
3. Bir deneme gönderin, sonra açın.

### Telegram

1. Telegram'da @BotFather'a /newbot yazın, bir ad seçin ve belirteci yukarıya yapıştırın.
2. Yeni botunuzu açın, Başlat'a dokunun ve herhangi bir şey yazın.
3. “Sohbetimi bul”a basın, bir deneme gönderin, sonra açın.

### Home Assistant

1. Home Assistant'ta profilinizi açın → Güvenlik → uzun ömürlü erişim belirteci oluşturup yukarıya yapıştırın. “Webhook” yolu belirteç istemez, yalnızca webhook tetikleyicisinin kimliğini ister.
2. Bir deneme gönderin, sonra açın.
Olay (steam_idle_message) veya webhook olarak otomasyonlarınız kind, title ve text alanlarına tepki verebilir.

### Kendi adresiniz (webhook)

Webhook kabul eden diğer her şey için: n8n, Node-RED, Slack, Mattermost veya kendi betiğiniz. Ev ağınızın dışında adres https ile başlamalıdır.

## 🌐 Tarayıcı uzantısı, Steam sayfalarında bir oyunun burada ne durumda olduğunu gösterir (2.7.8)

- **Oyun sayfasında bir kutu:** mağazada, toplulukta ve takas kartlarında saatleri, hedefi, başarımları ve oyunun çalışıp çalışmadığını görürsünüz. Tek tıkla başlatır veya durdurursunuz. Ücretsiz listenizdeyse kutu bunu da söyler.
- **Resimlerde küçük işaretler:** aramada, listelerde ve ana sayfada kütüphanenizdeki her oyun saatini taşır. ▶ = çalışıyor, ✓ = hedefe ulaşıldı.
- **Fiyat ve en düşük fiyat (3.2.3):** henüz sahip olmadığınız bir oyunun mağaza sayfasında kutu bugünkü fiyatı, tüm zamanların en düşük fiyatını tarihiyle ve aradaki farkı gösterir. En düşük fiyatta yeşile döner. Bunun için programın fiyat ayarlarında kendi ücretsiz IsThereAnyDeal anahtarınız gerekir.
- **Anahtarsız:** kutu, programın kendi gördüğü en düşük fiyatı ve ne zamandan beri izlediğini gösterir. Bunun tüm zamanların en düşüğü olduğunu iddia etmez.
- **Ayarlanabilir:** programda veya uzantıda kapatın, sahip olduğunuz oyunlarda da gösterin ve en düşük fiyata ne kadar yakınken yeşile döneceğini seçin.
- **Eşyaların değeri (3.6.4):** Pazar aramasında ve envanterinizde her eşyanın üzerindeki küçük etiket, kesintilerden sonra elinize ne geçeceğini ve ondan kaç tane olduğunu gösterir. Değerler programın zaten bildiklerinden gelir; dolu bir sayfa Steam'e tek bir sorgu bile göndermez. "≈", tüm pazarın listesinden alınan yaklaşık bir değeri gösterir.
- **Sayfası açık olan eşya:** fiyat, kesintilerden sonra elinize geçen, kaç tane olduğu, 30 günlük ve bir yıllık değişim, son bir yılın aralığı ve son 24 saatteki satışlar.
- **Envanteriniz:** Envanter sayfası kaç eşyanız olduğunu ve kesintilerden sonra ne getireceklerini gösterir.
- **Rozetler:** Bir rozetin sayfasında tek tıklama, sonraki seviye ve en yüksek seviye için eksik kartların kaça geleceğini getirir. Sonraki düğme, Steam'in kendi satın alma sayfasını bu kartlarla açar.
- **Yalnızca bakar:** Uzantı hiçbir zaman bir şey satın almaz, satmaz veya onaylamaz; bunu Steam'de siz yaparsınız. Her bölüm kapatılabilir; etiketlerin hangi tutarı göstereceğini ve hangi tutardan itibaren görüneceğini siz seçersiniz.
- **Tarayıcıdaki simge:** kaç oyunun çalıştığını gösterir. Tıklayınca onları görür, tek birini durdurur, oynama süresini başlatır veya durdurursunuz.
- **Nasıl alınır:** Ayarlar → Tarayıcı uzantısı → “Uzantıyı kur” üç adımı gösterir. Chrome, Edge, Brave, Opera, Vivaldi ve Firefox’ta çalışır. Henüz tarayıcı mağazalarında olmadığı için onu bir klasörden yüklersiniz; program güncellenince kendini yeniler. Firefox kapanınca onu unutur.
- **Gizlilik:** yalnızca aynı PC’deki programla, kendi anahtarıyla konuşur. Ne parolaları ne de Steam oturumunuzu görür ve başarım açamaz. İsterseniz yalnızca bakar.

## 🔤 Dilediğin yazı tipi: 60'ı hazır, 1.800'den fazlası tek tıkla (3.6.1)

- **Her bölüme kendi yazı tipi:** “Görünüm” → “Yazı tipleri” altında metnin, başlıkların, listelerin ve kodun neyle yazılacağını seçersin. Pencere hemen değişir, tek tıkla alışılmış yazı tipi geri gelir.
- **Binlercesini kaldıran bir liste:** her ad kendi yazı tipiyle yazılıdır, yüklemeden önce bile. Ara, türe, kaynağa ve yazı sistemine göre süz, kendi cümleni istediğin boyutta dene.
- **Yalnızca beğendiğini yükle:** 60 aile programla gelir. Google Fonts'taki 1.800'den fazla özgür yazı tipi “Yükle” ile tek tek yüklenir, hep denetlenmiş ve lisansıyla birlikte.
- **Kendi koleksiyonun:** “Kendi klasörlerim” ile programa yazı tipi klasörlerini gösterirsin. Yalnızca okunurlar, içlerinde hiçbir şey değiştirilmez ya da kopyalanmaz.
- **Boş kutucuk yok:** bir yazı tipinin yazamadığını, örneğin Arapça, Hintçe ya da Japoncayı, uygun bir başkası yazar. Sisteminde yoksa diye 19 yazı sistemi için küçük Noto yazı tipleri programla gelir.

## 🎲 Yazı tipi zarı: birkaç dakikada, saatte, günde, haftada ya da ayda bir başka yazı tipi (3.6.6)

- **Planlı sürpriz:** “Yazı tipleri” altındaki “Yazı tipini rastgele değiştir” ile pencere 20 dakikada bir, 3 günde bir ya da ayda bir, nasıl istersen, yeni bir yazı tipi çeker. Başlangıçta kapalıdır.
- **Kurallar senden:** hangi yazı tiplerinin katılacağını (birlikte gelenler, favoriler, bu bilgisayardakiler ya da hepsi), hangi türleri ve her şeyin mi, yalnızca başlıkların mı, yoksa her bölümün ayrı ayrı mı değişeceğini sen seçersin. Hepsine sıra gelmeden hiçbiri tekrar çıkmaz.
- **Her zaman dönüş var:** bildirimdeki ya da tepsi menüsündeki “Yazı tipimi geri getir” veya Ctrl+Shift+F kendi yazı tipini hemen geri getirir. Bu düğmeler her zaman alışılmış yazı tipiyle yazılır, zar hiyeroglif atsa bile.
- **Rahatsız etmez:** yalnızca dilini yazabilen yazı tipleri katılır, internetten hiçbir şey indirilmez ve sen yazarken, kaydırırken ya da bir soruyu yanıtlarken değişim bekler. Idle bunu fark etmez bile.
- **Yazı tiplerini kendi metninle dene:** “Yazı tipleri” altında deneme metnin listenin her satırında durabilir (“Listede de”); harfler ve 0 ile O gibi benzerler için hazır örnekler de var. En iyilerine yıldız ver.
- **Kendi sayfaları:** ayarlar artık “Yazı tipleri” ve altında “Diller” ile bitiyor. Dilleri başka pencere açmadan doğrudan orada indirip kaldırırsın, lehçelerin de kendi listesi olacak.
