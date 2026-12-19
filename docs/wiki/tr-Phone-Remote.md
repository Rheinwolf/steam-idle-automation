# Telefon kumandası 📱

PC programını telefonunuzdan kontrol edin – bulut yok, hesap yok. Telefon doğrudan PC'nizle konuşur.

## İki yol

| | Tarayıcı sayfası | Telefon uygulaması |
|---|---|---|
| Kurulum | hiçbir şey – sayfayı açın, *Ana Ekrana Ekle* | sürümden Android `.apk` / iPhone `.ipa` |
| Birden çok PC | hayır | evet |
| Arka planda bildirim | sınırlı | evet |

## Açın (PC)

*Ayarlar → Telefon kumandası → Aç.* Bir **QR kod**, **8 karakterlik bir eşleştirme kodu** ve PC'nin adresleri görünür. Windows'ta ilk kez: güvenlik duvarı sorusuna izin verin.

## Eşleştirin (telefon)

- **Tarayıcı:** QR kodu kamerayla tarayın (aynı Wi-Fi).
- **Uygulama:** *PC ekle → QR kodu tara*.

## Uygulamayı kurun

- **Android:** `SteamIdleAutomation-vX.Y.Z-Android.apk` dosyasını indirin, açın, bir kez *Bilinmeyen uygulamaları yükle*'ye izin verin. Güncellemeler eski sürümün üzerine kurulur.
- **iPhone:** `…-iOS-unsigned.ipa` dosyasını indirin, [Sideloadly](https://sideloadly.io/) ve ücretsiz Apple Kimliğinizle kurun. Apple bu tür uygulamaların 7 gün çalışmasına izin verir; Sideloadly PC'de çalıştığı sürece onları yeniler.

## Neler yapabilirsiniz

İlerleme ve kalan süreyle genel bakış; Oyun süresi, Başarımlar ve Free Packages'ı başlat/durdur; aramalı listeler; tek oyun başlatma; oyunları anında değiştirme; günlüğü okuma; bildirimler (hedefe ulaşıldı, paketler eklendi, çalışma bitti). Başarımlar yalnızca telefonda onaydan sonra başlar.

**Çevrimdışı alarmı:** bir bilgisayara 30 dakika ulaşılamazsa (15–240, bilgisayar başına ayarlanır) telefon bir kez, geri geldiğinde de bir kez bildirir.

## Güvenlik

- **Varsayılan olarak kapalı.**
- Her istek eşleştirme kodu ister; 10 yanlış kod o adresi bir dakika kilitler. *Yeni kod* tüm telefonların bağlantısını keser.
- **Şifreli (3.2.1):** PC'nin kendi oluşturduğu bir sertifikayla HTTPS. QR kod parmak izini taşır, böylece uygulama yalnızca *sizin* PC'nizi kabul eder (pinning) – aynı Wi-Fi'daki kimse dinleyemez. 3.2.6'dan beri sertifika kanıtlanmış `cryptography`/OpenSSL kütüphanesiyle oluşturulur.
- **Yeni sertifika:** asla / her başlatmada (varsayılan) / her X günde veya haftada. Eşleşmiş telefonlar onu kendiliğinden devralır.
- Tarayıcı her sertifika için bir kez uyarır (kendi yapımı) – bu beklenen bir durumdur.

## Yolda

PC ve telefona [Tailscale](https://tailscale.com/) kurun ve *Tailscale* işaretli adresi (100.x.x.x) kullanın. Modeminizde port açmayın.

Geliştiriciler: API [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md) içinde açıklanmıştır.
