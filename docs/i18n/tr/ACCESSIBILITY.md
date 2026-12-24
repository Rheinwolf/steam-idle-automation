# Erişilebilirlik

> 🌍 [English](../../../ACCESSIBILITY.md) · [Deutsch](../de/ACCESSIBILITY.md) · [Français](../fr/ACCESSIBILITY.md) · [Español](../es/ACCESSIBILITY.md) · [Italiano](../it/ACCESSIBILITY.md) · [Português (BR)](../pt-BR/ACCESSIBILITY.md) · [Nederlands](../nl/ACCESSIBILITY.md) · [Polski](../pl/ACCESSIBILITY.md) · [Русский](../ru/ACCESSIBILITY.md) · [Українська](../uk/ACCESSIBILITY.md) · **Türkçe** · [日本語](../ja/ACCESSIBILITY.md) · [简体中文](../zh-CN/ACCESSIBILITY.md) · [繁體中文](../zh-TW/ACCESSIBILITY.md) · [한국어](../ko/ACCESSIBILITY.md) · [العربية](../ar/ACCESSIBILITY.md) · [हिन्दी](../hi/ACCESSIBILITY.md)

> ℹ️ Bu bir çeviridir. Esas alınan sürüm İngilizce olandır.

Herkesin Steam Idle Automation'ı kullanabilmesini istiyoruz.

## Ne yapıyoruz
- **Renkler:** güçlü metin kontrastlı koyu tasarımlar; Flutter programı üç tema sunar (Steam Neon, Arcade Trophy, Minimal Studio).
- **Klavye:** ana işlevlere klavyeyle ulaşılabilir (Tab, Enter, Boşluk, tablolarda ok tuşları).
- **Anlaşılır metinler:** kısa, sade dil ve fareyle üzerine gelince açıklamalar.
- **Diller:** programlarda İngilizce ve Almanca; belgeler 17 dilde.
- **Ölçekleme:** programlar Windows, macOS ve Linux ekran ölçeklemesini izler.
- **Telefon uygulaması:** Android ve iPhone'un sistem yazı boyutunu izler.

## Desteklenen ortamlar
- Windows 10/11, macOS 14+ (Apple Silicon), Linux (x86_64, arm64).
- Telefon uygulaması için Android 7+ ve iPhone (iOS 15+).

## Bilinen sınırlamalar
- Python programında birkaç açık ve koyu tasarım ile ayarlanabilir metin boyutu vardır. Ekran okuyucularla (NVDA, JAWS, Ekran Okuyucusu, VoiceOver) ne kadar iyi çalıştığı henüz sistemli olarak test edilmedi.
- Büyük tablolar ekran okuyucuyla zordur; Flutter programı burada daha iyidir.
- Bazı durum renkleri (yeşil/kırmızı) renk körleri için anlaşılır olmak üzere yanındaki metne ihtiyaç duyar.

## Engel bildir
**Bug report** formuyla bir issue aç ve `accessibility` kelimesini ekle. Programı, yardımcı teknolojiyi ve neyin yanlış gittiğini belirt. Engelleri hata gibi ele alırız.
