# Güvenlik Politikası

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · **Türkçe** · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Bu bir çeviridir. Esas alınan sürüm İngilizce olandır.

## Desteklenen sürümler
Güvenlik düzeltmelerini yalnızca **en son sürüm** alır. Bildirmeden önce güncelle – PC programı ve telefon uygulaması güncellemeleri kendileri kontrol eder.

| Sürüm | Destek |
|---|---|
| En son 3.x sürümü | ✅ |
| Eski sürümler | ❌ |

## Güvenlik açığı bildir
**Güvenlik sorunları için lütfen herkese açık issue açma.**

1. [Security sekmesine](https://github.com/Rheinwolf/steam-idle-automation/security) git ve **Report a vulnerability**'ye tıkla (özel bildirim, yalnızca bakımcı görür).
2. Neyin etkilendiğini (program, sürüm, sistem), nasıl yeniden oluşturulacağını ve bir saldırganın ne yapabileceğini anlat.
3. Gerçek API anahtarını, Steam çerezlerini veya şifreleri asla ekleme.

## Sonra ne olur
- **7 gün** içinde ilk yanıtı alırsın.
- Doğrulanan sorunlar en kısa sürede yeni bir sürümde düzeltilir, ciddi olanlar önce.
- İstersen değişiklik günlüğünde adın geçer.
- Sorundan herkese açık bahsetmeden önce bize düzeltmek için makul bir süre tanı.

## Özellikle hassas alanlar
- Free Packages için **Steam giriş çerezleri** (Windows Kimlik Bilgileri Yöneticisi'nde saklanır).
- `config.json` içindeki **Steam Web API anahtarı**.
- **Telefon kumandası:** yerel web sunucusu, eşleştirme kodu, TLS sertifikası ve pinning.
- `steam_api64.dll` / `steamclient64.dll` yükleyen **worker süreçleri**.
- **Güncelleme kontrolü ve kurulum dosyaları.**

## Kapsam dışı
- Birinin bilgisayarını veya Windows hesabını zaten kontrol etmesini gerektiren sorunlar.
- Steam'in kendi kuralları veya sınırları (örneğin ücretsiz lisans sınırı).
- Bizim dağıtmadığımız Steam, Windows veya diğer yazılımlardaki hatalar.
