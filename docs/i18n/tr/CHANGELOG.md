# Değişiklik Günlüğü

> 🌍 [English](../../../CHANGELOG.md) · Türkçe

Her iki programı ilgilendiren değişiklikler burada **bir kez**, en yenisi önce listelenir. Aşağıdaki iki program günlüğü yalnızca o programda değişenleri listeler.

Steam Idle Automation iki bağımsız programdan oluşur; her birinin kendi değişiklik günlüğü vardır:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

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
- **Testler:** +6 Python (`tests/test_catalog.py`, `tests/test_ach_potential.py`), +2 Flutter (`test/catalog_test.dart`, `test/ach_potential_test.dart`)
