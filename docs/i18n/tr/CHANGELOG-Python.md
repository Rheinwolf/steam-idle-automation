# Değişiklik günlüğü – Steam Idle Automation (Masaüstü uygulaması)

> 🌍 [English](../../CHANGELOG-Python.md) · Türkçe

Burada yer almayan bir sürüm bu programda değişiklik içermez.

## [4.1.4] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [4.1.3] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [4.1.2] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [4.1.1] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [4.1.0] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [4.0.9] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [4.0.8] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [4.0.7] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Yeni – Demolar dışarıda kalıyor ve kendi kutuları var
- **Uygulamalar, araçlar ve demolar ayrı ayrı:** eskiden birlikte seçildikleri her yerde artık her birinin kendi kutusu var. Demolar varsayılan olarak kapalı; bir şey onları açarsa küçük bir not görünür.
- **Gerçek bir kontrol:** neyin demo olduğunu adı değil, Steam’in kendi verileri söyler. Demolar kapalıyken, nasıl başlatılırsa başlatılsın hiçbiri oynama süresi almaz. Steam’in tanımlamadığı ürünler de bekler ve kaç tane olduklarını görürsünüz.
- **Ücretsiz paketler:** her paket eklenmeden önce demo olup olmadığı kontrol edilir.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Düzeltildi – Program artık donmuyor
- **Kilitlenme bitti:** v4.0.0’dan beri canlı düğüm ile oyun resimlerinin yüklenmesi sonsuza kadar birbirini bekleyebiliyordu. Pencere donuyor, işlemci %100’e yakın çalışıyor ve telefon uygulaması bilgisayarı çevrimdışı sanıyordu. Artık hiçbiri diğerini beklemiyor.
- **Düğümü bu yüzden mi kapattınız?** Yeniden açabilirsiniz.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [4.0.3] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Yeni – Eksik kartları satın al: başlanmış setleri tamamlayın ve bunun Steam seviyenize ne kattığını görün
- **Önce başlananı bitirmek:** liste artık yalnızca her setin sıradaki rozeti için eksik olanı gösteriyor, böylece set başına 22 kart bir avuca iniyor. Seçilen rozet seviyesine kadar olan hesap tek dokunuş uzakta.
- **İstediğiniz gibi sıralayın:** en az eksik kart, en ucuz, en çok oynanan veya ada göre, artık telefonda da.
- **Ne kazandırır:** sayfa, sonraki Steam seviyesi için kaç rozet ve yaklaşık ne kadar para gerektiğini ve tüm açık setlerin birlikte kaç XP verdiğini söyler. Tamamlanmış setler ve hâlâ ücretsiz düşebilecek kartlar ayrı sayılır.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Yeni – Genel bakışta canlı düğüm
- **Neyin çalıştığı bir bakışta belli:** çalışan her oyun, çelik teller boyunca ilerleyen bir ışık noktasıdır; saatler için turuncu, başarımlar için mavi. Ücretsiz paketler eklenirken yeşil bir nokta yoldadır. Bir şey çalıştığı sürece düğümün kendisi de boşlukta salınır; hiçbir şey çalışmıyorsa soğuk çelik gibi durur ve işlem gücü harcamaz.
- **Yenilikler ışık olarak:** her yeni başarım tüm düğümden bir kez mavi bir ışık halkası geçirir, her yeni ücretsiz paket yeşil bir halka.
- **Seçim senin:** ayarlarda “Tasarım” altında düğüm hareket edebilir, yerinde durabilir ya da kapatılabilir. Küçük pencerede “Şu an çalışan” kutusuna geçer, böylece liste hiç satır kaybetmez.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.9.8] – 2027-01-02

### Düzeltildi – Eksik kartları satın al: bilgisayar tüm setlerin fiyatlarını okuyor
- **Yalnızca ilk on değil, hepsi:** bilgisayar artık telefon açık olsun olmasın, uygun tüm setlerin fiyatlarını azar azar okuyor. Steam’e yeterince yavaş soruyor, bu yüzden uzun bir liste birkaç saat sürüyor. Yeniden başlatmadan sonra kaldığı yerden devam ediyor.
- **Eski fiyat tarihiyle birlikte görünür kalıyor:** eskiden altı saat sonra kayboluyor ve yine “fiyat bilinmiyor” oluyordu. Sepet hâlâ asla eski fiyatlara göre doldurulmaz; bilgisayar önce Steam’e yeniden sorar.
- **Ne kadar ilerlediğini görüyorsun:** bilgisayar ve telefon örneğin “507 setten 120’si” gibi gösteriyor ve bir fiyatın neden hâlâ eksik olduğunu söylüyor.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.9.6] – 2027-01-02

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.9.5] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.9.4] – 2027-01-01

### Düzeltildi – Monitörler kapanıp açıldığında pencere erişilebilir kalıyor
- **Yeniden yerinde:** monitörler kapanınca veya açılınca Windows pencereyi oradan oraya savuruyor. Ortalık sakinleştikten yaklaşık üç saniye sonra program onu aynı monitörde, olduğu yere geri koyuyor.
- **Başlık çubuğu ekranda kalıyor:** bazı sayfalar pencereyi monitörden daha yüksek yapıyordu ve pencere, başlık çubuğuna kimse ulaşamayana kadar yukarı doğru büyüyordu. Artık hiçbir sayfa bunu yapamaz.
- **Basılı tutulan F11 bir kez sayılıyor:** eskiden saniyede 31 kereye kadar tam ekran ile pencere arasında geçiş yapıyor, görev çubuğu da birlikte titriyordu.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.9.2] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.9.1] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.9.0] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.8.9] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.8.8] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.8.7] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.8.6] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.8.5] – 2027-01-01

### Yeni – Eski pencereden on iki küçük şey geri döndü
- **Silmeden önce soruyor:** “Giriş profilini sil” artık önce soruyor. Steam kataloğunu silerken de soru, yeniden yüklemenin yaklaşık yarım saat sürdüğünü baştan söylüyor.
- **Artık susmuyor:** ayarlar kaydedilemezse, başarılı olana kadar bir mesaj ekranda kalıyor ve program her dakika yeniden deniyor. Günlük artık bir çalışmanın ne zaman beklemeye geçtiğini ve bir başlatmanın neden hâlâ fiyatları ya da bitirme sürelerini beklediğini yazıyor.
- **Ücretsiz paketler:** “Türler” altındaki “Steam Store aramasını kullan” seçeneğini kapatın, yalnızca yapıştırdığınız SteamDB listesi işlensin. Listenin altında ekranda hangi satırların olduğu görünüyor.
- **Açıklamalar ve bir tuş:** ipuçları başlatma düğmelerine, yedeklere, mağaza aramasına ve tepsi simgesinin üstüne geri döndü. Delete tuşu bir oyunu listeden çıkarıyor, günlük de yeniden daha fazla değişiklik yazıyor.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Yeni – Bir retten sonra kaç rastgele paketin deneneceğini siz ayarlıyorsunuz
- **Bir retten sonra denenecek rastgele paketler:** bir retten sonra 1, 2, 3, 5 veya 10 rastgele paket ya da biri geçene kadar gerektiği kadarı karar verir. Varsayılan 2’dir. Ücretsiz paket ayarlarında bulunur.
- **Üç yerine tek ayar:** “Biri geçene kadar” ara sırasında da 1 ila 10 dakika arasında giderek uzayan aralıklarla ve her seferinde başka bir paketle denemeyi sürdürür. Bekleme sırasındaki eski testin, onun aralığının ve hatalardan sonra otomatik atlamanın yerini alır.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Düzeltildi – Reddedilen tek bir paket artık diğer tüm ücretsiz paketleri bekletmiyor
- **Sıra yeniden ilerliyor:** Steam bir paketi reddettiğinde program nedenini ikinci kez soruyor, bir giriş sayfasına düşüyor ve bunu Steam’in etkinleştirme sınırı sanıyordu. Artık Steam’in ilk yanıtı geçerli. Bir retten sonra rastgele iki paket karar veriyor: biri geçerse yalnızca reddedilen paket eleniyor, geçmezse program ara veriyor. Her denetim başka paketler çekiyor.
- **Steam’in kendi sözleri geri döndü:** pakette Steam’in gerçekte ne dediği yazıyor. Temel ürün eksikse paket ara verilmeden hemen atlananlara taşınıyor.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.8.1] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.8.0] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.7.9] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.7.8] – 2027-01-01

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [3.7.7] – 2026-12-31

### Düzeltildi – Tam ekranın görünür bir çıkışı var, ikinci başlatma ikinci bir program açmıyor
- **Kolu olan bir kapı:** F11’den sonra büyütme düğmesi yalnızca tam ekran ile büyütülmüş pencere arasında geçiş yapıyordu. Artık başlık çubuğunda “Tam ekrandan çık” var. Esc, çift tıklama, büyütme düğmesi ve başlık çubuğunu sürüklemek de dışarı çıkarır, önceki boyuta döndürür.
- **Bir tane yeter:** program zaten çalışıyorsa yeni bir başlatma, aynı oyunları bir kez daha başlatan ikinci bir program açmak yerine onun penceresini öne getirir. O sırada kapanıyorsa yenisi bekler. Günlükte artık onu kimin başlattığı ve pencerenin nasıl değiştiği yazıyor.
- **Artık küçülmüyor:** büyütülmüş hâlde kapatılan pencere her başlatmada yaklaşık 16 piksel kaybediyordu. Artık boyutunu koruyor.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Değiştirildi – Boyutu ne olursa olsun her liste pencereyi doldurur
- **Artık ölü alan yok:** her büyük liste artık alt kenara kadar iner; Oynama süresi, Başarımlar, Free Packages ve diğer tüm sayfalarda, her pencere boyutunda. Şimdiye kadar en dolu sayfa diğerlerinin yüksekliğini belirliyor, altları nadasa kalıyordu.
- **Yakınlaştırma çerçevenin içinde kalır:** büyütmek veya küçültmek yalnızca satırları, metni ve resimleri değiştirir. Listenin çerçevesi yerinden oynamaz. Satırlar yine asla yarım kesilmez.
- **Üç seçenek eksildi:** aynı yükseklik, bunu hangi listelerin paylaştığı ve sabit satır sayısı kaldırıldı. Ayarlarındaki eski değerlerin artık bir etkisi yok.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Düzeltildi – Sessiz güncellemeler masaüstü kısayolunu korur, başarısız Setup bunu söyler
- **Masaüstün olduğu gibi kalır:** Windows Setup'ı penceresiz çalıştığında, örneğin bir betikten veya paket yöneticisinden, güncelleme artık masaüstü kısayolunu silmez. Kendi sildiğin kısayol da geri gelmez. Programın içinden yapılan güncellemelerde bu hata hiç yoktu.
- **Başarısızlığın adı başarısızlık:** Kurulum olmazsa penceresiz Windows Setup'ı artık başarı bildirmek yerine bir hata koduyla biter. Linux'taki Setup penceresi de aynısını yapar.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Yeni – Yazı tipi zarı: birkaç dakikada, saatte, günde, haftada ya da ayda bir başka yazı tipi
- **Planlı sürpriz:** “Yazı tipleri” altındaki “Yazı tipini rastgele değiştir” ile pencere 20 dakikada bir, 3 günde bir ya da ayda bir, nasıl istersen, yeni bir yazı tipi çeker. Başlangıçta kapalıdır.
- **Kurallar senden:** hangi yazı tiplerinin katılacağını (birlikte gelenler, favoriler, bu bilgisayardakiler ya da hepsi), hangi türleri ve her şeyin mi, yalnızca başlıkların mı, yoksa her bölümün ayrı ayrı mı değişeceğini sen seçersin. Hepsine sıra gelmeden hiçbiri tekrar çıkmaz.
- **Her zaman dönüş var:** bildirimdeki ya da tepsi menüsündeki “Yazı tipimi geri getir” veya Ctrl+Shift+F kendi yazı tipini hemen geri getirir. Bu düğmeler her zaman alışılmış yazı tipiyle yazılır, zar hiyeroglif atsa bile.
- **Rahatsız etmez:** yalnızca dilini yazabilen yazı tipleri katılır, internetten hiçbir şey indirilmez ve sen yazarken, kaydırırken ya da bir soruyu yanıtlarken değişim bekler. Idle bunu fark etmez bile.
- **Yazı tiplerini kendi metninle dene:** “Yazı tipleri” altında deneme metnin listenin her satırında durabilir (“Listede de”); harfler ve 0 ile O gibi benzerler için hazır örnekler de var. En iyilerine yıldız ver.
- **Kendi sayfaları:** ayarlar artık “Yazı tipleri” ve altında “Diller” ile bitiyor. Dilleri başka pencere açmadan doğrudan orada indirip kaldırırsın, lehçelerin de kendi listesi olacak.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Yeni – Diller ve yazı tipleri artık yalnızca klasörlerine bağlı
- **Koy, hazır:** `languages` klasörüne bir dil dosyası ya da `fonts` klasörüne bir yazı tipi koy, sonraki açılışta seçebilirsin. Sil, gitsin. Başka hiçbir şeyi değiştirmen gerekmez.
- **Eksik olması dert değil:** bozuk ya da eksik olan sessizce atlanır, yalnızca günlük not alır. Seçilen dil yoksa program İngilizce, o da yoksa bulduğu bir dili konuşur; yazı tipi yoksa standart olanı kullanır. İki klasör de boşken bile açılır.
- **Her dosya kendi adına konuşur:** dil dosyası kendi adını, yazı yönünü ve sayı biçimini söyler. Merkezi liste kalktı, yani bir dosya diğerlerini tökezletemez.
- **Kendi dosyaların kalır:** Setup, güncellemeler ve indirmeler onlara dokunmaz. Programın bir dil dosyasını değiştirdiysen, güncelleme onu değiştirmeden önce senin sürümün veri klasöründe saklanır.
- **Doğrudan klasöre:** “Dilleri yönet” içinde yeni “Klasörü aç” düğmesi var. Diller artık alfabetik sırada, İngilizce en başta.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Eklendi – Tarayıcı uzantısı: Steam sayfalarında pazar değerleri
- **Eşyaların değeri:** Pazar aramasında ve envanterinizde her eşyanın üzerindeki küçük etiket, kesintilerden sonra elinize ne geçeceğini ve ondan kaç tane olduğunu gösterir. Değerler programın zaten bildiklerinden gelir; dolu bir sayfa Steam'e tek bir sorgu bile göndermez. "≈", tüm pazarın listesinden alınan yaklaşık bir değeri gösterir.
- **Sayfası açık olan eşya:** fiyat, kesintilerden sonra elinize geçen, kaç tane olduğu, 30 günlük ve bir yıllık değişim, son bir yılın aralığı ve son 24 saatteki satışlar.
- **Envanteriniz:** Envanter sayfası kaç eşyanız olduğunu ve kesintilerden sonra ne getireceklerini gösterir.
- **Rozetler:** Bir rozetin sayfasında tek tıklama, sonraki seviye ve en yüksek seviye için eksik kartların kaça geleceğini getirir. Sonraki düğme, Steam'in kendi satın alma sayfasını bu kartlarla açar.
- **Yalnızca bakar:** Uzantı hiçbir zaman bir şey satın almaz, satmaz veya onaylamaz; bunu Steam'de siz yaparsınız. Her bölüm kapatılabilir; etiketlerin hangi tutarı göstereceğini ve hangi tutardan itibaren görüneceğini siz seçersiniz.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Düzeltildi – Diller kalıyor, çıkarılan sürücüdeki modlar kaybolmuyor, programlar güvenle açılıyor
- **Bozuk dil dosyası yerini bırakıyor:** program boşluk göstermek yerine sıradaki sağlam dosyayı kullanıyor. Başarısız bir indirme artık diğerlerini bekletmiyor, bir hata sürekli değil bir kez bildiriliyor ve ekrandaki dili kaldırmak artık pencereyi çökertmiyor.
- **“Oyunların için programlar” takılıp kalmıyor:** açılmak istemeyen bir program artık diğerlerini durdurmuyor, tam o sırada kapanan bir program da sonraki oyun için yeniden açılıyor. Temizlenen geçmiş temiz kalıyor. Linux'ta kısayollar ve basit betikler de açılıyor.
- **Çıkarılmış, kaybolmuş demek değil:** “Atölye modları” sırf bir sürücü takılı değil diye modlarını artık kayıp saymıyor. Sığmayan ya da okunamayan bir mod artık diğerlerinin kopyalanmasını yarıda kesmiyor.
- **“Yazı tipleri” hiçbir şeyi unutmuyor:** adında kesme işareti olan yazı tipleri çalışıyor, çıkarılmış bir sürücüdeki yazı tipi seçili kalıyor ve dolu bir disk artık yüklenen yazı tiplerinin listesini yok etmiyor.
- **Meşgul, yalnızca meşgul demek:** “Utanç yığını”, “Oyun günlüğü”, “Steam indirmeleri” ya da oyun geçmişi dosyasını bir anlığına okuyamazsa artık yerine daha eski bir yedek koymuyor. Windows'ta bir şey kaydedilirken pencere daha seyrek bekliyor.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Yeni – Dilediğin yazı tipi: 60'ı hazır, 1.800'den fazlası tek tıkla
- **Her bölüme kendi yazı tipi:** “Görünüm” → “Yazı tipleri” altında metnin, başlıkların, listelerin ve kodun neyle yazılacağını seçersin. Pencere hemen değişir, tek tıkla alışılmış yazı tipi geri gelir.
- **Binlercesini kaldıran bir liste:** her ad kendi yazı tipiyle yazılıdır, yüklemeden önce bile. Ara, türe, kaynağa ve yazı sistemine göre süz, kendi cümleni istediğin boyutta dene.
- **Yalnızca beğendiğini yükle:** 60 aile programla gelir. Google Fonts'taki 1.800'den fazla özgür yazı tipi “Yükle” ile tek tek yüklenir, hep denetlenmiş ve lisansıyla birlikte.
- **Kendi koleksiyonun:** “Kendi klasörlerim” ile programa yazı tipi klasörlerini gösterirsin. Yalnızca okunurlar, içlerinde hiçbir şey değiştirilmez ya da kopyalanmaz.
- **Boş kutucuk yok:** bir yazı tipinin yazamadığını, örneğin Arapça, Hintçe ya da Japoncayı, uygun bir başkası yazar. Sisteminde yoksa diye 19 yazı sistemi için küçük Noto yazı tipleri programla gelir.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Düzeltildi – Notların üzerine asla yazılmaz ve hiçbir başlatıcı oyunlarını kaybetmez
- **Notunun üzerine kimse yazmaz:** “Oyun notları” kaydetmeden önce dosyada şu an ne olduğuna bakar. Bu arada başka bir bilgisayar ya da telefonun notu değiştirdiyse program bunu söyler ve metnin pencerede kalır.
- **Kapandıysa kaydedilmiştir:** bir notun penceresi ancak not gerçekten kaydedilince kapanır. Kısa süre meşgul olan bir dosya ya da başka bir Steam hesabı artık metnine mal olmaz ve metin asla yanlış hesaba gitmez.
- **Hatırlatmalar doğru sayar:** uyku modu ve değiştirilen saat artık oyun süresini bozmaz, yeniden yazılan bir not da tekrar gösterilir.
- **Tek bir bozuk dosya kimseyi durdurmaz:** bir başlatıcının bir dosyası okunamıyorsa “Diğer mağazalardaki oyunlar” yine de diğerlerindeki her şeyi gösterir ve geri kalanını geçen seferden korur. Şimdiye kadar o başlatıcının tüm oyunları eksik kalabiliyordu.
- **Yalnızca yeni olan yenidir:** ilk kez okunan bir başlatıcı, başka bir karşılaştırma şekli ya da aynı klasörü kullanan ikinci bir bilgisayar artık yıllardır sahip olduğun oyunlar için mesaj getirmez.
- **Gizli olan gizli kalır:** gizli bir oyun yalnızca aile kütüphanesinden geliyorsa ya da kütüphanen hâlâ yükleniyorsa artık “Diğer mağazalardaki oyunlar” içinde görünmez. Saatlerin artık bir ondalık basamağı var; yarım saat artık “0 sa” değil.

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Düzeltildi – Steam Cloud gerçekten kopyalanıyor, oyuncu sayıları da neyin olağan olduğunu biliyor
- **Kopyalar gerçekten kendiliğinden gelir:** “Steam Cloud'daki kayıtlar” sayfasını birkaç günde bir açanlar otomatik kopyalamayı hep erteliyordu. Bir hata, durdurma veya programın kapanması sonrasında da artık günler sonra değil, birkaç saat sonra ya da bir sonraki açılışta devam eder.
- **Tek bozuk sayfa kimseyi durdurmaz:** Steam bir oyunun dosyalarını gösteremezse diğerlerinin hepsi yine de kopyalanır. Steam sayfasını yeniden düzenlerse program artık kopyanın eksiksiz olduğunu iddia etmez.
- **İki hesap, iki klasör:** bir bilgisayardaki iki hesapta aynı oyun varsa her biri kendi klasörünü alır. Şimdiye kadar biri diğerinin kayıtlarını eski sürümlerin arasından itebiliyordu.
- **Tuhaf adlar, derin klasörler:** adresinde özel harf veya boşluk olan dosyalar ulaşır, Windows'taki çok uzun yollar da.
- **Sonsuz bekleme yok:** hiç yanıt vermeyen bir ağ sürücüsü artık bilgisayarı açık tutmaz. Steam'e hâlâ sorulurken açtığınız bir oyun da artık boş liste yerine dosyalarını gösterir.
- **“Oyuncu sayıları” seyrek bakınca da öğrenir:** beş günde bir veya daha seyrek bakıldığında olağan sayı hiç bilinmiyordu. Yanıt vermeyen oyunlar artık diğerlerini bekletmez, sıfırdan uyanan bir oyun da en üstte durur.
- **Kapalı, kapalı demektir:** “Oyuncu sayıları” özelliğini kontrol sırasında kapatırsanız hemen biter. Büyük kütüphaneler kaydederken pencereyi artık durdurmaz, çıkarken de hiçbir şey kaybolmaz.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Düzeltildi – Başlatma seçenekleri bozulmuyor, parolalar gizli kalıyor ve hiçbir DLC eksik değil
- **Parolalar bilgisayarda kalır:** “Başlatma seçenekleri” artık onları tek tırnak içinde, noktalı virgülden sonra veya bir web adresinin içinde de telefondan gizler.
- **Yalnızca eksik olan eklenir:** `-novid -nojoy` içeren bir şablon artık `-novid` ifadesini iki kez yazmaz. `PROTON_LOG=1` gibi değişkenler en başta kalır, yoksa oyun başlamazdı.
- **Yanlışlıkla hiçbir şey silinmez:** farklı seçenekleri olan birkaç oyunu düzenleyip boş satırda OK'a basarsan her şey olduğu gibi kalır. Bir şeyi çıkarmak, onu hiç içermeyen oyunlara artık dokunmaz.
- **Hemen hazır:** başlatma seçenekleri kütüphanen yüklenmeden de açılır. Steam'de yaptığın değişiklik, başka bir değişiklik hâlâ beklerken de fark edilir.
- **Sunucuda “Oyunlarının DLC'leri”:** penceresiz çalışırken sayfa hep Steam bağlantısı olmadığını söylüyordu. Artık DLC'lerin orada da görünür.
- **Her DLC sayılır:** 500'den fazla DLC'si olan oyunlar kesiliyordu, Train Simulator'da neredeyse 900 tane var. Binlerce indirimde de pencere artık saniyelerce donmaz.
- **Yanlış alarm yok:** mağaza ülkesini değiştirirsen artık her DLC yeni indirim diye bildirilmez. Kontrol sırasında değiştirdiğin bir seçenek artık unutulmaz.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Düzeltildi – Idle indirmeden sonra hep geri geliyor, “Her şeyi durdur” Steam'e sorulan her soruya ulaşıyor
- **Yer açma her zaman bitiyor:** bir Steam klasörü yanıt vermeyince, örneğin kapatılmış bir ağ sürücüsünde, idle sonsuza dek duraklamış kalabiliyordu. Artık ayarladığınız en uzun süre her durumda geçerli.
- **“Steam indirmeleri” daha az şey kaçırıyor:** iki bakış arasında başlayıp biten küçük bir güncelleme artık listede. Yok saydığınız oyunlar, Steam'in meşgul olup olmadığına bakılırken yine sayılıyor; geri alınan saat de hızı artık şaşırtmıyor.
- **Seçenekler hemen etkili:** izlemeyi kapatmak yer açmayı da bitiriyor ve bilgisayarı artık bunun için uyanık tutmuyor. Listenin saklanma süresi hemen geçerli oluyor, elle yapılan bakış ise izleme kapalıyken de sonucunu gösteriyor.
- **“Her şeyi durdur” her şeye ulaşıyor:** “Artık satılmıyor” için sorulan sorular da artık duruyor. Başka bir seçeneği değiştirmek Steam seviyenizle ilgili soruları yeniden başlatmıyor. Hesap değiştirirken veya çevrimdışıyken mağaza rahat bırakılıyor.
- **“Artık satılmıyor” daha az soruyor:** mağaza yanıtında bir oyunu atlarsa, 30 saniyede bir değil, en erken bir saat sonra yeniden soruluyor. Oyunlarınızdan yalnızca birkaçını bilen bir mağaza artık değişmiş sayılmıyor.
- **Notlar kalıyor:** bir oyun kütüphanenizde kısa süre eksik olursa, mağazadan kaybolduğu gün 90 gün saklanıyor.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Düzeltildi – “Kupa dolabı” başarım modu olmadan doluyor, “Utanç yığını” gerçek temponuzu biliyor
- **“Kupa dolabı” artık boş kalmıyor:** yalnızca başarım modunun daha önce saydığı oyunları biliyordu. Artık her oyunu soruyor, son zamanlarda oynananları ise her bakışta yeniden soruyor.
- **İlki de sayılıyor:** bir oyunun ilk başarımı ve yeni başladığınız bir oyundaki her şey artık en yeniler arasında ve bildirimlerde görünüyor. Önceden bu yalnızca zaten başarımı olan oyunlarda oluyordu.
- **Daha az yanlış alarm:** Steam'in hakkında bir şey söylemediği tek bir oyun artık profilinizi gizli göstermiyor. Boş bir kütüphane dolabı boşaltmıyor ve %0,0'da elli başarımı olan bir oyun diğerlerini gizlemiyor.
- **“Her şeyi durdur” geçerli:** bir seçeneği değiştirmek Steam'e soruları artık yeniden başlatmıyor. Durdurmadan önce okunanlar yine de bildiriliyor.
- **“Utanç yığını” hesapları ayrı tutuyor:** liste okunurken SteamID'yi değiştirirseniz bir hesabın saatleri artık diğerinin notlarına karışmıyor.
- **Daha doğru tempo:** Steam Deck'te veya başka bir bilgisayarda oynadıklarınız artık “Utanç yığını” için sayılıyor. Yeni eklenen oyunlar bitirme süresini hemen alıyor, okuma sırasında yazdığınız süre de artık kaybolmuyor.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Düzeltildi – “Yer aç” ve “Oyun günlüğü” aynı şeyi söylüyor, sormadan hiçbir şey gitmiyor
- **Her yerde aynı gerçek saatler:** “Yer aç”, “Oyun günlüğü” ve “Bugün ne oynasam?” artık boşta çalıştırmayı aynı şekilde düşüyor. Kütüphane yüklendikten sonra boşta çalıştırılan bir oyunun gerçek saatleri eksik çıkıyor ya da oyun az önce oynanmış görünüyordu.
- **Önce oynandı, sonra boşta çalıştı:** Steam yalnızca son tarihi tutar. “Yer aç” artık gerçekten ne zaman oynadığınızı günlükten soruyor; böyle bir oyun unutulmuş diye önerilmiyor.
- **Her zaman önce soru:** yüklü oyunların iki listesi de yedek olsa bile Steam'e bir şey vermeden önce soruyor. Eksik bir kayıt yedeği artık yedek sayılmıyor. Steam sonrasında yine kendisi sorar.
- **“Her şeyi durdur” geçerli:** telefonda açık bir sayfa okumayı artık hemen yeniden başlatmıyor. On dakikadan eski bir liste bakıldığında yeniden okunuyor ve Steam'in iki adla bildiği bir kütüphane bir kez sayılıyor.
- **Günlük**, hesabınız sonradan belli olsa bile onu buluyor, çok eski oturumları hemen çıkarıyor ve kütüphane yüklenir yüklenmez doluyor.
- **Telefonlar:** bir sayfayı göremeyen telefon artık onun düğmelerine de basamıyor. Bu, “Yer aç”, “Oyun günlüğü”, kayıtlar, ekran görüntüleri, Steam seviyesi, Steam kontrolü, fiyatlar ve istek listesi için geçerli.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Düzeltildi – Daha güvenli ekran görüntüsü kopyaları ve daha nazik Steam kontrolü
- **Hiçbir şey asla değiştirilmez:** kopya yerinin yanına yazılır, aslıyla karşılaştırılır ve adını ancak ondan sonra alır. Aynı anda başka bir program oraya bu adla bir dosya koyarsa ikisi de kalır.
- **Tek bir bozuk resim hiçbir şeyi durdurmaz:** okunamayan bir ekran görüntüsü ya da klasörü dosya kabul etmeyen bir oyun, diğer oyunların resimlerini artık bekletmez. Dolu disk artık neden olarak söylenir.
- **Klasör:** “Eksikleri yeniden kopyala” bir şeyi unutmadan önce klasöre ulaşılabildiğinden emin olur. Steam'in kendi klasörünün içindeki bir klasör, örneğin bir bağlantı yüzünden başka adla görünse de tanınır.
- **Steam kontrolü nazikçe sorar:** iki istek arasında her zaman bir ara vardır. Steam bunun fazla olduğunu söylerse, kontrolü elle başlatsanız bile o adres 15 dakika rahat bırakılır.
- **İkinci bakış** yalnızca şüpheli olanı sorar, her şeyi baştan sormaz. Yarıda kesilen bir soru artık “Steam bir şeyi değiştirdi” sayılmaz.
- **“Her şeyi durdur”**, hemen ardından seçeneklerinden birini değiştirseniz bile Steam kontrolünü durmuş tutar.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Düzeltildi – Güvende kalan oyun kayıtları
- **Önce denetlenir, sonra sayılır:** biten her yedek saklanmadan önce yeniden okunur. Boş veya bozuk olan artık yedek yerine geçmez, okunamayan dosyalar da adıyla bildirilir.
- **Geri yükleme ya hep ya hiç:** önce yedek denetlenir, kayıtların ancak her dosya hazır olunca değiştirilir. Dolu bir disk artık yarım bir kayıt bırakmaz.
- **Temizlik:** az önce alınan yedek hep kalır, eksik yedekler artık tam olanların yerini almaz ve bir bilgisayardaki iki Steam hesabı birbirinin yedeklerini silmez.
- **Kapatma ve taşıma:** bilgisayar ancak az önce oynadığın oyun yedeklenince uyur veya kapanır. Yedek klasörü taşınırken yeni yedekler bekler.
- **“Her şeyi durdur”** artık elle başlattığın yedeklemeyi de üzerinde olduğu oyundan sonra bitirir. Durdurulan Steam seviyesi sorgusu yarım dakika sonra yeniden başlamaz.
- **İstek fiyatları:** bedava dağıtılan oyunlar bildirilir, ilk fiyat bilinmeden girilen istek değerini korur ve ülke değişince indirimlerden yeniden haberin olur. Uzun listelerde her oyun en düşük fiyatını alır.
- **Steam seviyesi:** Steam sitesinde başka bir hesap oturum açmışsa onun kartları artık senin seviyenle karışmaz.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Düzeltildi – Durdurulan durmuş kalır
- **Kart nöbetçisi:** elle veya “Her şeyi durdur” ile durdurduğun oyunlar, yeni kart gelene kadar artık gerçekten dinlenir. Önceden nöbetçi onları hemen yeniden başlatabiliyordu.
- **“Her şeyi durdur” ve çıkış** artık kaybedilen %100 denetimini ve ödenen fiyatların okunmasını da bitirir. Yarıda kalan tur, yapılmış sayılmak yerine sonra tamamlanır ve iade süresi bildirimi artık kaybolmaz.
- **Steam hesabını değiştirme:** bir hesabın ödenen fiyatları ve kartları artık diğerinde görünmez, arkadaşlardaki durumun da Steam kapanmadan önce geri alınır.
- **İade koruması:** nöbetçi hesap değişiminden sonra devam ederse, hâlâ iade edebileceğin oyunlara yine dokunmaz.
- **Dürüst bir bildirim:** nöbetçi bazı oyunları atladıysa artık tüm kartların toplandığını söylemez.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Düzeltildi – Satış artık yarıda kesilmiyor
- **Envanteri satma:** eşyaların satışa çıkarılırken bilgisayar açık kalır, güncellemeler bekler ve çıkarken önce sorulur. Steam hesabı değişmeden önce satış düzgünce sonlandırılır.
- **Satışın kalan süresi:** satışı duraklattığında veya önce ilanları onaylaman gerektiğinde durur. Önceden azalmaya devam ediyordu.
- **Gizli oyunlar bildirimlere girmez:** haberler ve kaybedilen %100'ler artık onların adını vermez, düğmelerdeki sayılar da listelerle aynıdır.
- **Arkadaşların başarımları:** saatlerini gizleyen arkadaşlar yeniden tam olarak okunur, böylece yeni başarımlar görünür. Steam'in boş yanıtı artık “başarım yok” sayılmaz.
- **Haberler:** eski bir gönderi, binlerce gönderi olsa da yeniden okunmadı yapılabilir.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Düzeltildi – Değişiklik günlüğü yeniden doğru metinleri gösteriyor
- **Eski bir 5.x sürümünden geçince:** pencere, bir zamanlar aynı numarayı taşıyan eski sürümlerin metinlerini gösteriyordu. Program artık bu kalıntıları kendisi tanıyor ve doğru metinleri yüklüyor. Otomatik güncellemeler de eski bir not yüzünden kapalı kalmıyor.
- **“İngilizce gösteriliyor” notu** yalnızca gerçekten İngilizce bir şey bulunan sürümlerde çıkıyor.
- Sürüm listesinin altında **yeni “Sil ve yeniden oluştur” düğmesi:** yalnızca değişiklik günlüğünün kayıtlı metinlerini siler ve yeniden yükler. Ayarlara ve oyun sürelerine dokunmaz, internet yoksa eski metinler kalır.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Eklendi – Tarayıcı uzantısı: mağaza sayfalarında fiyat ve en düşük fiyat
- **Fiyat ve en düşük fiyat:** henüz sahip olmadığınız bir oyunun mağaza sayfasında kutu bugünkü fiyatı, tüm zamanların en düşük fiyatını tarihiyle ve aradaki farkı gösterir. En düşük fiyatta yeşile döner. Bunun için programın fiyat ayarlarında kendi ücretsiz IsThereAnyDeal anahtarınız gerekir.
- **Anahtarsız:** kutu, programın kendi gördüğü en düşük fiyatı ve ne zamandan beri izlediğini gösterir. Bunun tüm zamanların en düşüğü olduğunu iddia etmez.
- **Ayarlanabilir:** programda veya uzantıda kapatın, sahip olduğunuz oyunlarda da gösterin ve en düşük fiyata ne kadar yakınken yeşile döneceğini seçin.
- **Para birimleri:** zloti, frank, Kanada doları ve daha birçok para birimi artık doğru tanınır; avro veya ABD doları sanılmaz.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Düzeltildi – Oynama süresi planları artık takılmıyor
- **“Listede yazdığı gibi” seçili bloklar:** listenin hedefi saat başına fiyat veya oyunu bitirmekse blok sonsuza dek bekliyor ve hiçbir şey başlamıyordu. Artık çalışıyor ve ayarlar uygun seçenekleri gösteriyor.
- **Yeni hedef her oyun için geçerli:** saatleri artırdıktan, planı değiştirdikten veya yeniden zar attıktan sonra tamamlanan oyunlar “bitti” olarak kalıyordu. Artık yeni hedefe kadar devam ediyorlar.
- **Eski telefon uygulamaları ve komut satırı:** saatleri değiştirmek yalnızca saatleri değiştirir. Önceden blok başka bir türe dönüşebiliyordu.
- **Penceresiz (sunucu):** telefondan gelen ve hedefi fiyat olan bir plan artık fiyatlarını hemen yüklüyor.
- **Yetişme hesaplayıcısı:** içinde “=” olan Steam bağlantıları kabul ediliyor.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Güvenlik – Güvenlik uyarıları incelendi, açıklar kapatıldı
- **Klasörler (Linux):** `XDG_CONFIG_HOME` veya `XDG_DATA_HOME` içindeki göreli bir yol artık standardın istediği gibi yok sayılır. Önceden ayarlar ve anahtar, programın başlatıldığı klasöre düşebiliyordu.
- **Dışarıdan gelen yollar:** sistem değişkenlerindeki klasörler, Steam klasörü ve Steam kitaplığı artık yalnızca tam yolları kabul eden ortak bir denetimden geçer. Verileriniz olduğu yerde kalır.
- **Oturum açma tarayıcısı (Linux, macOS):** oturum açmadan önce yalnızca bu programdan kalan oturum açma tarayıcısı kapatılır. Önceden komutunda benzer bir yol olan başka bir program da etkilenebiliyordu.
- **AppImage:** komut satırı kendini yalnızca gerçek bir `.AppImage` dosyasından yeniden başlatır.
- **Steam Deck eklentisi:** bir derleme aracında bildirilen iki açık kapatıldı. Eklentinin kendisi değişmedi.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Yeni – Her modda aynı boyutta listeler ve yalnızca tam satırlar
- **Tek boyut:** oynama süresi, başarımlar ve ücretsiz paketler listeleri artık tam olarak aynı yükseklikte, mod değiştirirken hiçbir şey zıplamaz. İstersen bu, büyük listesi olan tüm sayfalar için geçerli olur.
- **Oturan yakınlaştırma:** her adım tam olarak bir satır fazla ya da eksik gösterir ve satırlar listeyi doldurur. Pencere ne kadar büyük olursa olsun altta yarım satır kalmaz.
- **Satır satır:** kaydırma her zaman tam bir satırda durur, artık çubuğu sürükledikten sonra da. Listenin sonu da tam bir satırdır.
- **Tek yerden ayarlanır:** *Ayarlar → Görünüm → Liste boyutu ve tam satırlar*. Orada tüm modlar için sabit satır sayısını, yakınlaştırma adımı başına satırı ve tekerlek tıkı başına satırı da seçersin.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Değişti – Sıralama avcısı: sıralar ve saatler tek listede, sayı kartları en üstte
- **İki yerine tek liste:** sonraki sıralar ve saat hedefleri, saate göre dizilmiş tek bir listede. Her satır sırayı ve saati yan yana gösterir. 20.000 h gibi bir hedefte seni hangi sıraya götürdüğünü de görürsün (≈ = tahmini).
- **Sağa kadar okumak daha kolay:** iki satırda bir renklidir ve farenin altındaki satır öne çıkar. *Ayarlar → Sıralama avcısı → Sıra ve hedef listesini dönüşümlü renklendir* satır, sütun, ikisi veya hiçbiri seçeneklerini sunar.
- **Önce genel bakış:** oyun sayısı, toplam süre, hesap değeri ve başarım kartları artık sıralama avcısının üstünde. Bu kapatılabilir (*Sayı kartlarını sıralama avcısının üstünde göster*).
- **Daha iyi tahmin:** hızlı veya yavaş bir yükseliş artık ilk 100'e yakın sıraları bozmaz ve her satır listenin üstünde yazan hızla hesaplar.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Eklendi – Kurulum asistanı: en önemli ayarlar adım adım
- **İlk başlatmada** dokuz kısa adımda birer soru sorar: dil, Steam hesabı, oynama süresi, görünüm, telefon, yapay zekâ, resimler ve pencere kapanınca ne olacağı. İyi öneriler zaten seçilidir ya da “önerilen” diye işaretlidir.
- **Hiçbiri zorunlu değil:** “Atla” onu istediğin an kapatır ve her şey daha sonra ayarlardan değiştirilebilir. Programı zaten kullananlar rahatsız edilmez. Onu istediğin zaman ayarlarda “Genel” altında yeniden bulursun.
- **Arapça:** seçeneklerin daireleri artık sağda duruyor ve metinleri kesilmiyor.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Değişti – Telefon kumandası: her şey tek ve anlaşılır bir sayfada, tek QR koduyla
- **Yukarıdan aşağıya üç adım:** açın, telefonu nerede kullanmak istediğinizi seçin, eşleştirin. Eşleştirilmiş telefonlarınız hemen altında durur. Nadir gereken her şey “Gelişmiş” altında sıralıdır.
- **“Yalnızca evde” veya “Evde ve dışarıda”:** Cloudflare artık Wi-Fi ağınızın yanında ikinci bir dünya değil, onun üzerine eklenir. Evde her şey Wi-Fi üzerinden çalışmaya devam eder.
- **İki yerine tek QR kodu:** sayfa her zaman seçiminize uyan kodu gösterir. “Evde ve dışarıda” seçiliyken bir kez tararsınız, sonra telefon Wi-Fi ile posta kutusu arasında kendisi geçiş yapar.

## [2.8.8] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Değişti – Sıralama avcısı: sade geri sayımlar, ikinci bir hedef ve gün olarak toplam
- **Kutusuz geri sayım:** sonraki aşamaya kalan süre artık toplam oynama süresi gibi tek bir sade satırda yazıyor: 3 gün · 21 h · 47 min · 49 s. Bütün alan daha derli toplu.
- **Aynı anda iki hedef:** sonraki aşamanın yanında uzak bir hedefe ikinci bir geri sayım işler, değiştirmezseniz 100.000 saat (*Ayarlar → Sıralama avcısı → Yanında ikinci hedef, saat olarak*, 0 = kapalı). Dar pencerede ikisi alt alta durur.
- **Gün olarak toplam:** toplam oynama süresinin altında “= toplam 730,4 gün” yazar. Bu aynı sürenin çevrilmiş hâlidir, eklenecek bir şey yoktur. İsterseniz gün, saat, dakika ve saniyeye bölünür ya da kapatılır (*Toplam oynama süresini altında güne çevir*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Eklendi – Tarayıcı uzantısı, Steam sayfalarında bir oyunun burada ne durumda olduğunu gösterir
- **Oyun sayfasında bir kutu:** mağazada, toplulukta ve takas kartlarında saatleri, hedefi, başarımları ve oyunun çalışıp çalışmadığını görürsünüz. Tek tıkla başlatır veya durdurursunuz. Ücretsiz listenizdeyse kutu bunu da söyler.
- **Resimlerde küçük işaretler:** aramada, listelerde ve ana sayfada kütüphanenizdeki her oyun saatini taşır. ▶ = çalışıyor, ✓ = hedefe ulaşıldı.
- **Tarayıcıdaki simge:** kaç oyunun çalıştığını gösterir. Tıklayınca onları görür, tek birini durdurur, oynama süresini başlatır veya durdurursunuz.
- **Nasıl alınır:** Ayarlar → Tarayıcı uzantısı → “Uzantıyı kur” üç adımı gösterir. Chrome, Edge, Brave, Opera, Vivaldi ve Firefox’ta çalışır. Henüz tarayıcı mağazalarında olmadığı için onu bir klasörden yüklersiniz; program güncellenince kendini yeniler. Firefox kapanınca onu unutur.
- **Gizlilik:** yalnızca aynı PC’deki programla, kendi anahtarıyla konuşur. Ne parolaları ne de Steam oturumunuzu görür ve başarım açamaz. İsterseniz yalnızca bakar.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Düzeltildi – Setup, çoktan sona ermiş bir program yüzünden artık pes etmiyor
- **Kalıntılar Setup’ı artık durdurmuyor:** Windows bazen sona ermiş bir programı sonraki yeniden başlatmaya kadar listesinde tutar. Setup onu kapatmaya çalışıyor, başaramıyor ve hiçbir şeyi değiştirmeden duruyordu. Artık programın sona erdiğini fark edip devam ediyor.
- **Hata, hata gibi görünüyor:** son sayfa artık bir çarpı gösteriyor, “Bitti” yerine “Başarısız” diyor, nedenini ve ne yapılacağını söylüyor.
- **Daha kısa dosya adları:** indirmelerin adında artık “Python-Tkinter” yok. Yalnızca iki güncelleme dosyası bunu koruyor, çünkü eski sürümler onu arıyor. Sürüm sayfası onları bu ek olmadan gösterir.
- **Yeni kurulumlar** “Steam Idle Automation” klasörüne gider. Var olanlar yerinde kalır.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Düzeltildi – Windows görev çubuğunda ve Başlat menüsünde tek kayıt
- **Görev çubuğu ayarlarında artık kalıntı yok:** “SteamIdleAutomation.exe.sia-old7” gibi kayıtlar kaldırılır. Bunlar eski pencerenin güncellemelerinden kalmıştı. Diğer programların kayıtlarına dokunulmaz.
- **Simge açık kalır:** görev çubuğu ayarlarında açtıysanız ve Windows bunu unutursa program yeniden açar. Siz kapatırsanız kapalı kalır. Yeni ayar: “Simgeyi görev çubuğu ayarlarında açık tut”.
- **“Steam Idle Automation” adlı tek kısayol:** Başlat menüsünde, masaüstünde ve “Yüklü uygulamalar”da artık “Python/Tkinter” yazmaz. Yüklü kopyalar adlarını kendileri değiştirir. Kaldırma “Yüklü uygulamalar” üzerinden yapılır.
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Düzeltildi – Mac’te kendini imha modu
- **Mac’in belleği artık görünüyor:** kırmızı uyarı ve günlük, boş ve toplam belleği ve işlemci yükünü artık Mac’te de gösteriyor. Eskiden yalnızca bir çizgi vardı ve “Acil fren” sınırı hiç çalışmıyordu.
- **Çökmeden sonra:** uygulama artık Mac’te de bütün bilgisayarın mı yeniden başladığını yoksa yalnızca uygulamanın mı çöktüğünü anlıyor.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Eklendi – Yılın özetinde Steam Replay
- **Altıncı sayfa, “Steam Replay”:** yılın özeti artık Steam’in saydıklarını da gösteriyor: saatler, oyunlar, başarımlar, art arda günler, aylık saatler ve en çok oynanan oyunlar, uygulamanın kayıtlarının yanında.
- **Tahmin yok:** Steam 1 Ocak – 14 Aralık arasını tüm cihazlarında sayar, uygulama yalnızca bu bilgisayarda başlattıklarını. Sayfada bu yazar. Steam sayı vermezse nedeni görünür ve bir düğme Replay’i Steam’in sayfasında açar.
- **Dürüst not:** okuma, gerçek herkese açık Replay’lerle denendi. Gizli bir Replay için Steam oturumun veya Web API anahtarın gerekir; bu şimdilik yalnızca taklit bir Steam ile denendi.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Düzeltildi – Ayarlarda yanlış başlıklar
- **Doğru adlar geri döndü:** “Eşleştirilmiş telefonlar” bölümü “Fiyat geçmişi”, “Telefonla Steam girişi” bölümü “Oynatma listeleri” adını taşıyordu, üstelik yanlış açıklamayla. Uygulamanın iki parçası farklı metinler için aynı iç adı kullanmıştı.
- **Bir daha olmaz:** yeni bir test iki kez kullanılan iç adları bulur.
- **Kendini imha modu:** kırmızı uyarıyı kapattığında başlatma anahtarı hemen geçersiz olur. Şimdiye kadar pencere tamamen kaybolana dek geçerliydi.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Eklendi – Fazla kartları arkadaşlarla takas et
- **Envanterde “Kart takası”:** program fazla kartlarını arkadaşlarının herkese açık envanterleriyle karşılaştırır ve bire bir takasları listeler, her zaman aynı oyun ve aynı tür. Başka kişileri takas bağlantılarıyla ekleyebilirsin.
- **Yalnızca bakar:** program asla teklif göndermez, kabul etmez ya da onaylamaz. Tam listeyi gösterir ve Steam'in takas sayfasını tarayıcında açar; teklifi kendin hazırlar, gönderir ve onaylarsın. Sohbet için bir mesaj kopyalanmaya hazırdır.
- **Ayarlarda “Kart takası”:** herkesin ne alabileceği, kaç kopyanın kalacağı, parlak kartlar, tamamlanmış rozetler, fiyat sınırı, atlanan oyunlar ve iki envanter arasındaki ara. Dar bir pencerede envanter artık kesik sekmeler yerine bir liste gösterir.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Düzeltildi – Pencere açılırken veya kapanırken nadir çökme
- **Bellek her zaman doğru yerde temizlenir:** 2.2.8'dan beri pencere açıkken belleği yalnızca pencereyi çizen iş parçacığı temizler. Başlangıçta ve kapanışta bunu hâlâ başka bir iş parçacığı yapabiliyor ve kendisine ait olmayan bir pencereyi sökebiliyordu. Artık kural ilk pencereden en sona kadar geçerli.
- **Güncellemeler için neden önemli:** Eski sürüm kapanırken işi yenisine devreder. O anda bir çökme bu devri engelleyebilirdi.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Eklendi – Steam pazarı için fiyat alarmlı izleme listesi
- **Envanterde “İzleme listesi”:** eşyaları envanterinden ya da tüm pazardan sağ tıkla veya bir pazar sayfasının bağlantısıyla ekle. Her biri için en düşük ve en yüksek istediğin fiyatı, yüzde olarak değişimi, süreyi ve kendi aralığını seçersin.
- **Yalnızca haber verir:** alarm asla bir şey almaz ya da satmaz ve Steam'e senin girişin olmadan sorar. Bir kez haber verir, fiyat geri dönünce yeniden hazır olur ve PC'ye ve telefona gelir. Sessiz saatlerde bitmelerini bekler.
- **Ayarlarda “Fiyat alarmı”:** ne sıklıkla denetlediği, hangi fiyatın geçerli olduğu, art arda kaç denetim gerektiği, hatırlatmalar, sessiz saatler ve iki soru arasındaki ara. Steam için fazla olursa kendiliğinden yavaşlar.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Hedefli başarım setleri
- **“Setler” sekmesi:** Oyuna sağ tık → başarımlar → “Setler”. Steam'in set olarak listelediği her güncelleme, DLC veya sınıf; çubuk, kalanlar ve ulaşılamayanlarla kendi satırını alır.
- **Set başına hedef:** 50%, bir sayı ya da dokunmamak için 0. “Hedefe kadar aç” tam o kadarını açar, varsayılan olarak önce en yaygın olanları.
- **Otomatik çalışma buna uyar:** Tüm setler hedefindeyse oyun işaretlenir, yeri sıradakine geçer. Yeni bir hedef oyunu yeniden açar.
- **Elle de:** Eksik DLC'lerin başarımları ve arşivlenenler 🧩 ile işaretlenir ve elle açarken atlanır; otomatik çalışma bunu zaten yapıyordu.
- **Dürüst sonuç:** Program kaydettikten sonra yeniden bakar ve Steam'in kaç tanesini atladığını, reddettiğini ya da geri aldığını söyler.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Eklendi – Steam dışı oyunların kayıtları, daha güvenli kayıt defteri
- **Steam dışı oyunlar:** Kayıtlar sekmesi artık Steam'e kendi eklediğin oyunların ve belirttiğin klasörlerdeki oyunların kayıtlarını da bulur. Onları Ludusavi veritabanında arar (Steam'de olmayan yaklaşık 2.700 oyun ve başka yerlerde de bulunanlar).
- **Kendi oyunların:** Hiçbir listenin bilmediği her şey için bir ad gir ve klasörleri ya da dosyaları seç. Yedekleme ve geri yükleme diğer oyunlardaki gibi çalışır. Tüm sürücüler ve Belgeler gibi klasörler kabul edilmez.
- **Kayıt defteri güvenle geri yüklenir:** Geri yüklemeden önce artık mevcut kayıt defteri anahtarları da yedeklenir ve soru bu anahtarları gösterir. Yalnızca veritabanının bu oyuna verdiği anahtarlar yazılır; yedekteki diğer her şey dışarıda kalır. Yedeğin bir parçası bozuksa hiçbir şey değiştirilmez.
- **Yarım değer yok:** Unity oyunları bazı sayıları, yedeklerin eskiden ortadan kestiği alışılmadık bir biçimde saklar. Artık bayt bayt korunurlar. Yeni seçenekler: tüm kullanıcıların anahtarları, yeni değerleri koruma ya da tam geri yükleme, boyut sınırı. Linux'ta Proton ile çalışan oyunların kayıt defterindeki kayıtları henüz kapsanmıyor.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Düzeltildi – Yalnızca arka plan çalışırken pencere donuyordu
- **Free Packages:** Sayfa, Steam'in uzun paket listesini pencerenin içinde tekrar tekrar okuyordu. Bu artık arka planda ve yalnızca Steam listeyi değiştirdiğinde yapılıyor.
- **Envanter ve istatistikler:** Kesintiler sonrası fiyatlar satır başına değil, fiyat başına bir kez hesaplanıyor. İstatistikler pencerenin yanında sayılıyor.
- **Güncellemede oyun kaybolmaz:** Windows veya bir temizlik programı geçici klasörü boşaltmışsa bazı oyunlar yeni sürüme devredilemiyordu. Klasör artık yeniden oluşturuluyor.
- **Günlük suçluyu söylüyor:** Pencere 1,5 saniyeden uzun süre yanıt vermezse günlük, programın başka hangi bölümünün meşgul olduğunu da yazar.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Düzeltildi – Her şey yerindeyken “19 henüz yüklenmedi”
- **Doğru sayım:** Canlı akıştan gelen paketler ve ücretsiz DLC'ler listedeydi ama *yüklenen* sayısında yoktu. Sayfa bu yüzden hiçbir tıklamanın yükleyemeyeceği paketler istiyordu. Artık listedeki her şey sayılıyor; yalnızca arama gerçekten bitmemişse eksik görünüyor.
- ***HEPSİNİ yükle* yanıt veriyor:** Paketler eklenirken veya program Steam'i beklerken tıklamak hiçbir şey göstermiyordu. Şimdi kısa bir mesaj sonucu bildiriyor.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Yeni – Her oyun ücretsiz DLC'lerini de getirir
- **Önce oyun, hemen ardından DLC'leri:** bir oyun eklendiğinde program Steam'e hangi DLC'lerinin ücretsiz olduğunu sorar ve onları sıradaki yapar. Ana oyun zaten vardır, bu yüzden “ana oyun gerekli” artık onlarda olmaz.
- **Zaten sahip olduğun oyunlar:** arka planda taranır ve 14 gün sonra yeniden bakılır. Bulunanlar listede başarım sayısıyla durur. Ücretli olanlar elenir.
- **Ücretsiz ama yalnızca Steam üzerinden:** bazı ücretsiz DLC'lerin web'de paketi yoktur, onları yalnızca Steam ekleyebilir. Atlananlar arasında kalırlar, sağ tık onları Steam'de açar ve istersen program bunu kendisi yapar.
- **Karar senin:** yeni *Oyunlarının ücretsiz DLC'leri* kutusunda dokuz seçenek: hangi oyunlar, neyin öne geçeceği, neyin başlatmadan ekleneceği, bildirimler ve ne sıklıkla yeniden bakılacağı.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Düzeltildi – 1001'de 244'te takılma: kalanı bir DLC'ye ait
- **Çalışma devam ediyor:** Steam, hesabında olmayan bir DLC'nin başarımlarını açmaz; program yine de her kapıyı çalıyordu. Artık önce Steam'e soruyor, bunları atlıyor, geri kalan her şey açılınca oyunu işaretliyor ve yerini sıradakine veriyor. Geliştiricinin arşivlediği başarımlar da atlanıyor.
- **“Eksik DLC'ler”:** başarım listesinin üstündeki bir düğme, bu DLC'leri oyunu, başarım sayısı ve fiyatıyla gösterir. Ücretsiz olan tek tıkla Steam'de açılır; program kendiliğinden asla bir şey satın almaz veya eklemez.
- **Kendiliğinden geri gelir:** DLC hesaba gelince, Steam'de açtıktan 10 dakika sonra ya da 7 gün sonra oyun yeniden açık olur. Hepsi ayarlanabilir veya kapatılabilir.
- **Retten sonra bekleme yok:** Steam bir başarımı reddederse program bir sonrakinden önce artık beklemez.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Eklendi – Tüm pazarın fiyat geçmişi
- **“Tüm pazarın fiyat geçmişi” (varsayılan olarak kapalı):** Yaklaşık 460.000 eşyanın her birinin var olduğundan beri ne kadar tuttuğunu yüklüyor: önce seninkiler, yavaşça ve senin girişin olmadan. Bu kabaca altı ila yedi haftalık çalışma süresi ve yarım gigabayt demek; program ikisini de başlamadan önce hesaplıyor. Her yeniden başlatmadan sonra devam ediyor, duraklatılabiliyor ve envanterin ya da pazar listesi yüklenirken bekliyor. Kapsam, sıra, süre, hız ve boyut ayarlanabiliyor.
- **“Ne sıklıkla güncellensin”:** Kendi eşyaların (her gün) ve tüm pazar (7 günde bir, önceden 30) artık ayrı aralıklara sahip; her günden yılda bire ya da yalnızca elle. Tüm pazar her gün yüklenmeden önce program sayılarla uyarıyor: ayda yaklaşık 14 GB indirme.
- **Bir kez yüklenir, bedava sürer:** Sonrasında pazar listesinin her güncellemesi yeni fiyatı ekliyor. Pazar görünümünde 30 günlük bir sütun var ve grafik Steam'e yeniden sormadan açılıyor.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Değişti – Tüm önbellek ayarları tek yerde
- **Hepsi Ayarlar → “Önbellek ve Steam kataloğu” altında:** Envanter, geçmiş, pazar fiyatları, oyun paketleri, ProtonDB, bitirme süresi, başarım oranları, aile, sıralamalar, pingler ve resimler için seçenekler başka sayfalara ve pencerelere dağılmıştı. Artık konulara göre sıralı olarak burada; tüm değerlerin olduğu gibi kalıyor.
- **Hızlı bulunur:** Üstteki düğmeler her konuya götürür. Arama, öğelerinin geçmişini de bulur ve sonuç doğrudan doğru yere götürür.
- **Geçmişi yüklemek daha kolay:** Seçeneklerinin yanında onu göstermek, envanteri şimdi okumak ve fiyat geçmişini yüklemek için düğmeler var. Eski yerlerde önbellek ayarlarına götüren bir düğme kalıyor.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Düzeltildi – Envanter yüklenirken donmalar
- **Artık duraklama yok:** Büyük bir envanterde, fiyatlar veya fiyat geçmişleri yüklenirken pencere tekrar tekrar saniyelerce durabiliyordu. 1.137 satırlık ölçümümüzde liste artık yaklaşık 14 kat hızlı doluyor ve başka bir sayfa açıkken hiçbir şey hesaplanmıyor.
- **Steam pazarı neden beklediğini söylüyor:** Envanterin Steam'e soru sorarken ara veriyor, ama yalnızca hangi oyunların pazarı olduğunu sorduğunu gösteriyordu. Artık beklediğini ve hiçbir şeyin kaybolmadığını yazıyor.
- **Yeniden başlatınca hemen devam:** Oyun listesini tekrar sormadan kayıtlı yerden hemen sürdürüyor.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Daha anlaşılır ayarlar:** “Her şeyi kendiliğinden yeniden yükle” artık “Otomatik güncelle” adını taşıyor; hem Steam pazarında hem de paketlerde. Steam pazarında hiçbir şey silinmez. Pazar kartı ayrıca hangi oyunu okuduğunu söyler: Steam'in kendisiyle başlar.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Eklendi – Envanter için bir seyir defteri
- **Her eşyanın bir geçmişi var (varsayılan olarak kapalı):** Açıldığında envanterin her okunuşu neyin yeni, giden, artan, azalan, pahalanan ya da ucuzlayan olduğunu tarih ve saatle yazar. Steam bir oyunun envanterini vermezse o envanter gitmiş sayılmaz. Öncesi sonradan tamamlanamaz.
- **“Geçmiş”:** Yeni görünüm tüm değişiklikleri listeler; “Bir günde neler vardı” herhangi bir gün neyin olduğunu ve o zaman ne kadar ettiğini gösterir. Bir eşyaya sağ tıklayıp “Zaman içinde adet ve fiyat” seçmek grafiğini, listesini ve CSV olarak dışa aktarmayı gösterir.
- **Ne kadar süreceğini sen seçersin:** 3, 7, 14 veya 30 gün, 3 veya 6 ay, 1 yıl, tümü ya da kendi gün sayın; tüm eşyalar için veya tek bir eşya için. Daha kısa bir sürede eski kayıtlar silinmeden önce sorulur. Hiçbir gün eksik kalmasın diye envanter 24 saatte bir kendiliğinden okunabilir.
- **Grafikler** fiyat ve değer için artık 3, 7 ve 14 gün ile 6 ayı da sunuyor.

### Düzeltildi – Nadir bir çökme
- **Takılmayı aramak çökmeye yol açabiliyordu:** v2.3.9'den beri günlük, pencerenin nerede takıldığını not eder. Bu denetim, pencerenin yarım çizilmiş bir bölümünü gereğinden uzun yaşatabiliyor ve program çökebiliyordu. Artık yalnızca okuyor.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Düzeltildi – Pencere önbelleği bekliyordu
- **Beklemesiz değişiklik günlüğü:** Zaten önbellekteydi, ama açılırken pencere programın başka bir bölümünün büyük bir listeyi kaydetmesini bekliyordu. Başlangıçtan hemen sonra bu saniyeler sürebiliyordu. Artık pencereden ayrı okunuyor.
- **Okuma artık kaydetmeyi beklemiyor:** Bu, fiyatlar, paketler ve kitaplık gibi önbellekteki tüm listeler için geçerli.
- **Günlük nerede takıldığını söylüyor:** Pencere 1,5 saniyeden uzun süre yanıt vermezse günlük o sırada ne yaptığını not eder.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Eklendi – Envanter her şeyi hatırlıyor
- **İçerik ve fiyatlar kalıyor:** Envanter sayfası internet veya oturum olmadan bile son bilinen durumla hemen açılıyor. Eski fiyatlar kaybolmak yerine griye dönüyor. Eski bir fiyata göre asla satış yapılmıyor; önce Steam'e yeniden soruluyor.
- **“Fiyat geçmişi”:** Bir eşyaya sağ tıklamak, satılan adetlerle birlikte grafiğini gösteriyor; ayrıca 30 günlük eğilim sütunu ve CSV olarak dışa aktarma var. “Değerin seyri” envanterinin günden güne ne kadar ettiğini gösteriyor.
- **“Tüm pazar” (varsayılan olarak kapalı):** Yaklaşık 460.000 eşyayı fiyat ve teklifleriyle önbelleğe koyuyor ve aranabilir yapıyor. Yavaşça ve senin girişin olmadan soruyor, kaldığı yeri hatırlıyor ve duraklatılabiliyor. Tüm sınırlar ayarlanabilir.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Düzeltildi – Günlük kullanımın kaydında bulundu
- **Kullanımdaki bir dosya artık bozuk sayılmıyor:** Bir virüs tarayıcı veya eşitleme programı ayar dosyasını kısa süre tuttuğunda program eski yedek kopyayı alıyordu. Artık kısa bir süre bekleyip dosyayı yeniden okuyor.
- **Steam’in reddettiği oyunlar:** Hesabınızda lisansı olmayan oyunlar her çalıştırmada hata veriyordu. Steam çevrimiçi olduğu hâlde bir oyunu iki kez reddederse, oyun artık bir süre dışarıda bırakılıyor ve daha sonra yeniden soruluyor.
- **Envanter ve pazar:** Steam Topluluğu oturumunuzu tanımıyorsa envanter sayfası artık sizi oturum açmaya götüren düğmeyi gösteriyor. Program ayrıca artık tekrar tekrar 20 saniyeye kadar beklemiyor.
- **Etkinlik yardımcısı:** Listedeki son oyundan sonra o gün için durmadan önce Steam’e indirim öğesini eklemesi için kısa bir süre tanıyor.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [2.2.8] – 2026-12-24

### Değiştirildi – Artık tek pencere
- **Klasik pencere kaldırıldı:** Tkinter ile çiziliyordu ve takılıyordu. Onu kullananlar güncellemeden sonra hiçbir şey yapmadan yeni pencereyi (Qt) alır; ayarlar ve çalışan oyunlar kalır. Güncelleme penceresindeki eski sürümlerle veya veda sürümüyle geri dönülebilir.
- **Artık yeni pencerede de var:** ücretsiz IsThereAnyDeal anahtarı için bir düğme, üstte “32/32 dolu”, uzunluğu yanlış API anahtarında bir uyarı, kaydetme başarısız olursa bir mesaj ve günlükte daha fazla satır.
- **Başlangıçtan hemen sonra nadir çökme:** bellek artık yalnızca pencereyi çizen iş parçacığında temizlenir, asla çizimin ortasında değil. En olası neden buydu.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [2.2.4] – 2026-12-24

### Düzeltildi – Paket arama
- **Eski paketler kayboluyor:** Paket kataloğu ilk kez tamamlandığında arama güncel olmayan paketleri göstermeye devam edebiliyordu. Artık hemen kayboluyorlar.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [2.2.2] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [2.2.1] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Düzeltildi
- **Yeni pencerede ayarlar:** kapalı bir *Gelişmiş* bloğunun altındaki seçenekler onunla birlikte kayboluyordu, örneğin önbellek tablosu. Yeniden görünüyorlar.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Yeni – Oynama süresi listesini süzme
- **Oynama süresi listesinin üstünde sekmeler:** *Tümü*, *Açık*, *Biten* ve *Atlanan*, her birinde oyun sayısıyla, tıpkı Başarımlar ve Free Packages gibi. Klasik ve yeni pencerede.
- **Her zaman canlı:** hedefine ulaşan oyun *Açık* sekmesinden *Biten* sekmesine kendiliğinden geçer. Seçilen sıra korunur; oynama süresi ve başarımlar kendi sekmesini ayrı ayrı hatırlar.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Yeni – PC aydınlatması pencerenin renklerinde
- **Klavye, fare, fanlar ve bellek de katılıyor:** pencerenin dönen ışığıyla aynı hareketli renkleri aynı tempoda gösterirler. Yavaş bir kuyruklu yıldız atlamak yerine lambadan lambaya süzülür.
- **İki yol, kurulacak bir şey yok:** zaten kullanıyorsan OpenRGB ile (orada “SDK Server”ı aç), yoksa yalnızca pencere öndeyken çalışan Windows dinamik aydınlatması ile.
- **Eski aydınlatma geri gelir:** kapattığında, programdan çıktığında ve bir çökmeden sonra bir sonraki başlangıçta. Renkler asla cihazların belleğine yazılmaz.
- **Varsayılan olarak kapalı, çok seçenekli:** efekt, renkler, yön, hız, parlaklık, tüm cihazlardan geçen tek ışık ya da her birinde tam tur, yalnızca oyunlar çalışırken ve her cihaz için bir onay kutusu. Her iki pencerede.
- Deneysel: henüz gerçek RGB cihazlarla denenmedi. Sende çalışsa da çalışmasa da lütfen bir GitHub issue ile bize yaz.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### İyileştirildi – Yeni pencere akıcı çalışıyor
- **Temalar ve sayfalar:** Yeni bir tema artık pencereyi dondurmuyor. Gördüğünüz kısım anında değişir, gerisi ardından gelir. Sayfalar ve menüler yavaş animasyon olmadan açılır, büyük ayar grupları parça parça oluşur.
- **Dönen ışık:** Yavaş bir kuyruklu yıldız artık sarsılarak değil, düzgün biçimde süzülüyor.
- **Listeler:** Çalışan tüm oyunlar yeşildir. Boş alana tıklamak seçimi kaldırır, liste kısaldığında veya uzadığında seçim kendi oyununda kalır. Enter seçili oyunu açar, oyun menüsü eksik lisansı belirtir ve bir AppID kopyalandığında bu onaylanır.
- **Testler:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### İyileştirildi – Önce pencere, sonra gerisi
- **Pencere başlangıçtan sonra artık donmuyor:** görünmeyen ayarlar sayfası her başlangıçta kuruluyor ve kitaplık okunurken pencereyi kilitliyordu. Bu artık sayfayı açtığınızda oluyor. 8 saniyelik kitaplıkla yapılan testte en uzun donma 8 saniyeden yarım saniyeye indi (Linux).
- **Sırayla:** önce çalışan oyunlar ve genel bakış gelir. Steam girişi, Steam kataloğu ve profil denetimi tek tek ardından gelir. Kitaplık, girişi yenileyen görünmez tarayıcıyı da artık 20 saniyeye kadar beklemiyor. Genel ayarlarda *Hepsi birden* seçilebilir ve aralar ayarlanabilir.
- **Düzeltildi – güncellemeden hemen önceki başlatma kayboluyordu:** Başlat'a bastıktan sonra kitaplık hâlâ okunurken program güncelleme için yeniden başlarsa yeni sürümün bundan haberi olmuyordu. Artık oyunları yeni sürüm başlatıyor. Güncellemeden sonra kitaplık iki yerine bir kez okunuyor.
- **Düzeltildi – kapatılan pencere artık gerçekten sonlanıyor:** Bir bilgisayarda klasik pencerenin programı kapatıldıktan sonra görünmeden açık kaldı ve saatlerce 2 GB ayrılmış tuttu. Artık yeni pencere gibi kaydettikten hemen sonra sonlanıyor.
- **Testler:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### İyileştirildi – Belleğin dörtte biri
- **Çok daha az RAM:** tüm Steam kataloğuyla (317.000 uygulama) pencere 1.393 MB kullanıyordu, şimdi 331 MB (Linux'ta ölçüldü).
- **Seçim sizin:** “Önbellek ve Steam kataloğu” altında *Otomatik*, *Her şey RAM'de* ve *Yalnızca etkin kısım* (aynı testte 210 MB) var. *Otomatik*, 24 GB takılı RAM'den itibaren her şeyi tutar; sınır ve kalan uygulama sayısı ayarlanabilir. *Yalnızca etkin kısım* ile filtreli mağaza araması birkaç saniye sürer.
- **Daha hafif oyun süreçleri:** her oyunun küçük süreci artık ayarları yüklemez. Aynı anda 32 oyunda bu birikir.
- **Testler:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Düzeltildi
- **Yeni pencere ve sunucu modu:** çalışan sunucu modunu bitirmek için “Evet” denince yalnızca bittiği yazılıyordu. Artık gerçekten bitiyor.

## [2.0.1] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Düzeltildi – Qt
- **Yeni pencere (Qt) çok daha seyrek takılıyor:** pencere çizilirken arka plandaki işler yol verir.
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Yeni – Yılın özeti
- **Bilgisayarının personel dosyası:** istatistik sayfasındaki *Yılın özeti* düğmesi beş sayfalık bir dosya açar: Puantaj, Vardiyalar, Görevler, Ödüller, Referans. Her sayfa resim olarak kaydedilebilir.
- **Yalnızca kanıtlananlar:** kaydedilen çalışmaları ve Steam'deki başarım zamanlarını sayar, hiçbir şeyi tahmin etmez ve verilerin hangi günden başladığını söyler. İlk açılışta programın kendi günlüğünden daha eski çalışmaları okur. Birden fazla Steam hesabı varsa bunu yapmaz, çünkü günlük çalışmanın kime ait olduğunu söylemez.
- **Altı seçenek:** örneğin listedeki oyun sayısı, oyun adlarını gizlemek ya da espri yerine sade cümleler.
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Düzeltildi – Önbellek listesi
- Önbellek listesinde etiket adlarına veya Atölye adlarına tıklamak, boşluk yerine yeniden önbelleğin ne işe yaradığını gösterir.
- **Testler:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Düzeltildi – Pencere kendi monitöründe kalıyor
- **Simge durumundayken yapılan güncellemeden sonra:** küçük bir pencere sonradan ana monitörde açılabiliyordu. Artık önce yerine konuyor, sonra simge durumuna küçültülüyor.
- **Taşınan veya gizlenen:** Win + Shift + ok tuşuyla başka bir monitöre taşınan, ekranı kaplayan pencere bir sonraki sefer orada açılır; saatin yanına gizlenen pencere de son yerini korur.
- **Testler:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Düzeltildi – Oynama süresi bir kez sayılıyor
- **Durdurma veya duraklatmadan sonra:** bir oturum artık Steam'in zaten güncellediği saatlere eklenmiyor. Önceden bu oyunlar bitmiş sayılıyor ve program yeniden başlatılana kadar sonraki başlatmada atlanıyordu.
- **Testler:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Değiştirildi – Yakınlaştırmalı, düzenli yeni pencere
- **Her işin kendi menü girişi var:** oynama süresi, başarımlar ve *Ücretsiz paketler* artık yan yana, *Idle*, *Oyunlar* ve *Sonuçlar* altında sıralı. Menü adlarını ve kaç oyunun çalıştığını gösterir.
- **Geçiş gerçekten geçiş:** başarımlara tıkladıktan sonra program meşgulken eski oynama süresi listesi artık ekranda kalmıyor. Arama kutuları yine sütunlarının üstünde.
- **Yakınlaştırma:** listeleri aramanın yanındaki düğmelerle, Ctrl + fare tekerleğiyle veya Ctrl + ve Ctrl − ile büyütüp küçültün (%70–250). Pencerenin tamamı da büyütülebilir (%80–200, yeniden başlatınca).
- **Windows gibi ayarlar:** tüm ekrana yayılmak yerine derli toplu, ortada ve beş bölüme ayrılmış. Güncellemelerin kendi sayfası var.
- **Testler:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Yeni – Her oyun listesinde satır numaraları
- **En solda numaralar:** *Oynama süresi* ve *Başarımlar* listeleri artık Free Packages'ın zaten yaptığı gibi satırlarını sayıyor: kaydırırken listenin neresinde olduğunu gösteren sade sayılar. Her yeni sıralama, sekme veya aramadan sonra sayım yeniden 1'den başlar.
- **Yalnızca yol gösterir:** numaralar hiçbir şeyi sıralamaz; sıra yine menüden gelir. “#” üzerine tıklamak hiçbir şeyi değiştirmez ve Free Packages'ta üstündeki işe yaramayan arama kutusu kaldırıldı.
- **Kapatılabilir:** her iki pencerenin ayarlarında yeni seçenek, `config.json` içinde `row_numbers` olarak kaydedilir.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

- **Testler:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Düzeltildi – Yeni pencere akıcı ve listelerini gösteriyor
- **Filtreler oyunlarını yine gösteriyor:** *Hâlâ açık*, *Bitti* ve diğer başarım filtreleri tıklanınca boş kalıyordu. *Free Packages*, depolama yöneticisi ve pazarda da aynı hata vardı. Geçiş artık saniyenin birkaç yüzde biri sürüyor.
- **Kaydırma yeniden yapıldı:** tekerleği hemen izleyen ve program meşgulken daha uzun sürmeyen tek bir hareket. Dokunmatik yüzeyler ve serbest dönen tekerlekler de kayar. Satırlar bir kez çizilir, sonra yalnızca taşınır.
- **Resimler önceden hazır:** tüm kütüphanenin kayıtlı resimleri başlangıçtan sonra belleğe alınır. Eksikler arka planda Steam'den alınır.
- **Oynama süresi ve başarımlar hemen değişir,** başarısız bir oyundan sonra Steam'in yavaş yanıtı da pencereyi artık bekletmez.
- **Ayarlanabilir:** kayma hissi, çizilen satırlar, önceden okuma, önceden indirme ve resim belleği (`config.json` içinde `qt_scroll_style`, `qt_row_cache`, `qt_pic_*`).
- **Testler:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Düzeltildi – Küçük pencereler
- **Yeni pencere:** dar bir pencerede düğme sıraları ikinci satırda devam eder, filtre paneli katlanır ve oyun adları üç harfe küçülmek yerine okunur kalır.
- **Klasik pencere:** alttaki durum satırı ve SteamDB içe aktarma düğmeleri görüntünün dışına itilmişti, yeniden görünüyor. Düğme sıraları ikinci satırda devam eder, *Free Packages* filtreleri alçak bir pencerede tek satıra katlanır (başlığa tıklamak onları açar).
- **Komut satırı ve sunucu:** değiştirilen aile ve hedef ayarları kütüphane yüklenirken de fark edilir.
- **Testler:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Değişti – Yeni pencere (Qt)
- **Akıcı ve modern:** program yeni bir pencereyle açılır. Listeler akıcı kayar ve tam satırlarda durur; görünüm Windows, macOS ve Linux'ta aynıdır. Tüm sayfalar ve tüm seçenekler taşındı.
- **Tasarımlar ve dolaşan ışık:** hazır tasarımlar veya kendi renklerin, ayrıca pencerenin, kartların veya tablonun çevresinde dolaşan renkli bir ışık. Hepsi ayarlanabilir ve kapatılabilir.
- **Grafik katmanı yok:** pencere Direct3D ve OpenGL olmadan çizilir, bu yüzden MSI Afterburner ve RivaTuner görünmez.
- **Klasik pencere şimdilik kalıyor:** sol alttaki *Klasik pencere* programı onunla yeniden başlatır, oradaki ayarlardaki *Yeni pencere (Qt)* geri getirir. Çalışan oyunlar devam eder.
- **Bilmekte fayda var:** Qt birlikte geldiği için indirme daha büyük. Yeni pencerenin açılamadığı yerde (örneğin 14'ten eski macOS) klasik pencere kendiliğinden açılır.
- **Düzeltildi – duraklatmadan sonra:** program siz oynadığınız, başka bir cihaz kullanıldığı veya bir zamanlama istediği için duraklatıldığında, duraklatılan oyunlar yeniden başladıktan hemen sonra kapanıyor ve oturumdan düşüyordu. Artık devam ediyorlar.
- **Testler:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Düzeltildi – Güncellemeden sonra yeniden başlatma
- **Pencere hemen kullanılabilir:** mağaza kataloğu ve fiyat listesi arka planda okunur. Önceden program açıldıktan sonra yaklaşık on saniye “yanıt vermiyor” gösterebiliyordu.
- **Çalışan oyunlar artık durmuş görünmüyor:** yeni sürüm onları devralana kadar program bunu belirtir. Hiçbir oyun iki kez çalışmasın diye *Başlat* bu sürede kilitlidir.
- **Doğru monitör:** ekranı kaplayan pencere ana monitörde değil, bulunduğu monitörde açılır.
- **Testler:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Eklendi – Komut satırı ve sunucu modu
- **Tıklamak yerine yazın:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` ve diğerleri çalışan programı yönetir; betikler için `--json` ve çıkış kodları vardır.
- **Sunucu modu:** `steam-idle serve` hiç pencere olmadan, aynı ayarlar, zamanlamalar, duraklamalar, telefon kumandası ve yapay zekâ erişimiyle çalışır. Steam'i bekler, Steam yokken duraklar ve düzgünce kapanır.
- **Docker imajı:** `ghcr.io/rheinwolf/steam-idle-automation:server`, Steam ve oturum açmak için bir tarayıcı penceresiyle gelir. Oturumu siz açarsınız. Kapsayıcıda oturum açma ve süre biriktirme henüz gerçek bir hesapla denenmedi.
- **Ayarlanabilir:** yeni ayar grubu *Komut satırı ve sunucu modu* (`config.json` içinde `cli_*`, `server_*`). Başarımlar her seferinde `--yes` ister.
- **Testler:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Düzeltildi – Fare tekerleği iki pencereyi birden kaydırıyordu
- **Yalnızca farenin altındaki pencere kayar:** *Ayarlar* sekmesi açıkken ikinci bir pencerede (kayıtlar, başarımlar, listeler, herhangi bir iletişim kutusu) tekerleği çevirmek arkadaki ayarlar sayfasını da kaydırıyordu. Sayfa tüm programın her tekerlek olayını dinliyordu. Artık yalnızca fare sayfanın üzerindeyken kayar; sayfadaki hâlâ kayabilen bir metin kutusu veya liste tekerleği kendine alır, açılır liste veya sayı kutusu değeri değişirken artık sayfayı kaydırmaz.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Düzeltildi – Pencere "Güncellemeleri denetle"de donuyordu
- **Artık donma yok:** Windows programın kendi klasörüne yazmasına izin vermediğinde (genellikle Program Files'a tüm kullanıcılar için kurulum), *Güncellemeleri denetle* – ve 6 saatte bir otomatik denetim – yeni bir sürüm bulunur bulunmaz tüm pencereyi donduruyordu. Oyunlar program kapatılana kadar arka planda devam ediyordu. Nedeni yerleşik güncelleyicinin yazma testiydi: Windows "erişim reddedildi" yanıtını veriyor, Python'un geçici dosya işlevi bunu "ad zaten kullanılıyor" sanıp sıradaki adı deniyordu – yaklaşık iki milyar kez. Test artık tek bir deneme dosyası yazıyor ve hemen yanıt veriyor.
- **1.3.8–1.4.3 için önemli:** 1.4.4'yi bir kez sürüm sayfasındaki `…-Windows-Setup.exe` ile kurun; eski sürümün güncelleme penceresi yine donardı.
- **Testler:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [1.4.1] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Eklendi – Program 17 dil konuşuyor
- **15 yeni dil:** Fransızca, İspanyolca, İtalyanca, Portekizce (Brezilya), Felemenkçe, Lehçe, Rusça, Ukraynaca, Türkçe, Japonca, Çince (Basitleştirilmiş), Çince (Geleneksel), Korece, Arapça ve Hintçe, İngilizce ve Almancaya katıldı – programın yaklaşık 1.530 metninin tamamı, aynı yer tutucularla (bir test her birini denetler).
- **Sistem dilini izler:** *Ayarlar → Dil* başta *Auto / System* (önerilen) üzerindedir. Program Windows'un görüntüleme dilini (macOS/Linux'ta sistem yerel ayarını) kullanır; bu dil 17 dil arasında değilse İngilizceye döner. Her dil elle de seçilebilir; `config.json` bunu `language` olarak saklar (boş = otomatik). Değişiklik yeniden başlatmadan sonra geçerli olur ve program bunu söyler.
- **Sayılar ve Steam metinleri uyumlu:** 1,5 yazan diller ondalık virgül kullanır; Steam sayfaları ve başarım adları seçilen dilde istenir (Steam'de Hintçe olmadığı için Hintçe İngilizce kullanır).
- Tkinter'da sağdan sola düzen olmadığı için Arapça soldan sağa gösterilir. Flutter programı hâlâ İngilizce ve Almanca konuşur.
- **Testler:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.

## [1.3.1] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Kendine ait değişiklik yok – [ortak değişiklik günlüğüne](CHANGELOG.md) bakın.
- **Testler:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Eklendi – Tüm Steam kataloğunu önbelleğe alma, önbellekler kendi klasöründe
- **Tüm Steam kataloğu (isteğe bağlı, varsayılan olarak kapalı):** *Ayarlar → Tüm Steam kataloğunu önbelleğe al* **Steam'deki tüm uygulamaların** listesini ve başarım sayılarını yükler (Web API anahtarı + SteamID64) ve başarımı olan her oyun için Steam profil kontrolünü ("Steam is learning about this game") yapar – önce kendi oyunların. Yeni bir oyun böylece geldiği anda zaten bilinir. 0'dan ∞'a sıralı olarak `steam_catalog.json` dosyasına kaydedilir.
- **Güncelle veya yeniden oluştur:** *Kataloğu güncelle* yalnızca yeni ve değişen uygulamaları sorar (günde bir kez otomatik olarak da); *Kataloğu yeniden oluştur …* onaydan sonra `steam_catalog.json` ve `profile_features_cache.json` dosyalarını siler ve sıfırdan başlar. İlk tam profil kontrolü arka planda yaklaşık iki gün sürer (her 2,5 saniyede bir mağaza sayfası), sonra yalnızca yeni oyunlar eklenir.
- **Free Packages** kataloğun başarım sayılarını kullanır ve bunları artık Steam'e sormaz.
- **Önbellek klasörü:** tüm önbellekler artık ayarlardan ve ilerlemeden ayrı, kendi klasöründe – varsayılan `<veri klasörü>\cache`, ayarlarda başka bir klasör seçilebilir. Mevcut önbellekler oraya bir kez taşınır, hiçbir şeyin üzerine yazılmaz ve yeniden yüklenmez; güncellemeler onlara asla dokunmaz. İki program da aynı klasörü kullanır (`config.json` anahtarı `cache_dir`).
- **Testler:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Eklendi – Yerel Windows ARM64 indirmeleri
- **Windows ARM64:** ARM dizüstüleri (ör. Snapdragon X) için yeni indirmeler: `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Pencere, Windows'un x64 öykünmesi yerine yerel ARM64 kodu olarak çalışır.
- **Steam kısmı x64 kalır:** Valve, Steam kitaplığını (`steam_api64.dll`) yalnızca x64 için sunar ve bir ARM64 programı onu yükleyemez. Bu yüzden oyun başına çalışan küçük worker x64 kalır ve tıpkı ARM dizüstülerindeki Steam'in kendisi gibi Windows'un öykünmesinde çalışır. ARM64 indirmesinin içinde `steam_worker_x64.exe` olarak gelir.
- **Güncellemeler ARM64 kalır:** ARM64 sürümü yalnızca ARM64 dosyalarıyla güncellenir, x64 sürümü bunları asla seçmez.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### Değiştirildi – Her JSON dosyası okunabilir ve sıralı
- **A'dan Z'ye, 0'dan sonsuza sıralı:** programın yazdığı her veri dosyası (ayarlar, biten oyun listeleri, Steam profil kontrolü, mağaza önbellekleri, fiyatlar …) artık girdilerini okuma sırasıyla listeler: adlar alfabetik, AppID'ler değere göre (9, 10'dan; 10, 100'den önce). Yeni kontrol edilen bir oyun sona eklenmek yerine yerine yerleştirilir.
- **Her yerde okunabilir:** tüm JSON dosyaları artık satır başına bir girdi içeren okunabilir düzeni kullanır; hiçbiri artık bitmeyen tek bir satır değil. Günlük dosyası olduğu gibi kalır.
- **Anlamı olan sıra korunur:** sırası önemli olan listeler (koleksiyon kuralları, arama sırası, zaman çizelgeleri) sırasını korur. AppID listeleri (hariç tutma listesi, ek AppID'ler, duraklatma istisnaları) sıralı kaydedilir.
- **İki uygulamada da aynı:** Python ve Flutter birebir aynı dosyayı yazar. Mevcut dosyalar bir sonraki kayıtta sıralanır.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### Eklendi – Her sürümün bir paketi var
- **Her sürüm için paket:** *Record a deployment* iş akışı artık sürümün ghcr.io üzerinde paketi olup olmadığını da kontrol ediyor. Eksikse, o sürümün etiketinden bir kez oluşturup yayımlıyor. Yalnızca 0.0.3 eksikti; diğer tüm sürümlerin zaten bir paketi vardı.
- **Her sürüm için dağıtım:** 0.0.3'den 1.1.4'ye kadar 111 sürümün tamamı artık sürüm sayfasına bağlantı veren GitHub dağıtımları olarak kayıtlı.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Değiştirildi – Windows .exe dosyaları Microsoft Defender'a artık kötü amaçlı yazılım gibi görünmüyor
- **Kendi önyükleyicisi:** Microsoft Defender'ın makine öğrenmesi v1.1.4 Portable'ı "Truva atı" sandı – yanlış alarm. Nedeni, binlerce kötü amaçlı yazılımın bayt bayt paylaştığı hazır PyInstaller önyükleyicisi (.exe'nin başındaki küçük açıcı). Her sürüm artık kendi önyükleyicisini kaynak koddan derliyor; hazır olan geri gelirse bir kontrol sürümü durduruyor.
- **Dosya ayrıntıları:** her Windows .exe artık yayıncıyı (Rheinwolf), ürünü, sürümü ve telif hakkını gösteriyor (sağ tık → *Özellikler* → *Ayrıntılar*).
- **SSS:** Defender veya başka bir antivirüs programı bildirdiğinde ne yapılmalı.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Eklendi – Tam yol haritası, her sürüm bir dağıtım olur
- **Yol haritası yeniden tam:** README'deki yol haritası (İngilizce ve 16 çevirinin tamamı) 0.0.2'dan 1.1.4'ye kadar yayımlanan her sürümü yeniden listeler. Yeni bir test, hiçbir sürümün kendi satırı olmadan yayımlanamamasını sağlar.
- **Dağıtımlar:** biten her sürüm artık sürüm sayfasına bağlantı veren bir GitHub dağıtımı (ortam *release*) olarak kaydedilir; ancak tüm dosyalar yüklendikten sonra. Eski sürümler yeni *Record a deployment* iş akışıyla kaydedilebilir.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Eklendi – Steam profili denetimi: ayarlarda açıklama + baştan başlat
- **Ayarlar denetimi gösterir:** *Steam profili gibi* altında canlı bir satır ne kadar ilerlediğini söyler (ör. *2.600 oyundan 1.514'ü denetlendi – sürüyor, en fazla yaklaşık 45 dk kaldı*; bitince: kaçı sayılıyor, kaçını Steam saymıyor, kaçının mağaza sayfası yok), ayrıca sayının neden tahminle başlayıp oyun oyun kesinleştiğine dair basit bir açıklama.
- **Denetimi baştan başlat …** (önce sorar) `profile_features_cache.json` dosyasını yedeğiyle birlikte tamamen siler ve tüm oyunları yeniden denetler – sayı tuhaf görünüyorsa ya da denetim hatalarla durduysa. Hâlâ süren bir denetim durur ve eski dosyayı geri yazamaz.
- **Düzeltildi – Steam profili sayısı fazla yüksekti:** "100'den fazla başarım" ve "Steam Koleksiyon Kartları" kısayolları "profilde sayılır" kabul ediliyordu – eski oyunlarda yanlış ("18+": 5.000 başarım, "Deuterium Wars": kartlar, ikisini de Steam saymıyor). Artık her oyunun mağaza sayfası okunuyor; eski önbellekler "sayılır" yanıtlarını bir kez unutup yeniden denetliyor.
- **Testler:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Eklendi – Saatin yanında çalışmaya devam + pencere hafızası
- **X ne yapar:** *Ayarlar → Ekstralar → Pencere X düğmesi*: her seferinde sor, saatin yanında çalışmaya devam et veya çık. Soruda *Seçimimi hatırla* var.
- **Saatin yanındaki simge (bildirim alanı):** sol tık = uygulamanın renklerinde küçük genel bakış (Oyun süresi, Başarımlar, Free Packages; durum, ilerleme çubuğu, sayılar ve kalan süre), çift tık = pencereyi aç, sağ tık = durum, *Pencereyi aç*, Oyun süresi ve Başarımlar başlat/durdur ve *Çık* içeren menü. İpucu kısa bir özet gösterir. İsteğe bağlı: küçült düğmesi de oraya gizler. Doğrudan Windows ile konuşur, ek paket yok.
- **Pencere hafızası:** monitör, konum, boyut ve büyütülmüş/tam ekran (**F11**) bir sonraki başlatmada geri gelir. O monitör yoksa pencere ekran dışı yerine ana monitörde açılır.
- **Otomatik başlatma *küçültülmüş*** simge kullanılıyorsa saatin yanına gider.
- **Testler:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Düzeltildi – yeni Claude Desktop sürümlerinde *Claude Desktop'u bağla*
- **Yine doğru dosya:** yeni Claude Desktop sürümleri verilerini `%LOCALAPPDATA%\Claude-Data\claude_<id>\` klasörüne taşıdı. Düğme hâlâ yalnızca bir "taşındı" notunun kaldığı eski klasöre yazıyordu, bu yüzden Claude programı hiç görmüyordu. Artık yeni klasörü (doğrudan ya da not üzerinden) bulup oraya yazıyor; taşınmadan sonra eski klasörlere dokunmuyor.
- **"Bağlı" doğruyu söylüyor:** Claude'un artık okumadığı bir klasördeki eski kayıt artık bağlı sayılmıyor.
- 🔒 Yine yalnızca `Claude` klasöründe ya da doğrudan `Claude-Data` içindeki bir `claude_<id>` klasöründe bulunan `claude_desktop_config.json` dosyaları. Nottan yalnızca klasör adı alınır, asla bir yol alınmaz.
- **Testler:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Eklendi – Yapay zekâ asistanları (MCP)
- **Yapay zekâ asistanları (MCP):** Program **MCP** (Model Context Protocol) konuşur; Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio ve daha birçoğunun anladığı açık standart. Her yapay zekâ için tek arayüz – hiçbirinin kendine ait bir arayüze ihtiyacı yok.
- *Ayarlar → Yapay zekâ asistanları (MCP) → Yapay zekâ asistanlarına izin ver.* **Claude Desktop'ı bağla**'ya tıklayın – ya da **Diğer yapay zekâ uygulamaları…**, uygulamanızı seçin ve gösterilen metni kopyalayın.
- **Her zaman (salt okunur):** üç modun durumu ve kalan süre · büyük listelerde (binlerce oyun) ada, duruma, ilerlemeye, saate veya açık başarımlara göre arama · bir listenin istatistikleri · bir oyunu her yerde bulma · günlük (gizli bilgiler filtrelenir) · olaylar (tur bitti, hedefe ulaşıldı, paket eklendi) · 17 dilde bu kılavuz.
- **Yalnızca *Kontrole izin ver* ile:** Oyun süresi, Başarımlar ve Free Packages başlat/durdur · kütüphaneyi yenile · aynı anda oyun sayısı · tek bir oyunu başlat/durdur. Başarımlar ayrıca sohbette sizin *evet* demenizi ister: yapay zekâ önce sormak zorundadır.
- 🔒 **Yalnızca 127.0.0.1** üzerinde dinler – ağınızdaki veya internetteki hiçbir şey ona ulaşamaz. **Kendi anahtarını** ister (telefon kodu değil). 10 yanlış anahtar bir dakika kilitler. *Yeni anahtar*, URL kullanan uygulamaların bağlantısını keser; `--mcp` ile bağlananlar anahtarı kendileri okur. Steam Web API anahtarını, oturum çerezlerini, telefon kodunu veya sırrını asla vermez. Günlük satırları filtrelenir.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Eklendi – Başarımları Steam profili gibi sayma
- **İki sayım, her biri açılıp kapatılabilir:** *Tüm kütüphane*, sahip olduğun her oyunun her başarımını toplar (eskisi gibi). *Steam profili gibi*, mağaza sayfasında "Steam is learning about this game" yazan oyunları dışarıda bırakır – Steam bunları profildeki başarım ve tamamlanan oyun sayılarına katmaz, profilin daha az göstermesinin nedeni budur. İki anahtar da Ayarlar'da *Doğal açma*'nın yanında; *Neden iki sayı?* ayrıntılı açıklar.
- **Uygulama bunu nasıl anlar:** 100'den fazla başarım ya da Steam Koleksiyon Kartları her zaman sayılır; aksi hâlde mağaza sayfası bir kez okunur (Steam engellemesin diye her 2 saniyede bir sayfa) ve `profile_features_cache.json` içinde hatırlanır (iki program da kullanır).
- **Testler:** 9 yeni test (`test_profile_features.py`), toplam 579.

## [1.0.8] – 2026-12-20

### Eklendi – Birleşik hedef: ücretli oyunlar fiyata, geri kalanı oynama süresine göre
- **Yeni hedef modu *Birleşik*:** fiyatı olan oyunlar saat başına fiyat hedeflerine kadar (örneğin 0,00 €/sa), ücretsiz oyunlar, ücretsiz lisanslar, uygulamalar, araçlar ve fiyatı olmayan oyunlar sabit hedef oynama süresine kadar çalışır – ikisi tek çalıştırmada.
- **Güvenli başlangıç:** fiyatlar yüklenirken hiçbir şey başlamaz; hedef oynama süresi 0 ise yalnızca fiyatı olan oyunlar çalışır.
- **Çalışma sırasında hedefi değiştirme:** Playtime çalışırken sabit süre, sonsuz, saat başına fiyat ve birleşik arasında geçiş yapmak (ya da saatleri veya €/sa hedefini değiştirmek) artık önce onay ister. Evet dendikten sonra kuyruk yeniden oluşturulur ve kalan süresi değişen çalışan oyunlar yeni kalan süreyle hemen yeniden başlar – zaten geçen süre sayılır.
- **Testler:** 6 yeni test (`test_price_target.py`, `test_live_retarget.py`), toplam 570.

## [1.0.7] – 2026-12-20

### Eklendi – Üç mod için toplam kalan süre
- **Her şey için tek bir bitiş zamanı:** Genel Bakış'ın üstünde yeni bir *Toplam kalan süre (tüm modlar)* şeridi, Free Packages her şeyi alana, tüm başarımlar açılana ve her oyun hedef saatine ulaşana kadar ne kadar süre kaldığını gösterir. Modlar yan yana çalışır; bu yüzden üç ETA'nın toplamı değil, en yavaş modun bittiği andır – tarihin hemen yanında yazan *darboğaz*.
- **Bilerek paralel hesaplanır:** alınan oyunlar ölçülen Free Packages hızında gelir, başarımı olan bir oyun önce açılır, sonra idle edilir, Başarımlar ve Oynama süresi kendi sınırlarını korur ve Steam'in 32 yerini paylaşır. Günlük ritmin çalışma süresini gerçek bir tarihe çevirir. Hiçbir şey çalışmıyorsa işaretli Free Packages adımlarının önizlemesini gösterir. Adım adım hesap için fareyle üzerine gel.
- **Testler:** 13 yeni test (`test_total_eta.py`, Flutter programıyla ortak durumlar), toplam 564.

## [1.0.6] – 2026-12-20

### Değiştirildi – Ayarlar sayfası büyük ekranların genişliğini kullanıyor
- **Üç sütuna kadar:** geniş bir pencerede (yaklaşık 2100 px'ten itibaren, örn. tam ekran 32" bir monitör) Ayarlar sekmesi gruplarını üç sütunda, yaklaşık 1300 px'ten itibaren iki sütunda, altında ise eskisi gibi tek sütunda gösterir. Hangi grubun hangi sütunda olduğu sabittir, böylece hiçbir şey yer değiştirmez.
- **Satırlar kesilmek yerine alt satıra geçiyor:** daha dar bir sütuna artık sığmayan düğme ve alan sıraları bir sonraki satırda devam eder, uzun ipucu metinleri de sütun genişliğine göre kaydırılır.
- **Testler:** 3 yeni test (`test_settings_layout.py`), toplam 551.

## [1.0.5] – 2026-12-19

### Düzeltildi – giriş yapmış olmana rağmen “oturum süresi doldu”
- **Artık sahte “oturum süresi doldu” yok:** birkaç dakikada yaklaşık 30 paketten sonra Steam sonrakileri giriş sayfasına yönlendirdi, oysa giriş sorunsuzdu (kontrol her seferinde *giriş yapıldı* dedi). Uygulama bunu süresi dolmuş oturum sandı, oturumu tekrar tekrar yeniledi ve sonunda yeni çerezler istedi. Artık girişi kontrol ediyor: giriş yapılmış ama yine de giriş sayfasına gönderilmiş = Steam’in etkinleştirme sınırı, böylece normal bekleme başlar ve oturuma dokunulmaz.

### Değiştirildi – Free Packages artık yalnızca paket ekliyor
- **Otomatik ardışık düzen kalktı:** Free Packages’taki *Başlat* artık yalnızca paket ekliyor – bekleme süresiyle (cooldown) ve açıksa beklemeden sonra sıradaki paketleri alan sürekli döngüyle. *Kütüphaneyi yenile*, *Başarımları aç* ve *Oynama süresi biriktir* anahtarları kaldırıldı: Başarımlar ve Oynama süresi kendi sekmelerinde başlatılır, Free Packages artık onları devralmaz. Eski ayarlar otomatik olarak kapatılır.
- **Testler:** 7 yeni test (`test_login_redirect_limit.py`, `test_claim_only.py`), toplam 548.

## [1.0.4] – 2026-12-19

### Düzeltildi – Her sürüm tam olarak kendi versiyonunu içerir
- **Sürüm doğru commit'i derler:** bir sürümün her derleme adımı artık tam olarak onu başlatan commit'i alır. Önceden başladığı anda `main`'in gösterdiği yeri alıyordu; derleme sırasında birleştirilen bir pull request önceki sürüm numarasıyla çıkabiliyor ya da bir sürüm atlanıyordu (v1.0.0 bu yüzden indirme almadı).
- **Testler:** 3 yeni test (`test_release_workflow.py`), toplam 541.

## [1.0.3] – 2026-12-19

### Düzeltildi – paketler listede görünen sırayla ekleniyor
- **Önce görünen üst kısım:** *Mağaza araması: en yeni* ve başarımlara göre sıralı listeyle uygulama en yeni oyunları (çoğu zaman başarım sayısı bilinmeyen, yani listenin çok altındaki) alıyordu, listenin üstü ise hiç kıpırdamıyordu. Artık paketleri tam olarak listenin sırasıyla alıyor: en üstteki oyun kontrol edilip eklenir ve *Açık* listesinden çıkar, sonra sıradaki yukarı kayar.
- **Testler:** 3 yeni test (`test_claim_follows_view.py`), toplam 538.

## [1.0.2] – 2026-12-19

### Düzeltildi – Çökmeye dayanıklı kaydetme, iki program aynı anda
- **Artık kaybolan veya yarım yazılmış dosya yok:** her veri dosyası (ayarlar, bitmiş oyunlar, ücretsiz paket geçmişi, önbellekler, telefon kumandası sertifikası …) benzersiz adlı geçici bir dosyaya yazılır, kontrol edilir ve ancak ondan sonra değiştirilir. Çökme, elektrik kesintisi veya dolu disk önceki sürümü korur.
- **Otomatik onarım:** son sağlam sürüm `<dosya>.bak` olarak kalır. Bozuk bir dosya başlangıçta buradan geri yüklenir, bozuk olan `<dosya>.corrupt` olarak saklanır ve program size bildirir.
- **Python ve Flutter aynı anda:** kaydetme yalnızca değiştirilen ayarları yazar ve diğer programın bu arada yaptığı değişiklikleri korur (aynı ayar: sonraki kayıt geçerli olur); bitmiş oyun listeleri birleştirilir.
- **Başarısız kayıtlar gösterilir:** dolu disk veya eksik yazma izni artık sessizce başarısız olmak yerine açık bir mesaj verir.
- **Günlükte daha fazla gizli bilgi saklanıyor:** telefon kumandasının jetonu ve eşleştirme kodu ile IsThereAnyDeal anahtarı da maskelenir.
- **Sürüm yalnızca yeşil testlerle:** bir sürüm ancak tüm Python ve Flutter testleri geçtikten sonra derlenir.
- **Belgeler:** README girişi, başlık bandı ve başlıklar 17 dilin tamamında düzeltildi; *Veri ve gizlilik* wiki sayfası güvenli kaydetmeyi açıklıyor.
- **Testler:** 35 yeni test (güvenli kaydetme, ortak test verileriyle Flutter programıyla ayar uyumluluğu, arayüz metinleri, Setup AppId'leri), toplam 535.

## [1.0.1] – 2026-12-19

### Değiştirildi – Design Alpha: dönen animasyon yerine kopyalanan dosyaların listesi
- **Design Alpha Setup – canlı dosya listesi:** Design Alpha Setup kurulum sayfasında artık az önce kopyaladığı her dosyayı, kendiliğinden kayan bir listede sayaçla (*123 dosya kopyalandı*) gösterir. Dönen kuyruklu yıldız kaldırıldı. Normal Setup değişmedi.
- **Testler:** Setup testleri güncellendi, toplam 500.

## [1.0.0] – 2026-12-19

### Düzeltildi – Erken Erişim tanınmıyordu, yanlış bekleme süresi
- **Erken Erişim artık tanınıyor:** 0.9.8, Idle Medieval Tavern için hâlâ "ücretsiz SubID yok" yazıyordu. Nedeni: her Steam mağaza sayfasında, sayfada hiç satın alma kutusu olmasa bile satın alma kutusundan bahseden bir stil kuralı var ve kontrol bunu bir kutu sanıyordu. Artık yalnızca gerçek bir satın alma kutusu sayılır; liste *satın alma seçeneği olmayan Erken Erişim – artık yeni oyunculara satılmıyor* der. `/api/appdetails` bir uygulama hakkında bir şey bilmiyorsa (mağazadan kaldırılan oyunlar), "hesabın için mağaza sayfası yok" yerine mağaza sayfasının kendisi de okunur.
- **Kapalı oyun testleri:** Gridiron, NightSpawn ve benzeri sayfalar yalnızca *Erişim iste* sunar – liste artık *kapalı oyun testi – yalnızca mağaza sayfasındaki "Erişim iste" ile* der.
- **Limite sayacımız değil Steam karar verir:** kendi sayacımız (90 dakikada yaklaşık 30) Steam'in limitini yalnızca tahmin eder; elle ekleme ve diğer uygulama onu öne geçirebilir (elle ekleme hâlâ çalışırken 32/30 gösteriyordu). "Dolu" dediğinde bir sonraki paket yine de denenir: Steam kabul ederse, limiti kendisi bildirene kadar bundan sonra Steam karar verir – bekleme süresi ancak o zaman başlar.
- **Testler:** 8 yeni test (`test_store_page_reason_real.py`), toplam 500.

## [0.9.9] – 2026-12-19

### Değiştirildi – Daha akıllı Setup, isteğe bağlı yeni görünüm
- **Çalışan program önce kapatılır:** Windows Setup kurulumdan önce programın kurulum klasöründen çalışıp çalışmadığını kontrol eder ve kapatılıp kapatılmayacağını sorar. Önce nazikçe kapatır (X'e tıklamak gibi, böylece idle temiz şekilde durur), 6 saniye sonra hâlâ çalışıyorsa zorla kapatır. Başka yerlerdeki Portable kopyalar çalışmaya devam eder.
- **Güncellemede masaüstü kısayolu:** güncelleme artık *Masaüstü kısayolunu koru* kutusunu gösterir; kısayol masaüstündeyse işaretlidir. İşareti kaldırırsanız kısayol silinir. Combo Setup aynısını iki program için yapar.
- **Design Alpha:** yeni koyu görünümlü ek bir Setup `…-Setup-Design-Alpha.exe` (arka plan resmi, karşılama sayfası, yumuşak açılış, kurulum sırasında animasyon). Tamamen aynı programı kurar.
- **Testler:** 5 yeni Setup testi (`test_combo_installer.py`), toplam 492; Windows deneme çalıştırması artık kapatmayı ve kısayolu da kontrol ediyor.

## [0.9.8] – 2026-12-19

### Değiştirildi – Ücretsiz lisansı olmayan her oyun için açık bir neden
- **"Ücretsiz SubID yok" yerine açık nedenler:** bir mağaza sayfasında eklenecek bir şey yoksa liste artık nedenini söyler: yalnızca indirimde olan veya ücretsiz hafta sonu sunan oyunlar için *ücretli (17,49€, -75%)*, *satın alma seçeneği olmayan Erken Erişim – artık yeni oyunculara satılmıyor*, *satıştan kaldırıldı*, *henüz çıkmadı (yakında)*, *yalnızca Steam istemcisiyle ücretsiz oynanır* ya da *sayfada satın alma seçeneği yok – kaldırılmış veya bölgende satılmıyor*. Ücretli oyunlar *ücretli* grubuna girer ve bir hafta sonra yeniden kontrol edilir. Daha önce atlanan girişler, *Atlananları yeniden dene* kullanılana kadar eski metinlerini korur.
- **Testler:** 10 yeni test (`test_no_free_sub_reason.py`), toplam 487.

## [0.9.7] – 2026-12-19

### Düzeltildi – Arama sırasında sayaçlar, pencereler doğru monitörde
- **Arama sırasında sayaçlar:** *Yüklenen / Toplam*, tüm sayfalar yüklenene kadar Steam'in toplamını *~* ile gösterir (Steam bunu yalnızca tahmin eder), *açık* ise yalnızca yüklenmiş oyunları sayar – *Açık* sekmesiyle aynı sayı, ör. *10.530 açık · ~13.104 henüz yüklenmedi*. Önceden henüz yüklenmemiş oyunlar açık sayılıyordu (10.530 yerine 23.634). İlerleme satırı *Yüklenen: 11.600 / ~24.704* şeklinde.
- **Pencereler doğru monitörde açılır:** ek pencereler (Yeniden yükle penceresi, geçmiş, lisans temizliği …) ve mesajlar programın penceresinin ortasında, aynı monitörde açılır. Önceden Windows bunları ana monitörün sol üst köşesine koyuyordu – program ikinci monitörde tam ekrandayken bu bir çökme gibi görünüyordu.
- **Testler:** 8 yeni test (`test_dialog_place_and_counts.py`), toplam 477.

## [0.9.6] – 2026-12-19

### Değişti – Korumalı başarımları yeniden dene
- **Düğme taşındı:** *Korumalıları yeniden dene* artık Başarımlar sekmelerinin arasında ayrı bir sekme gibi durmuyor. Yalnızca *Kontrol edildi – korumalı* sekmesinde, biraz aralıklı ve sayısız görünür: *🔁 Yeniden dene ▾* içinde *Tüm korumalı oyunlar (n)* olan bir menü açar. Tek bir oyun sağ tık › *🔁 Bu korumalı oyunu yeniden dene* ile *Açık*'a geri döner.
- **Testler:** 4 yeni test (`test_retry_protected_menu.py`), toplam 469.

## [0.9.5] – 2026-12-19

### Değişti – Free Packages önbelleği okunabilir
- **Okunabilir önbellek dosyaları:** `free_cache.json` (Free Packages araması) ve `appdetails_cache.json` (fiyatlar, temel oyunlar) artık tek bir sonsuz satır yerine düzenli bir liste olarak kaydediliyor: girintili, her satırda bir kayıt. Bunları herhangi bir metin düzenleyicide açıp aşağı kaydırabilirsiniz. Mevcut dosyalar bir sonraki kayıtta okunabilir hale gelir (herhangi bir arama veya *🔄 Yeniden yükle*). Program her iki biçimi de okur.
- **Testler:** 3 yeni test (`test_readable_json.py`), toplam 465.

## [0.9.4] – 2026-12-19

### Eklendi – Korumalı başarımları yeniden dene, Free Packages için gerçek yeniden yükleme, vurgu
- **Korumalıları yeniden dene:** Başarımlar sekmelerinde yeni bir *🔁 Korumalıları yeniden dene (n)* düğmesi var, Free Packages'taki *Atlananları yeniden dene* gibi. *Kontrol edildi – korumalı* altındaki her oyunu *Açık*'a geri gönderir ve bir sonraki Başarımlar turu onu Steam'in güncel listesine göre yeniden kontrol eder. Steam'in korumalı (yalnızca sunucu) olarak işaretlediği başarımları hiçbir araç açamaz – yeniden denemek, oyun güncellendiyse veya daha önce bir şey ters gittiyse işe yarar.
- **🔄 Yeniden yükle gerçekten sıfırdan başlar:** kısa bir pencere neyin silineceğini sorar: arama önbelleği (liste, toplam, başarım sayıları), uygulama ayrıntıları önbelleği (fiyatlar, ana oyunlar), otomatik atlananlar (ücretli, ana oyun eksik, ücretsiz paket yok …) ve isterseniz kendi atladıklarınız. Seçim hatırlanır. Zaten eklenen oyunlar her zaman kalır. Sayaçlar 0'dan başlar ve tüm Mağaza taranırken yeniden artar. *⚡ HEPSİNİ yükle* ise her şeyi korur ve yalnızca son aramanın kaldığı yerden devam eder.
- **Vurgu kaybolur:** bir listenin dışında herhangi bir yere (üstüne, bir düğmeye, başka bir listeye) veya listenin boş bir yerine tıklamak artık vurgulanan satırı kaldırır. Sağ tık menüsünden bir öğe seçmek onu korur.
- **Güncelleme hataları yeniden görünüyor:** bir güncellemenin indirilmesi başarısız olursa pencere sessizce çökmek yerine hata mesajını gösterir.
- **Testler:** 12 yeni test (`test_retry_protected_reload.py`), toplam 462.

## [0.9.3] – 2026-12-19

### Düzeltildi – Free Packages: ücretsiz ana oyunlar, ücretli oyunlar, Yeniden dene düğmesi
- **Önce ücretsiz ana oyun:** Bir DLC kendisi ücretsiz olan bir ana oyun gerektiriyorsa (free-to-play ya da %100 indirimli hediye), program DLC'yi kalıcı olarak atlamak yerine önce ana oyunu, sonra DLC'yi ekler. Bazı free-to-play oyunlar (ör. *Simutrans*) yalnızca Steam istemcisinde eklenebilir – o zaman DLC bunu belirtir ve sağ tık › *Ana oyunu Steam'de ekle (istemci)* Steam'in kurulum penceresini açar (kapatmanız yeterli, oyun kütüphanede kalır).
- **Atlananlar kendiliğinden geri gelir:** Ana oyun bekleyen DLC'ler, ana oyuna sahip olur olmaz yeniden *Açık* listesine döner.
- **Ücretli oyunlar artık denenmiyor:** Steam'in "ücretsiz" araması ücretsiz hafta sonu ya da deneme sürümündeki oyunları da listeler (ör. 17,49 € fiyatlı *Battlefield 6*). Bunlar artık lisans aranmadan önce *Ücretli* olarak atlanır.
- **Yeniden dene düğmesi onarıldı:** *Atlananları yeniden dene ▾* bir menü açar: tüm atlanan paketler (zaten sahip olunanlar ve elle atlananlar hariç) ya da tek bir atlama türü, her biri sayısıyla. Önceden yalnızca "reddedilen" paketleri geri alıyor, hiçbir şey yapmıyor gibi görünüyordu. "Ücretli" olanlar bir hafta sonra yeniden kontrol edilir.
- **Testler:** 13 yeni test (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Düzeltildi – Ana oyunu olmayan DLC ve modlar
- **Ana oyun doğru tanınıyor:** topluluk modları (ör. *Turok 2: Rok Match*) artık da kontrol ediliyor – Steam mağaza verileri onlar için ana oyun belirtmiyor, bu yüzden program onu mağaza sayfasından okuyor. Steam'in app-details hizmeti meşgulse (5 dakikada yaklaşık 200 istek), bunun yerine mağaza sayfası soruluyor; bir DLC artık gözden kaçmıyor.
- **Boş bir HTTP 500 artık "olası bekleme süresi" değil:** Steam, ana oyunu olmayan bir DLC'yi boş bir HTTP 500 ile reddeder. Program hemen mağazayı kontrol eder; ana oyun yoksa paket kalıcı olarak atlanır (*needs the base game … – Steam refused the claim*) ve bekleme süresi tahminine sayılmaz. Steam kendi cümlesini gönderirse, kelimesi kelimesine gösterilir.
- **Atlanan atlanmış kalır:** atlanmış olarak kaydedilen paketler, *Reddedilenlerin hepsini yeniden dene* sonrasında eski bir *Hata* etiketiyle *Açık* sekmesinin en üstünde artık görünmez. Tek bir paketi elle almak da aynı kontrolleri kullanır.
- **Testler:** 13 yeni test (`test_dlc_base_game.py`), toplam 437.

## [0.9.1] – 2026-12-19

### Eklendi – PC ile başlat ve yeniden başlatmadan sonra devam et
- **Otomatik başlatma:** *Ayarlar › PC ile başlat* bu sürüm için bir oturum açma girdisi ekler (Windows kayıt defteri *Run*, Linux autostart klasörü, macOS LaunchAgent; yönetici hakkı gerekmez). Seçenekler: *sonra idle'a devam et* (açık) Steam çalışana kadar artı bir bekleme süresi (60 sn, ayarlanabilir) bekler ve yeniden başlatmadan önce çalışıyorlarsa Oyun süresi ve/veya Başarımları yeniden başlatır; *simge durumunda* (açık). Durdur düğmesi notu siler (`resume.json`, iki sürüm ortak kullanır); pencereyi kapatmak silmez – böylece elektrik kesintisi veya Windows Update yeniden başlatması uzun bir oturumu artık bitirmez.
- **Testler:** 13 yeni test (`test_autostart.py`), toplam 424.

## [0.9.0] – 2026-12-19

### Belgeler – Eksiksiz wiki
- **17 dilde 12 wiki sayfası:** kurulum, başlarken, oyun süresi, başarımlar, Free Packages, ek araçlar, telefon kumandası, ayarlar başvurusu (her ayar varsayılan değeriyle), veri ve gizlilik, SSS ve sorun giderme, geliştirici kılavuzu.
- **Her zaman güncel:** bir özellik veya ayardaki her değişiklik wiki'yi aynı pull request'te günceller; yeni bir test (`tests/test_wiki.py`) her sayfanın tüm dillerde var olduğunu ve wiki bağlantılarının çalıştığını kontrol eder.
- **Programın kendisinde hiçbir şey değişmez.**

## [0.8.9] – 2026-12-19

### Düzeltildi – Free Packages internet kesintisinden sonra devam ediyor
- **Artık sahte hata yok:** internet gidince paketler artık başarısız olarak işaretlenmiyor ("store page network error"). Program Steam'e hiç ulaşılamadığını fark eder, "📡 İnternet yok 0:12:34" gösterir ve bekler.
- **Kendi kendine devam eder:** her 10–60 saniyede kontrol eder ve bağlantı gelir gelmez aynı paketle devam eder; günlük bağlantının ne zaman gidip ne zaman geldiğini yazar. Kesinti artık Steam reddi sayılmaz; sahte bir cooldown başlatamaz ve iyi paketleri atlatamaz.
- **Mağaza taraması:** kesinti artık taramanın deneme hakkını tüketmez – tarama duraklar ve kaldığı yerden devam eder.
- **Testler:** 10 yeni test (`test_offline_resume.py`), toplam 406.

## [0.8.8] – 2026-12-19

### Belgeler – Wiki şimdilik geri çekildi
- **Fazla erken geldi:** v0.8.7 ile gelen wiki, önce v0.8.9 çıkabilsin diye şimdilik kaldırıldı. v0.9.0 ile eksiksiz olarak geri geliyor.
- **Programın kendisinde hiçbir şey değişmez.**

## [0.8.7] – 2026-12-19

### Belgeler – Eksiksiz wiki
- **17 dilde 12 wiki sayfası:** kurulum, başlarken, oyun süresi, başarımlar, Free Packages, ek araçlar, telefon kumandası, ayarlar başvurusu (her ayar varsayılan değeriyle), veri ve gizlilik, SSS ve sorun giderme, geliştirici kılavuzu.
- **Her zaman güncel:** bir özellik veya ayardaki her değişiklik wiki'yi aynı pull request'te günceller; yeni bir test (`tests/test_wiki.py`) her sayfanın tüm dillerde var olduğunu ve wiki bağlantılarının çalıştığını kontrol eder.
- **Programın kendisinde hiçbir şey değişmez.**

## [0.8.6] – 2026-12-19

### Belgeler – Topluluk standartları ve wiki
- **Topluluk dosyaları:** yeni davranış kuralları, katkı rehberi, güvenlik politikası (bir açığın gizlice nasıl bildirileceği), erişilebilirlik beyanı ve destek sayfası – hepsi 17 dilde.
- **GitHub şablonları:** hata bildirimi ve özellik isteği formları, özel güvenlik bildirimleri için bir bağlantı ve pull request kontrol listesi.
- **Wiki:** ana sayfa, kurulum ve SSS 17 dilde; sayfalar `docs/wiki/` içinde durur ve her push'ta otomatik olarak GitHub wiki'sine kopyalanır.
- **Programın kendisinde hiçbir şey değişmez.**

## [0.8.5] – 2026-12-19

### Eklendi – İstatistik paneli
- **Yeni İstatistik sayfası:** oyun sayısı, oynanan ve hiç başlatılmayanlar, toplam oyun süresi, oynanan oyun başına ortalama ve medyan, oyun süresi dağılımı grafiği ve en çok oynadığın oyunlar. Başarımlar: toplamdan açılanlar, kusursuz oyunlar, başlanmış oyunlar ve ortalama ilerleme.
- **SteamDB gibi hesap değeri:** kütüphanenin normal fiyat, güncel fiyat ve tüm zamanların en düşük fiyatıyla (IsThereAnyDeal anahtarı) değeri, hiç oynanmayan oyunların değeri, genel saat başına fiyatın, kaç oyunun zaten 0,00 €/sa'e yuvarlandığı ve iki liste: en pahalı saatler ve 0,00 €/sa'e yakın oyunlar. *Fiyatları yükle* mağaza fiyatlarını API anahtarı olmadan getirir; kendi fiyatların her zaman kazanır.
- **Testler:** 6 yeni test (`test_stats_dashboard.py`), toplam 396.

## [0.8.4] – 2026-12-19

### Güvenlik – Daha güvenli güncellemeler ve telefon kumandası
- **Doğrulanmış güncellemeler:** yerleşik güncelleyici artık yalnızca HTTPS ile GitHub'dan indirir, GitHub'ın her dosya için yayımladığı SHA-256 sağlama toplamını kontrol eder ve uyuşmayan dosyayı reddeder – kurulum yönetici haklarıyla başlamadan önce. İndirmeler artık yeni ve özel bir geçici klasöre gider ve bir dosya adı artık bu klasörün dışını gösteremez.
- **Telefon kumandası:** hata yanıtları artık dahili hata metni içermez (PC'deki klasör adlarını açığa çıkarabiliyordu) ve yanlış kod denemeleri listesi sınırlıdır, böylece çok sayıda tahmin eden adres belleği dolduramaz.
- **Kod taraması incelendi:** GitHub code scanning'in (CodeQL) 118 bulgusunun tamamı incelendi. Bunlar yanlış alarm: "kontrolsüz" yollar kendi ayarlarından, ortam değişkenlerinden, testlerden ve derleme betiklerinden gelir ve programlar her zaman kabuk olmadan başlatılır. Güçlendirmeye değen tek nokta düzeltildi: Linux AppImage konumu yalnızca gerçekten bir `.AppImage` dosyasını gösteriyorsa kabul edilir.
- **Testler:** güncelleme indirmesi için 6 yeni test (yanlış sağlama toplamı, yabancı sunucular, yönlendirmeler, güvensiz dosya adları).

## [0.8.3] – 2026-12-19

### Eklendi – "Saat başına fiyat" idle hedefi
- **Oyun başına yeni hedef:** tek bir sabit hedef süre yerine her oyun, saat başına fiyatı bir hedefe ulaşana kadar çalışabilir (Ayarlar › Hedef). Varsayılan 0,00 €: oyun, fiyat ÷ saat 0,00 €'ya yuvarlanana kadar (0,005 €'nun altı) çalışır, ör. 0,49 € → 98 sa, 1,79 € → 358 sa. İsteğe bağlı üst sınır, pahalı oyunların binlerce saat gerektirmesini önler. Ücretsiz ve fiyatı olmayan oyunlar dahil edilmez.
- **Dört fiyat kaynağı:** normal Steam fiyatı (varsayılan), indirimli güncel fiyat, tüm zamanların en düşük Steam fiyatı (IsThereAnyDeal, kendi ücretsiz anahtarını ister; yoksa normal fiyat kullanılır) veya yalnızca kendi fiyatların. Mağaza fiyatları API anahtarı gerektirmez ve `prices_cache.json` içinde bir gün önbelleğe alınır.
- **Kendi fiyatların:** bir oyuna sağ tık › *Kendi fiyatımı gir* veya CSV içe aktar (`AppID;fiyat` ya da `ad;fiyat`). Kendi fiyatın her zaman önceliklidir ve iki uygulamanın paylaştığı `own_prices.json` dosyasına kaydedilir. Genel bakış her oyunun kendi hedefini gösterir (ör. 12,3 / 98).
- **Testler:** 8 yeni test (`test_price_target.py`), toplam 384.

## [0.8.2] – 2026-12-19

### Güvenlik – Kanıtlanmış kütüphanelerden sertifikalar
- **Artık kendi kriptografimiz yok:** telefon kumandasının anahtarı ve sertifikası artık kendi eğri hesaplarımız yerine `cryptography` paketi (OpenSSL) tarafından oluşturuluyor.
- **Sizin için hiçbir şey değişmiyor:** aynı dosyalar, eşleşmiş telefonlar çalışmaya devam ediyor, parmak izi yalnızca zaten yeni bir sertifika zamanı geldiğinde değişiyor.
- **Kaynaktan çalıştırma:** `start.bat` / `start.sh` eksikse `cryptography` paketini kendileri kurar; o olmadan kumanda şifresiz çalışır ve bunu günlüğe yazar.
- **Testler:** sertifika testleri yeniden yazıldı (OpenSSL ile denetlendi), toplam 376.

## [0.8.1] – 2026-12-19

### Değiştirildi – Daha akıllı süre tahmini (ETA)
- **Aşamalı Free Packages:** tahmin artık açık listeyi beklenen alımlar ve hızlı atlamalar olarak ayırır (çalıştırmalarınızdan öğrenilir) ve uygulamanın sayaç ayarı yerine Steam'in gerçek sınırından, yani 90 dakikada yaklaşık 30 lisanstan (≈ saatte 20) başlar. Ardından ölçülen hızınız devreye girer; yakın günler daha çok sayılır.
- **Günlük ritim:** program hangi saatlerde gerçekten çalıştığını öğrenir. Bitiş zamanı artık "PC hiç uyumazsa" yerine gerçek bir takvim tarihidir.
- **Üzerine gelince açıklama:** her aşamayı görmek için bir ETA kartının üzerine gelin: açık paketler, beklenen alımlar ve atlamalar, ölçülen hız, saf çalışma süresi, ritminiz ve gerçekçi bir aralık.
- **Oyun süresi ve başarımlar:** Free Packages çalışırken kart, henüz gelecek oyunlar dahil süreyi de gösterir. Başarımlar, bitmiş oyunlardan açılış süresini ve başarım başına saniyeyi öğrenir (minik bir doğrusal model – tek bir yapay nöron).
- **Ortak öğrenme dosyası:** iki program da aynı `eta_stats.json` (sürüm 2) dosyasını okuyup yazar ve birbirinin verisini korur.
- **Testler:** 5 yeni test, toplam 376.

## [0.8.0] – 2026-12-19

### Eklendi – İsteğe bağlı kütüphane düzenleme, daha akıllı ücretsiz lisans temizliği
- **Koleksiyonları düzenle (isteğe bağlı):** Ayarlar'daki yeni düğme, işaretlediğin kurallara göre ek Steam koleksiyonları oluşturur: mağazadaki ana tür, oynama süresi (hiç / 1 saatten az / 1–10 saat / 10 saatten fazla), bu bilgisayarda kurulu, ücretsiz lisanslar / uygulamalar ve %100 başarım. Varsayılan olarak hiçbir şey olmaz. Kendi koleksiyonlarına ve sıralamana asla dokunulmaz: uygulama yalnızca kendi oluşturduğu koleksiyonları (ad önekiyle işaretli) yazar ve siler. Steam kapalı olmalı, her yazmadan önce yedek alınır ve *Yedeği geri yükle* onu geri koyar.
- **Ücretsiz lisans temizliği paketin içinde ne olduğunu bilir:** Steam mağazasından okunan ve 30 gün önbelleğe alınan yeni *Tür* (oyun, demo, DLC, yazılım, diğer) ve *Başarımlar* sütunları, ayrıca tür filtresi, ör. yalnızca *Demo*.
- **Başarımlı oyunlar korunur:** *Başarımlı oyunları koru* varsayılan olarak açık. Bu lisanslar gri görünür, seçilemez ve silmede atlanır: başarımlı ücretsiz oyunlar kalır, demolar gidebilir.
- **Testler:** 12 yeni test (`test_collections_tidy.py, test_license_cleanup.py`), toplam 371.

## [0.7.9] – 2026-12-19

### Düzeltildi – Çalışan oyunların saatleri fazla gösteriliyordu
- **Çalışan oyunların saatleri:** bir oyun idle edilirken genel bakış tüm çalışma süresini Steam'in sayısının üstüne ekliyordu. Ancak kütüphane birkaç dakikada bir yenileniyor ve Steam'in sayısı oturumun bir kısmını zaten içeriyor – oturum iki kez sayılıyordu. Bir oyun örneğin 30,8 / 26 sa gösterirken gerçekte 25,9 saatti ve hedefte durma çalışmıyor gibi görünüyordu. Durmanın kendisi hep doğruydu (her oyun yalnızca hedef + 6 dk'ya kadar çalışır). Artık liste *başlangıçtaki saat + geçen süre* gösteriyor (Steam'in sayısı yalnızca daha yüksekse kazanır).
- **Testler:** 3 yeni test (`test_live_hours.py`), toplam 348.

## [0.7.8] – 2026-12-19

### Eklendi – Kayıt dosyası yöneticisi
- **Oyun kayıtları:** Ayarlar'daki yeni düğme, bu bilgisayarda Steam Cloud kaydı olan her oyunu listeler (dosyalar, boyut, son değişiklik). Seçilen ya da tüm oyunları istediğin bir klasöre ZIP dosyası olarak yedekle, oyun başına en yeni N tanesini sakla ve istediğin yedeği geri yükle. Başka bir bilgisayara taşımak için klasörü kopyala, orada seç ve geri yükle. İki uygulama da aynı ZIP biçimini kullanır.
- **Güvenli geri yükleme:** her geri yüklemeden önce mevcut dosyalar yedeklenir (bu güvenlik kopyaları asla silinmez), yedekte olmayan dosyalara dokunulmaz, ZIP içindeki güvensiz yollar reddedilir ve Steam hâlâ açıksa uygulama uyarır.
- **Düzeltildi:** veri klasörünün yanındaki *Aç* düğmesi v0.7.6'dan beri disk alanı düğmesinin metnini gösteriyordu.
- **Testler:** 12 yeni test (`test_savegames.py`), toplam 345.

## [0.7.7] – 2026-12-19

### Güvenlik – Şifreli telefon kumandası
- **PC'nin kendi sertifikasıyla HTTPS:** telefon kumandası artık şifreli (TLS) çalışıyor. Program ilk açılışta kendi sertifikasını oluşturur; iki program da aynısını kullanır (`config.json` yanında `remote_tls_cert.pem`).
- **Pinning:** QR kod sertifikanın parmak izini taşır. Uygulama yalnızca o sertifikayı kabul eder; aynı Wi-Fi'deki kimse dinleyemez veya PC'niz gibi davranamaz. *Ayarlar → Telefon kumandası* parmak izini gösterir.
- **Yeni sertifika – siz seçin:** *asla*, *her açılışta* (varsayılan) veya *her X günde/haftada*. Eşleşmiş telefonlar yenisini QR koddaki bir sırla güvenceye alınmış olarak kendiliğinden devralır – yeniden taramaya gerek yok.
- **Tarayıcı:** web kumandası her sertifika için bir kez uyarır (kendinden imzalı); bu beklenen bir durum. Şifreleme kapatılabilir.
- **Testler:** 11 yeni test, toplam 344.

## [0.7.6] – 2026-12-19

### Eklendi – Disk alanı ve kurulumlar
- **Disk alanı ve kurulumlar:** Ayarlar'daki yeni düğme her Steam kütüphane klasörünü (boş alan ve doluluk çubuğu), boyuta göre her kurulu oyunu son oynanma tarihiyle ve *Klasörü aç* ile *Steam'de kaldır* düğmeleriyle gösteren bir pencere açar (kaldırmayı Steam yapar).
- **Artıklar:** artık kurulu olmayan oyunların gölgelendirici önbelleği ve Atölye dosyaları, ayrıca yarım kalan indirmeler ve geçici klasörler, boyutlarıyla. Seçilen artıklar yalnızca geri dönüşüm kutusuna gider (Windows, macOS, Linux) – asla kalıcı silinmez ve asla bir oyun klasörü değildir.
- **Testler:** 7 yeni test (`test_storage.py`), toplam 333.

## [0.7.5] – 2026-12-19

### Eklendi – İstek listesi ve indirim alarmı
- **İstek listesi:** Free Packages sekmesindeki yeni *İstek listesi …* düğmesi Steam istek listenizi bugünkü fiyatlar, indirimler ve her indirimin bitiş zamanıyla gösterir – en büyük indirim önce. Çift tıklama mağaza sayfasını açar.
- **İndirim alarmı:** en düşük indirimi (varsayılan %50) ve/veya bir fiyat sınırını ve kontrol sıklığını (saat, 0 = kapalı) ayarlayın. Yeni indirimler her fiyat için bir kez günlüğe yazılır; indirim bitince oyun unutulur, böylece bir sonraki yeniden bildirilir (`wishlist_alerts.json`). Free Packages girişi olmadan çalışır – liste herkese açık olmalı ya da bir Web API anahtarı girilmeli.
- **Testler:** 8 yeni test (`test_wishlist.py`), toplam 326.

## [0.7.4] – 2026-12-19

### Eklendi – Çok sayıda Steam anahtarını tek seferde etkinleştirme
- **Anahtar etkinleştir:** Free Packages sekmesindeki yeni *Anahtar etkinleştir …* düğmesi bir pencere açar. Herhangi bir metni yapıştırın (e-posta, paket sayfası, liste) – uygulama içindeki her Steam anahtarını bulur ve Free Packages girişiyle birkaç saniye arayla hesabınızda tek tek etkinleştirir.
- Her anahtar sonucunu gösterir (etkinleştirildi, zaten sahip, geçersiz, zaten kullanılmış, ana oyun eksik, bölge kilitli …). Steam'in saatlik sınırına ulaşılınca uygulama durur, kalanlar *bekliyor* olarak kalır. Geçmiş dosyası `keys_redeemed.json` anahtarları yalnızca kısaltılmış saklar (`ABCDE-*****-*****`).
- **Testler:** 8 yeni test (`test_key_redeem.py`), toplam 318.

## [0.7.3] – 2026-12-19

### Eklendi – Steam'in kendi steamclient64.dll'i
- **Steam'in kendi kütüphanesi:** uygulama artık bir oyunun `steam_api64.dll` dosyasının yanı sıra Steam istemcisinin kendi `steamclient64.dll` dosyası üzerinden de Steam ile konuşabiliyor (Steam Achievement Manager gibi). Her zaman Steam sürümünle uyumludur ve hiç kurulu oyun gerektirmez.
- *Otomatik* (varsayılan) bir oyunun `steam_api64.dll` dosyasını kullanmaya devam eder, yalnızca hiçbiri bulunamazsa Steam'in kendi kütüphanesine geçer. *Her zaman Steam'inki* (Ayarlar) onu her seferinde kullanır.
- **Testler:** 8 yeni test (`test_steamclient.py`), toplam 310.

## [0.7.2] – 2026-12-19

### Eklendi – Kendin oynarken duraklat
- **Kendin oynarken duraklat:** Uygulama her 10 saniyede bir hangi Steam uygulamalarının çalıştığına bakar (Windows kayıt defteri, Linux'ta registry.vdf). Uygulamanın başlatmadığı bir oyun çalışıyorsa Oynama süresi, Başarımlar ve kart kasma duraklar – oyunları durur, yarıda kalanlar geçen süreyle birlikte kuyruğun başına döner.
- Oyununu kapattıktan yaklaşık 20 saniye sonra her şey kendiliğinden devam eder. Hep çalışan araçlar (Wallpaper Engine, SteamVR, yeniden dağıtılabilirler, Linux çalışma ortamları) sayılmaz; başka AppID'leri *Oynamak sayılmaz* alanına ekle. Varsayılan olarak açık, Ayarlar'dan kapatılabilir.
- **Testler:** 8 yeni test (`test_play_detect.py`), toplam 302.

## [0.7.1] – 2026-12-19

### Eklendi – Koleksiyon kartı kasma
- **Koleksiyon kartı kasma:** Oynama süresi görünümündeki yeni *Koleksiyon kartları* düğmesi steamcommunity.com'daki rozet sayfanı (Free Packages sekmesindeki girişle) okur ve hâlâ kart düşecek her oyunu listeler; en az kartı kalanlar önce.
- *Kasmayı başlat* bu oyunlardan aynı anda en fazla N tanesini çalıştırır (varsayılan 4), rozet sayfasını birkaç dakikada bir yeniden okur (varsayılan 20), kartı kalmayan oyunları durdurup sıradakileri başlatır ve hiç kart kalmayana kadar sürer. Hariç tutulan oyunlar atlanır; kasma Steam'in 32 oyun sınırını diğer modlarla paylaşır.
- **Testler:** 10 yeni test (`test_card_farming.py`), toplam 294.

## [0.7.0] – 2026-12-19

### Eklendi – Ücretsiz lisansları temizle
- **Ücretsiz lisansları temizle:** Free Packages sekmesindeki yeni *Ücretsiz lisansları temizle …* düğmesi, Steam'in kaldırmana izin verdiği ücretsiz lisansları – Steam › Hesap › Lisanslar ile aynı liste – arama ve *yalnızca bu uygulamanın aldıkları* filtresiyle listeler.
- Satırları seç, onayla; kısa aralıklarla tek tek kaldırılırlar. Hiçbir şey kendiliğinden kaldırılmaz. Kaldırılan paketleri ne Free Packages ne de bekçi yeniden alır; bir paketi geri almak yalnızca hâlâ ücretsizken mümkündür.
- **Testler:** 6 yeni test (`test_license_cleanup.py`), toplam 289.

## [0.6.9] – 2026-12-19

### Eklendi – Süreli ücretsiz kampanyalar için bekçi
- **Bekçi:** Free Packages sekmesindeki yeni bir satır, birkaç saatte bir (ne sıklıkla olacağını sen seçersin, 0 = kapalı) Steam Store'a hangi ücretli oyunların şu anda %100 indirimde – sonsuza dek ücretsiz – olduğunu sorar ve uygulama açıkken yenilerini kendiliğinden alır. Free-to-play oyunlar dışarıda kalır.
- Etkinleştirme sınırına uyar, zaten sahip olduğun, aldığın veya atladığın oyunları atlar ve otomatik alma kapalıysa ya da giriş yapmadıysan yalnızca bulduklarını bildirir. *Şimdi kontrol et* onu hemen çalıştırır; satır bir sonraki ve son kontrolü gösterir. Varsayılan olarak kapalı; iki uygulama da free_watch.json dosyasını paylaşır.
- **Testler:** 7 yeni test (`test_free_watch.py`), toplam 283.

## [0.6.8] – 2026-12-19

### Eklendi – Başarımları doğal açma
- **Doğal aç:** ayarlardaki yeni bir anahtar önce en yaygın başarımları açar – dünyada kaç oyuncunun sahip olduğuna göre sıralanır – böylece profilin oyunun iç sırasıyla değil, gerçek bir oyuncununki gibi dolar.
- **Rastgele aralar:** *Gecikme*nin yanında artık bir *en fazla* alanı var. Gecikmeden büyükse, iki başarım arasındaki her ara bu ikisi arasında rastgele bir süre olur (ör. 5–30 dakika). Önizleme ve onay bunu belirtir. İkisi de varsayılan olarak kapalı; eski davranış aynı kalır.
- **Testler:** 4 yeni test (`test_natural_unlock.py`), toplam 276.

## [0.6.7] – 2026-12-19

### Eklendi – Oyun başına başarım görünümü (tek tek başarımları açma veya yeniden kilitleme)
- **Bir oyuna sağ tık → Başarımları göster:** bir pencere o oyunun tüm başarımlarını durumu, açıklaması, açtığın tarih ve dünyada kaç oyuncunun ona sahip olduğuyla listeler. Arama ve *Tümü / Açık / Kilitli* filtresi dahil. Metinler Steam istemcinin dilinde gelir.
- **Tam olarak seçtiğini aç veya yeniden kilitle** – onayla, hemen Steam'e kaydedilir. Yeniden kilitlemek (Steam Achievement Manager gibi) açma tarihini de siler. Korumalı 🔒 başarımlar (yalnızca oyunun sunucusu değiştirebilir) atlanır. Otomatik çalıştırmalar başarımlara hâlâ asla kendiliğinden dokunmaz.
- **Nasıl çalışır:** worker'ın iki yeni modu var: `--list-achievements` ve başarım adlarıyla `--unlock` / `--lock`; okurken veya kaydederken Steam oyunu birkaç saniye çalışıyor gösterir.
- **Testler:** 8 yeni test (`test_achievement_view.py`), toplam 272.

## [0.6.6] – 2026-12-19

### Eklendi – Free Packages: yalnızca ücretsiz kampanyalar, demolar gerçekten kapalı
- **Yalnızca ücretsiz kampanyalar (−100 %):** yeni bir filtre zaten her zaman ücretsiz olan oyunları (free to play) dışarıda bırakır ve yalnızca süreli ücretsiz kampanyaları tutar – etkinleştirdikten sonra sonsuza kadar sende kalanları. Uygulama etkinleştirmeden hemen önce Steam Store'a sorar (yanıtlar bir hafta `appdetails_cache.json` içinde saklanır).
- **Demolar gerçekten kapalı:** *Demolar* kapalıyken Steam aramasından sızan demolar artık mağaza verilerinden tanınıp onlar da dışarıda bırakılır. İki filtre de yalnızca paketleri gizler, hiçbir şeyi atlanmış olarak kaydetmez; kapatınca her şey geri gelir.
- **Testler:** 5 yeni test (`test_cost_filter.py`), toplam 264.

## [0.6.4] – 2026-12-19

### Güvenlik – Steam oturum çerezleri Windows Kimlik Bilgileri Yöneticisi'nde
- **Artık düz metin çerez yok:** Windows'ta Free Packages için iki Steam çerezi (`sessionid`, `steamLoginSecure`) artık Windows Kimlik Bilgileri Yöneticisi'nde (*Denetim Masası › Kimlik Bilgileri Yöneticisi › Windows Kimlik Bilgileri*, kayıt `SteamIdleAutomation/FreePackagesCookies`) Windows oturumunla şifrelenmiş olarak durur. `config.json` yalnızca boş alanlar tutar; kopyalanan veya eşitlenen bir veri klasörü artık Steam oturumunu taşımaz.
- **Otomatik taşınır:** eski bir sürümün `config.json` içinde bıraktığı çerezler bir sonraki açılışta oraya taşınır ve dosyadan silinir. İki program aynı kaydı paylaşır, bir kez giriş yapmak yeter. *Çerezleri kaydet* kapatılınca kayıt silinir. macOS ve Linux şimdilik eskisi gibi çalışır.
- **Testler:** 7 yeni test (`test_credstore.py`), toplam 259.

## [0.6.3] – 2026-12-19

### Eklendi – Korumalı başarımlar ve iade koruması
- **Korumalı başarımlar atlanır:** bazı başarımları yalnızca oyunun kendi sunucusu verebilir (Steam Achievement Manager bunlara *korumalı* der). Uygulama bunları Steam'in yerel önbelleğinden (`appcache/stats/UserGameStatsSchema_<AppID>.bin`) okur, artık açmaya çalışmaz ve yalnızca korumalılar kaldığında oyunu bitmiş sayar. Liste bunları `🔒 n` olarak gösterir.
- **İade koruması:** Steam, satın alımdan sonraki 14 gün içinde ve 2 saatten az oynanmış bir oyunu iade eder. Uygulamanın ilk kez gördüğü oyunlara artık 14 gün geçene veya 2 saate ulaşılana kadar dokunulmaz; böylece idle asla iade hakkını yemez. Uygulama her oyunu ilk ne zaman gördüğünü hatırlar (`first_seen.json`, iki program için ortak); en ilk açılışta her oyun eski sayılır, yani hiçbir şey bekletilmez. Ücretsiz lisanslar sayılmaz ve bir oyunu elle başlatmak hâlâ çalışır. Ayar: *İade koruması* (açık), gün ve saat ayarlanabilir.
- **Testler:** 8 yeni test (`test_refund_protected.py`), toplam 252.

## [0.6.2] – 2026-12-19

### Eklendi – Free Packages: etkinleştirmeden önce denetim
- **Sahip olunanlar doğrudan Steam hesabından:** Steam'e tek bir istek (`/dynamicstore/userdata`) sahip olduğun tüm uygulamaları ve paketleri, ayrıca istek ve yok sayma listeni getirir. Zaten sahip olduğun şeyler artık denenmez. Ayar: *Steam hesabından sahiplik* (açık).
- **Ön denetim:** etkinleştirmeden önce uygulama Steam Store'a paketin, ana oyununa sahip olmadığın bir DLC ya da müzik mi olduğunu veya hesabın için mağaza sayfası olup olmadığını (bölge kilidi, kaldırılmış) sorar. Bunlar hemen atlanır ve nedeniyle kaydedilir; böylece 90 dakikadaki ~30 etkinleştirmeden hiçbirini harcamaz. Yanıtlar bir hafta saklanır (`appdetails_cache.json`). Ayar: *Ön denetim* (açık).
- **Yeni filtreler:** *Yok sayılan oyunları dışarıda bırak* (açık) ve *Yalnızca istek listesi* (kapalı). Yalnızca paketleri gizler, hiçbir şeyi atlandı olarak kaydetmez; kapatınca hepsi geri gelir.
- **Testler:** 9 yeni test (`test_store_userdata.py`), toplam 244.

## [0.6.1] – 2026-12-19

### Eklendi – Linux ve macOS için taşınabilir sürümler
- **Linux AppImage:** her sürümde artık `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` ve `…-linux-arm64-Portable.AppImage` var – tek dosya, `chmod +x`, çift tık. Hiçbir şey kurulmaz; `.tar.gz` ve `.deb` eskisi gibi kalır.
- **macOS taşınabilir ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip`, `.dmg` ile aynı ad hoc imzalı `SteamIdleAutomation.app`'i ve kısa bir *First Launch* notunu içerir. Açın, istediğiniz yere koyun, başlatın (ilk sefer: sağ tık → *Aç*).
- **AppImage'ın yanında veri klasörü:** AppImage her başlangıçta değişen geçici bir klasörden çalışır. Program artık `.AppImage` dosyasının bulunduğu klasörü kendi klasörü sayar; böylece *Veri klasörü → Programın yanında* ve yanına konan bir `libsteam_api.so` çalışır.
- **Her pull request'te kontrol:** yeni bir kontrol AppImage'ı (x86_64 + ARM64) ve macOS ZIP'ini derleyip test eder. 4 yeni test (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Düzeltildi – Free Packages: Steam'in gerçek sınırı ve anlaşılır hata mesajları
- **Artık yeniden giriş döngüsü yok:** Steam'den gelen HTTP 403 artık *bu paket hesabın için engelli* (bölge kilidi veya kaldırılmış) anlamına geliyor, *oturum kapandı* değil. Önceden böyle tek bir paket (ör. SubID 105502) uygulamanın girişi binlerce kez yenilemesine yol açıyordu. Ayrıca bir acil fren, 10 dakika içinde 3 oturum yenilemesinden sonra işlem hattını durdurur.
- **Steam'in gerçek sınırı:** saatte 50 değil, 90 dakikada yaklaşık 30 ücretsiz lisans. Uygulama kendi etkinleştirmelerini sayar (iki program için ortak) ve Steam reddetmeden önce kendiliğinden duraklar. Ayarlar: *Steam sınırı: azami etkinleştirme* ve *başına (dk)*, 0 = kapalı, serbestçe ayarlanabilir. Yeni kurulumlar 30 / 90 ile başlar; mevcut kurulumlar sen değiştirene kadar 50 / 60'ı korur.
- **Steam'in 84 sonuç kodunun tamamı:** her yanıt önce numarasına göre sınıflandırılır (sahip olunan, sınır, ana oyun eksik, mevcut değil, geçici, hesap) ve Not sütunu Steam'in mesajını uygulama dilinde gösterir – Steam bir hata sayfası gönderirse kelimesi kelimesine. Ana oyun gerektiren veya bölge kilitli paketler yeniden denenmek yerine hemen atlanır.
- **Daha küçük günlük:** 10 MB'ı geçince günlük dosyası `.1` olarak yeniden adlandırılır (en fazla 3 eski dosya tutulur).
- **Günlük sınırları size kalmış (Günlük sekmesi):** günlüğü istediğiniz boyutta ya da hiç bölmeyin, istediğiniz kadar eski parça saklayın (0 = hepsi, en eskisi önce silinir). Bir ipucu, bölme olmadan hiçbir şeyin otomatik silinmediğini ve yalnızca "Dosyayı temizle"nin yer açtığını açıklar. "Dosyayı temizle" artık eski parçaları da siler; günlük düzeyi Ayarlar'dan Günlük sekmesine taşındı.
- **Testler:** 21 yeni test (`test_claim_limits.py`), toplam 231.

## [0.5.9] – 2026-12-18

### Eklendi – her sütunda bir arama kutusu
- **Sütuna göre arama:** her tabloda artık sütun başlıklarının hemen yanında bir sıra arama kutusu var – *Ad*, *AppID*, *Oynama süresi*, *Durum* … içine yazın, yalnızca eşleşen satırlar kalır. Birden çok kutu birlikte çalışır.
- **Küçük arama dili:** düz metin (büyük/küçük harf ve kelime sırası önemsiz), `!demo` eşleşmeleri gizler, `>20`, `<5`, `>=`, `<=`, `=` ve `5..10` hücredeki ilk sayıyı karşılaştırır (saat, %, başarımlar), `a | b` ikisinden birini bulur. *Esc* kutuyu boşaltır; etkin kutular vurgulanır.
- **Nerede:** kütüphane tablosu (⏱ Oynama süresi / 🏆 Başarımlar) ve 🎁 Free Packages tablosu. Filtre etkinken çalışan oyunlar güncellenmeye devam eder; *#* sütunu tam listedeki sırayı korur.
- **Testler:** 10 yeni test (`test_column_filter.py`), toplam 209.

## [0.5.8] – 2026-12-18

### Eklendi – Windows için birleşik Setup
- **İki program için tek Setup:** yeni `SteamIdleAutomation-v…-Combo-Setup.exe`, Python/Tkinter ve Flutter/Dart'ı tek seferde kurar. Her program kendi adını, klasörünü, Başlat menüsü girdisini, kaldırıcısını ve güncelleme denetimini korur – birleşik Setup yalnızca iki normal Setup'ı sessizce art arda çalıştırır.
- **Aynı zamanda güncelleyici:** yeniden çalıştırıldığında kurulu programları mevcut klasörlerinde ve aynı kullanıcı(lar) için günceller. *Hazır* sayfası ne olacağını gösterir, örn. *güncelleme 0.5.7 → 0.5.8* veya *yeni kurulum*.
- **Seçim:** ikisi de işaretli; istemediğinin işaretini kaldır. Masaüstü simgeleri ve *Kurulumdan sonra başlat* isteğe bağlıdır.
- **Her Setup aynı zamanda güncelleyicidir:** Python/Tkinter ve Flutter/Dart Setup'ları artık mevcut bir kurulumu tanır ve yalnızca gerekeni sorar – lisans, klasör, Başlat menüsü veya görev sayfaları yok. Klasörü, kısayolları ve kurulum kipini korur, çalışan programı kapatır ve yerinde güncellemeden önce *Güncelleme 0.5.7 → 0.5.8* gösterir. Ayarlar ve ilerleme kalır.
- **Her pull request'te denetlenir:** bir Windows testi birleşik Setup'ı yer tutucu Setup'larla derler, iki kez çalıştırır (kurulum, güncelleme) ve iki klasörde iki ayrı programı denetler.

## [0.5.7] – 2026-12-18

### Eklendi – Telefondan uzaktan kumanda
- **Telefondan kontrol:** *Ayarlar → Telefondan uzaktan kumanda*. Aç, QR kodunu tara; telefonun tarayıcısı genel bakışı gösterir: ilerleme, kalan süre, çalışan oyunlar ve ⏱ Oyun süresi, 🏆 Başarımlar ve 🎁 Free Packages için başlat/durdur.
- **Ana ekranda uygulama gibi:** iPhone *Paylaş → Ana Ekrana Ekle*, Android *Uygulamayı yükle*. Koyu Steam görünümü, İngilizce ve Almanca.
- **Listeler ve tek oyunlar:** arama ve filtrelerle Oyun süresi, Başarımlar ve Free Packages; tek dokunuşla bir oyunu başlat veya durdur; paralel oyun sayısını değiştir; günlüğü oku.
- **Bildirimler:** çalışma başladı, bitti veya durdu, oyun hedefe ulaştı, paketler eklendi.
- **Güvenli:** varsayılan olarak kapalı. Her istek 8 karakterli kodu ister; 10 yanlış kod adresi bir dakika kilitler; *Yeni kod* tüm telefonların bağlantısını keser. Başarımlar yalnızca telefonda onaydan sonra başlar. Dışarıda: Tailscale.
- **İki program için tek kumanda:** Python/Tkinter ve Flutter/Dart aynı sayfayı ve aynı API'yi sunar.
- **Yerel uygulamaya hazır:** yetenek listesi, anlık bildirimler için olay akışı ve bir uygulamanın okuyabileceği QR biçimiyle belgelenmiş, sürümlü API (`docs/REMOTE_API.md`).
- **Testler:** 13 yeni test (`test_remote_server.py`), toplam 191.

## [0.5.6] – 2026-12-18

### Düzeltildi – Başlatma sırasında tek liste ve başarımlar için sekmeler
- **Başlangıçta gizli oyun yok:** hedef oynama süresiyle neyin bittiğine yalnızca Steam'in gerçek saatleri karar verir. Önceki bir çalıştırmadan `done.json` içindeki oyunlar açık görünüyor ama başlangıçta sessizce atlanıyordu (ör. 26 saatin 25,x saatinde 30 oyun).
- **Tek liste, yukarıdan aşağıya:** ⏱ Oynama süresinde çalışan, bekleyen ve açık oyunlar seçilen sırada tek bir listeyi paylaşır. Çalışan oyun artık üstteki bir bloğa atlamaz; saatlerinin koyduğu yerde durur ve canlı olarak yükselir.
- **Başarım sekmeleri:** tablonun üstünde *Tümü / Açık / Bitti / Kontrol edildi – korumalı / Atlandı*, Free Packages'taki gibi. Ayrı *Listeyi göster* penceresinin yerini alır.
- **Free Packages:** *Atlandı* bağlantısı ayrı bir pencere yerine *Atlandı* sekmesini açar; *Reddedilenleri yeniden dene* sekmelerin yanındadır.
- **Testler:** toplam 178.

## [0.5.5] – 2026-12-18

### Eklendi ve düzeltildi – Oyun süresi sırası ve hedefte güvenilir duruş
- **⏱ Oyun süresi için sıra:** tablonun üstünde yeni *Sıra* alanı: *en az kalan süre önce* (varsayılan – hedefe en yakın oyunlar önce başlar), *en çok kalan süre önce*, *ad A → Z / Z → A* ve *rastgele* (*Yeniden karıştır* ile). Tabloyu ve başlatma kuyruğunu aynı şekilde sıralar ve `playtime_order` olarak kaydedilir.
- **Bekleyen oyunlar gerçek başlatma sırasında:** tablo onları ada göre listeliyordu, bu yüzden sıradaki oyunlar rastgele görünüyordu. Başlayacak bir sonraki oyun artık hep en üstte.
- **Yeni oyunlar sırayı korur:** otomatik yenilemenin bulduğu oyunlar sona eklenmek yerine seçilen sıraya yerleşir.
- **Asla hedefin ötesine geçmez:** bekleyen oyunlar her yenilemede güncel oyun süresini alır; başka yerde süre kazanan bir oyun artık eski, fazla uzun kalan süresiyle yeniden başlamaz. Hedefe zaten ulaşmış oyunlar çıkarılır ve hiç başlatılmaz.
- **Testler:** 12 yeni test (`test_playtime_order.py`), toplam 175.

## [0.5.4] – 2026-12-18

### Düzeltildi – tüm kütüphane yeniden bulunuyor (~600 yerine 1.500+ oyun)
- **Yeni Steam önbellek biçimi:** güncel Steam istemcileri yerel uygulama listesini artık tek bir dosyada (`appcache/appinfo.vdf`) değil, 256 küçük dosyada (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`) tutuyor. Uygulama bu biçimi tanımıyordu, hiç yerel oyun bulamıyor ve yalnızca Steam Web API'nin döndürdüklerini (yaklaşık 600 satın alınmış ve oynanmış oyun) gösteriyordu. Ücretsiz lisanslar, hiç oynanmamış free-to-play oyunlar, araçlar ve yerel Steam istemcisindeki yazılımlar geri geldi.
- Tek dosyalı eski Steam istemcileri çalışmaya devam ediyor.
- **Testler:** 2 yeni test, toplam 163.

## [0.5.3] – 2026-12-18

### Eklendi – kendi adı, değişiklik günlüğü ve güncelleme denetimi olan bağımsız program
- **Her yerde net ad:** pencere başlığı, Windows *Uygulamalar ve özellikler*, Başlat menüsü ve masaüstü kısayolu artık *Steam Idle Automation v0.5.3 (Python/Tkinter)* gösterir. Eski "(Python)" kısayolları güncellemede değiştirilir.
- **Kendi günlüğü:** bu dosya. Flutter/Dart programının kendi günlüğü var (`CHANGELOG-Flutter.md`).
- **Güncelleme denetimi:** uygulama açılışta daha yeni bir sürüm arar ve yalnızca bu programın değişikliklerini gösterir. *Şimdi güncelle* kendi Setup dosyasını indirip başlatır; taşınabilir kopyalar indirme sayfasını açar. Ayarlar: *Açılışta yeni sürüm ara* ve *Güncellemeleri şimdi denetle*.
- **Yeni dosya adları:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testler:** 7 yeni test (`test_updater.py`), toplam 161.

## [0.5.2] – 2026-12-16

### Düzeltildi – temiz Windows paketleri, gerçek başarım sayıları ve doğru sürüm numarası
- **Python ve Flutter artık birbirinin üzerine yazmıyor:** iki Windows yükleyicisi de aynı AppId'yi, klasörü ve kısayol adını kullanıyordu; birini kurmak diğerinin yerini alıyor ve kısayol yanlış uygulamayı açabiliyordu. Python sürümünün artık kendi AppId'si, klasörü ve *Steam Idle Automation (Python)* kısayolu var; Flutter sürümü *Steam Idle Automation (Flutter)* olarak kurulur ve klasöründeki eski Python kalıntılarını siler.
- **Açık dosya adları:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` ve `…-Python-Portable.exe`.
- **Başarım sayıları tüm kütüphane için yüklenir:** Flutter uygulaması Steam'e her oyunu ayrı soruyordu (aynı anda yaklaşık 1.800 istek); Steam çoğunu sınırladı ve bu oyunlar *açık (?)* kaldı. Artık Python uygulaması gibi istek başına 100 oyun soruyor, sınırlanan istekleri bekleyerek tekrarlıyor ve başarımı olmayan oyunları (özel sunucular, araçlar) tanıyor.
- **Her yerde doğru sürüm:** pencere başlığı ve kenar çubuğu sabit *v2.2* / *v2.3* gösteriyordu; sürüm artık tek bir sabitten geliyor.
- **Testler:** 2 yeni Flutter testi (`ach_counts_test.dart`), toplam 43.

## [0.5.0] – 2026-12-15

### Eklendi – Python uygulaması: Free Packages için liste sırası, durum sekmeleri ve tıklanabilir kutucuklar
- **Liste sırası**, Flutter uygulamasıyla aynı 8 seçenekle: başarımlar (en çok/en az önce), ad A–Z / Z–A, AppID (en yeni/en eski önce), durum ve rastgele. Yalnızca zaten yüklenmiş olanı yeniden sıralar – yeni mağaza taraması yok.
- **Durum sekmeleri** Free Packages tablosunun üstünde: *Tümü*, *Açık*, *Eklendi* ve *Atlandı*, her biri sayısıyla.
- **Tıklanabilir kutucuklar:** *Eşleşmeler* hepsini gösterir, *Eklendi* eklenenlere, *Kalan süre* açık olanlara geçer.
- **Ayrı mağaza tarama sırası** (alaka, en yeni, en iyi incelemeler), `free_store_sort_by` olarak kaydedilir. Eski ayarlar otomatik taşınır; böylece iki uygulama da `free_sort_by`'ı aynı şekilde anlar (liste sırası).
- **Kaydetme diğer uygulamanın ayarlarını korur:** Python uygulaması `config.json`'u kaydederken artık yalnızca Flutter uygulamasının bildiği anahtarları silmiyor.
- **Testler:** 8 yeni test (`test_free_view.py`), toplam 154 Python testi.

## [0.4.1] – 2026-12-14

### Düzeltildi
- **Windows 10/11 HiDPI ve Çoklu Monitörde Tam Ekran Kapatma (X) Tıklamasının Arkadaki Pencereyi Kapatması (`src/steam_idle/app.py`):**
  - `tk.Tk()` öncesinde yerel Windows **Per-Monitor V2 DPI Awareness** etkinleştirildi ve pencere/satır yükseklikleri `get_ui_scale()` ile ölçeklendi; böylece sağ üst **X** tıklamasının arkadaki tam ekran pencereyi (örn. tarayıcı) kapatması sorunu giderildi ve 4K ekranlarda keskin görünüm sağlandı.
  - `on_close()` içine yeniden giriş koruması (`_closing`) ve 50 ms gecikmeli `root.destroy()` eklendi.

## [0.4.0] – 2026-12-14

### Eklendi ve İyileştirildi
- **Ücretsiz Paketlerden Oynama Süresi ve Başarımlara Gerçek Zamanlı Aktarım (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - **🎁 Free Packages** iş parçacığı tarafından başarıyla eklenen her paket (sürekli işlem hattı, erken bekleme süresi yoklaması veya sağ tıkla tekli ekleme) **anında gerçek zamanlı (0 ms)** olarak **⏱ Playtime** ve **🏆 Achievements** listelerine, sayaçlarına ve tahmini sürelere (ETA) aktarılır — boşta olsalar bile Steam Web API önbelleğini beklemeden.
  - Çalışan zamanlayıcılar yeni oyunu doğrudan canlı kuyruklara ekler (aktif Başarım sıralamasını koruyarak); **⏸ Standby** modundaki zamanlayıcılar ise yerel Steam istemcisinin lisansı alması için kısa bir 2,5 sn gecikmeden sonra otomatik uyanır.
  - `_merge_live_library()` geciken Steam Web API yanıtlarında yeni eklenen oyunları korur; yalnızca SubID içe aktarmaları arka planda otomatik eşitleme planlar.

## [0.3.9] – 2026-12-14

### Eklendi ve İyileştirildi
- **Odak dışındayken bile koyu kalan Windows 10/11 başlık çubuğu (`src/steam_idle/app.py`):** Ana pencere ve tüm iletişim kutuları için yerel DWM öznitelikleri (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`).
- **Mavi metin vurgusu bırakmayan temiz açılır listeler (`src/steam_idle/app.py`):** `TCombobox` seçim renkleri koyu temaya uyarlandı ve seçim sonrası otomatik temizleme eklendi.
- **Tüm 3 modda sağ tıkla tekil başlatma / ekleme (`app.py`, `scheduler.py`):** **⏱ Oynama süresi**, **🏆 Başarımlar** ve **🎁 Free Packages**.

## [0.3.8] – 2026-12-14

### Eklendi – İlk Kararlı Çapraz Platform Sürümü (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Tam macOS Apple Silicon (ARM64) ve Linux (x86_64 + ARM64) Desteği:**
  - **Çapraz Platform Steamworks Algılama (`steamworks.py`):** `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2, `.app`/`.bundle` içi dahil) ve `libsteam_api.so` (Linux ELF64 `x86_64` & `aarch64`) dosyalarını otomatik bulup doğrular.
  - **Steam Klasörleri, Yapılandırma, Temizlik ve Giriş (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** macOS (`~/Library/Application Support/Steam`) ve Linux (yerel, Flatpak ve Snap) Steam algılama, macOS/Linux Steam yeniden başlatma ve POSIX mini tarayıcı temizliği.
  - **macOS & Linux Arayüz İyileştirmeleri (`virtual_table.py`, `app.py`, `start.sh`):** macOS sağ tık (`<Button-2>` / `Ctrl+Tık`), akıcı trackpad ve X11 kaydırma, PNG pencere simgesi ve `start.sh`.
- **Çoklu Platform Paketleme ve 4 İşletim Sistemli CI:** `.ico`/`.png`/`.icns` üretir ve her sürümde **8 dosya** yayınlar: Windows (`.exe` taşınabilir & kurulum), macOS ARM64 (`.dmg`), Linux x86_64 & ARM64 (`.tar.gz` + `install.sh` ve `.deb`), kaynak ZIP ve GHCR paketi.

## [0.3.7] – 2026-12-14

### Düzeltildi
- **Başarımlar tablosu ve başlangıç kuyruğu artık 1:1 eşleşiyor (Başlat'a basınca liste atlamıyor) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Önceden `achievements_done.json` içinde yer alıp sunucu korumalı/DLC başarımları kalan oyunlar Başlat öncesinde üstte **`○ açık`** görünüyordu ve başlayınca atlandıkları için liste aniden değişiyordu.
  - Bu oyunlar artık gerçek açık oyunların altında kendi **`✔ kontrol edildi (korumalı)`** (`ROW_CHECKED`) durumunu alıyor; tablo ve başlangıç sırası birebir aynı kalıyor.
- **Genel bakış tablosunda sağ tık menüsü (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - **🏆 Başarımlar** sekmesinde kontrol edilmiş/tamamlanmış bir oyuna sağ tıklayarak **↻ Başarımları yeniden kontrol et** seçeneğiyle oyunu canlı kuyruğa geri alabilir, Steam sayfasını açabilir veya AppID kopyalayabilirsiniz.

## [0.3.6] – 2026-12-14

### Eklendi
- **Başarımlar genel bakışı ve açma sırası için yapılandırılabilir sıralama (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - **🏆 Başarımlar** tablosunun hemen üstünde (ve **Ayarlar → Ekstralar** ile senkronize) `config.json` içinde `achievements_order` olarak saklanan **7 sıralama modu**:
    - **📈 İlerleme (%100'e en yakın)** *(varsayılan)*
    - **🏆 En çok başarım önce (yüksek → düşük)**
    - **🏆 En az başarım önce (düşük → yüksek)**
    - **🎯 En çok açık başarım önce**
    - **🔤 Ad (A → Z)** ve **🔤 Ad (Z → A)**
    - **🎲 Rastgele** – yenilemelerde sabit kalır ve özel **🔀 Yeniden karıştır** düğmesi sunar
  - **Canlı kuyruk yeniden sıralama ve tam senkronizasyon:** Sıralamayı değiştirmek tabloyu, kuyruk önizlemesini ve **halihazırda çalışan** başarım kuyruğunu (`Scheduler.reorder_pending`) aktif oyunları kesmeden anında günceller.

## [0.3.5] – 2026-12-14

### Düzeltildi
- **Başarısız rastgele ve bekleme süresi (cooldown) yoklamaları anında orijinal sırasına döner (takılı kalan yeşil satırlar giderildi) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Daha önce `run_deep_sanity_probe()` içindeki rastgele yoklamalar başarısız olduğunda `CLAIM_CLAIMING` durumunda (üstte yeşil olarak sabitlenmiş) kalıyor ve listenin en üstünde birikiyordu.
  - Artık başarısız rastgele yoklamalar (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) ve arka plan cooldown yoklamaları anında `waiting` yayarak her paketi tam olarak orijinal sıralı konumuna (`○ Bekliyor`) geri döndürür.
  - `_upsert_free_row(..., update_state=False)` içindeki iş parçacığı-arayüz yarış durumu giderildi; cooldown sonrası yeniden başlatmada veya durdurmada kalan `CLAIM_CHECKING` / `CLAIM_CLAIMING` durumları otomatik temizlenir.
- **Free Packages tablosunda daha net durum renkleri (`src/steam_idle/app.py`):**
  - **Kehribar (`#f0b429`)** artık devam eden istekleri (`⏳ Kontrol…` / `▶ Ekleniyor…`) gösterirken, **Yeşil (`#a4d007`)** yalnızca **gerçekten eklenen** paketler (`✔ Eklendi`) için kullanılır.

## [0.3.4] – 2026-12-14

### İyileştirildi
- **3+ engelli paket kümelerine karşı tüm katalogdan rastgele doğrulama testi (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Üst üste 3 `HTTP 500` reddinden sonra bekleme süresi başlatmadan önce **tüm listeden en fazla 2 yeni rastgele paket** dener (biri başarılı olursa bekleme olmadığını kanıtlar ve 3× otomatik atlamayı ilerletir); bekleme testleri de rastgele seçilir.

## [0.3.3] – 2026-12-14

### Eklendi
- **Ücretsiz paketleri elle atlamak için sağ tık bağlam menüsü (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`):**
  - **🎁 Free Packages** listesinde herhangi bir satıra sağ tıklayarak **⏭ Paketi atla** (veya geri al), Steam sayfasını aç veya AppID/SubID kopyala; aktif bekleme sırasında bile anında etki eder ve **`X atlandı ↗`** penceresinde **👤 Elle atlandı** olarak görünür.

## [0.3.2] – 2026-12-14

### İyileştirildi
- **Dev listeler için her zaman görünür, daha büyük ve yüksek kontrastlı kaydırma çubukları (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - 25.000–100.000+ satırda bile en az %10 tutamak yüksekliği, ~19 px kalıcı çelik mavisi tasarım, sağ kenardan kırpılmaya karşı koruma ve **📜 Günlük** sekmesinde otomatik gizlenmeyen kalıcı çubuk.

## [0.3.1] – 2026-12-14

### Eklendi
- **3 doğrulanmış reddedilmeden sonra alınamayan ücretsiz paketleri otomatik atlama (`src/steam_idle/freepackages.py`):**
  - Tek bir paket gerçek bekleme süresi dışında 3 kez reddedilirse (sonraki paketin eklenmesiyle doğrulanır, örn. bölge kısıtlaması `HTTP 500`, **Ayarlar → Free Packages** altında ayarlanabilir), otomatik atlanır ve bekleme testleri dönerek takılmayı önler.
- **«Eklendi» altında tıklanabilir «X atlandı ↗» bağlantısı (`src/steam_idle/app.py`):**
  - Atlanan tüm paketleri neden, kategori, arama, çift tıklamayla Steam sayfası ve **↻ Yeniden dene** düğmeleriyle gösterir.

## [0.3.0] – 2026-12-14

### Eklendi
- **Ayarlanabilir sürekli hata ayıklama günlüğü (`src/steam_idle/debug_log.py`):**
  - **Üç günlük seviyesi** (**Ayarlar → Ekstralar** ve doğrudan **📜 Günlük** sekmesi araç çubuğundan seçilebilir): `off` (dosya yok), `important` (varsayılan — önemli olaylar/hatalar) ve `all` (`worker --debug`, HTTP, CDP, 32 slot havuzu ve çökme kancaları dahil tam izleme).
  - **Her yeniden başlatmada boş satırlarla devam eden tek dosya:** Tüm kayıtlar `steam_idle.log` dosyasına üzerine yazmadan sürekli eklenir; her açılışta **3 boş satır** ve oturum başlığı eklenir.
  - **Otomatik gizli bilgi sansürleme** (API anahtarı, `sessionid`, `steamLoginSecure`) ve gelişmiş **📜 Günlük** araç çubuğu (dosyayı/klasörü aç, canlı debug satırlarını göster, boyut bilgisi, temizle).

## [0.2.9] – 2026-12-14

### Düzeltildi
- **Windows 11 Microsoft Edge ile Mini-Tarayıcı çerez yakalama (`src/steam_idle/steam_login.py`):**
  - Edge uyumluluk yeniden başlatıcısının neden olduğu erken iptali (`--edge-skip-compat-layer-relaunch`) düzeltir, pencere durumunu CDP üzerinden izler, `Browser.close` ile temizce kapatır ve `/account/licenses/` yerine Steam ana sayfasına yönlendirir.

## [0.2.8] – 2026-12-14

### Eklendi
- **Yerleşik Steam Mini-Tarayıcı Girişi ve Otomatik 24 Saatlik Oturum Yenileme (`src/steam_idle/steam_login.py`):**
  - **Tek tıkla `🌐 Steam Login` düğmesi** (**🎁 Free Packages** ve **Ayarlar** altında) – artık F12 Geliştirici Araçlarından `sessionid` ve `steamLoginSecure` kopyalamaya gerek yok!
  - İzole profille (`steam_login_profile`) doğrudan `store.steampowered.com/login/` üzerinde sade bir mini tarayıcı (Edge/Chrome/Brave) açar, iki çerezi otomatik yakalayıp doğrular ve pencereyi kapatır.
  - **Otomatik 24 saatlik arka plan yenileme:** “Beni hatırla” işaretliyse süresi dolan çerezler arka planda (`--headless=new`) sessizce yenilenir. Giriş profilini silme düğmesi de eklendi.

## [0.2.7] – 2026-12-14

### Eklendi
- **Tıklamayla satır vurgulama ve çift tıklamayla Steam sayfasını açma (`VirtualTable`):**
  - **🎁 Free Packages**, **⏱ Oynama Süresi** veya **🏆 Başarımlar** listesinde herhangi bir satıra tıklamak tüm satırı (`#2e5c8a`) vurgular ve kaydırma/sıralama sırasında o oyunu takip eder.
  - Çift tıklama (veya `Enter`) ilgili Steam Mağaza sayfasını doğrudan tarayıcıda açar (`/app/<appid>/` veya `/sub/<subid>/`).

### Düzeltildi
- **`.exe` içinde `UnicodeEncodeError: 'charmap'` worker çökmesi (`entry.py` & `worker.py`):** `stdout`/`stderr` için UTF-8 (`errors="replace"`) zorunlu kılındı; Unicode/emoji başarım adları artık hata penceresi açmıyor.
- **Free Packages taramasında %100 katalog kapsamı:** Alaka sıralamasındaki %15–35 sayfa tekrarlarını önlemek için deterministik `Released_DESC` kullanılır ve eski eksik önbellekler otomatik tamamlanır.
- **Gece oturum süresi dolduğunda engellemeyen uyarı ve otomatik `sessionid` yenileme:** Durmadan önce `verify_session()` kontrol edilir ve pencereyi kilitlemeyen satır içi uyarı gösterilir.

## [0.2.6] – 2026-12-14

### Düzeltildi
- **Free Packages taraması artık birkaç bin öğeden sonra durmuyor (`src/steam_idle/freepackages.py`):**
  - **Canlı geri sayımlı `HTTP 429` otomatik devamı:** Önbelleği hemen kaydeder, sayfa hızını uyarlar (`0,4 sn` taban), Steam hız sınırını canlı geri sayımla (`15 sn → 30 sn → 60 sn …`) bekler ve %100’e kadar otomatik devam eder.
  - **`5xx`, `IncompleteRead` ve boş ara sayfa kurtarması:** `http.client.HTTPException` hatalarını yakalar, geçici ağ/JSON hatalarını ve katalog ortasındaki boş sayfaları otomatik yeniden dener.

## [0.2.5] – 2026-12-14

### Eklendi
- **Otomatik Yenileme (Başlangıçta & Çalışırken) + Yeni Oyunlar İçin Bekleme (Standby) Modu:**
  - **Başlangıçta güncel kütüphane:** **⏱ Oynama Süresi** veya **🏆 Başarımlar** altında **▶ Başlat** tıklandığında Steam kütüphanesi (başarım ilerlemesiyle birlikte) her zaman taze olarak yenilenir.
  - **Canlı periyodik yenileme (`auto_refresh_minutes`, varsayılan `3 dk`, `0 = kapalı`):** Çalışırken veya beklemedeyken kütüphane arka planda yenilenir ve yeni eklenen oyunlar anında kuyruğa alınır.
  - **Free Packages anlık uyandırma:** **🎁 Free Packages** yeni oyun eklediğinde otomatik yenileme **🏆 Başarımlar** ve **⏱ Oynama Süresi** modlarını hemen uyandırır.
  - **Bekleme / Duraklatma Modu (`watch_for_new_games`, varsayılan açık):** Açık oyunlar bittiğinde mod **⏸ Standby** durumuna geçer (kehribar rozet + geri sayım) ve manuel **■ Durdur** basılana kadar yeni oyunları bekler. **Yenile** artık çalışma sırasında da kullanılır.

## [0.2.4] – 2026-12-14

### Eklendi
- **Sanallaştırılmış tam katalog tabloları (`src/steam_idle/virtual_table.py`) – TÜM paketler 60 FPS kaydırılabilir:**
  - **🎁 Free Packages:** Eski 450 satırlık görüntüleme sınırı tamamen kaldırıldı. Yüklenen ve içe aktarılan her paket (10.000–66.000+ öğe) artık kaydırılabilir listede – Aktif → tüm Bekleyenler → tüm Eklenen/Atlananlar → tüm Sahip Olunanlar – yeni **`#`** sıra sütunu ve canlı satır aralığı göstergesiyle yer alıyor.
  - **⏱ Oynama Süresi & 🏆 Başarımlar:** Kütüphane genel bakış tablosu da `VirtualTable` ile 10.000+ oyunda dahi akıcı çalışır.
  - **Önbellekli sahiplik kontrolü:** Yerel `packageinfo.vdf` okumaları 30 sn önbelleğe alınarak 66.000+ paketin canlı akışında arayüz donmaları önlenir.

## [0.2.3] – 2026-12-14

### Eklendi
- **3 modun tamamında öğrenen ETA (`eta.py` + `eta_stats.json`):**
  - **⏱ Oyun Süresi:** Başlamadan önce ve canlı çalışırken kalan süre ve bitiş tarih/saati (32 slot havuzu dahil, sonsuz modda `∞`).
  - **🏆 Başarımlar:** Açık başarım sayısı, ayarlanan gecikme ve öğrenilen oyun başına süreyle hesaplanır (`kabaca` → `öğreniyor` → `kesin`).
  - **🎁 Free Packages:** Başlangıçta kaba tahmin, ilk 90 saniye sıçrama koruması ve günler boyunca `eta_stats.json` içine kaydedilen gerçek ritim öğrenmesi + canlı tarama ETA.

## [0.2.2] – 2026-12-13

### Eklendi
- **Ortak 32 slot havuzu (`SteamSlotPool`) ve bağımsız başlat/durdur:** **⏱ Oyun Süresi**, **🏆 Başarımlar** ve **🎁 Free Packages** artık birbirinden tamamen bağımsız başlatılıp durdurulabilir; `32 / 32` dolduğunda gerçek oyunların süre kaydetmeyeceği canlı olarak uyarılır.
- **Tur başına maks. saat `0 = kapalı` ve sonsuz mod (`∞`):** `0` yapıldığında yalnızca hedef süre geçerli olur; ikisi de `0` olursa Durdur'a kadar sonsuz çalışır (uyarı ile).
- **TÜM Free Packages canlı akışı + yerel önbellek (`free_cache.json`):** 250 ve `x/50` sınırı kaldırıldı; tüm paketler canlı sıralanıp Belgeler klasörüne önbelleklenir.

### Değiştirildi
- **Ayarlar → Ekstralar altındaki eski «Başarımları aç» kutucuğu kaldırıldı.**

## [0.2.1] – 2026-12-13

### Eklendi
- **Otomatik Cooldown testi (`free_cooldown_probe_enabled`, varsayılan 60 sn'de bir):**
  - Steam'in kayan 50/saat limiti sırasında reddedilen ilk paketi düzenli olarak test eder; limit erken açılırsa 61 dakika beklemeden hemen devam eder.
- **Cooldown sonrası kayıpsız baştan başlatma:** Cooldown veya ardışık HTTP 500 nedeniyle reddedilen tüm oyunlar korunur ve başarım sayısına göre azalan sırada listenin en başından tekrar denenir.

### Değiştirildi
- **🎁 Free Packages Genel Bakış içine taşındı (`⏱` / `🏆` / `🎁`):** Daha kompakt genel bakış ve arama filtreleri; web oturumu ve işlem hattı ayarları **Ayarlar** sekmesine taşındı.

## [0.2.0] – 2026-12-13

### Eklendi
- **🎁 Ücretsiz Paketler sekmesinde ayrıntılı canlı genel bakış:** neden/ayrıntı gösteren 6 sütunlu renkli canlı tablo, ilerleme çubuğu ve bekleme bandı.
- **`🏆 Önce en çok başarım` sıralaması:** ücretsiz oyunların kesin başarım sayısını alıp azalan sırada ekler.
- **✔ Oturumu test et düğmesi:** `store.steampowered.com/account/licenses/` üzerinden çerezleri doğrular.

### Düzeltildi
- **Gerçek `CookieJar` oturumu:** mağaza sayfalarının atlanmasına yol açan 302 yönlendirme döngüsü düzeltildi.
- **Güvenilir 50/saat bekleme algılama:** HTTP 429, 53/84 kodları ve art arda 3 reddi bekleme olarak algılar ve `claimed_free.json` içine kalıcı olarak gömmez.

## [0.1.9] – 2026-12-13

### Eklendi
- **🎁 Ücretsiz Paketler ve Oto-Boru Hattı sekmesi (tarayıcı sekmesi gibi arka planda duraklamaz):**
  - Hazır ayarlarla ayrıntılı Steam Mağaza araması (**TÜM paketler**, **Demosuz tümü**, **Demosuz + başarımlar**, **Oyunlar + başarımlar**), tür/özellik filtreleri, anahtar kelime ve canlı önizleme.
  - `packageinfo.vdf` üzerinden zaten sahip olunan paketleri otomatik atlayan **SteamDB** (`steamdb.info/freepackages/`) liste/betik içe aktarma.
  - Saatlik **50 paket** sınırına ve otomatik bekleme süresine uyan **1. Ücretsiz paket ekle → 2. Kütüphaneyi yenile → 3. Başarımları aç → 4. Oynama süresi kas** zinciri (çerezler varsayılan olarak yalnızca RAM'de tutulur).

## [0.1.8] – 2026-12-13

### Eklendi
- **Otomatik Steam kalıntı temizliği (`cleanup_steam_leftovers`, varsayılan olarak açık):** yüklü olmayan bir oyun tamamlandıktan sonra boş `steamapps/shadercache/<appid>` klasörünü (0 dosya) ve sahipsiz `HKCU\Software\Valve\Steam\Apps\<appid>` kayıt defteri anahtarını otomatik temizler; kurulu oyunlara asla dokunmaz.
- **Ayarlar altında tek tık bakım düğmeleri:** **🧹 Steam kalıntılarını şimdi temizle** ve **🔄 Steam'i yeniden başlat** (oturumdan çıkmadan temiz yeniden başlatma ile geçici «yüklü» görüntüsünü anında sıfırlar).
- Pano, Ayarlar ve günlükte yüklü olmayan oyunların 0 bayt yer kapladığını ve Steam yeniden başlatıldığında normale döndüğünü açıklayan ipucu.

### Değiştirildi
- Arka plan worker'ları artık `SteamOverlayGameId` ayarlamıyor; böylece Steam Arayüzü gereksiz yere bağlanmıyor.

## [0.1.7] – 2026-12-13

### Eklendi
- **İsteğe bağlı API anahtarı ve SteamID64 (kurulumsuz anında çalışır):**
  - Steam Web API anahtarı girilmediğinde uygulama etkin hesabı `config/loginusers.vdf` (veya `userdata/`) üzerinden otomatik algılar, kütüphaneyi yerel Steam istemcisinden yükler ve `appcache/stats/*.bin` önbelleğindeki başarımları 1 saniyeden kısa sürede okur.
  - API anahtarı girildiğinde tüm cihazlardaki bulut oynama süreleri ve eksiksiz başarım sayıları için **hibrit mod** (Web API + yerel önbellek) etkin kalır.
- Ayarlar'da canlı **Etkin mod** göstergesi, **ℹ️ Artılar ve Eksiler** karşılaştırma penceresi ve `README.md` içinde karşılaştırma tablosu eklendi.

### Değiştirildi
- API anahtarı olmadan ilk açılışta artık zorla Ayarlar sekmesine geçilmiyor – yerel kütüphane hemen yükleniyor.

## [0.1.6] – 2026-12-13

### Eklendi
- Başarımlar modu için oynama süresi sınırından tamamen bağımsız **Aynı anda oyun (1–32)** ayarı (`achievements_max_parallel`, varsayılan: **1**) eklendi.
- Canlı önizleme, onay penceresi ve **Şu an çalışan** kartı artık başarımlar modunun kendi eşzamanlılık sınırını gösteriyor.

## [0.1.5] – 2026-12-13

### Düzeltildi
- **🏆 Başarımlar** görünümündeyken **Başlat (Start)** düğmesine basmak artık oynama süresine dönmek yerine doğrudan başarım modunu başlatır ve düğme etiketi otomatik uyarlanır.
- **Ayarlar → Başarım hızı** altına canlı önizleme eklendi; böylece `Oyun başına en fazla (0 = hepsi)` ve `Bekleme (sn.)` ayarları anında anlaşılır.
- Başarımlar açıkken oynama süresi modu açık başarımı olmayan oyunları atlar ve sunucu korumalı başarımlar tamamlanmayı artık sonsuza dek engellemez.

## [0.1.4] – 2026-12-13

### Eklendi
- Oynama süresi görünümünün yanında tam **Başarımlar genel bakışı** (**⏱ Oynama süresi** | **🏆 Başarımlar** geçişiyle):
  - Kütüphanenizdeki tüm oyunları (çalışanlar, açık başarımı olanlar, %100 tamamlananlar, başarımı olmayanlar, hariç tutulanlar ve filtrelenenler) `açılan / toplam`, ilerleme çubuğu ve durumla listeler.
  - Steam toplu API (`GetTopAchievementsForGames`) ile arka planda yüklenen genel başarım ilerleme çubuğu ve her açılışta canlı güncelleme.
- **Listeyi göster** artık etkin görünüme göre (oynama süresi kuyruğu veya açık başarımı olan oyunlar) uyum sağlar.

### Değiştirildi
- **🏆 Yalnızca başarımlar** modu, halihazırda %100 tamamlanmış (ve 0 başarımlı) oyunları gereksiz işçi başlatmadan otomatik atlar ve görünümü **🏆 Başarımlar** sekmesine geçirir.

## [0.1.3] – 2026-12-13

### Eklendi
- Ayarlanabilir başarım hızı (hem **Yalnızca başarımlar** hem de oynama süresi modu için):
  - **Oyun başına en fazla** (`--achievements-max`, `0 = hepsi`): tek seferde oyun başına kaç başarım açılacağını sınırlar; kilitli başarımı kalan oyunlar `achievements_done.json` içine tamamlandı olarak eklenmez.
  - **Bekleme (sn.)** (`--achievements-delay`, `0 = anında`): her başarım arasında ayarlanan saniye kadar bekler ve ayrı zaman damgaları için her açılışta `StoreStats()` çağırır; Durdur düğmesine anında yanıt verir.
- Ayarlar'da seçilebilir ortak **Veri klasörü** (varsayılan: `Documents\Steam Idle Automation` – Kurulum, Taşınabilir `.exe` ve kaynak kod sürümleri arasında ortak): **Belgeler (ortak)**, **Programın yanında (taşınabilir)**, **AppData** veya **Özel klasör…**, **Gözat** ve **Aç** düğmeleri ile ilk çalıştırmada otomatik veri aktarımı.

### Değiştirildi
- Küçük ekranlarda veya yüksek Windows DPI ölçeklemesinde Kaydet ve Sıfırla düğmelerine her zaman erişilebilmesi için Ayarlar sekmesi artık kaydırılabilir.

## [0.1.2] – 2026-12-13

### Düzeltildi
- Başarımlar artık `SteamAPI_SteamUserStats_v011` veya `SteamUserStats()` dışa aktarmayan SDK 1.35–1.49 `steam_api64.dll` kopyalarıyla da çalışıyor: sarmalayıcı artık DLL dışa aktarımlarından tam ABI sürümünü algılayarak `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` üzerinden `ISteamUserStats` arayüzünü alıyor.
- `load_stats()` artık yalnızca sayıyı değil, kullanıcının gerçek başarım durumunun Steam'den gelmesini bekliyor; gerekirse `StoreStats()` çağrısını bir kez yeniden deniyor ve otomatik DLL aramasında düz API içermeyen çok eski DLL'leri atlıyor.

## [0.1.1] – 2026-12-13

### Düzeltildi
- Windows sürüm iş akışı artık çalıştırılabilir dosya testlerini PowerShell yerine `python packaging/build.py --smoke-test` (`subprocess.run`) ile çalıştırıyor; böylece taşınabilir `.exe` ve `Setup.exe` dosyaları GitHub Releases'a güvenilir biçimde yükleniyor.

## [0.1.0] – 2026-12-13

### Eklendi
- Yerel Steam istemci önbellek okuyucusu (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` ve `userdata/<id>/config/localconfig.vdf`): Steam Web API'nin atladığı ücretsiz lisansları, hiç oynanmamış veya az oynanmış oyunları ve sahip olunan uygulama/araçları gerçek yerel oynama süreleri ve başarım bilgileriyle birlikte bulur.
- Kullanıma hazır Windows çalıştırılabilir dosyaları – Python kurulumu gerektirmez:
  - **Taşınabilir (Portable)** (`SteamIdleAutomation-v0.1.0-portable.exe`): ayarları, ilerlemeyi ve günlüğü hemen yanına kaydeden tek bağımsız `.exe`.
  - **Kurulum (Installer)** (`SteamIdleAutomation-v0.1.0-setup.exe`): Başlat Menüsü kısayolu, isteğe bağlı masaüstü kısayolu, kaldırıcı ve `%APPDATA%\Steam Idle Automation` içinde düzenli veri saklama sunan Inno Setup kurulumu.
- Kurulu Steam oyunlarınızdan otomatik `steam_api64.dll` bulma (başarım destekli modern 64-bit DLL tercih edilir; programın yanına elle koyulan DLL hâlâ önceliklidir).
- Uygulama simgesi (`assets/icon.ico`), yerel derleme betiği (`packaging/build.py`) ve GitHub Actions üzerinde otomatik Windows sürüm derlemeleri.

### Değiştirildi
- Paketlenmiş `.exe` dosyaları arka plan işçilerini `python -m steam_idle.worker` yerine `--worker` ile başlatır.
- Günlükteki kütüphane özeti artık yalnızca kurulu olanları değil, yerel olarak bulunan tüm uygulama ve araçları sayar.

## [0.0.9] – 2026-12-13

### Eklendi
- Daha fazla kaynak: ücretsiz lisanslar (`include_free_sub`), Valve'ın henüz incelemediği oyunlar, herhangi bir Steam kütüphane klasörüne kurulu tüm uygulamalar/araçlar/yazılımlar ve kendi AppID'lerin.
- Genel bakışta filtreler: Oyunlar, Ücretsiz, Uygulamalar ve araçlar, Kendi AppID'ler ve ada göre arama. Yalnızca filtreden geçenler çalıştırılır.
- 🔄 Yeniden yükle düğmesi; kütüphane pencere açılınca otomatik yüklenir.

### Değiştirildi
- Genel bakış her zaman tüm kütüphaneyi gösterir: tür, saat (oynanan / hedef), yüzde olarak ilerleme ve durum (çalışıyor, bekliyor, açık, bitti, hariç, filtrelendi). Çalışanlar en üstte.
- Genel ilerleme çubuğu artık tüm kütüphaneyi kapsar (hariç tutulan ve filtrelenenler sayılmaz).

### Düzeltildi
- Kütüphane yüklenirken çıkan bir hata mesajı gösterilmek yerine pencereyi çökertebiliyordu.

## [0.0.8] – 2026-12-13

### Eklendi
- “🏆 Yalnızca başarımlar” düğmesi: başarımı olan her oyunun tüm başarımlarını oyun süresi biriktirmeden açar. Her oyun yalnızca birkaç saniye açık kalır, aynı anda en fazla ayarlanan sayı kadar. Hariç tutma listesi geçerli kalır; başarımı olmayan oyunlar atlanır.
- Ayrı ilerleme dosyası `achievements_done.json`; bitenler listesi oyun başına açılan başarımları, günlük ise turun toplamını gösterir.
- Worker seçeneği `--achievements-only`.

## [0.0.7] – 2026-12-13

### Değiştirildi
- “Şunun üzerindekileri atla” artık **hedef oyun süresi**: her oyun hedefi biraz geçene kadar çalışır (+6 dakika pay), ör. 12,5 saat oynanmış ve hedef 13 saat → 0,6 saat çalışır. “Oyun başına saat” artık bir tur için üst sınır.
- Kuyruk hedefe en yakın oyunlarla başlar. Liste her oyunun ne kadar çalışacağını gösterir ve kalan süre tahmini her oyunun kendi süresini kullanır.
- Üst sınır nedeniyle yarıda kalan oyun bitti sayılmaz ve sonraki turda devam eder.

## [0.0.6] – 2026-12-13

### Eklendi
- Canlı genel bakış: durum, geçen süre, kalan süre ve ilerleme çubuğuyla çalışan oyunlar tablosu; çalışan, bekleyen, biten ve toplam kalan süre kartları; genel ilerleme çubuğu; “Sıradakiler” ve “Bu turda bitenler” listeleri.
- Sekmeli modern koyu tasarım (Genel bakış, Ayarlar, Günlük).

### Değiştirildi
- Ayarlar gruplandı ve açıklandı; test AppID alanı açıkça yalnızca Test düğmesi için işaretlendi ve genel bakış, Başlat'ın tüm kütüphaneyi otomatik yüklediğini belirtiyor.

## [0.0.5] – 2026-12-13

### Eklendi
- Grafik arayüz (`start.bat`): API anahtarı (gizli), SteamID64, oyun başına saat, aynı anda oyun sayısı, oynama süresi sınırı, hariç tutma listesi, başarımlar ve dil alanları; Test, Listeyi göster, Başlat, Durdur ve Tamamlananları sıfırla düğmeleri; canlı günlük ve durum satırı.
- Oynanmış ücretsiz oyunlar dahil `IPlayerService/GetOwnedGames` ile kütüphane yükleme; yanlış anahtar veya gizli profil için anlaşılır mesajlar.
- Tamamlanan, hariç tutulan ve uzun süre oynanan oyunları atlayan, aynı anda en fazla 32 oyunluk kuyruk; ilerleme `done.json`, ayarlar `config.json` içinde.
- Liste görünümünde tahmini toplam süre.
- Durdur'a basıldığında ve pencere kapatıldığında tüm oyunların düzgünce kapatılması.
- Günlük dosyaları `steam_idle.log` (arayüz) ve `test_worker.log` (test betiği).

## [0.0.4] – 2026-12-13

### Eklendi
- Arka plan işlemi `steam_idle.worker`: `steam_api64.dll` (ctypes) aracılığıyla bir oyunun AppID'si ile Steam'e kaydolur, belirlenen süre çalışır ve düzgünce kapanır.
- Farklı SDK sürümleri için destek (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 ve eski erişim yolu; isteğe bağlı `RequestCurrentStats`).
- Tüm başarımların isteğe bağlı olarak açılması (`--achievements`, varsayılan olarak kapalı).
- Durdurma dosyası, üst işlem izleme veya Ctrl+C ile durdurma.
- `test_worker.bat`: AppID 480 (Spacewar) ile 2 dakikalık çift tıklama testi.
- Taklit Steam kütüphaneleriyle otomatik testler ve bir test iş akışı.

## [0.0.3] – 2026-12-13

### Düzeltildi
- Sürüm iş akışı artık kodu doğrudan git ile alıyor, çünkü `actions/checkout` SHA-256 depolarını desteklemiyor.

## [0.0.2] – 2026-12-13

### Eklendi
- Proje iskeleti: README, MIT lisansı, `.gitignore`, değişiklik günlüğü.
- Otomatik sürüm ve paket iş akışı (GitHub Actions).
- Kurulum kılavuzu ve yol haritası.
- README ve değişiklik günlüğünün 16 dile çevirileri (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Eklendi
- İlk commit: README dosyasıyla birlikte depo.
