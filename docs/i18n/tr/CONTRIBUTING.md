# Katkıda Bulunma

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · **Türkçe** · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Bu bir çeviridir. Esas alınan sürüm İngilizce olandır.

Yardım etmek istediğin için teşekkürler! Her hata bildirimi, fikir, çeviri ve pull request memnuniyetle karşılanır.

## Hata bildir veya özellik iste
1. [support@rheinwolf.net](mailto:support@rheinwolf.net) adresine ne olduğunu veya ne istediğini yaz.
2. Programı (Python veya telefon uygulaması), sürümü ve sistemini belirt.
3. Mümkünse `Belgeler/Steam Idle Automation` içindeki `steam_idle.log` dosyasını ekle – **önce API anahtarlarını, çerezleri ve şifreleri sil.**

Güvenlik sorunları asla normal bir mesaja veya herkese açık bir pull request'e yazılmaz: bkz. [SECURITY.md](SECURITY.md).

## Değişiklik yap
1. Depoyu fork'la ve `main`'den bir dal oluştur.
2. Testleri çalıştır:
   - Python: `python -m unittest discover -s tests` (yeni testleri `unittest.TestCase` olarak yaz).
   - Telefon uygulaması: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. `CHANGELOG.md` / `CHANGELOG-Python.md` / `CHANGELOG-Mobile.md` dosyasına bir kayıt ekle.
4. Bir pull request aç ve şablonu doldur.

## Proje kuralları
- **Dil:** kod, yorumlar ve belgeler İngilizce. Metinler ve belgeler 16 çeviride de var (`docs/i18n/<dil>/`); onları güncelle veya pull request'te eksik olduklarını yaz.
- **Sürüm numaraları:** `main` üzerindeki her değişiklik bir sürümdür ve numarası sırasıdır: 306. sürüm 3.0.6, 1648. sürüm 16.4.8. Pull request aynı numarayı taşır, bu yüzden onu yalnızca sırası gelince aç.
- **Yalnızca kendi hesabın:** başkalarının hesapları, çok oyunculu hile veya anti-cheat atlatma için özellik yok.
- **Başarımlar varsayılan olarak kapalı kalır.**
- **Depoda sır yok:** anahtarları, çerezleri, şifreleri veya imza dosyalarını asla commit'leme.

## Davranış Kuralları
Katılarak [Davranış Kurallarını](CODE_OF_CONDUCT.md) kabul etmiş olursun.
