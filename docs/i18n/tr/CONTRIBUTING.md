# Katkıda Bulunma

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · **Türkçe** · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Bu bir çeviridir. Esas alınan sürüm İngilizce olandır.

Yardım etmek istediğin için teşekkürler! Her hata bildirimi, fikir, çeviri ve pull request memnuniyetle karşılanır.

## Hata bildir veya özellik iste
1. Önce [mevcut issue'larda](https://github.com/Rheinwolf/steam-idle-automation/issues) ara.
2. **Bug report** veya **Feature request** formuyla yeni bir issue aç.
3. Programı (Python/Tkinter, Flutter/Dart veya telefon uygulaması), sürümü ve sistemini belirt.
4. Mümkünse `Belgeler/Steam Idle Automation` içindeki `steam_idle.log` dosyasını ekle – **önce API anahtarlarını, çerezleri ve şifreleri sil.**

Güvenlik sorunları asla herkese açık bir issue'ya yazılmaz: bkz. [SECURITY.md](SECURITY.md).

## Değişiklik yap
1. Depoyu fork'la ve `main`'den bir dal oluştur.
2. İki masaüstü programını eşit tut: `src/steam_idle/` içindeki bir özellik genellikle `flutter_preview/lib/` içinde de gerekir.
3. Testleri çalıştır:
   - Python: `python -m unittest discover -s tests` (yeni testleri `unittest.TestCase` olarak yaz).
   - Flutter: `cd flutter_preview && flutter test`.
   - Telefon uygulaması: `cd mobile && flutter test`.
4. `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md` dosyasına bir kayıt ekle.
5. Bir pull request aç ve şablonu doldur.

## Proje kuralları
- **Dil:** kod, yorumlar ve belgeler İngilizce. Metinler ve belgeler 16 çeviride de var (`docs/i18n/<dil>/`); onları güncelle veya pull request'te eksik olduklarını yaz.
- **Sürüm numaraları:** tüm programlar için tek ortak numara, iki haneli kısım yok (3.2.9'dan sonra 3.3.0 gelir). Küçük düzeltmeler yalnızca son kısmı artırır.
- **Yalnızca kendi hesabın:** başkalarının hesapları, çok oyunculu hile veya anti-cheat atlatma için özellik yok.
- **Başarımlar varsayılan olarak kapalı kalır.**
- **Depoda sır yok:** anahtarları, çerezleri, şifreleri veya imza dosyalarını asla commit'leme.

## Davranış Kuralları
Katılarak [Davranış Kurallarını](CODE_OF_CONDUCT.md) kabul etmiş olursun.
