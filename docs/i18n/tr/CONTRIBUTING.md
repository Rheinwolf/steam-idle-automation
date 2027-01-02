# Katkıda Bulunma

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · **Türkçe** · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Bu bir çeviridir. Esas alınan sürüm İngilizce olandır.

Yardım etmek istediğin için teşekkürler! Her hata bildirimi, fikir ve çeviri memnuniyetle karşılanır.

## Hata bildir veya özellik iste
1. Formu doldur: [Hata bildir](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) veya [Fikir öner](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). GitHub hesabın yok mu? [support@rheinwolf.net](mailto:support@rheinwolf.net) adresine yaz.
2. Programı (Python veya telefon uygulaması), sürümü ve sistemini belirt.
3. Mümkünse `Belgeler/Steam Idle Automation` içindeki `steam_idle.log` dosyasını ekle – **önce API anahtarlarını, çerezleri ve şifreleri sil.**

Güvenlik sorunları asla normal bir mesaja veya herkese açık bir gönderiye yazılmaz: bkz. [SECURITY.md](SECURITY.md).

## Değişiklik yap
Bu depoda pull request'leri yalnızca projenin sahibi açabilir, çünkü her pull request numarası bir sürüm numarasıdır. Yine de kodu kendi kopyanda değiştirip gösterebilirsin:
1. Depoyu fork'la ve `main`'den bir dal oluştur.
2. Testleri çalıştır:
   - Python: `python -m unittest discover -s tests` (yeni testleri `unittest.TestCase` olarak yaz).
   - Telefon uygulaması: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Dalının bağlantısını paylaş: [Tartışma başlat](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Proje kuralları
- **Dil:** kod, yorumlar ve belgeler İngilizce. Metinler ve belgeler 40 çeviride de var (`docs/i18n/<dil>/`); onları güncelle veya gönderinde eksik olduklarını yaz.
- **Sürüm numaraları:** `main` üzerindeki her değişiklik bir sürümdür ve numarası sırasıdır: 306. sürüm 3.0.6, 1648. sürüm 16.4.8. Pull request aynı numarayı taşır, bu yüzden projenin sahibi onu yalnızca sırası gelince açar.
- **Yalnızca kendi hesabın:** başkalarının hesapları, çok oyunculu hile veya anti-cheat atlatma için özellik yok.
- **Başarımlar varsayılan olarak kapalı kalır.**
- **Depoda sır yok:** anahtarları, çerezleri, şifreleri veya imza dosyalarını asla commit'leme.

## Davranış Kuralları
Katılarak [Davranış Kurallarını](CODE_OF_CONDUCT.md) kabul etmiş olursun.
