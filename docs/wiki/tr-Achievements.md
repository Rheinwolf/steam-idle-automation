# Başarımlar 🏆

> Başarımlar **varsayılan olarak kapalıdır**. Kilitlerini açmak sizin kararınız – birçok oyuncu bunu kendi profilinde hile sayar ve bazı oyunlar buna tepki verir.

## Modlar

- **Yalnızca başarımlar:** program başarımlı oyunları dolaşır ve kilitlerini açar, oyun süresi biriktirmeden (oyun başına 5 saniyelik oturum).
- **Oyun başına başarım görünümü** (0.6.7): bir oyuna sağ tık › *Başarımlar …* her başarımı açılma oranıyla gösterir. Tek tek başarımların kilidini açın veya **yeniden kilitleyin**.
- **Doğal kilit açma** (0.6.8): önce en yaygın başarımlar (dünya genelindeki açılma oranına göre), aralarında rastgele bir duraklamayla – bir saniyede 50 kupa yerine gerçek oyun gibi görünür.

## Ayarlar

| Ayar | Anlamı |
|---|---|
| Aynı anda oyun (`achievements_max_parallel`) | oyun süresinden ayrı, varsayılan 1 |
| Oyun başına en fazla (`achievements_max`) | `0` = hepsi |
| Arada duraklama (`achievements_delay_seconds`) | iki başarım arasındaki saniye |
| Rastgele en fazla (`achievements_delay_max_seconds`) | doğal kilit açmada: iki değer arasında rastgele duraklama |
| Doğal sıra (`achievements_natural`) | önce yaygın olanlar |
| Sıra (`achievements_order`) | ilerleme, en çok/en az başarım, en çok açık, ad, rastgele |

## Gerçek bir oynanış gibi açma temposu (1.5.4)

Başarımlar modu için: sıra ve aralar sabit bir saniye sayısı yerine gerçek bir oynanışı izler. Her oyun bu süre boyunca açık kalır ve yerini tutar. Kendi hesabındaki tek oyunculu başarımlar içindir; hariç tutma listesi (çok oyunculu ve hile korumalı oyunlar) geçerliliğini korur.

- **Dünya geneli açılma oranlarına göre sıra ve aralar:** önce yaygın başarımlar gelir, sıradaki ne kadar nadirse ara o kadar uzun olur. Oyun başına saati veya başarım başına ortalama dakikayı sen belirlersin.
- **Ya da bir arkadaşın herkese açık profili gibi:** arkadaşın açma zamanlarındaki sıra ve aralar aynen, istersen daha hızlı. Arkadaşta olmayan başarımlar ve profilin göstermediği oyunlar dünya oranlarını izler veya kilitli kalır – seçim senin.
- **Varsayılan olarak kapalı, her değer ayarlanabilir:** ayarlarda rastgele sapma, en kısa ve en uzun ara ile canlı önizleme sunan yeni *Açma temposu (gerçek oynanış gibi)* grubu (`config.json` içinde `ach_pace_*`). Hariç tutma listesi geçerli kalır, durdurulan çalışma sonra devam eder ve Steam her zamanki gibi gerçek açılma tarihini gösterir.

## Gerçek profillere göre açma temposu (2.5.4)

- **Birden çok profil:** En çok beş herkese açık profil şablon olabilir. Uygulama uyan ilk profili ya da en çok başarımı olanı alır. Gizli olan, çok az saat bilgisi bulunan veya başarımların çoğunu aynı anda almış profilleri atlar.
- **Zamanına uyar:** Sırayı ve araları ya da yalnızca sırayı al, bütün şablonu istediğin saate uzat veya kısalt. Profilde olmayan başarımlar, dünya oranlarının uyduğu yerde araya girebilir. İstersen gece hiçbir şey açılmaz.
- **Oyuna özel önizleme:** Bir oyunun başarımlarındaki “Tempo şablonu”, daha hiçbir şey olmadan sırayı, arayı ve beklenen zamanı gösterir. Her oyunun kendi profili olabilir.
- **Az şey saklanır:** Yalnızca başarım adları ve aralarındaki saniyeler; isim yok, SteamID yok, tarih yok. Duraklatılan oyun, çevrimdışıyken bile aynı şablonla devam eder (30 gün, ayarlanabilir, önbellek sayfasından silinebilir).

## Kaybedilen %100: yeni başarım alan bitmiş oyunlar (3.2.0)

Bir geliştirici çoktan bitirdiğiniz bir oyuna başarım ekler ve oyun sessizce %100'ün altına düşer. Program kusursuz oyunlarınızı hatırlar, Steam ile karşılaştırır ve size haber verir. Web API anahtarı varsa doğrudan Steam'e sorulur; yoksa yalnızca bu PC'deki Steam istemcisinin dosyaları okunur ve bazı değişiklikler geç fark edilir.

- **Program kusursuz oyunlarınızı takip eder:** bir geliştirici çoktan bitirdiğiniz bir oyuna başarım eklediğinde veya bazıları sıfırlandığında oyun sessizce %100'ün altına düşer. Artık bir mesaj alırsınız; liste hangi oyun olduğunu, ne zaman olduğunu ve kaç başarımın eksik olduğunu gösterir.
- **Yeniden %100:** Başarımlar modunun bu oyunları hemen mi alacağını, birkaç gün mü bekleyeceğini yoksa size mi bırakacağını seçersiniz. Listedeki bir düğme, sorduktan sonra tek bir oyunu veya hepsini devreder.
- **Düzeltildi:** Başarımlar modu bir kez biten oyuna bir daha hiç bakmıyordu, bu yüzden sonradan eklenen başarımlar sonsuza dek kilitli kalıyordu.
- **Her şey ayarlanabilir:** ne sıklıkla bakılacağı, neyin ve kaç yeni başarımdan itibaren bildirileceği, Steam ailesi oyunları, PC ve telefondaki mesajlar.
- **Android ve iPhone:** aynı düğmelerle aynı liste, Başarımlar sayfasında ve açık bir oyun olur olmaz ilk sayfada.

## En hızlı %100, rehber arama ve zaman içinde başarımlar (1.6.5)

- **Hangi oyun neredeyse bitti?** Genel bakıştaki ve istatistiklerdeki *En hızlı %100 …*, bitmemiş oyunlarını geriye ne kadar kaldığına göre sıralar; hesap, eksik başarımlarının dünya geneli açılma oranlarına dayanır. Çaba, oyunları karşılaştırmak için bir puandır, saat sayısı değildir.
- **Her başarım için bir rehber:** *Rehber ara*, tam olarak bu başarımı Steam, Google, DuckDuckGo, Bing, YouTube veya kendi adresinde arar.
- **Zaman içinde başarımlar:** istatistiklerdeki çubuk grafik, açtığın başarımları gün, hafta, ay veya yıl olarak gösterir; en iyi gün ve art arda günler de yer alır. API anahtarı varsa tarihler Steam'den, yoksa bu bilgisayardaki Steam istemcisinin dosyalarından gelir. Tüm seçenekler ayarlardadır (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Listeler

**Tümü / Açık / Biten / Kontrol edilen / Atlanan** sekmeleri. *Kontrol edilen*, hiçbir şeyin açılamadığı oyunlardır (ör. sunucu korumalı başarımlar).

- **Korumalıları yeniden dene:** Başarımlar sekmelerinde yeni bir *🔁 Korumalıları yeniden dene (n)* düğmesi var, Free Packages'taki *Atlananları yeniden dene* gibi. *Kontrol edildi* altındaki her oyunu *Açık*'a geri gönderir ve bir sonraki Başarımlar turu onu Steam'in güncel listesine göre yeniden kontrol eder. Steam'in korumalı (yalnızca sunucu) olarak işaretlediği başarımları hiçbir araç açamaz – yeniden denemek, oyun güncellendiyse veya daha önce bir şey ters gittiyse işe yarar. (0.9.4) 0.9.6'dan beri *🔁 Yeniden dene ▾* düğmesi yalnızca *Kontrol edildi* sekmesinde, aralıklı ve sayısız görünür; menüsü tüm korumalı oyunları sunar, tek bir oyun sağ tıkla yeniden denenir.
- **Lisans yok:** Ücretsiz hafta sonu, iade veya ödünç sonrasında oyun listede kalır ama Steam onu artık başlatmaz. Böyle oyunlar her turda hata vermek yerine kontrol edilmiş sayılır ve senin olduklarında kendiliğinden geri gelir. (1.7.5)
- **Çalışma devam ediyor:** Steam, hesabında olmayan bir DLC'nin başarımlarını açmaz; program yine de her kapıyı çalıyordu. Artık önce Steam'e soruyor, bunları atlıyor, geri kalan her şey açılınca oyunu işaretliyor ve yerini sıradakine veriyor. Geliştiricinin arşivlediği başarımlar da atlanıyor. (2.4.5)
- **“Eksik DLC'ler”:** başarım listesinin üstündeki bir düğme, bu DLC'leri oyunu, başarım sayısı ve fiyatıyla gösterir. Ücretsiz olan tek tıkla Steam'de açılır; program kendiliğinden asla bir şey satın almaz veya eklemez. (2.4.5)
- **Kendiliğinden geri gelir:** DLC hesaba gelince, Steam'de açtıktan 10 dakika sonra ya da 7 gün sonra oyun yeniden açık olur. Hepsi ayarlanabilir veya kapatılabilir. (2.4.5)
- **Retten sonra bekleme yok:** Steam bir başarımı reddederse program bir sonrakinden önce artık beklemez. (2.4.5)
- **Satır numaraları:** en soldaki sayı, listenin şu an gösterilen hâlindeki yeri belirtir. Yalnızca kaydırırken yol gösterir ve hiçbir şeyi sıralamaz; sıra menüden gelir. Ayarlardan kapatılabilir. (1.7.6)

## Korumalı başarımlar

Bazı oyunlar başarımları kendi sunucularında tutar. Program Steam'in şemasını (`appcache/stats/UserGameStatsSchema_<id>.bin`) okur ve tekrar tekrar denemek yerine onları atlar. Steam'in reddettiği oyunlar (ör. başlatma hatası) geçerli çalışma için atlanır.

## Önceden sayılar

API anahtarıyla her oyun için *açılan / toplam* hemen görünür ve %100'deki oyunlar otomatik atlanır. Anahtarsız yalnızca Steam'in zaten önbelleğe aldığı oyunlar sayı gösterir.

**İki başarım sayımı** (1.0.9): *Tüm kütüphane*, sahip olduğun her oyunun her başarımını sayar. *Steam profili gibi*, mağazada "Steam is learning about this game" ile işaretli oyunları dışarıda bırakır – Steam bunları başarım vitrininde ve tamamlanan oyunlarda saymaz. Her sayım Ayarlar'da *Doğal açma*'nın yanında açılıp kapatılır. İlk kontrol her 2 saniyede bir mağaza sayfası okur, sonra hatırlanır (`profile_features_cache.json`). Mağaza sayfası olmayan oyunlar kontrol edilemez ve sayılır. 1.1.3'dan beri ayarlar bu denetimin ne kadar ilerlediğini gösterir (*y oyundan x'i denetlendi*); *Denetimi baştan başlat …* önbelleği tamamen silip tüm oyunları yeniden denetler.

**Tüm Steam kataloğu** (1.1.9): *Tüm Steam kataloğunu önbelleğe al* açıkken uygulama yalnızca kütüphaneni değil, Steam'deki her uygulamayı kontrol eder – önce kendi oyunların, sonra geri kalanı. Yeni oyunlar böylece geldikleri anda bilinir. *Kataloğu güncelle* yalnızca yeni ve değişen uygulamaları sorar (günde bir kez kendiliğinden de), *Kataloğu yeniden oluştur …* `steam_catalog.json` ve `profile_features_cache.json` dosyalarını silip sıfırdan başlar. İlk tam tur arka planda yaklaşık iki gün sürer. Web API anahtarı ve SteamID64 gerekir.

**Her şey katalogda** (1.2.0): katalog her uygulamanın mağaza bilgilerini de saklar – tür (oyun, demo, DLC, mod, yazılım, film müziği …), fiyat, indirim ve başarım ya da koleksiyon kartı olup olmadığı. Başarım sayıları ve profil denetimi yalnızca başarımı olan uygulamalar için sorulur. *Katalog istatistikleri …* toplamları gösterir.

**Steam profil denetimi yine tüm kataloğu kapsıyor (önce sayılar, 429 yavaşlatır)** (1.2.8): mağazada *Steam Başarımları* işareti olan oyunlar, tam sayıları henüz bilinmese de denetlenir; denetim sayılar gelir gelmez mağaza ayrıntılarını beklemeden tüm kataloğu alır.

**Başarım potansiyeli** (1.2.0): Başarımlar sekmesi artık tüm free package'lar etkinleştirilip içlerindeki her başarım açılsa kaç başarımın olacağını da gösteriyor (*Potansiyel …*: başarımların, henüz sahip olmadığın free package'lar, onların başarımları, toplam, kalanlar ve en çok başarımı olan free package'lar). Zaten sahip olduğun uygulamalar bir kez sayılır.

**Tablo: tüm Steam'de neler mümkün** (2.2.1): **Her şey tek bakışta:** Başarımlar sekmesindeki küçük tabloda üç satır var: *Kütüphane*, *Tüm ücretsiz paketlerle* ve *Steam'deki tüm oyunlar*. Her biri oyunları, başarımlarını, sende olanları ve *Steam'in saydığı* altında profilinde görünen kısmı gösterir. Her satır üstündekini içerir. **Uydurma sayı yok:** son satır için önbellekteki Steam kataloğu gerekir; o zamana kadar sıfır yerine bunu yazar. Denetlenmemiş oyun olduğu sürece *≥* "en az" demektir. Artık satılmayan oyunlar dışarıda kalır ve bir not bunun kaç başarım olduğunu söyler. **Ayarlanabilir:** *Tablo* düğmesi tabloyu katlar; sütunlar, artık satılmayan oyunlar ve demolar ayarlardan değiştirilir. Alçak bir pencerede liste önceliklidir, düğmeye tıklamak tabloyu yine de gösterir.

## İstatistik ve başarım düzenleyici (1.3.7)

Bir oyuna sağ tık → *İstatistikleri düzenle (değerleri değiştir) …* oyunun tüm istatistiklerini açar: ad, mevcut değer, varsayılan ve oyunun koyduğu sınırlar. Bir satıra dokunun, yeni değeri yazın (`1 000`, `1,5` ve `1.5` çalışır) ve *Kaydet*'e basın. Steam'e bir şey gitmeden önce program oyunun kurallarını denetler: minimumun altı, maksimumun üstü ya da yalnızca artabilen bir istatistikte öncekinden düşük değer engellenir; oyunun kayıt başına izin verdiğinden büyük bir sıçrama veya çok büyük bir değişiklik uyarı gösterir. 🔒 korumalı istatistikleri (yalnızca oyunun sunucusu değiştirebilir), ⌀ ortalamaları (salt okunur) işaretler.

Her kayıttan önce eski değerler veri klasöründeki `stats_backups/<AppID>/` içine gider; *Yedek …* onları geri getirir. *Her şeyi sıfırla …* (önce ayarlardan açın) her istatistiği, istenirse her başarımı da sıfırlar – Steam bunu geri alamaz. Tüm seçenekler *Ayarlar → İstatistik ve başarım düzenleyici* altındadır; [ayarlar başvurusuna](tr-Settings-Reference) bakın.

## Hedefli başarım setleri (2.5.9)

- **“Setler” sekmesi:** Oyuna sağ tık → başarımlar → “Setler”. Steam'in set olarak listelediği her güncelleme, DLC veya sınıf; çubuk, kalanlar ve ulaşılamayanlarla kendi satırını alır.
- **Set başına hedef:** 50%, bir sayı ya da dokunmamak için 0. “Hedefe kadar aç” tam o kadarını açar, varsayılan olarak önce en yaygın olanları.
- **Otomatik çalışma buna uyar:** Tüm setler hedefindeyse oyun işaretlenir, yeri sıradakine geçer. Yeni bir hedef oyunu yeniden açar.
- **Elle de:** Eksik DLC'lerin başarımları ve arşivlenenler 🧩 ile işaretlenir ve elle açarken atlanır; otomatik çalışma bunu zaten yapıyordu.
- **Dürüst sonuç:** Program kaydettikten sonra yeniden bakar ve Steam'in kaç tanesini atladığını, reddettiğini ya da geri aldığını söyler.
