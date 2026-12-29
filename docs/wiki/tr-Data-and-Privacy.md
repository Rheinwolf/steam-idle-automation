# Veri ve gizlilik

## Verilerim nerede?

Varsayılan olarak **`Belgeler/Steam Idle Automation`** içinde – tüm sürümler tarafından paylaşılır. *Ayarlar → Veri klasörü* şunlara geçebilir: programın yanı (taşınabilir), sistemin uygulama verisi klasörü veya seçtiğiniz herhangi bir klasör. Mevcut dosyalar kopyalanır, hiçbir şey silinmez.

## Dosyalar

| Dosya | İçerik |
|---|---|
| `config.json` | tüm ayarlar |
| `done.json` / `achievements_done.json` | biten oyunlar (durdurup devam edebilmeniz için) |
| `claimed_free.json` | alınan ve atlanan ücretsiz paketler, aktivasyon sayacı |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Steam mağaza verisi önbellekleri; `free_cache.json` ve `appdetails_cache.json` okunabilir biçimde, satır başına bir kayıt olarak kaydedilir (0.9.5) |
| `steam_catalog.json` (1.1.9) | tüm önbellekler, kendi klasöründe (varsayılan `<veri klasörü>\cache`, ayarlardan değiştirilebilir); 1.1.9'de yeni: `steam_catalog.json` = Steam'deki her uygulama ve başarım sayısı |
| `steam_cache.db` (1.3.1) | tüm önbellekler önbellek klasöründe tek bir SQLite dosyasında (katalog, profil denetimi, Free Packages araması, mağaza ayrıntıları, fiyatlar, etiketler, lisans türleri); yukarıdaki JSON önbellekleri bir kez devralınır ve sonra silinir. *Ayarlar → Önbellek yönetimi*: yenile, sil, JSON olarak dışa aktar, yalnızca bellek |
| `store_pictures.db` (2.1.4) | Oyun resimleri (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Oyun listesi, Steam Ailesi, İstek listesi, Envanter, Pazar fiyatları, Takas botunun stoku, En yeni mod sürümleri |
| `ping_history` / `steam_cache.db` (2.3.3) | Ping geçmişi. Telefon ve PC'nin birbirine yanıt vermesi ne kadar sürdü. Telefon uygulaması gösterir. Yalnızca burada bulunur: "Yenile" bir şey değiştirmez, silmek kalıcıdır. |
| `net_history` / `steam_cache.db` (2.8.5) | İnternet kesintileri: başlangıç, bitiş, süre ve Steam ile karşılaştırmanın sonucu. Yalnızca burada bulunur, bu yüzden silmek kalıcıdır. |
| `store_pictures.db` (1.7.4) | Tüm Steam mağazasının resimleri, yalnızca siz açtıysanız |
| `family.json` (1.6.9) | Steam ailesi: üyeler, paylaşılan oyunlar, son oynananlar |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Değişiklik günlüğü, GitHub'dan yüklenir |
| `steam_packages` / `steam_cache.db` (2.1.9) | Paket kataloğu: Steam'in her paketi: ad, fiyat, içerik, mağaza dışındakiler de. Yenileme fiyatları ve değişiklikleri sorar, hiçbir şeyi silmez. |
| `price_history` / `steam_cache.db` (2.3.8) | Fiyat geçmişleri: eşyaların eskiden kaç para olduğu ve envanterinin değeri. Yenile onları eski olarak işaretler, bir sonraki bakışta Steam'e yeniden sorulur; hiçbir şey kaybolmaz. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Envanterin geçmişi: Her eşyadan ne zaman kaç tane olduğu, fiyatlarıyla. Yalnızca burada var: “Yenile” hiçbir şeyi değiştirmez, silme ise kalıcıdır. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam pazarı: Steam pazarının her eşyası, fiyatı ve teklifleriyle. Yenile pazarı baştan dolaşır ve hiçbir şey silmez. |
| `market_history.db` (2.4.4) | Pazarın fiyat geçmişleri: Steam pazarındaki her eşyanın eskiden ne kadar tuttuğu, ayrı bir dosyada (market_history.db). Yenilemek eksikleri yüklemeye devam eder. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Arkadaş listen ve karşılaştırdığın kişilerin kartları. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Arkadaş listen ve arkadaşlarının oyunlarındaki saatleri, Steam'in herkese gösterdiği biçimde. Arkadaşlarının adları ve saatleri bu durumda bu PC'den telefona gider, her zaman şifreli hat üzerinden. Telefon hiçbirini kaydetmez. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Arkadaşlarının oyunlarında kaç başarımı olduğu, Steam'in herkese gösterdiği haliyle. Arkadaşlarının adları ve başarımları bu durumda bu PC'den telefona gider, her zaman şifreli hat üzerinden. Steam ikisini de zaten herkese gösterir, telefon da hiçbirini kaydetmez. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Oyun gecesi için kayıtlı grupların: bir ad ve içindeki arkadaşların SteamID'leri, ayrıca en son kimlerin işaretli olduğu. Mağazanın bir oyun hakkında söyledikleri birkaç saat saklanır. Hepsi bu PC'de kalır. O zaman arkadaşlarının adları ve sahip oldukları oyunlar bu bilgisayardan telefona, her zaman şifreli hattan gider. Steam ikisini de zaten herkese gösterir ve telefon hiçbirini saklamaz. |
| `purchases.json` (3.3.0) | Steam alışverişlerin: gün, ad, fiyat ve işlem numarası, ayrıca bir ad için seçtiğin oyun. Ödeme bilgisi yoktur. Bu PC'de kalır. |
| `card_watch.json` (3.3.1) | Her Steam hesabı için: en son ne zaman bakıldığı, hangi oyunlarda kart kaldığı ve hangilerini elle durdurduğun. Bu PC'de kalır. |
| `wish_prices.json` (3.3.3) | Her Steam hesabı için: istek fiyatların, istek listendeki oyunların en düşük fiyatları ve sana bildirilmiş fırsatlar. Bu PC'de kalır. |
| `steam_level.json` (3.3.5) | Her Steam hesabı için: seviyen, gün gün XP'n ve kaç rozetin olduğu. Bu bilgisayarda kalır. |
| `steam_check.json` (3.3.7) | Steam'e sorulan her sorunun sonucu, yanıtın ne kadar sürdüğü, en son ne zaman yolunda olduğu ve hangi Steam hesabı için olduğu. Yanıtların içeriği asla. Bu bilgisayarda kalır. |
| `shot_guard.json` (3.3.8) | Hangi ekran görüntülerinin hangi adlarla kopyalandığı ve her oyunun klasörü. Resim yoktur. Bu PC'de kalır. |
| `room_guard.json` (3.4.0) | Hangi sürücülerin dolmak üzere olduğu ve ne zaman bildirildiği. Bu bilgisayarda kalır. |
| `play_diary.json` (3.4.1) | Hangi oyunları ne zamandan ne zamana kadar kendin oynadığın. Bu bilgisayarda kalır; kapatmadığın sürece eşleşmiş telefonlar bakabilir. |
| `trophies.json` (3.4.3) | Açılmış başarımların, adları ve nadirlikleriyle; her Steam hesabı için bir liste. Bu bilgisayarda kalır; eşleştirilmiş telefonlar, sen kapatmadıkça buna bakabilir. |
| `shame_pile.json` (3.4.4) | Elle ayarladığın durumlar ve yığının her günkü yüksekliği, her Steam hesabı için ayrı. Bu PC'de kalır; eşleştirilmiş telefonlar, sen kapatmadıkça yığına bakabilir. |
| `gone_games.json` (3.4.7) | Steam mağazasının her oyunun hakkında en son ne dediği, bir oyunun ne zamandan beri olmadığı ve son değişiklikler, Steam hesabı başına. Bu bilgisayarda kalır; kapatmadığın sürece eşleşmiş telefonlar listeye bakabilir. |
| `addons.json` (3.4.9) | Oyunlarının DLC'leri, bilinen son fiyatları, hangilerine sahip olduğun ve hangilerinin yeni olduğu, Steam hesabı başına. Bu PC'de kalır; kapatmadığın sürece eşleşmiş telefonlar listelere bakabilir. |
| `launch_options.json` (3.5.0) | Programın en son okuduğu hâliyle Steam'in başlatma seçenekleri, yazılmayı bekleyenler ve son bir yılın değişiklikleri, Steam hesabı başına. Yanındaki `launch_backups` klasörü, Steam dosyasının her yazmadan önceki kopyalarını tutar. Bir başlatma seçeneğine parola yazdıysan ikisinde de bulunabilir. Bu bilgisayarda kalırlar. |
| `players_now.json` (3.5.2) | Oyunlarının her birini kaç kişinin oynadığı: son sayı, her günün en iyisi, görülen en yüksek sayı ve bunlarla ilgili bildirimler. Steam'e yalnızca bir oyunun numarası sorulur, asla hesabınla değil. |
| `cloud_saves.json` (3.5.3) | Oyunlarından hangilerinin Steam Cloud'da dosyası olduğu, kaç tane ve ne büyüklükte oldukları, hangilerinin ne zaman kopyalandığı. Kopyaların kendisi seçtiğin klasördedir. Program Steam'in kendi sayfasına senin web oturumunla sorar, başka kimse bunu öğrenmez. |
| `jotter.json` (3.5.5) | Her oyun hakkında yazdıkların, puanın, sabitlenip sabitlenmediği ve en son ne zaman değiştirdiğin. Silinen notlardan yalnızca saat kalır, böylece eski bir kopya onları geri getirmez. Bunların hiçbiri Steam'e ya da başka bir yere gitmez. |
| `other_shops.json` (3.5.6) | Diğer mağazaların oyunları, son okunduğu hâliyle: ad, mağaza, yüklü olup olmadığı, oradaki saatlerin ve daha önce bildirilen eşleşmeler. Klasör veya giriş bilgisi yok. Hiçbiri Steam'e, mağazalara veya başka bir yere gitmez. |
| `companions.json` (3.5.8) | Eklediğin programlar: ad, dosya, başlatma seçenekleri, klasör, oyunlar ve sonunda ne olacağı, ayrıca açılış ve kapanış geçmişi. Bu bilgisayarda kalır; telefonlar yalnızca adları ve durumları alır. |
| `mod_watch.json` (3.5.9) | Atölye modların: numara, ad, oyun, boyut, son değişiklik, birinin ne zamandan beri kayıp olduğu ve hangilerinin kopyası olduğu. Bu bilgisayarda kalır; Steam'e yalnızca mod numaraları gönderilir. Kopyalar seçtiğin klasördedir. |
| `languages/` (3.6.0) | Sonradan indirdiğin diller. Program onları GitHub'dan yükler. Buraya kendi dil dosyalarını da koyabilirsin, güncellemeler onlara dokunmaz (3.6.5). |
| `downloads.json` (3.4.6) | Steam'in hangi oyunları indirdiği, boyutu, süresi ve hızıyla; başka bir şey seçmezsen bir yıl boyunca. Bu PC'de kalır; kapatmadığın sürece eşleşmiş telefonlar bakabilir. |
| `friend_status.json` (3.2.9) | Her Steam hesabı için oturumdan önceki Steam durumun; çökme sonrasında bile geri gelebilsin diye. Bu PC'de kalır. |
| `card_buy` / `steam_cache.db` (3.2.7) | Rozetleriniz, içindeki kartlar ve eksiklerin pazardaki fiyatı. |
| `game_news` / `steam_cache.db` (3.2.4) | oyunların hakkındaki en yeni yazıların başlıkları ve ilk sözcükleri. Boşaltılırsa kendiliğinden yeniden dolar; okundu işaretleri ve yıldızlar kalır. |
| `market_watch.json` (2.6.1) | İzleme listesi / Fiyat alarmı |
| `own_games.json` (1.7.2) | son dakikalardaki kendi oyunların; sonraki program onları başka bir cihaz sanmasın diye |
| `eta_stats.json` | süre tahmininin öğrendikleri |
| `window_python.json` | pencerenin son konumu (monitör, konum, boyut, büyütülmüş/tam ekran) |
| `first_seen.json` | bir oyunun ilk göründüğü zaman (iade koruması) |
| `own_prices.json` | kendi fiyatlarınız (saat başına fiyat hedefi) |
| `own_times.json` (1.6.4) | kendi bitirme sürelerin |
| `rank_hunter.json` (1.9.5) | ölçülen toplam oynama süresi ve Steam Ladder'ın son yanıtı; her bakıştaki sıran (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | gözcü ve indirim alarmı belleği |
| `release_calendar.json` (2.8.1) | çıkış takviminin tarihleri, daha önce bildirilenler, sessize alınan oyunlar |
| `news_marks.json` (3.2.4) | Oyunlarının haberleri: hangi yazıları okuduğun, yıldızlı oyunlar ve gizlenen oyunlar |
| `perfect_games.json` (3.2.0) | %100 olan oyunlar ve başarım sayıları, hangilerinin bunu kaybettiği |
| `free_live.json` (1.8.4) | canlı bulgular ve henüz çıkmamış ücretsiz paketler (Steam'in değişiklik listesi) |
| `phone_push.json` (1.8.8) | bekleyen bildirimler, bugünkü sayı ve çevrimdışı alarmının saati |
| `morning_report.json` (1.9.6) | Günaydın raporu için kütüphanenin görüntüsü ve son rapor |
| `messenger.json`, `messenger_post.json` (2.5.8) | Mesajlaşma: bu PC'nin anahtarları ve sohbetleri, şifreli, ve alıcısını bekleyen mühürlü mektuplar |
| `rgb_restore.json` (2.0.9) | Geri gelebilmesi için eski PC aydınlatması; yalnızca program onu denetlerken bulunur |
| `steam_login_profile/phone_login.json` (2.0.3) | Telefonla Steam girişi: Bu girişi şifreli sakla ve kendiliğinden yenile |
| `keys_redeemed.json` | etkinleştirilen anahtarlar, **maskelenmiş** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | telefon kumandası sertifikası |
| `steam_idle.log` (+ parçalar) | günlük dosyası |
| `self_destruct_….log` (2.6.6) | Kendini imha modu: çökme günlükleri, her çalıştırma için bir tane |
| `self_destruct_backup/` (2.6.6) | Kendini imha modu: son üç başlatmadan önceki ayar, liste ve veritabanı kopyaları |
| `accounts/` (1.5.9) | kullanılmayan hesapların listeleri ve ayarları, hesap başına bir klasör, gizli bilgiler şifreli; `steam_backup/` Steam ayarlarının yedeklerini içerir. Taşıma paketi yalnızca kullanılan hesabın giriş bilgilerini içerir |
| `version_backups/`, `version_back_*.json` (2.2.0) | Eski sürüme dönüş: Eski sürüme dönmeden önce ayarları ve listeleri kopyala |
| `screenshots/` (1.6.3) | silinen ekran görüntülerinin yedekleri (`shots_backup_dir` klasörü değiştirir). Atölye öğelerinin adları hesabın olmadan Steam'e sorulur ve önbelleğe alınır |
| `control_….json` (1.5.5) | komut satırının çalışan programı nasıl bulduğu (bağlantı noktası ve tek kullanımlık anahtar, yalnızca siz okuyabilirsiniz, kapanışta silinir) |
| `savegames/`, `collections_backup/` | yedekler, otomatik olanlar da (3.3.4) |
| `location.json` (kullanıcı başına) | hangi veri klasörünün etkin olduğu |

## Okunabilir, sıralı dosyalar (1.1.7)

Tüm JSON dosyaları okunabilir biçimde, satır başına bir girdiyle ve A'dan Z'ye, 0'dan sonsuza sıralı kaydedilir (AppID'ler değere göre: 9, 10, 100). Yeni bir girdi, örneğin yeni kontrol edilen bir oyun, sona değil yerine yerleşir. Sırası önemli olan listeler (koleksiyon kuralları, arama sonuçları, zaman çizelgeleri) sıralarını korur. Günlük dosyası değiştirilmez.

## Güvenli kaydetme ve kurtarma (1.0.2)

- Her dosya önce benzersiz adlı geçici bir dosyaya yazılır, kontrol edilir ve ancak ondan sonra değiştirilir. Çökme, elektrik kesintisi veya dolu disk önceki sürüme dokunmaz.
- Her kaydetmeden önce son sağlam sürüm `<dosya>.bak` olarak saklanır (dosya başına bir kopya). Başlangıçta bir dosya bozuksa program onu `.bak` dosyasından otomatik olarak geri yükler, bozuk olanı `<dosya>.corrupt` olarak saklar ve size bildirir.
- Kaydetme başarısız olursa (disk dolu, yazma izni yok) açık bir mesaj görürsünüz – asla kaydedilmiş gibi gösterilmez.

## Ne nereye gider

- Program **yalnızca** Steam (mağaza, topluluk, Web API) ve – kullanıyorsanız – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder ve GitHub (güncelleme kontrolü) ile konuşur.
- Güncellemeler için push seçerseniz (1.8.5) ntfy.sh ile de: IP adresinizi ve programın sürümünü görür. Programdan başka bir şey almaz.
- Telemetri yok, bizde hesap yok, bulut yok.
- Telefon kumandası: telefon ↔ PC doğrudan, şifreli.
- Dışarıdayken telefon kumandası (2.1.6, yalnızca sen kurarsan): mühürlü mesajlar kendi Cloudflare hesabından geçer. Cloudflare internet adreslerini, zamanı ve boyutu görür, içeriği görmez.
- İnternet ve IP adresleri (2.8.5): Bu PC'nin hangi adresten geldiğini Cloudflare'e sorar; yalnızca biri PC'de veya telefonda genel bakışa baktığında. Başka bir şey gönderilmez.
- Bildirimler – doğrudan telefon uygulamasından (2.3.7): Bildirimler isteğe bağlıdır. Uygulama yenilikleri PC'nize kendisi sorar. Yalnızca kendi Cloudflare posta kutunuza bir Apple push anahtarı koyarsanız, bu kutu bu iPhone'un push adresini saklar ve Apple oyun adları içermeyen kısa, genel bir bildirim iletir. Ayrı ntfy uygulaması, kendi kuralları olan başka bir yoldur.
- Mesajlaşma (2.5.8): Her mesaj gönderen cihazda mühürlenir ve yalnızca alıcıda açılır (X25519 ve AES-256 ile HPKE, Ed25519 imzalı). Ne Cloudflare ne de iki telefonun arasındaki PC okuyabilir. PC kimin kime ne zaman ve yaklaşık ne kadar yazdığını görür. Cloudflare yalnızca bir şeyin geçtiğini görür.
- Programın ayarları telefonda (2.9.8): **Şimdilik yalnızca PC’de:** tablolar, oturum açma, düğmeler, görünüm ve sizi dışarıda bırakabilecek birkaç şey. Parolalar ve anahtarlar asla taşınmaz, telefon yalnızca birinin kayıtlı olup olmadığını görür. Kalanı adım adım gelecek.
- Mesajlaşma (2.9.5): Tüm cihazlarda aynı ayarlar kullanıldığında katılan cihazlar ayarlarını birbirine, her mesaj gibi mühürlü olarak bildirir. Cihazın kendisinde onay verilmeden hiçbiri katılmaz. Katılan bir cihaz diğerlerinin ayarlarını da değiştirebilir, örneğin eski mesajların ne zaman silineceğini.
- Discord, Telegram, Home Assistant veya kendi adresinize bildirimler (2.6.0, yalnızca siz ayarlarsanız): ileti doğrudan bilgisayarınızdan gider. Discord ve Telegram onu okuyabilir ve IP adresinizi görür. Oyun adları çıkarılabilir.
- Epic, GOG ve Prime Gaming'deki ücretsiz oyunlar (2.6.4, kapatılabilir): uygulama Epic, GOG ve Amazon'un herkese açık sayfalarını oturum açmadan ve çerez kullanmadan okur. Mağazalar IP adresinizi görür; Epic ve GOG ayrıca ülkenizin iki harfini alır.
- Steam Replay (2.6.8, kapatılabilir): yılın özetini açtığında uygulama, Steam oturumun veya Web API anahtarınla Replay’ini Steam’den ister. İstek yalnızca Steam’e gider ve yanıttan hiçbir şey kaydedilmez.
- Yazı tipi yükleme (3.6.1): program dosyayı ancak “Yükle” düğmesine bastığında Google'dan alır (fonts.gstatic.com, dosya taşındıysa fonts.google.com). Google o zaman IP adresini ve hangi yazı tipi olduğunu görür. Bu tıklama olmadan kimseye sorulmaz.

## Gizli bilgiler

- **Steam parolası:** asla gerekmez, asla saklanmaz.
- **Diğer tüm gizli bilgiler** (API anahtarı, telefon eşleştirmesi, YZ anahtarı, IsThereAnyDeal/SteamGridDB anahtarı, hatırlanan Steam girişi): `config.json` içinde, AES-256-GCM ile şifreli (`sia1:…`). Ana anahtar sistemin kasasında (Windows DPAPI, macOS anahtar zinciri, Linux Secret Service) ya da kasa yoksa yalnızca senin okuyabildiğin bir anahtar dosyasında (`master_key.json`) durur. Günlük, anahtarları, çerezleri ve kodları otomatik gizler.
- **Yeni PC veya hesap (1.3.6):** *Ayarlar → Şifreleme ve taşıma → Taşıma paketi oluştur*, bir parola seç, veri klasörünü ve paketi kopyala, ardından yeni PC'de *Taşıma paketini içe aktar*.
- `config.json` dosyasını veya ayarların ekran görüntülerini paylaşma.

## Her şeyi silin

Programı kaldır, ardından `Belgeler/Steam Idle Automation` klasörünü ve ana anahtar klasörünü sil: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (ve anahtar zinciri kaydı `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## steam_cache.db'nin içine bakmak (1.3.1)

`steam_cache.db` sıradan bir SQLite dosyasıdır, her SQLite görüntüleyicisi açabilir. Ücretsiz [DB Browser for SQLite](https://sqlitebrowser.org) iyi iş görür:

1. DB Browser for SQLite'ı kurun ve *Dosya → Veritabanını salt okunur aç…* seçin, ardından önbellek klasörünüzdeki `steam_cache.db` dosyasını seçin (*Ayarlar → Önbellek klasörü → Aç*). Salt okunur, uygulama çalışırken de güvenlidir.
2. *Verilere göz at* sekmesi, `docs` tablosu: `doc` önbellektir (örneğin `steam_catalog`), `key` kayıttır (çoğu zaman bir AppID), `value` kaydın JSON hâlidir. Aramak için bir sütunun üstündeki filtre satırına yazın, örneğin `doc` altına `steam_catalog`, `key` altına `620`.
3. `doc_info` tablosu her önbelleğin en son ne zaman değiştiğini, `meta` tablosu biçim sürümünü ve her önbelleğin son yenilenme zamanını gösterir.
4. *SQL çalıştır* sekmesi soruları yanıtlar, örneğin `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Düz bir dosya mı istersiniz? *Ayarlar → Önbellek yönetimi → JSON olarak dışa aktar* seçilen önbelleği `<önbellek klasörü>\export\<önbellek>.json` dosyasına yazar. Uygulama çalışırken veritabanını düzenlemeyin.
