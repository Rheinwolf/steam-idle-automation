# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **Bu uygulama nasıl yapılıyor**
>
> Kodun tamamını bir yapay zekâ (Claude) yazdı. Ben tek bir satır bile yazmadım. Fikirler, işlevler ve tasarım bana ait.
>
> Programlama bilmiyorum ama bu uygulamayı geliştirmek ve denemek bana inanılmaz keyif veriyor.
>
> Neden var? Benzer araçların çoğu ağırlıklı olarak metin, terminal ve ayar dosyalarından oluşuyor. Ben herkesin anlayabileceği gerçek bir arayüz istedim; telefondan uzaktan kumanda ve diğer her şeyle birlikte.
>
> **Yardımın çok makbule geçer!** Bir hata mı buldun, bir fikrin ya da daha iyi bir ifaden mi var? Çevirileri de yapay zekâ yazıyor, bu yüzden kendi dilindeki düzeltmeler çok işe yarar. Bana [Discord sunucusunda](https://discord.gg/tMVYPW7TgJ) ya da [Yardım ve iletişim](SUPPORT.md) sayfasındaki yollardan biriyle yaz. Her türlü desteğe sevinirim.
>
> **🐞 [Hata bildir](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [Fikir öner](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [Çeviriyi düzelt](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [Tartışma başlat](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-22-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · **Türkçe** · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)

> ℹ️ Bu bir çeviridir. Esas alınan sürüm İngilizce olandır.

**Kendi** Steam kütüphaneniz için grafik arayüzlü hepsi bir arada bir araç kutusu: oynama süresi biriktirir, başarımları seçtiğiniz hızda açar (isteğe bağlı, varsayılan olarak kapalı), ücretsiz Steam paketlerini alır ve daha birçok Steam yardımcısı sunar – oyunu gerçekten başlatmadan, terminal olmadan ve yapılandırma dosyalarını elle düzenlemeden. Windows, macOS (Apple Silicon) ve Linux için tek bir programdır; ayrıca isteğe bağlı bir telefon kumandası (Android/iOS) vardır.

> ✅ **Güncel sürüm ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 & Linux ARM64.** 4 platform için hazır paketler (Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), yerel/API kütüphane, oynama süresi, başarımlar (7 sıralama), mini tarayıcılı Free Packages ve ortak `Documents/Steam Idle Automation` klasörü.

<!-- tour:start -->
## 📸 İçeriye bir bakış

<a href="../../../docs/screenshots/tr/playtime.webp"><img src="../../../docs/screenshots/tr/playtime.webp" alt="Oyun süresi" width="100%"></a>

**Oyun süresi:** Aynı anda 30 oyuna kadar çalışır. Yeşil satırlar şu anda çalışıyor, çubuk hedefe ne kadar kaldığını gösterir, üstteki kutular ise her şeyin ne zaman biteceğini söyler.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/tr/achievements.webp"><img src="../../../docs/screenshots/tr/achievements.webp" alt="Başarımlar" width="100%"></a><br>
<b>Başarımlar</b><br>
Her oyunda kaç başarımın eksik olduğunu görün. Kilit açma varsayılan olarak kapalıdır; hızı ve sırayı siz belirlersiniz.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/tr/free-packages.webp"><img src="../../../docs/screenshots/tr/free-packages.webp" alt="Ücretsiz paketler" width="100%"></a><br>
<b>Ücretsiz paketler</b><br>
Ücretsiz Steam paketlerini bulur ve Steam'in sınırı içinde arka planda alır. Sağdaki filtreler ne alacağınızı belirler.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/tr/statistics.webp"><img src="../../../docs/screenshots/tr/statistics.webp" alt="İstatistikler" width="100%"></a><br>
<b>İstatistikler</b><br>
Toplam oyun süreniz, bir sonraki hedefe geri sayım, rütbeniz ve hedefe ulaşacağınız yaklaşık tarih.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/tr/designs.webp"><img src="../../../docs/screenshots/tr/designs.webp" alt="Tasarımlar" width="100%"></a><br>
<b>Tasarımlar</b><br>
On hazır tasarım ya da kendi renkleriniz. Bir tıklama yeter, pencere hemen değişir.
</td>
</tr>
</table>

<sub>Büyük görmek için bir resme tıklayın. Resimlerdeki oyunlar ve sayılar uydurmadır.</sub>
<!-- tour:end -->

## PC için tek program

Steam Idle Automation, Windows, macOS ve Linux için **tek bir programdır** ve her yerde aynı pencereyi kullanır.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Değişiklik günlüğü | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

2.7.0’e kadar olan sürümler güncellemelerini bulabilsin diye yalnızca iki güncelleme dosyası `…-Python-Tkinter-…-Update.zip` eski adı taşır. Tkinter’ın kendisi 2.2.8’dan beri yok.

**🧩 Sistem başına bir Setup:** Windows `…-Windows-Setup.exe` (animasyonlu, x64 veya ARM64'ü kendisi seçer), Linux `…-Linux-Setup.run` (animasyonlu, x86_64 veya ARM64'ü kendisi seçer, `sh <dosya>` ile başlatın) ve macOS `…-macOS-Setup.dmg`. Yukarıdaki tablodaki tüm tekil dosyalar (Setup'lar, Portable'lar, paketler) sürüm sayfasındaki `…-All-Files.zip` içindedir.

**🎒 Linux ve Mac'te taşınabilir:** `…-linux-x86_64-Portable.AppImage` (veya `-arm64-`) TEK bir dosyadır – çalıştırılabilir yapın (`chmod +x` ya da *Özellikler → Çalıştırmaya izin ver*) ve çift tıklayın, kurulum yok. Mac'te `…-macos-arm64-Portable.zip` dosyasını açın ve `SteamIdleAutomation.app`'i başlatın (ilk sefer: sağ tık → **Aç**, çünkü Apple tarafından imzalı değil).

Program güncellemeleri kendisi arar. 1.2.5'den beri Setup olmadan saniyeler içinde güncellenir: `…-Update.zip` dosyasını arka planda indirir ve **⟳ Update now**, oyunlar çalışmaya devam ederken dosyaları değiştirir.

**PC için Flutter programı sona erdi:** Son sürümü v2.2.8'dır ve [kendi sayfasında](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8) kalır. Kurulu bir kopya çalışmaya devam eder, ama artık güncelleme almaz. Ayarlar ve ilerleme ortaktır: bu sürümdeki programı kur ve devam et. Telefon uygulamaları kalır ve her sürümle birlikte gelir.

## Neler yapar

- Steam Web API üzerinden tüm Steam kütüphanenizi yükler (`IPlayerService/GetOwnedGames`, oynanmış ücretsiz oyunlar dahil).
- Her oyun için görünmez bir arka plan işlemi başlatır. Bu işlem `steam_api64.dll` (`ctypes` ile Steamworks Flat API) aracılığıyla oyunun AppID'si ile Steam'e kaydolur; böylece Steam oyunu "çalışıyor" olarak gösterir ve oynama süresini sayar.
- **İsteğe bağlı:** oyunun tüm başarımlarının kilidini açar (**varsayılan olarak kapalı**).
- Her oyunu ayarlanabilir bir süre çalıştırır (varsayılan: 12 saat), ardından düzgünce kapatır.
- Aynı anda en fazla 30 oyun (Steam sınırı 32), ayarlanabilir.
- Tamamlanmış oyunları (ilerleme kaydedilir, böylece durdurup daha sonra devam edebilirsiniz), belirli bir oynama süresinin üzerindeki oyunları ve bir hariç tutma listesini atlar (varsayılan olarak CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege ve GTA V gibi çok oyunculu/hile korumalı oyunlar).
- Canlı günlük penceresi, durum satırı, `config.json` içinde saklanan ayarlar, `start.bat` dosyasına çift tıklayarak başlatma.

## Gereksinimler

- Windows 10 veya 11
- [Python 3.10 veya üzeri](https://www.python.org/downloads/) (kurulum sırasında **"Add python.exe to PATH"** seçeneğini işaretleyin)
- Açık ve oturum açılmış Steam istemcisi
- Bir Steam Web API anahtarı ve SteamID64 numaranız (aşağıya bakın)
- `steam_api64.dll` dosyasının bir kopyası (aşağıya bakın – Valve'a ait olduğu için bu depoda **bulunmaz**)

## Yerel mod (API anahtarsız) vs Steam Web API anahtarı

| Özellik | ⚡ Yalnızca yerel Steam istemcisi (anahtarsız) | ✔ Steam Web API anahtarı + yerel önbellek *(önerilen)* |
|---|---|---|
| **Kurulum** | Kurulum yok – anında başlar, hesabı `loginusers.vdf` dosyasından otomatik algılar | <https://steamcommunity.com/dev/apikey> adresinden ücretsiz anahtar |
| **Gizli Steam profili** | ✅ *Oyun detayları* gizliyken bile çalışır | ❌ *Oyun detayları → Herkese Açık* gerektirir |
| **Kütüphane** | Yerel önbellekteki tüm sahip olunan/ücretsiz oyunlar, uygulamalar ve araçlar (`packageinfo.vdf` / `appinfo.vdf`) | Tam Web API + yerel önbellek birlikte (eksik oyun yok) |
| **Oynama süresi doğruluğu** | **Bu bilgisayarda** eşitlenen yerel süreler (`localconfig.vdf`) | ✅ Tüm PC / Steam Deck cihazlarında kesin **bulut oynama süreleri** |
| **Önceden başarım sayısı** | Yalnızca `appcache/stats/*.bin` önbelleğindeki oyunlar (diğerleri `?` gösterir) | ✅ **Her** oyun için kesin `açılan / toplam` (~3 sn), %100 bitenleri otomatik atlar |
| **Süre kasma ve başarım açma** | ✅ %100 aynı (çalışan Steam istemcisi + `steam_api64.dll` üzerinden) | ✅ %100 aynı (çalışan Steam istemcisi + `steam_api64.dll` üzerinden) |

## Kurulum (adım adım)

1. **İndirin:** Proje sayfasında yeşil **Code** düğmesine → **Download ZIP** seçeneğine tıklayın veya en son ZIP'i [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) sayfasından indirin. İstediğiniz bir klasöre çıkarın.
2. **`steam_api64.dll` edinin:** Steam kütüphane klasörünüzü açın (ör. `C:\Program Files (x86)\Steam\steamapps\common`), yüklü herhangi bir oyunun klasöründe `steam_api64.dll` dosyasını arayın ve aracın klasörüne (`start.bat` dosyasının yanına) **kopyalayın**.
3. **API anahtarınızı alın:** <https://steamcommunity.com/dev/apikey> adresini açın, giriş yapın, alan adı olarak `localhost` yazın, şartları kabul edin ve **Kaydol** düğmesine tıklayın. Anahtarı gizli tutun.
4. **SteamID64 numaranızı bulun:** Steam istemcisinde sağ üstteki adınıza tıklayın → **Hesap ayrıntıları**. `7656119…` ile başlayan 17 haneli sayı sizin SteamID64 numaranızdır.
5. **Başlatın:** `start.bat` dosyasına çift tıklayın. API anahtarınızı ve SteamID64'ünüzü girin, Steam'in oyunu çalışıyor olarak gösterip göstermediğini kontrol etmek için **Test (2 min)** düğmesine, hangi oyunların işleneceğini ve ne kadar süreceğini görmek için **Show list** düğmesine, son olarak da **Start** düğmesine tıklayın. Pencereyi istediğiniz zaman kapatabilirsiniz – çalışan oyunlar düzgünce durdurulur ve bir sonraki başlatmada kaldığınız yerden devam edilir. `test_worker.bat`, arayüz olmadan hızlı test için kullanılmaya devam eder.

## 📱 Telefondan uzaktan kumanda (0.5.7'da yeni)

Programı telefonunun tarayıcısından yönet – uygulama mağazası, hesap ve bulut yok.

1. **PC'de:** *Ayarlar → Telefondan uzaktan kumanda → Aç*. Bir QR kodu ve 8 karakterli eşleştirme kodu görünür.
2. **Telefonda (aynı Wi-Fi):** QR kodunu kamerayla tara. İlk başlatmada Windows güvenlik duvarını sorar – *Erişime izin ver*'e tıkla.
3. **Uygulama gibi:** iPhone: *Paylaş → Ana Ekrana Ekle*; Android: *Uygulamayı yükle*.

İlerleme ve kalan süreyle genel bakış, ⏱ Oyun süresi, 🏆 Başarımlar ve 🎁 Free Packages için başlat/durdur, aramalı listeler, tek dokunuşla tek oyunlar, paralel oyun sayısı, günlük ve bildirimler (oyun hedefe ulaştı, paketler eklendi, çalışma bitti) elinde.

- **Dışarıdayken:** PC'ye ve telefona [Tailscale](https://tailscale.com/) kur ve *Tailscale* olarak işaretli adresi (100.x.x.x) kullan.
- **Güvenlik:** varsayılan olarak kapalı. Her istek eşleştirme kodunu ister, 10 yanlış kod o adresi bir dakika kilitler, *Yeni kod* tüm telefonların bağlantısını keser. Başarımlar yalnızca telefonda onaydan sonra başlar.
- **Şifreleme (0.7.7'da yeni):** bağlantı, PC'nin kendi oluşturduğu sertifikayla HTTPS üzerinden yapılır; uygulama parmak izini QR koddan denetler, böylece aradaki kimse dinleyemez veya PC gibi davranamaz. *Yeni sertifika*: *asla*, *her açılışta* veya *her X günde/haftada* – eşleşmiş telefonlar kendiliğinden devralır. Tarayıcı her sertifika için bir kez uyarır (kendinden imzalı); bu normal.
- **Geliştiriciler:** gelecekteki yerel uygulama için API [docs/REMOTE_API.md](../../REMOTE_API.md) dosyasında anlatılıyor.

### 📱 Android ve iPhone için telefon uygulaması (0.6.5 ile yeni)

Tarayıcı sayfası yerine gerçek bir uygulama – aynı özellikler, ayrıca QR tarayıcı, birden çok PC ve arka planda bildirimler. Her telefonda yerel bir uygulama: Android'de Google'ın Material 3 Expressive tasarımıyla Kotlin, iPhone'da Liquid Glass ile SwiftUI (`mobile/`); her sürüm onu PC programıyla aynı sürüm numarasıyla getirir.

- **Android:** sürümden `SteamIdleAutomation-vX.Y.Z-Android.apk` dosyasını indirin, açın ve bir kez *Bilinmeyen uygulamaları yükle* izni verin. Güncellemeler eski sürümün üzerine kurulur.
- **iPhone:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` dosyasını indirin ve [Sideloadly](https://sideloadly.io/) ile kendi Apple Kimliğinizle (ücretsiz) kurun. Apple bu tür uygulamaları 7 gün çalıştırır; Sideloadly PC'de çalıştığı sürece onları otomatik yeniler.
- **Eşleştirme:** PC'de *Ayarlar → Telefon kumandası*'nı açın, uygulamada *PC ekle → QR kodu tara*'ya dokunun.
- **Bildirimler – doğrudan telefon uygulamasından (2.3.7):** Telefon uygulaması PC ile kendi hattını açık tutar; evde doğrudan, dışarıda kendi posta kutunuz üzerinden. Android bunun için gizleyebileceğiniz küçük sessiz bir bildirim gösterir. Neyin bildirileceğini siz seçersiniz. Gerçek anlık bildirim için ücretli bir Apple geliştirici hesabı ve kendi Cloudflare posta kutunuzda bir anahtar gerekir. O zamana kadar uygulamanın ne zaman bakabileceğine iOS karar verir, bu yüzden bir bildirim geç gelebilir.
- **Telefona anlık bildirimler (1.8.8):** bir oyun hedefine ulaştı, her şey bitti, bir şey durdu, yeni ücretsiz paketler eklendi. Mesaj artık dışarıdayken de, telefon uygulaması çalışmadan size ulaşır. Apple, Sideloadly ile kurulan uygulamalara anlık bildirim izni vermez; bu yüzden mesajları ücretsiz *ntfy* uygulaması (iPhone ve Android) alır. Açın, özel kanalı ntfy'ye bir kez girin, bir deneme gönderin.

## 🤖 Yapay zekâ asistanları (MCP) (1.1.0'te yeni)

Listelerde gezinmek yerine bir yapay zekâya sorun: *“Kütüphanem ne durumda?”*, *“Bitmeye en yakın 10 oyun hangisi?”*, *“Free Packages neden duraklatıldı?”*, *“Fiyat hedefi nasıl çalışır?”* – ve izin verirseniz *“Oyun süresini durdur”*.

Program **MCP** (Model Context Protocol) konuşur; Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio ve daha birçoğunun anladığı açık standart. Her yapay zekâ için tek arayüz – hiçbirinin kendine ait bir arayüze ihtiyacı yok.

1. *Ayarlar → Yapay zekâ asistanları (MCP) → Yapay zekâ asistanlarına izin ver.*
2. **Claude'u bağla** → **Uzantıyı Claude'da aç** düğmesine tıklayın ve Claude'da *Yükle*'yi onaylayın. Başka bir yapay zekâ uygulaması: **Diğer yapay zekâ uygulamaları…**, uygulamayı seçin ve gösterilen metni kopyalayın.
3. Pencere üç lamba gösterir; Claude bağlanır bağlanmaz üçüncüsü yeşil olur. Claude'a sorun: *"Steam kütüphanem ne durumda?"*

- **Her zaman (salt okunur):** üç modun durumu ve kalan süre · büyük listelerde (binlerce oyun) ada, duruma, ilerlemeye, saate veya açık başarımlara göre arama · bir listenin istatistikleri · bir oyunu her yerde bulma · günlük (gizli bilgiler filtrelenir) · olaylar (tur bitti, hedefe ulaşıldı, paket eklendi) · 22 dilde bu kılavuz.
- **Yalnızca *Kontrole izin ver* ile:** Oyun süresi, Başarımlar ve Free Packages başlat/durdur · kütüphaneyi yenile · aynı anda oyun sayısı · tek bir oyunu başlat/durdur. Başarımlar ayrıca sohbette sizin *evet* demenizi ister: yapay zekâ önce sormak zorundadır.
- **Varsayılan olarak kapalı.** Kontrol ikinci, ayrı bir anahtardır (bir kez sorar).
- **Yalnızca 127.0.0.1** üzerinde dinler – ağınızdaki veya internetteki hiçbir şey ona ulaşamaz.
- Steam Web API anahtarını, oturum çerezlerini, telefon kodunu veya sırrını asla vermez. Günlük satırları filtrelenir.
- 📖 [Wiki: Yapay zekâ asistanları (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Komut satırı ve sunucu modu (1.5.5'te yeni)

Her şeyi metin komutlarıyla başlatın, durdurun ve izleyin ya da programı penceresiz çalıştırın, örneğin bir ev sunucusunda. Steam orada çalışıyor ve oturum açık olmalıdır. Bunu yalnızca bu bilgisayar ve kullanıcı hesabınız kullanabilir.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Docker imajı:** `ghcr.io/rheinwolf/steam-idle-automation:server`, Steam ve oturum açmak için bir tarayıcı penceresiyle gelir. Oturumu siz açarsınız. Kapsayıcıda oturum açma ve süre biriktirme henüz gerçek bir hesapla denenmedi.
- 📖 [Wiki: Komut satırı ve sunucu modu](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Command-Line-and-Server)

## Yol Haritası

| Sürüm | İçerik | Durum |
|---|---|---|
| 0.0.1 | İlk commit: README dosyasıyla birlikte depo | ✅ |
| 0.0.2 | Proje iskeleti, lisans, belgeler, çeviriler | ✅ |
| 0.0.3 | Düzeltme: SHA-256 deposu için sürüm iş akışı | ✅ |
| 0.0.4 | Arka plan işlemi (`ctypes` ile `steam_api64.dll`, birden çok SDK sürümü, isteğe bağlı başarımlar) | ✅ |
| 0.0.5 | Tkinter arayüzü, kütüphane yükleme, filtreler, kuyruk, ilerleme dosyası, `start.bat` | ✅ |
| 0.0.6 | Canlı genel bakışlı modern koyu arayüz: çalışan oyunlar, kalan süre, ilerleme çubukları | ✅ |
| 0.0.7 | Hedef oyun süresi: her oyun yalnızca hedefi biraz geçene kadar çalışır, en kısalar önce | ✅ |
| 0.0.8 | “Yalnızca başarımlar” modu: oyun süresi biriktirmeden başarımları açma | ✅ |
| 0.0.9 | Tüm kütüphane: ücretsiz lisanslar, kurulu uygulamalar/araçlar, kendi AppID'ler, filtreler, kütüphane geneli ilerleme | ✅ |
| 0.1.0 | Tam yerel Steam kütüphanesi (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), otomatik `steam_api64.dll`, taşınabilir ve kurulum `.exe` | ✅ |
| 0.1.1 | Düzeltme: GitHub Actions'ta Windows sürümü hızlı testi | ✅ |
| 0.1.2 | Düzeltme: Steam SDK 1.35–1.49 DLL'leriyle başarımlar (ISteamClient üzerinden) | ✅ |
| 0.1.3 | Başarım hızı (oyun başına sınır + saniye bekleme) ve seçilebilir ortak veri klasörü (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Tam başarımlar genel bakışı (`açılan / toplam`, ilerleme çubukları, açık ve tamamlanan oyunlar, canlı güncellemeler) | ✅ |
| 0.1.5 | Geçerli modu bilen Başlat düğmesi, başarım temposu önizlemesi | ✅ |
| 0.1.6 | Başarımlar için ayrı eşzamanlı oyun sınırı (varsayılan 1), oynama süresinden bağımsız | ✅ |
| 0.1.7 | İsteğe bağlı API anahtarı (anında yerel Steam modu + artı/eksi karşılaştırması, anahtarla hibrit mod) | ✅ |
| 0.1.8 | Yüklü olmayan oyunlar için otomatik Steam kalıntı temizliği (boş `shadercache` ve kayıt defteri), arayüz ipucu ve tek tıkla Steam yeniden başlatma | ✅ |
| 0.1.9 | **🎁 Ücretsiz Paketler ve Oto-Boru Hattı:** ayrıntılı arama ve filtreler (TÜMÜ / demosuz / başarımlar / SteamDB içe aktarma) → ekleme (arka planda 50/saat döngü) → yenileme → başarımlar → oynama süresi | ✅ |
| 0.2.0 | **🎁 Ücretsiz Paketler Canlı Önizleme ve En Çok Başarım Sıralaması:** 6 sütunlu canlı tablo, `🏆 Önce en çok başarım`, CookieJar düzeltmesi, oturum testi ve güvenilir 50/saat bekleme algılama | ✅ |
| 0.2.1 | **🎁 Genel Bakış altında Free Packages, düzenli Ayarlar ve Cooldown otomatik testi:** Genel Bakış içinde kompakt görünüm (`⏱` / `🏆` / `🎁`), oturum ve işlem hattı Ayarlar'a taşındı, 60 sn'de bir otomatik kontrol ve baştan kayıpsız devam | ✅ |
| 0.2.2 | **Ortak 32 slot havuzu, bağımsız başlat/durdur, `0 = kapalı` / sonsuz mod ve TÜM Free Packages canlı akışı + önbellek:** `32/32` uyarısıyla bağımsız kontrol, Ekstralar'daki eski kutucuk kaldırıldı ve `x/50` sınırı olmadan `free_cache.json` canlı önbellek | ✅ |
| 0.2.3 | **3 modun tamamında öğrenen ETA (`eta_stats.json`):** Oyun Süresi, Başarımlar ve Free Packages için kalan süre ve tahmini bitiş tarih/saati (saatler ve günler içinde gerçek ritmi öğrenerek sürekli hassaslaşır) + canlı tarama ETA | ✅ |
| 0.2.4 | **Sanallaştırılmış tam katalog tabloları (`VirtualTable`, 66.000+ satırda 60 FPS):** 450 satır sınırı kaldırıldı – `#` sıra sütunu ve canlı aralıkla tüm Free Packages kaydırılabilir + sanallaştırılmış kütüphane tablosu ve `packageinfo.vdf` önbelleği | ✅ |
| 0.2.5 | **Otomatik Yenileme (Başlangıç & Canlı) + Bekleme Modu:** Başlangıçta her zaman yeniler, periyodik olarak (varsayılan 3 dk) ve Free Packages sonrası günceller, bitince manuel Durdur’a kadar **⏸ Standby** modunda bekler | ✅ |
| 0.2.6 | **Dayanıklı %100 Free Packages Tarayıcısı:** Canlı geri sayımlı `HTTP 429` otomatik devamı, uyarlanabilir hız ve `5xx` / `IncompleteRead` / boş sayfa yeniden denemeleriyle 10.000–66.000+ paketi kesintisiz tarar | ✅ |
| 0.2.7 | **Satır Vurgulama + Çift Tıkla Steam, Worker UTF-8 Düzeltmesi ve %100 Tarama:** Tıklama satırı vurgular, çift tık Steam’i açar; `cp1252` çökmesi giderildi; tekrarsız `Released_DESC` taraması + engellemeyen oturum uyarısı | ✅ |
| 0.2.8 | **Yerleşik Steam Mini-Tarayıcı Girişi ve 24s Otomatik Yenileme (`steam_login.py`):** Tek tık `🌐 Steam Login` F12 olmadan `sessionid` + `steamLoginSecure` yakalar + arka planda 24s otomatik yenileme | ✅ |
| 0.2.9 | **Mini-Tarayıcı Windows 11 Edge Düzeltmesi:** Erken iptali (`--edge-skip-compat-layer-relaunch`) giderir, CDP ile izler, `Browser.close` ile temizce kapatır ve Steam ana sayfasına yönlendirir | ✅ |
| 0.3.0 | **Sürekli hata ayıklama günlüğü (`debug_log.py`):** 3 seviye (**Kapalı** / **Yalnızca önemli** / **Tümü** — `worker --debug`, HTTP/CDP/havuz/çökme dahil), her yeniden başlatmada boş satırla devam eden `steam_idle.log`, otomatik sansür ve hızlı **📜 Günlük** çubuğu | ✅ |
| 0.3.1 | **Bekleme güvenli 3× otomatik atlama ve tıklanabilir «Atlandı ↗» penceresi:** Bölge kısıtlı/bozuk paketleri bekleme dışındaki 3 doğrulanmış redden sonra otomatik atlar (dönen testler), nedenleri `claimed_free.json` içine kaydeder ve **Eklendi** altındaki **`X atlandı ↗`** bağlantısını tıklanabilir yapar (filtre, arama, Steam ve **↻ Yeniden dene**) | ✅ |
| 0.3.2 | **Her zaman görünür, daha büyük kaydırma çubukları:** 25.000–100.000+ satırda en az %10 tutamak yüksekliği (`virtual_table.py`), ~19 px kalıcı çelik mavisi tasarım ve **📜 Günlük** sekmesinde kalıcı kaydırma çubuğu | ✅ |
| 0.3.3 | **Elle atlama için sağ tık menüsü:** **🎁 Free Packages** satırına sağ tıklayarak atla/geri al, Steam aç veya ID kopyala — bekleme sırasında bile anında etki eder ve **`X atlandı ↗`** içinde **👤 Elle atlandı** olarak görünür | ✅ |
| 0.3.4 | **3+ engelli paket kümesine karşı tüm katalogdan rastgele doğrulama:** 3× `HTTP 500` sonrası bekleme öncesi tüm listeden en fazla 2 yeni rastgele paket dener (10+ engelli oyunda bile takılmaz; bekleme testleri de rastgele) | ✅ |
| 0.3.5 | Başarısız rastgele testler eski yerlerine döner (takılı yeşil satır yok), daha net tablo renkleri | ✅ |
| 0.3.6 | Seçilebilir başarım sırası (7 mod + canlı karıştırma) | ✅ |
| 0.3.7 | Başarım tablosu başlatma kuyruğuyla 1:1 eşleşir, sağ tık "yeniden kontrol et" | ✅ |
| 0.3.8 | Platformlar arası kararlı sürüm: Windows x64, macOS Apple Silicon, Linux x86_64 ve ARM64 | ✅ |
| 0.3.9 | Koyu Windows başlık çubuğu, temiz açılır listeler, tek öğeyi sağ tıkla başlatma/ekleme | ✅ |
| 0.4.0 | Free Packages yeni oyunları canlı olarak Oynama süresi ve Başarımlar'a aktarır | ✅ |
| 0.4.1 | Düzeltme: büyütülmüş pencereyi kapatmak artık arkadaki pencereye tıklamıyor | ✅ |
| 0.4.2 | Yeni sürüm: yerel Flutter/Dart masaüstü uygulaması | ✅ |
| 0.4.3 | Flutter sürümü: Python uygulamasının tüm özellikleri ve gerileme testleri | ✅ |
| 0.4.4 | Flutter sürümü: tüm ayarlar, kapak önbelleği, tam hata ayıklama günlüğü ve Windows yükleyicisi | ✅ |
| 0.4.5 | Free Packages: canlı istatistikler, tarama ayarları yerinde, 8 sıralama | ✅ |
| 0.4.6 | Free Packages listesi düzeltildi: başarımlar, sıralama, duraklama nedenleri, adlar, AppID ve seçim | ✅ |
| 0.4.7 | Flutter: yalnızca kaydedilen ayarlar artık gerçekten çalışıyor, güvenlik soruları, "Listeyi göster" ve "Oturumu test et" | ✅ |
| 0.4.8 | Flutter: sağ tık menüleri, tam atlananlar listesi, açıklamalar, kendi veri klasörü, mağaza tarama sırası | ✅ |
| 0.4.9 | İngilizce ve Almanca Flutter uygulaması, dil seçiciyle | ✅ |
| 0.5.0 | Python uygulaması: Free Packages liste sırası, durum sekmeleri ve tıklanabilir kutucuklar | ✅ |
| 0.5.1 | Steam'in reddettiği oyunlar Başarımlar turunda atlanır | ✅ |
| 0.5.2 | Python ve Flutter için ayrı yükleyiciler, doğru sürüm numaraları | ✅ |
| 0.5.3 | Python/Tkinter ve Flutter/Dart iki ayrı program olur | ✅ |
| 0.5.4 | Tüm kütüphane yeniden bulunur (Steam'in yeni bölünmüş appinfo önbelleği) | ✅ |
| 0.5.5 | Oynama süresi sırası (en az kalan süre önce) ve hedefte güvenilir durma | ✅ |
| 0.5.6 | Başlatma sırasına göre tek liste, Başarımlar sekmeleri, tek EXE olarak Flutter Portable | ✅ |
| 0.5.7 | 📱 Her iki program için telefon uzaktan kumandası | ✅ |
| 0.5.8 | Her iki program için birleşik Setup; her Setup aynı zamanda güncelleyicidir | ✅ |
| 0.5.9 | Her tablo sütununda bir arama kutusu | ✅ |
| 0.6.0 | Steam'in gerçek ücretsiz lisans sınırı, HTTP 403 düzeltmesi, 84 sonuç kodunun tamamı | ✅ |
| 0.6.1 | Linux (AppImage) ve macOS (ZIP) için taşınabilir sürümler | ✅ |
| 0.6.2 | Steam hesabındaki oyunlar, eklemeden önce kontrol, yok sayılanlar/istek listesi filtreleri | ✅ |
| 0.6.3 | Korumalı başarımlar atlanır, iade koruması | ✅ |
| 0.6.4 | Steam giriş çerezleri Windows Kimlik Bilgileri Yöneticisi'nde | ✅ |
| 0.6.5 | 📱 Android ve iPhone için telefon uygulaması | ✅ |
| 0.6.6 | Free Packages: yalnızca bedava dağıtımlar, demolar gerçekten kapalı | ✅ |
| 0.6.7 | Oyun başına başarım görünümü: tek tek başarımları açma veya kilitleme | ✅ |
| 0.6.8 | Doğal açma: en yaygınlar önce, rastgele duraklamalar | ✅ |
| 0.6.9 | Gözcü modu: süreli bedava dağıtımları otomatik alır | ✅ |
| 0.7.0 | Ücretsiz lisansları temizleme | ✅ |
| 0.7.1 | Koleksiyon kartı toplama | ✅ |
| 0.7.2 | Siz oynarken idle duraklar | ✅ |
| 0.7.3 | Steam'in kendi steamclient64.dll dosyasını kullanır | ✅ |
| 0.7.4 | Birçok Steam anahtarını tek seferde etkinleştirme | ✅ |
| 0.7.5 | İstek listesi ve indirim alarmı | ✅ |
| 0.7.6 | Disk alanı ve kurulumlar | ✅ |
| 0.7.7 | Şifreli telefon kumandası (sertifika sabitlemeli TLS) | ✅ |
| 0.7.8 | Kayıt dosyası yöneticisi | ✅ |
| 0.7.9 | Çalışan oyunlar mevcut turu artık iki kez göstermiyor | ✅ |
| 0.8.0 | İsteğe bağlı kütüphane düzenleme, daha akıllı ücretsiz lisans temizliği | ✅ |
| 0.8.1 | Ritminizi öğrenen çok aşamalı kalan süre tahmini | ✅ |
| 0.8.2 | Kanıtlanmış kütüphanelerden sertifikalar (kendi kriptografimiz yok) | ✅ |
| 0.8.3 | Idle hedefi "saat başına fiyat" | ✅ |
| 0.8.4 | Doğrulanmış güncellemeler, daha güvenli kumanda, kod taraması incelendi | ✅ |
| 0.8.5 | Hesap değeriyle istatistik paneli | ✅ |
| 0.8.6 | Topluluk standartları, şablonlar ve 17 dilde wiki | ✅ |
| 0.8.7 | Tam wiki: 17 dilde 12 sayfa | ✅ |
| 0.8.8 | Wiki şimdilik geri çekildi | ✅ |
| 0.8.9 | Free Packages internet kesintisinden sonra devam eder | ✅ |
| 0.9.0 | Tam wiki: 17 dilde 12 sayfa | ✅ |
| 0.9.1 | Bilgisayarla otomatik başlatma, yeniden başlatmadan sonra devam, telefonda çevrimdışı alarmı | ✅ |
| 0.9.2 | Ana oyunu olmayan DLC ve modlar tanınır | ✅ |
| 0.9.3 | Önce ücretsiz ana oyunlar, ücretli oyunlar atlanır, "Atlananları yeniden dene" düzeltildi | ✅ |
| 0.9.4 | Korumalı başarımları yeniden deneme, Free Packages yeniden yükleme penceresi | ✅ |
| 0.9.5 | Free Packages önbelleği okunabilir kaydedilir (satır başına bir kayıt) | ✅ |
| 0.9.6 | Korumalı başarımları kendi sekmesindeki bir menüden yeniden deneme | ✅ |
| 0.9.7 | Arama sırasında dürüst sayaçlar, iletişim kutuları uygulama penceresinin üstünde açılır | ✅ |
| 0.9.8 | Ücretsiz lisansı olmayan her mağaza sayfası için açık bir neden | ✅ |
| 0.9.9 | Setup önce çalışan programı kapatır, masaüstü kısayolunu korur, Design Alpha görünümü | ✅ |
| 1.0.0 | Erken Erişim tanınır, etkinleştirme sınırına Steam karar verir | ✅ |
| 1.0.1 | Design Alpha Setup kopyalanan dosyaların canlı listesini gösterir | ✅ |
| 1.0.2 | Her iki uygulamada çökmeye dayanıklı kaydetme, sürüm kilidi | ✅ |
| 1.0.3 | Paketler listenin gösterdiği sırayla eklenir | ✅ |
| 1.0.4 | Her sürüm tam olarak onu başlatan commit'i derler | ✅ |
| 1.0.5 | Steam sınırında artık yanlış "oturum süresi doldu" yok | ✅ |
| 1.0.6 | Geniş ekranlarda üç sütuna kadar ayarlar sayfası | ✅ |
| 1.0.7 | Üç modun tamamı için toplam kalan süre | ✅ |
| 1.0.8 | Birleşik hedef, tur sırasında hedefi canlı değiştirme | ✅ |
| 1.0.9 | Steam profilindeki gibi başarım sayımı (kapatılabilir) | ✅ |
| 1.1.0 | 🤖 Yapay zekâ asistanları (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … programı okuyabilir ve (isteğe bağlı) yönetebilir | ✅ |
| 1.1.1 | "Claude Desktop'ı bağla" yeni Claude veri klasörünü bulur | ✅ |
| 1.1.2 | Saatin yanında çalışmaya devam eder (özet içeren tepsi simgesi), pencereyi hatırlar | ✅ |
| 1.1.3 | Steam profili kontrolü ayarlarda açıklanır ve yeniden başlatılabilir; profil sayısı düzeltildi | ✅ |
| 1.1.4 | Yol haritası yeniden tam, her sürüm bir GitHub dağıtımı olur | ✅ |
| 1.1.5 | Kendi önyükleyicisi ve dosya ayrıntıları olan Windows .exe (yayıncı Rheinwolf), daha az Defender yanlış alarmı | ✅ |
| 1.1.6 | Her sürüm kendi paketini de alır; eski sürümler dağıtım olarak kaydedildi | ✅ |
| 1.1.7 | Her JSON dosyası okunabilir ve A–Z / 0–∞ sıralı, yeni girdiler yerine yerleşir | ✅ |
| 1.1.8 | İki program için yerel Windows ARM64 indirmeleri (Steam worker'ı x64 kalır) | ✅ |
| 1.1.9 | Tüm Steam kataloğunu önbelleğe alma (güncelle / yeniden oluştur) ve ayrı önbellek klasörü | ✅ |
| 1.2.0 | Katalog her uygulamayı (demo, DLC, mod …) mağaza bilgileri ve istatistik penceresiyle dizinliyor | ✅ |
| 1.2.1 | Tek ortak günlük: ortak değişiklikler bir kez yazılır | ✅ |
| 1.2.2 | Windows ile şifrelenen eşleşme, tek kullanımlık kodlar, PC yeniden bulunuyor, kendi TOTP parolan, uygulama açılış ekranı | ✅ |
| 1.2.3 | Flutter düzeltmesi: eski ayarların şifrelenmesi artık config.json dosyasını kilitlemiyor | ✅ |
| 1.2.4 | İki program için tek animasyonlu Windows kurulumu (x64/ARM64), tek tek dosyalar tek ZIP'te | ✅ |
| 1.2.5 | Yükleyici olmadan saniyeler içinde güncelleme: arka planda indirme, tek tık, oyunlar devam eder | ✅ |
| 1.2.6 | Flutter programı Linux ve macOS'ta, Linux (.run) ve macOS (.dmg) için birer Setup | ✅ |
| 1.2.7 | Steam girişi güncellemelerden sonra kalır, giriş penceresini kapatmak düğmeyi kilitlemez | ✅ |
| 1.2.8 | Steam profil denetimi yine tüm kataloğu kapsıyor (önce sayılar, 429 yavaşlatır) | ✅ |
| 1.2.9 | Steam'in kendi steamclient64.dll dosyası her yerde varsayılan (oyun DLL'si = hata ayıklama seçeneği) | ✅ |
| 1.3.0 | Her dağıtım kendi sürümünü gösterir, boşluk yok | ✅ |
| 1.3.1 | Tüm önbellekler tek SQLite dosyasında (steam_cache.db), ayarlarda önbellek yönetimi | ✅ |
| 1.3.2 | 1.3.1'ün eksiksiz Windows sürümü (Flutter testleri Windows'ta da) | ✅ |
| 1.3.3 | İki programda da her zaman en yeni SQLite, sürüm önbellek yönetiminde | ✅ |
| 1.3.4 | Önbellek yönetimi canlı ve doğru, her türü içeren Free Packages önbelleği | ✅ |
| 1.3.5 | Her pull request için ön izleme Windows kurulumu (yayından önce dene) | ✅ |
| 1.3.6 | Her sistemde tüm gizli bilgiler için AES-256 şifreleme + taşıma paketi (Argon2id) | ✅ |
| 1.3.7 | İstatistik ve başarım düzenleyici (SAM/SGI gibi değer değiştirme, yedekler, 20 seçenek) | ✅ |
| 1.3.8 | Idle zamanlamaları: her işlevin ne zaman çalışacağı (kurallar, işlev başına, tarih aralığı) | ✅ |
| 1.3.9 | Ludusavi veritabanından Steam Cloud dışı kayıt konumları | ✅ |
| 1.4.0 | 17 dilde Python arayüzü, sistem dilini izler | ✅ |
| 1.4.1 | Kayıt dosyası düzenleyici (JSON/INI/XML/plist/SQLite/kayıt defteri/hex, her değişiklikten önce yedek, 22 seçenek) | ✅ |
| 1.4.2 | Liquid Glass'lı yerel iPhone uygulaması (iOS 26), yeni simgeler, 26 tasarım seçeneği | ✅ |
| 1.4.3 | 17 dilde Flutter arayüzü, sistem dilini izler | ✅ |
| 1.4.4 | Düzeltme: Python penceresi "Güncellemeleri denetle"de donuyordu | ✅ |
| 1.4.5 | Düzeltme: Free Packages artık çıkmamış ("Çok yakında") oyunları listelemiyor | ✅ |
| 1.4.6 | Önbellek ve Steam kataloğu tek yerde, profil kontrolü artık kütüphaneden yeniden başlamıyor | ✅ |
| 1.4.7 | Kendi Kayıtlar sekmesi: tüm kitaplıkta arama, kayıtları tek tıkla düzenleme, yedekleme veya açma; sağ tık → Kaydı düzenle | ✅ |
| 1.4.8 | Düzeltme: fare tekerleği bir iletişim kutusunun arkasındaki pencereyi de kaydırıyordu | ✅ |
| 1.4.9 | Mağaza araması sekmesi: tüm Steam kataloğu, filtreler, hazır ayarlar, sahip olunan oyunları gizleme | ✅ |
| 1.5.0 | Güncelleme penceresi ortak değişiklikleri gösterir; tüm kullanıcılar kurulumunda tek tıkla güncelleme | ✅ |
| 1.5.1 | Free Packages: puan, etiket ve dile göre ince filtre, playtestler, oynarken duraklatma | ✅ |
| 1.5.2 | Başka bir cihazda (ör. Steam Deck) oynarken idle duraklar | ✅ |
| 1.5.3 | Koleksiyonlar kurallara göre kendiliğinden dolar (demolar, %100, tür, etiketler, değerlendirme …), önizleme ve yedekle | ✅ |
| 1.5.4 | Gerçek bir oynanış gibi açma temposu: sıra ve aralar dünya oranlarından veya bir arkadaşın herkese açık profilinden | ✅ |
| 1.5.5 | Komut satırı ve penceresiz sunucu modu, ayrıca Steam içeren bir Docker imajı | ✅ |
| 1.5.6 | Flutter programında da yapay zekâ asistanları; her sürümde gerçek Claude eklentisi; lambalı bağlantı penceresi | ✅ |
| 1.5.7 | Anlaşılır oyun kayıtları, 20 oyun için hile menüsü, kendi GitHub deposundan modlar (yalnızca çevrimdışı oyunlar) | ✅ |
| 1.5.8 | Tasarımlar, dolaşan ışık ve akıcı kaydırma ile yeni Python penceresi (Qt); klasik pencere kullanılabilir kalır | ✅ |
| 1.5.9 | Kendi Steam hesapların arasında parolasız geçiş; her hesabın kendi listeleri ve ayarları var | ✅ |
| 1.6.0 | Linux için tek animasyonlu Setup: iki program, x86_64 ve ARM64 tek dosyada | ✅ |
| 1.6.1 | Koleksiyon kartları, envanter ve Topluluk Pazarı tek pencerede: fiyatlar, mücevher değerleri, eksik kartlar, yalnızca sen evet dersen satış | ✅ |
| 1.6.2 | Steam etkinlik yardımcısı: indirimin ücretsiz verdikleri, kalanlar, tarihler ve hatırlatmalar; istenirse keşif listesi | ✅ |
| 1.6.3 | Ekran görüntülerini (yedekleme, geri getirme, dışa aktarma, ekleme) ve kaldırılmış oyunların kalıntıları dahil Atölye dosyalarını yönetme | ✅ |
| 1.6.4 | “Oyunu bitirmek için gereken süre kadar” hedefi (IGDB veya kendi sürelerin), kütüphanede sütunla | ✅ |
| 1.6.5 | Kütüphanedeki en hızlı %100, her başarım için rehber arama, açtığın başarımların grafiği | ✅ |
| 1.6.6 | Boş başarım yerlerini oyun süresi için kullan | ✅ |
| 1.6.7 | Flutter programı: güncellemeden hemen sonra kullanılabilir, çalışan oyunlar görünür kalır, pencere doğru monitörde açılır | ✅ |
| 1.6.8 | Eksik oyun resimleri Steam ve SteamGridDB'den, Python kütüphane listesinde resimler | ✅ |
| 1.6.9 | Steam ailesi: sahipleriyle ödünç oyunlar ve idle için dikkatli kurallar | ✅ |
| 1.7.0 | Tüm yeni işlevler birlikte test edildi: ortak yerler, küçük pencereler ve kalan Almanca metinler düzeltildi | ✅ |
| 1.7.1 | Tüm değişiklik günlüğünü kendi dilinizde gösteren güncelleme penceresi; tamamlanmamış sürümler atlanır | ✅ |
| 1.7.2 | Yeni pencere: akıcı kaydırma, beklemesiz filtreler, önceden yüklenen resimler; pencere değişince oyunlar çalışmaya devam eder | ✅ |
| 1.7.3 | Kurulum, oyunlar çalışırken günceller | ✅ |
| 1.7.4 | İsterseniz tüm Steam mağazasının resimleri önceden: boyut önce ölçülür, duraklatılır ve sürdürülür | ✅ |
| 1.7.5 | Lisansı olmayan oyunlar sonsuza dek açık kalmak yerine kontrol edilmiş sayılır | ✅ |
| 1.7.6 | Her oyun listesinin solunda satır numaraları, yalnızca kaydırırken yol göstermek için | ✅ |
| 1.7.7 | Otomatik güncellemeler: kapalı, yalnızca indir veya kendiliğinden kur; kendi arama saatlerinle ve Windows sorusu olmadan | ✅ |
| 1.7.8 | Steam resim sunucusunu taşıdıktan sonra mağaza resimleri yeniden yükleniyor ve hatalar gerçek nedeni söylüyor | ✅ |
| 1.7.9 | Yeni pencere düzenli ve derli toplu: ayrı menü girişleri, ortalanmış ayarlar, listeler ve pencere için yakınlaştırma | ✅ |
| 1.8.0 | Otomatik güncellemeler artık Free Packages'ı beklemiyor; o da sonra kaldığı yerden devam ediyor | ✅ |
| 1.8.1 | Free Packages, Steam oturumu kayıtlı değilken de güncellemeden sonra devam ediyor | ✅ |
| 1.8.2 | Oynama süresi bir kez sayılıyor: güncelleme, durdurma ve duraklatmadan sonra doğru saatler | ✅ |
| 1.8.3 | Tüm klasörler tek genel bakışta: her birini kendi yerine taşı, güvenle kopyalanır ve karşılaştırılır | ✅ |
| 1.8.4 | Yeni ücretsiz paketler Steam'in değişiklik listesinden canlı gelir ve sıranın başına geçer | ✅ |
| 1.8.5 | Güncellemeler aranmak yerine push ile bildirilebilir; sabit arama saati kaldırıldı | ✅ |
| 1.8.6 | Güncellemeden sonra pencere, simge durumunda olsa bile ekranı kaplayarak kendi monitöründe geri gelir | ✅ |
| 1.8.7 | Saatin yanındaki simge program çalıştığı sürece orada | ✅ |
| 1.8.8 | Uygulama kapalıyken bile telefona anlık bildirimler ve PC sustuğunda alarm | ✅ |
| 1.8.9 | Kart pazarı: en yüksek alım emri, kendi ilanların için yeni fiyatlar, deste paketi yapma ve açma, topluluk girişi onarıldı | ✅ |
| 1.9.0 | Mağaza aramasında ve koleksiyon kurallarında bitirme süresi, Steam Deck ve ProtonDB, “Ustalaşılan” ve “Yarım bırakılan” şablonları | ✅ |
| 1.9.1 | Rozetler, SteamCardExchange botunun hangi eksik kartları stokta tuttuğunu bağlantıyla gösterir (takas teklifi gönderilmez) | ✅ |
| 1.9.2 | Steam Deck: bir Decky eklentisi Oyun Modunda idle durumunu gösterir, bilgisayarı başlatır veya durdurur | ✅ |
| 1.9.3 | Ana sayfa olarak envanter: filtrele, koru ve hiç kullanmadığın her şeyi sat | ✅ |
| 1.9.4 | Tuzak teli: Steam oyun süresi eklemediğinde veya farklı saat gösterdiğinde uygulama bunu kendisi fark eder | ✅ |
| 1.9.5 | İstatistik sayfasında sıralama avcısı: toplam oynama süresi, sonraki hedefe canlı geri sayım, kendi unvanın | ✅ |
| 1.9.6 | Her sabah telefona bir rapor: dünden beri saatler, yeni ücretsiz oyunlar, başarımlar ve hatalar | ✅ |
| 1.9.7 | Bir düğme her şeyi durdurur, ikincisi programı da gerçekten kapatır | ✅ |
| 1.9.8 | Yılın özeti: saatler, vardiyalar ve referans mektubuyla bilgisayarının personel dosyası, yalnızca kaydedilen verilerden | ✅ |
| 1.9.9 | 33. oyunu kendin başlattığında bildirim; bekleyen bir oyun yer açabilir | ✅ |
| 2.0.0 | Steam girişi zamanında yenilenir; süresi dolarsa yalnızca Free Packages bekler | ✅ |
| 2.0.1 | Sıralama avcısı klasik pencerede de var, her yerde aynı toplam süre, Steam sınırı kendi dilinde açıklanıyor | ✅ |
| 2.0.2 | Çok daha az bellek: Steam kataloğu RAM'de yalnızca bir kez, isterseniz yalnızca etkin kısmı durur | ✅ |
| 2.0.3 | Telefondan Steam girişi: tek dokunuş Steam uygulamasını açar, Free Packages devam eder | ✅ |
| 2.0.4 | Python programı daha hızlı başlıyor: önce pencere, genel bakış ve çalışan oyunlar, gerisi sırayla | ✅ |
| 2.0.5 | iPhone uygulaması: her kart ve her oyun bir sayfa açar, iOS 27 tasarımı, canlı etkinlik, araç takımları, Siri; aynı sayfalar Android'de | ✅ |
| 2.0.6 | iPhone uygulamasının adı artık *Idle Remote*, PC'siz demo, TestFlight ve AltStore PAL için hazırlandı | ✅ |
| 2.0.7 | Python programının akıcı yeni penceresi: temalar, sayfalar ve listeler anında tepki verir, çalışan oyunlar yeşildir | ✅ |
| 2.0.8 | Sen durdurana kadar çalışan, en fazla 32 favori oyunluk listeler ve yalnızca ücretli oyunlar için bir mod | ✅ |
| 2.0.9 | PC aydınlatması (RGB): klavye, fare ve fanlar pencerenin dönen ışığını gösterir | ✅ |
| 2.1.0 | Oynama süresi listesi Tümü, Açık, Biten ve Atlanan sekmeleriyle, her zaman canlı | ✅ |
| 2.1.1 | Yeni oyun başına fiyatla ucuz oyun paketi araması; işaretli oyunlar birlikte Steam sepetine gider | ✅ |
| 2.1.2 | Sıralama avcısında Steam Ladder: dünyadaki, bölgedeki ve ülkedeki yerin ve sırada kimi geçeceğin | ✅ |
| 2.1.3 | Klasör taşıma: çubuk sürekli ilerler; pencereler programın olduğu yerde açılır; tüm değişiklik günlüğü çevrimdışı | ✅ |
| 2.1.4 | Tüm pencereler için tek resim deposu; oyunlar, istek listesi, envanter ve fiyatlar açılışta hemen görünür; tüm önbellekler tek tabloda | ✅ |
| 2.1.5 | Yeni Windows sonrası eski veri klasörünü bağlama: tanınır ve birleştirilir, hiçbir şeyin üzerine yazılmaz | ✅ |
| 2.1.6 | Dışarıdayken VPN'siz telefon kumandası: kendi ücretsiz Cloudflare hesabındaki bir posta kutusu üzerinden; Tailscale adım adım yardımla seçenek olarak kalıyor | ✅ |
| 2.1.7 | Bir oyun başlattığında bekleyen oyunlar kendiliğinden yer açar ve 32 kalır; güncellemeden sonra 33 oyun yok | ✅ |
| 2.1.8 | Başarımlar bir çalışma sırasında yalnızca bir kez sayılır; oyun süresi ve durum satırı açık görünüme uyar; klasik pencere takılmadan çizilir | ✅ |
| 2.1.9 | Paket kataloğu: Steam'deki her paket önbellek veritabanında, Steam'in değişiklik listesiyle güncel tutulur | ✅ |
| 2.2.0 | Değişiklik günlüğü: bitmemiş sürümler işaretlenir ve her eski sürüm geri getirilebilir | ✅ |
| 2.2.1 | Başarımlar sekmesinde tablo: kütüphane, ücretsiz paketler ve Steam'deki tüm oyunlar, Steam profilinin saydığıyla birlikte | ✅ |
| 2.2.2 | Telefon kumandası: adres listesi Cloudflare'in yerini ve kurulu olup olmadığını söylüyor | ✅ |
| 2.2.3 | Telefon kumandası: ev ve dışarısı için tek kart, sabit adres ve kullanılan yol | ✅ |
| 2.2.4 | Telefon uygulaması: doğrudan ana PC ile açılır, PC listesi kapatılabilir, bağlantı yolu görünür | ✅ |
| 2.2.5 | Yeni README: Rozetler, uygulama simgesi ve resimler | ✅ |
| 2.2.6 | Telefon uygulaması: PC'ye gidiş dönüş milisaniyesini gösteren Ping düğmesi, uygulama sürümüne dokununca yenilikler | ✅ |
| 2.2.7 | Paylaşılan yerler: hedefine en uzak oyun duraklar, neredeyse biten oyun yeniden başlatmadan sonra beklemez | ✅ |
| 2.2.8 | PC programı için tek pencere, Qt penceresi; klasik pencere ve PC için Flutter programı birer veda sürümü alıyor | ✅ |
| 2.2.9 | PC için tek program, bölüm 1: Flutter programı artık derlenmiyor | ✅ |
| 2.3.0 | PC için tek program, bölüm 2: Kaynak kodu kaldırıldı | ✅ |
| 2.3.1 | PC için tek program, bölüm 3: Geri kalanı kaldırıldı | ✅ |
| 2.3.2 | PC için tek program: Flutter programı artık dahil değil, telefon uygulamaları kalıyor | ✅ |
| 2.3.3 | Ping geçmişi: her ölçüm iki yönde de PC'de saklanır ve telefon uygulamasında gösterilir | ✅ |
| 2.3.4 | README’de yeni resimler: PC için tek program | ✅ |
| 2.3.5 | Güncellemeler göz önünde: başlık çubuğunda düğmeler, geri sayımlı Windows bildirimi ve pencere yokken bir kart | ✅ |
| 2.3.6 | Günlük kullanımdan hatalar: kullanımdaki dosyalar, Steam’in reddettiği oyunlar ve pazar oturumu | ✅ |
| 2.3.7 | Bildirimler doğrudan telefon uygulamasından, ntfy olmadan: Android'de anında, iPhone için hazırlandı | ✅ |
| 2.3.8 | Envanter kalıcı olarak saklanıyor: içerik, fiyatlar, fiyat geçmişi ve istersen tüm Steam pazarı | ✅ |
| 2.3.9 | Değişiklik günlüğü açılırken pencere artık donmuyor | ✅ |
| 2.4.0 | Envanterdeki her eşyanın geçmişi: kaç tane vardı, ne kadardı ve ne zaman | ✅ |
| 2.4.1 | Artık yalnızca iki ad var: masaüstü uygulaması ve telefon uygulaması | ✅ |
| 2.4.2 | Envanter yüklenirken pencere artık donmuyor; Steam pazarı neyi beklediğini söylüyor | ✅ |
| 2.4.3 | Uygulamanın tüm önbellek ayarları, ayarlarda tek bir yerde sıralı duruyor | ✅ |
| 2.4.4 | İstersen Steam pazarındaki her eşyanın fiyat geçmişi ve kendi eşyaların ile tüm pazar için ayrı güncelleme aralıkları | ✅ |
| 2.4.5 | Eksik bir DLC'nin başarımları artık çalışmayı durdurmuyor ve program kalanın hangi DLC'de olduğunu ve fiyatını gösteriyor | ✅ |
| 2.4.6 | Free Packages her oyunun ücretsiz DLC'lerini arar ve hemen ardından ekler | ✅ |
| 2.4.7 | Free Packages yeniden doğru sayıyor: listede zaten duran paketler artık “henüz yüklenmedi” görünmüyor | ✅ |
| 2.4.8 | Telefon uygulaması: mini terminal olarak günlük | ✅ |
| 2.4.9 | Sıralama avcısı: yalnızca ücretli oyunları karşılaştır, iPhone'da canlı saatler | ✅ |
| 2.5.0 | Android uygulaması: Pixel görünümüyle sıfırdan yapıldı | ✅ |
| 2.5.1 | İnternet kesintisi: oyunlar çalışmaya devam eder, sonra uygulama Steam ile karşılaştırır ve telefondaki bilgi panosu sonucu gösterir | ✅ |
| 2.5.2 | Android uygulaması, değişiklik günlüğünün hemen yanında kendini günceller; iPhone uygulaması yeni sürümü haber verir | ✅ |
| 2.5.3 | Daha az donma: Free Packages, envanter ve istatistikler artık pencereyi bekletmiyor | ✅ |
| 2.5.4 | Gerçek profillere göre açma temposu: birden çok profil, oyuna özel önizleme ve profil, sakin geceler | ✅ |
| 2.5.5 | Steam dışı oyunların kayıtları ve Windows kayıt defterindeki kayıtlar için daha güvenli yedekler | ✅ |
| 2.5.6 | Yıldırım başlangıç: genel bakış hazır olur olmaz pencere açılır, diğer sayfalar sakin bir anda gelir | ✅ |
| 2.5.7 | Telefonları yönet: eşleştirilmiş tüm telefonların listesi, her biri için yetkiler (yalnızca bakma, kumanda, yönetici), tek tek çıkarma | ✅ |
| 2.5.8 | PC ile telefonlar arasında mesajlaşma: tekli ve grup sohbetleri, uçtan uca şifreli | ✅ |
| 2.5.9 | Çubuklu ve kendi hedefi olan başarım setleri; elle açma ulaşılamayanları atlar | ✅ |
| 2.6.0 | Discord, Telegram, Home Assistant veya kendi adresinize bildirim, her biri kendi bildirim seçimi ve deneme düğmesiyle | ✅ |
| 2.6.1 | Steam pazarındaki eşyalar için PC ve telefonda fiyat alarmlı bir izleme listesi | ✅ |
| 2.6.2 | Pencere açılırken veya kapanırken nadir çökme artık yok | ✅ |
| 2.6.3 | iPhone uygulaması: mesajlaşma demoda çalışıyor ve Anahtar Zinciri kapalıysa bunu söylüyor | ✅ |
| 2.6.4 | Epic, GOG ve Prime Gaming'deki ücretsiz oyunları bitiş tarihi ve mağaza bağlantısıyla gösterir ve bildirir | ✅ |
| 2.6.5 | Fazla kartları arkadaşlarla bire bir takas et | ✅ |
| 2.6.6 | Kendini imha modu: tüm kütüphane aynı anda | ✅ |
| 2.6.7 | Düzeltildi: Ayarlarda yanlış başlıklar | ✅ |
| 2.6.8 | Steam Replay sayfalı yılın özeti: uygulamanın sayılarının yanında Steam’in kendi sayıları | ✅ |
| 2.6.9 | Düzeltildi: Mac’te kendini imha modu | ✅ |
| 2.7.0 | Düzeltildi: Windows görev çubuğunda ve Başlat menüsünde tek kayıt | ✅ |
| 2.7.1 | Düzeltildi: Setup, çoktan sona ermiş bir program yüzünden artık pes etmiyor | ✅ |
| 2.7.2 | Telefonu her yerden eşleştirme, mobil veriyle ve VPN açıkken | ✅ |
| 2.7.3 | iPhone kendi adını gösteriyor ve seçilen ondalık basamaklar her yerde geçerli | ✅ |
| 2.7.4 | Telefondaki günlük canlı ve istediğiniz kadar uzun | ✅ |
| 2.7.5 | Android uygulaması: eski bir sürüme dönüş ve yeni ad | ✅ |
| 2.7.6 | 20 ondalık basamağa kadar toplam oyun süresi, attosaniyeye kadar bölünmüş | ✅ |
| 2.7.7 | Yılın özeti artık telefonda da var | ✅ |
| 2.7.8 | Tarayıcı uzantısı, Steam sayfalarında bir oyunun burada ne durumda olduğunu gösterir | ✅ |
| 2.7.9 | Bilgisayar idle sırasında uyanık kalır ve her şey bitince uykuya geçebilir | ✅ |
| 2.8.0 | Bir zar, bugün ne oynayacağınızı kendi kütüphanenizden seçer | ✅ |
| 2.8.1 | Çıkış takvimi, istek listendeki oyunların ne zaman çıkacağını gösterir | ✅ |
| 2.8.2 | Telefon uygulaması: Android 7.0 GitHub'a yeniden ulaşıyor | ✅ |
| 2.8.3 | Telefon uygulaması: Günlük artık yükleme sırasında kesilmiyor | ✅ |
| 2.8.4 | Sıralama avcısı: sade geri sayımlar, ikinci bir hedef ve gün olarak toplam | ✅ |
| 2.8.5 | İnternet kesintilerini işaretleme, geçmişine bakma ve tüm IP adresleri | ✅ |
| 2.8.6 | Tuzak teli: ne kadar eksik, neden ve nasıl düzelir | ✅ |
| 2.8.7 | Telefon uygulaması: Android telefonlar modelini gösteriyor | ✅ |
| 2.8.8 | Bir telefon başka bir telefonu eşleyebilir | ✅ |
| 2.8.9 | Telefon kumandası: her şey tek ve anlaşılır bir sayfada, tek QR koduyla | ✅ |
| 2.9.0 | Android uygulaması: PC olmadan demo, Google Play'e hazır | ✅ |
| 2.9.1 | Kurulum asistanı: en önemli ayarlar adım adım | ✅ |
| 2.9.2 | Sıralama avcısı: ilk 100’ün çok altında bile bir sonraki her sıra | ✅ |
| 2.9.3 | Telefon uygulaması: uzun değerler artık metni ezmiyor | ✅ |
| 2.9.4 | Telefon listesi: Android güvenlik güncellemesi ne kadar eski? | ✅ |
| 2.9.5 | Mesajlaşma: tüm cihazlarda aynı ayarlar | ✅ |
| 2.9.6 | Bildirimler: 29 yerine tek ileti ve daha derli toplu ayarlar | ✅ |
| 2.9.7 | Yalnızca mesajlaşmada değil, tüm cihazlarda aynı ayarlar | ✅ |
| 2.9.8 | Programın ayarları telefonda | ✅ |
| 2.9.9 | Telefon uygulaması: demo artık gerçek bilgisayarınla karışmıyor | ✅ |
| 3.0.0 | Steam Ladder'ı tek dokunuşla yeniden sorgulama, telefonda ve PC'de | ✅ |
| 3.0.1 | Sıralama avcısı: sıralar ve saatler tek listede, sayı kartları en üstte | ✅ |
| 3.0.2 | Kendini imha modu: yüklü oyunlar gerçekten açılır ve hiçbir telefon başlatamaz | ✅ |
| 3.0.3 | Ücretsiz ve ücretli oyunlar art arda, ilk listeyi de sen seçersin | ✅ |
| 3.0.4 | Kalan tüm kartlar tek seferde, kart gelince de bildirim | ✅ |
| 3.0.5 | Her modda aynı boyutta listeler ve yalnızca tam satırlar | ✅ |
| 3.0.6 | Her değişiklik için bir numara ve bir yardım ve iletişim sayfası | ✅ |
| 3.0.7 | Toplam oyun süren bir hedefe ulaşınca küçük bir kutlama, PC'de ve telefonda | ✅ |
| 3.0.8 | Bir oyunun oynama süresi sıralaması için yetişme hesaplayıcısı | ✅ |
| 3.0.9 | Idle'ın elektrik maliyeti | ✅ |
| 3.1.0 | Android: ana ekran için widget | ✅ |
| 3.1.1 | Bilgisayarına ne yapacağını söyle: telefon uygulamasında sesli komutlar | ✅ |
| 3.1.2 | Oyun süreni Steam arkadaşlarınınkiyle karşılaştır | ✅ |
| 3.1.3 | iPhone: widget Android'e yetişiyor | ✅ |
| 3.1.4 | Android ve iPhone uygulamaları aynı seviyede | ✅ |
| 3.1.5 | Telefon ayarları yeniden düzenlendi, baştan beri her yerde aynı | ✅ |
| 3.1.6 | Her şeyi anında değiştirmek yerine bir Kaydet düğmesi | ✅ |
| 3.1.7 | Oynama süresi kendi sayfasında bloklardan kurulur | ✅ |
| 3.1.8 | Güvenlik uyarıları incelendi, açıklar kapatıldı | ✅ |
| 3.1.9 | Oynama süresi planları ve telefon uygulamaları için düzeltmeler | ✅ |
| 3.2.0 | Kaybedilen %100: yeni başarım alan bitmiş oyunlar | ✅ |
| 3.2.1 | Oyun süreni telefonda da arkadaşlarınla karşılaştır | ✅ |
| 3.2.2 | Tek tek oyunları tüm listelerde gizleme | ✅ |
| 3.2.3 | Tarayıcı uzantısı: mağaza sayfalarında fiyat ve en düşük fiyat | ✅ |
| 3.2.4 | Kendi oyunlarının haberleri ve yama notları | ✅ |
| 3.2.5 | Tüm envanteri kendi hızında sat | ✅ |
| 3.2.6 | Başarımlarını Steam arkadaşlarınınkilerle karşılaştır | ✅ |
| 3.2.7 | Eksik kartları tek paket hâlinde satın alma | ✅ |
| 3.2.8 | Satış, arkadaşlar, haberler ve gizli oyunlar için düzeltmeler | ✅ |
| 3.2.9 | Arkadaşlara görünmez | ✅ |
| 3.3.0 | Ödenen fiyatlar | ✅ |
| 3.3.1 | Kart nöbetçisi | ✅ |
| 3.3.2 | Kart nöbetçisi, durdurma ve hesap değiştirme için düzeltmeler | ✅ |
| 3.3.3 | İstek listen için istek fiyatları | ✅ |
| 3.3.4 | Oyun kayıtları kendiliğinden yedeklenir | ✅ |
| 3.3.5 | Steam seviyen ve yukarı çıkmanın en ucuz yolu | ✅ |
| 3.3.6 | Daha güvenli oyun kayıtları, istek fiyatları ve Steam seviyesi için düzeltmeler | ✅ |
| 3.3.7 | Steam denetimi, Steam bir şeyi değiştirince fark eder | ✅ |
| 3.3.8 | Ekran görüntüleri kendiliğinden kendi klasörünüze gelir | ✅ |
| 3.3.9 | Daha güvenli ekran görüntüsü kopyaları ve daha nazik Steam kontrolü | ✅ |
| 3.4.0 | Sürücü dolunca hangi oyunlar gidebilir | ✅ |
| 3.4.1 | Gerçekten oynadıklarının günlüğü | ✅ |
| 3.4.2 | “Yer aç” ve “Oyun günlüğü” aynı şeyi söylüyor, sormadan hiçbir şey gitmiyor | ✅ |
| 3.4.3 | En nadir başarımların için bir kupa dolabı | ✅ |
| 3.4.4 | Utanç yığınını eritmek | ✅ |
| 3.4.5 | “Kupa dolabı” başarım modu olmadan doluyor, “Utanç yığını” gerçek temponuzu biliyor | ✅ |
| 3.4.6 | Steam'in indirmeleri bir bakışta | ✅ |
| 3.4.7 | Hangi oyunlarının artık satın alınamadığını gör | ✅ |
| 3.4.8 | Idle indirmeden sonra hep geri geliyor, “Her şeyi durdur” Steam'e sorulan her soruya ulaşıyor | ✅ |
| 3.4.9 | Oyunlarında hangi DLC'lerin eksik olduğunu ve kaça mal olduklarını gör | ✅ |
| 3.5.0 | Tüm oyunlarının başlatma seçeneklerini gör, değiştir ve geri getir | ✅ |
| 3.5.1 | Başlatma seçenekleri bozulmuyor, parolalar gizli kalıyor ve hiçbir DLC eksik değil | ✅ |
| 3.5.2 | Şu anda oyunlarını kaç kişi oynuyor | ✅ |
| 3.5.3 | Steam Cloud'undaki kayıtları gör ve bilgisayarına kopyala | ✅ |
| 3.5.4 | Steam Cloud gerçekten kopyalanıyor, oyuncu sayıları da neyin olağan olduğunu biliyor | ✅ |
| 3.5.5 | Her oyun için kendi notların, puanların ve durumun | ✅ |
| 3.5.6 | Diğer mağazalardaki oyunların, Steam ile karşılaştırılmış | ✅ |
| 3.5.7 | Notların üzerine asla yazılmaz ve hiçbir başlatıcı oyunlarını kaybetmez | ✅ |
| 3.5.8 | Oyunlarınla başlayan ve biten programlar | ✅ |
| 3.5.9 | Atölye modlarını izle ve sakla | ✅ |
| 3.6.0 | Her dil ayrı bir dosya | ✅ |
| 3.6.1 | Dilediğin yazı tipi: 60'ı hazır, 1.800'den fazlası tek tıkla | ✅ |
| 3.6.2 | Diller kalıyor, çıkarılan sürücüdeki modlar kaybolmuyor, programlar güvenle açılıyor | ✅ |
| 3.6.3 | Beş yeni dil: Endonezce, Vietnamca, Tayca, Bengalce ve Urduca | ✅ |
| 3.6.4 | Tarayıcı uzantısı: Steam sayfalarında pazar değerleri | ✅ |
| 3.6.5 | Diller ve yazı tipleri artık yalnızca klasörlerine bağlı | ✅ |
| 3.6.6 | Yazı tipi zarı: birkaç dakikada, saatte, günde, haftada ya da ayda bir başka yazı tipi | ✅ |
| 3.6.7 | Steam arkadaşlarınla oyun gecesi | ✅ |
| 3.6.8 | Sessiz güncellemeler masaüstü kısayolunu korur, başarısız Setup bunu söyler | ✅ |
| 3.6.9 | Üç lehçe: Bavyera Almancası, Aşağı Almanca ve İsviçre Almancası | ✅ |
| 3.7.0 | Oyun gecesi yeni arkadaşları tanıyor, tarayıcı sakin soruyor, lehçedeki sistemler Almanca alıyor | ✅ |
| 3.7.1 | Telefon uygulamasının tamamı gerçek zamanlı | ✅ |
| 3.7.2 | Telefonda iki süre birden: şu anki oyunlar için ve tüm ücretsiz paketlerle | ✅ |
| 3.7.3 | Telefonla Steam girişi yeniden çalışıyor, sona ermeden önce uyarıyla | ✅ |

## Topluluk

[Davranış Kuralları](CODE_OF_CONDUCT.md) · [Katkıda Bulunma](CONTRIBUTING.md) · [Güvenlik Politikası](SECURITY.md) · [Kod imzalama](CODE_SIGNING.md) · [Erişilebilirlik](ACCESSIBILITY.md) · [Destek](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Home)

## Sorumluluk reddi

Bu proje yalnızca **kendi** Steam hesabınızla kullanılmak içindir. Oynama süresi biriktirmek ve başarımların kilidini açmak, Steam Abone Sözleşmesi'nin ruhuna ve bazı oyunların kurallarına aykırı olabilir. Hile koruması olan oyunlarla asla kullanmayın. Kullanım riski size aittir. Bu proje Valve Corporation ile bağlantılı değildir. Steam ve Steam logosu Valve Corporation'ın ticari markalarıdır.

## Lisans

[MIT](../../../LICENSE) – yalnızca lisansın İngilizce metni hukuken bağlayıcıdır.

Paketlenmiş Python programı ayrıca PySide6 (LGPLv3) ve PySide6-Fluent-Widgets (GPLv3) içerir ve bu nedenle GPLv3 koşullarıyla dağıtılır. Bu depodaki kaynak kod MIT olarak kalır. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
