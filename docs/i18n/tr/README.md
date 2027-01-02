<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. Aynı anda 32 oyun. Sıfır çaba." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · **Türkçe** · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Oynamadan oynama süresi topla

Bu program Steam oyunların için oynama süresi toplar, **aynı anda 32 oyuna kadar ve hiçbirini başlatmadan**. Başlat'a tıklarsın, kendine bir kahve alırsın, kütüphanen kendi kendine ilerler.

Buna başarımlar, ücretsiz oyunlar, takas kartları, istatistikler ve bir telefon uygulaması eklenir. Hepsi gerçek bir pencerede: terminal yok, yapılandırma dosyası yok, bilgisayar mühendisliği diploması yok.

**[⬇️ İndir](#i̇ndir)** · **[🚀 Başlarken](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Başlamadan önce lütfen bir kez oku**
>
> **Bunu kim yaptı.** Kodun tamamını bir yapay zekâ (Claude) yazıyor, tek bir satır bile bana ait değil. Fikirler, özellikler, tasarım ve denemeler benden. Programlama bilmiyorum ama yine de çok eğleniyorum. Programa güvenip güvenmeyeceğine kendin karar verebilesin diye bunu açıkça söylüyorum. Kaynak kodun tamamı burada, herkes inceleyebilir.
>
> **Neden var.** Benzer araçların çoğu metin, terminal ve yapılandırma dosyalarından ibaret. Ben herkesin hemen anlayacağı bir arayüz istedim; telefondan kumanda ve gereken her şeyle birlikte.
>
> **Steam bu konuda ne düşünüyor.** İyi bir şey değil. [Steam Abonelik Sözleşmesi](https://store.steampowered.com/subscriber_agreement/) 4. bölümde otomatik programları yasaklar ve sahte oynama süresini örnek olarak verir. Bu yüzden Valve bir hesabı uyarmadan bile kısıtlayabilir veya kapatabilir. Tek tek oyunların da kendi kuralları olabilir. Programı yalnızca **kendi** hesabınla kullan ve **hile koruması olan oyunlarla asla kullanma**: orada yasaklanmaya yol açabilir. Başarım açma başlangıçta kapalıdır.
>
> **Sorumluluk ve lisans.** Programı kendi sorumluluğunda kullanırsın, garanti yoktur. Kaynak kod [MIT lisansı](../../../LICENSE) altındadır: lisans metni yanında kaldığı sürece kullanabilir, değiştirebilir ve paylaşabilirsin. Hazır PC programı, içindeki pencere kitaplığı nedeniyle GPLv3 altındadır. Bu projenin Valve Corporation ile bağlantısı yoktur. Steam ve Steam logosu Valve Corporation'ın ticari markalarıdır.
>
> **Yardım her zaman hoş karşılanır.** Programlama bilmediğim için her ipucu iki kat değerli: bir hata, bir fikir ya da eğri bir cümle, çünkü çevirileri de yapay zekâ yazıyor. Tüm yollar [Topluluk](#topluluk) bölümünde.

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## İndir

| Cihazın | [Sürüm sayfasındaki](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) şu dosya |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Sonra Steam'i başlat, programı aç ve **Test (2 dk)** düğmesine tıkla. Steam çalışan bir oyun gösteriyorsa her şey yolunda demektir, gerisini **▶ Başlat** halleder. Program Steam parolanı asla sormaz.

📖 [Kurulum](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Installation)

# Neler yapabilir

<sub>Bütün resimlerdeki oyunlar, adlar ve sayılar uydurmadır.</sub>

## ⏱ Oyun süresi

Hedefi sen belirlersin, program listeyi tamamlar: sabit saat, oyunu bitirmenin olağan süresi ya da fiyatını çıkarana kadar. Kendin bir oyun başlatırsan ona yer açar.

<img src="../../../docs/screenshots/tr/playtime.webp" alt="Oyun süresi" width="100%">

📖 [Oyun süresi](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Playtime)

## 🏆 Başarımlar

Her oyunda neyin eksik olduğunu gör ve istersen aç. Hızı ve sırayı sen belirlersin; istersen hepsini bir saniyede değil, gerçek oyuncular kadar sakin.

<img src="../../../docs/screenshots/tr/achievements.webp" alt="Başarımlar" width="100%">

📖 [Başarımlar](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Achievements)

## 🎁 Ücretsiz oyunlar ve takas kartları

Ücretsiz Steam paketlerini bulur ve Steam'in sınırı içinde arka planda alır. Epic, GOG ve Prime'daki ücretsiz oyunları haber verir, istersen takas kartlarını da toplar.

<img src="../../../docs/screenshots/tr/free-packages.webp" alt="Ücretsiz oyunlar ve takas kartları" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Free-Packages)

## 📚 Utanç yığını

Satın alıp hiç dokunmadığın her şey ve bitirmek için gereken süre. Yalnızca gerçek saatler sayılır, boşta çalıştırma düşülür. İnsanın kendini kandırması zaten saçma olurdu.

<img src="../../../docs/screenshots/tr/library.webp" alt="Utanç yığını" width="100%">

## 🎲 Oyun gecesi

Bu akşam kimin oynadığını işaretle; hangi oyunların hepinizde olduğunu, kimde neyin eksik olduğunu ve kaça mal olacağını gör. Anlaşamazsanız program kura çeker.

<img src="../../../docs/screenshots/tr/friends.webp" alt="Oyun gecesi" width="100%">

## 📊 İstatistikler

Toplam oynama süren, sıran ve bir sonraki aşamaya ulaşacağın gün. Yıl özetini, oyun günlüğünü, eksik DLC'leri ve bir düzineden fazla başka aracı da buradan açarsın.

<img src="../../../docs/screenshots/tr/statistics.webp" alt="İstatistikler" width="100%">

📖 [Ek araçlar](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Extra-Tools)

## 📱 Android uygulaması

Her şeyi koltuktan gör ve yönet; evde ve yolda, şifreli ve hesapsız. Widget, bildirimler ve yıl özetiyle; kendi kendini güncelleyebilir.

<img src="../../../docs/screenshots/tr/android.webp" alt="Android uygulaması" width="100%">

📖 [Telefon kumandası](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Phone-Remote)

## 🍏 iPhone, iPad ve Mac

**iPhone ve iPad:** Apple'ın cam görünümünde ayrı bir uygulama; Android uygulamasının gösterdiği her şey, ayrıca Siri ve Canlı Etkinlikler. App Store'da yok. [Sideloadly](https://sideloadly.io/) ve ücretsiz Apple kimliğinle kurarsın; Apple o zaman her seferinde 7 gün çalışmasına izin verir, Sideloadly de onu PC'den yeniler. Ücretsiz Apple kimliğiyle widget'lar ve gerçek anlık bildirimler çoğunlukla kapalı kalır.

<img src="../../../docs/screenshots/tr/iphone.webp" alt="iPhone, iPad ve Mac" width="100%">

**Mac:** Windows'takiyle aynı program, Apple Silicon Mac'ler için. Apple uygulamayı tanımadığından ilk açılışta bir kez sağ tıklayıp **Aç** seçeneğini seç. Mac'te Steam hangi oyunu kendin oynadığını söylemez, bu yüzden bunu bekleyen özellikler orada yoktur.

## 🧭 Tarayıcı uzantısı

Bir oyunun ne durumda olduğunu, ne kadar ettiğini ve çalışıp çalışmadığını doğrudan Steam sayfalarında gösterir. Başlatmak ve durdurmak da oradan mümkün.

<img src="../../../docs/screenshots/tr/browser.webp" alt="Tarayıcı uzantısı" width="100%">

## 🤖 Yapay zekâ asistanları

Claude'a, ChatGPT'ye ya da başkalarına sor: “Kütüphanem ne durumda?” Ancak sen açınca okuyabilir, yalnızca ikinci bir evetle yönetebilirler.

<img src="../../../docs/screenshots/tr/assistants.webp" alt="Yapay zekâ asistanları" width="100%">

📖 [Yapay zekâ asistanları (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-AI-Assistants) · [Komut satırı ve sunucu modu](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Command-Line-and-Server)

## 🎨 Görünüm

On tasarım ya da kendi renklerin, 1.800'den fazla yazı tipi, 41 dil ve 3 lehçe. Aşağı Almanca dahil, çünkü yapabiliyorduk.

<img src="../../../docs/screenshots/tr/designs.webp" alt="Görünüm" width="100%">

## 🔑 API anahtarına ihtiyacım var mı?

Hayır. Anahtar olmadan program kütüphaneni doğrudan Steam'den okur. [Ücretsiz anahtarla](https://steamcommunity.com/dev/apikey), oyun ayrıntıların herkese açıksa diğer cihazlarındaki saatleri de bilir.

📖 [API anahtarıyla mı, anahtarsız mı?](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Getting-Started#api-anahtarıyla-mı-anahtarsız-mı) · [Veri ve gizlilik](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Data-and-Privacy)

# Her şey nasıl başladı

İlk sürüm tam olarak bir satır metindi. Tarih 13 Aralık 2026'ydı.

**0.0.6 · İlk gerçek pencere** · 13 Aralık 2026

<img src="../../../docs/history/v0.0.6.webp" alt="İlk gerçek pencere" width="100%">

**0.6.5 · Telefon uygulaması** · 19 Aralık 2026

<img src="../../../docs/history/v0.6.5.webp" alt="Telefon uygulaması" width="100%">

**1.5.8 · Yeni pencere** · 22 Aralık 2026

<img src="../../../docs/history/v1.5.8.webp" alt="Yeni pencere" width="100%">

**3.6.8 · Discord sunucusu da anlatıyor** · 31 Aralık 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Discord sunucusu da anlatıyor" width="100%">

**📜 [Tüm büyük güncellemeler ve resimlerle hikâyenin tamamı](HISTORY.md)** · [Yol Haritası](ROADMAP.md) · [Değişiklik Günlüğü](CHANGELOG.md)

# Topluluk

**[💬 Discord sunucusuna gel](https://discord.gg/tMVYPW7TgJ)**: sorular, hatalar ve dilekler için forumlar, ayrıca her güncelleme kendi dilinde.

| 🐞 [Hata bildir](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Fikir öner](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Çeviriyi düzelt](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Tartışma başlat](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [SSS ve sorun giderme](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-FAQ) | 🆘 [Yardım ve iletişim](SUPPORT.md) |

[Davranış kuralları](CODE_OF_CONDUCT.md) geçerlidir. Kısacası: nazik ol.

# Geliştiriciler için

| 🛠️ [Katkıda Bulunma](CONTRIBUTING.md) | 📘 [Geliştirici kılavuzu](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Güvenlik Politikası](SECURITY.md) |
| ✍️ [Kod imzalama politikası](CODE_SIGNING.md) | ♿ [Erişilebilirlik](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/tr-Home) |

# Lisans

[MIT](../../../LICENSE) – yalnızca lisansın İngilizce metni hukuken bağlayıcıdır.

Paketlenmiş Python programı ayrıca PySide6 (LGPLv3) ve PySide6-Fluent-Widgets (GPLv3) içerir ve bu nedenle GPLv3 koşullarıyla dağıtılır. Bu depodaki kaynak kod MIT olarak kalır. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Bu bir çeviridir. Esas olan İngilizce sürümdür.</sub>
