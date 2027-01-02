# Başlarken

## 4 adımda ilk başlatma

1. **Steam'i başlatın** ve oturum açın.
2. **Steam Idle Automation'ı başlatın.** Hesabınız otomatik bulunur (`loginusers.vdf`) ve kütüphaneniz Steam'in yerel önbelleğinden yüklenir – API anahtarı gerekmez.
3. **Test:** **Test (2 dk)**'ya tıklayın. Steam arkadaş listenizde şimdi "Spacewar oynuyor" görmelisiniz (AppID 480, Valve'ın ücretsiz test oyunu). Görüyorsanız her şey çalışıyor.
4. **Başlat:** ⏱ **Oyun süresi** veya 🏆 **Başarımlar**'ı seçin ve **▶ Başlat**'a tıklayın.

Pencereyi istediğiniz zaman kapatabilirsiniz. Çalışan oyunlar düzgünce durur ve bir sonraki başlatma kaldığı yerden devam eder.

## Kurulum asistanı: en önemli ayarlar adım adım (2.9.1)

- **İlk başlatmada** dokuz kısa adımda birer soru sorar: dil, Steam hesabı, oynama süresi, görünüm, telefon, yapay zekâ, resimler ve pencere kapanınca ne olacağı. İyi öneriler zaten seçilidir ya da “önerilen” diye işaretlidir.
- **Hiçbiri zorunlu değil:** “Atla” onu istediğin an kapatır ve her şey daha sonra ayarlardan değiştirilebilir. Programı zaten kullananlar rahatsız edilmez. Onu istediğin zaman ayarlarda “Genel” altında yeniden bulursun.

## Sekmeler

| Sekme | Neler var |
|---|---|
| 📊 Genel bakış | Oyun süresi ve Başarımlar listeleri, ilerleme, kalan süre, başlat/durdur |
| 🎁 Free Packages | ücretsiz paketleri arama ve alma, istek listesi, anahtarlar |
| ⚙ Ayarlar | ayarlanabilen her şey, artı araçlar (kayıtlar, disk alanı, koleksiyonlar …) |
| 📜 Günlük | programın şu an ne yaptığı, günlük dosyası, günlük sınırları |

## API anahtarıyla mı, anahtarsız mı?

| | anahtarsız (yerel) | anahtarla *(önerilir)* |
|---|---|---|
| Kurulum | yok | ücretsiz anahtar, 1 dakika |
| Gizli profil | çalışır | *Oyun ayrıntıları* herkese açık olmalı |
| Oyun süreleri | bu PC'de eşitlenenler | tüm PC'lerden kesin bulut süreleri |
| Başarım sayıları | yalnızca Steam'in önbelleğe aldığı oyunlar | her oyun, hemen |
| Idle / kilit açma | aynı | aynı |

**Anahtar almak:** <https://steamcommunity.com/dev/apikey> adresini açın, oturum açın, alan adı olarak `localhost` yazın, kutuyu işaretleyin, **Register**'a tıklayın. 32 karakterlik anahtarı *Ayarlar → API anahtarı*'na kopyalayın, **Kaydet**'e tıklayın. 17 haneli SteamID64'ünüz kendiliğinden doldurulur.

> 🔐 Anahtara şifre gibi davranın: asla bir sohbette veya ekran görüntüsünde paylaşmayın.

## İyi ilk ayarlar

- **Hedef oyun süresi:** her oyunun kaç saate ulaşması gerektiği (ör. 26). Zaten üzerinde olan oyunlar atlanır.
- **Aynı anda oyun:** en fazla 30 (Steam hesap başına 32'ye izin verir; program 2'sini size boş bırakır).
- **Hariç tutma listesi:** hile korumalı oyunları içinde bırakın.

Her alanın ayrıntıları: [Ayarlar başvurusu](tr-Settings-Reference).

## Genel bakışta canlı düğüm (4.0.0)

- **Neyin çalıştığı bir bakışta belli:** çalışan her oyun, çelik teller boyunca ilerleyen bir ışık noktasıdır; saatler için turuncu, başarımlar için mavi. Ücretsiz paketler eklenirken yeşil bir nokta yoldadır. Bir şey çalıştığı sürece düğümün kendisi de boşlukta salınır; hiçbir şey çalışmıyorsa soğuk çelik gibi durur ve işlem gücü harcamaz.
- **Yenilikler ışık olarak:** her yeni başarım tüm düğümden bir kez mavi bir ışık halkası geçirir, her yeni ücretsiz paket yeşil bir halka.
- **Seçim senin:** ayarlarda “Tasarım” altında düğüm hareket edebilir, yerinde durabilir ya da kapatılabilir. Küçük pencerede “Şu an çalışan” kutusuna geçer, böylece liste hiç satır kaybetmez.

## Yeni pencere akıcı çalışıyor (2.0.7)

- **Temalar ve sayfalar:** Yeni bir tema artık pencereyi dondurmuyor. Gördüğünüz kısım anında değişir, gerisi ardından gelir. Sayfalar ve menüler yavaş animasyon olmadan açılır, büyük ayar grupları parça parça oluşur.
- **Dönen ışık:** Yavaş bir kuyruklu yıldız artık sarsılarak değil, düzgün biçimde süzülüyor.
- **Listeler:** Çalışan tüm oyunlar yeşildir. Boş alana tıklamak seçimi kaldırır, liste kısaldığında veya uzadığında seçim kendi oyununda kalır. Enter seçili oyunu açar, oyun menüsü eksik lisansı belirtir ve bir AppID kopyalandığında bu onaylanır.
