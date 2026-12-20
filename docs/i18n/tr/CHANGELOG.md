# Değişiklik Günlüğü

> 🌍 [English](../../../CHANGELOG.md) · Türkçe

Her iki programı ilgilendiren değişiklikler burada **bir kez**, en yenisi önce listelenir. Aşağıdaki iki program günlüğü yalnızca o programda değişenleri listeler.

Steam Idle Automation iki bağımsız programdan oluşur; her birinin kendi değişiklik günlüğü vardır:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.7] – 2026-12-20

### Eklendi – İki program için tek bir animasyonlu Windows kurulumu
- **Çok dosya yerine tek dosya:** sürüm sayfası artık iki program için tek bir `…-Windows-Setup.exe` sunuyor. x64 ya da ARM64'ü kendisi seçer; Python programını, Flutter programını ya da ikisini işaretlersiniz ve her biri için yeni mi kurulacağını yoksa güncelleneceğini mi (önceki → sonraki sürüm), klasörü, çalışıp çalışmadığını (önce kapatılır) ve masaüstü kısayolunu gösterir.
- **Animasyonlu:** dönen 3D para logosu, hareket eden bir 3D ızgaranın üzerinde yıldızlı kutup ışığı gökyüzü, fareye doğru eğilen cam kartlar, parlayan düğmeler, kopyalanan dosyaları canlı gösteren bir ilerleme halkası ve sonunda konfeti. Animasyonlu pencere açılamazsa klasik kurulum sihirbazı açılır; sessiz kurulumlar (`/VERYSILENT`) her zaman klasik olanı kullanır.
- **Tek tek dosyalar tek ZIP'te:** her sistemin ayrı kurulumları ve Portable sürümleri `SHA256SUMS.txt` ile birlikte `…-All-Files.zip` içinde. Sürüm sayfasında Windows kurulumu, telefon uygulamaları, ZIP ve yerleşik güncelleyici için dört `…-Update.zip` dosyası kalır.
- **Eski sürümler:** 3.6.6 ve öncesinin güncelleme denetimi artık ZIP içinde olan tek tek kurulumları arar – 3.6.7'yi yeni Windows kurulumuyla bir kez elle kurun.

## [3.6.5] – 2026-12-20

### Güvenlik – Eşleşme şifreli saklanıyor, tek kullanımlık kodlar, PC yeniden bulunuyor
- **Şifreli gizli bilgiler (Windows):** Steam Web API anahtarı, telefonun eşleşme kodu ve sırrı, yapay zekâ anahtarı ve IsThereAnyDeal anahtarı `config.json` içinde `dpapi1:…` olarak, Windows oturumunla (DPAPI, Edge ve Chrome'un parolalar için kullandığı kasa) şifrelenmiş saklanır. Eski sürümlerin düz metin değerleri ilk açılışta şifrelenir. Başka bir PC'deki veya Windows hesabındaki kopya açılamaz – orada yeniden eşleştir. Linux ve macOS düz metinde kalır.
- **Tek kullanımlık kodlar:** uygulama artık eşleşme kodu yerine her 30 saniyede değişen bir kod gönderir (RFC 6238'e göre TOTP, HMAC-SHA256, 8 hane). PC şu anki kodu ±30 saniye kabul eder ve saatler farklıysa telefona kendi saatini bildirir. Tarayıcı sayfası ve eski uygulama sürümleri eşleşme kodunu kullanmaya devam eder.
- **Kendi parolan:** *Uzaktan kumanda → Tek kullanımlık kodların parolası …* 128 karakterlik yeni bir parola üretir ya da kendi parolanı alır (16–128 görünür karakter). Eşleşmiş telefonlar ardından QR kodu yeniden tarar. Yeni bir eşleştirme (*Yeni kod*) otomatik olarak böyle 128 karakterlik bir parola alır.
- **PC yeniden bulunuyor:** modem PC'ye yeni bir adres verirse uygulama ev ağına sorar (uzaktan kumanda bağlantı noktasında UDP yayını). PC yalnızca sırdan türetilmiş bir kimlikle yanıt verir ve uygulama yeni adresi kendisi kaydeder.
- Eşleşme yeniden başlatmalardan zaten sağ çıkıyordu (`config.json` içindeydi); artık şifreli saklanıyor ve yeni bir IP adresinden de etkilenmiyor.

## [3.6.4] – 2026-12-20

### Değişti – Tek ortak değişiklik günlüğü
- Her iki programı ilgilendiren değişiklikler artık `CHANGELOG.md` içinde ve sürüm notlarının başında (*Her iki programda yenilikler*) **bir kez** yazılıyor. Python ve Flutter günlükleri yalnızca kendi değişikliklerini, yoksa *Kendine ait değişiklik yok* yazar.

## [3.6.3] – 2026-12-20

### Eklendi – Katalog Steam'deki her şeyi dizinliyor, istatistik penceresiyle
- **Her uygulama, her tür:** Steam kataloğu artık oyunları, demoları, DLC'leri, modları, yazılımları, film müziklerini, videoları ve donanımı listeliyor ve her birinin mağaza bilgilerini saklıyor – tür, ücretsiz mi, fiyat, indirim, paket, ana oyun, demo, başarımlar ve koleksiyon kartları (`IStoreBrowseService/GetItems`, anahtar gerekmez, istek başına 200 uygulama). Bir günden eski bilgiler yeniden alınır; bir oyun sayfasında bulunan demolar kataloğa eklenir.
- **Başarımlar:** başarım sayıları ve Steam profil denetimi yalnızca gerçekten başarımı olan uygulamalar için sorulur, böylece tam tur çok kısalır.
- **Free Packages** ana oyunu ve ücretli/ücretsiz denetimini önce katalogdan okur ve katalogdaki henüz sahip olmadığın ücretsiz adayları (paketli 0 €, free to play) listesine ekler.
- **Katalog istatistikleri …:** yeni bir pencere Steam'de her türden kaç uygulama olduğunu, kaçının şu an ücretsiz, free to play, hediye (%100 indirim) veya indirimde olduğunu, kaçında başarım ve kart bulunduğunu, kaçının sende olduğunu ve profil denetiminin ne kadar ilerlediğini gösterir.
- **Başarım potansiyeli:** Başarımlar sekmesi artık tüm free package'lar etkinleştirilip içlerindeki her başarım açılsa kaç başarımın olacağını da gösteriyor (*Potansiyel …*: başarımların, henüz sahip olmadığın free package'lar, onların başarımları, toplam, kalanlar ve en çok başarımı olan free package'lar). Zaten sahip olduğun uygulamalar bir kez sayılır.
