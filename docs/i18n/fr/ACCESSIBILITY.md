# Accessibilité

> 🌍 [English](../../../ACCESSIBILITY.md) · [Deutsch](../de/ACCESSIBILITY.md) · **Français** · [Español](../es/ACCESSIBILITY.md) · [Italiano](../it/ACCESSIBILITY.md) · [Português (BR)](../pt-BR/ACCESSIBILITY.md) · [Nederlands](../nl/ACCESSIBILITY.md) · [Polski](../pl/ACCESSIBILITY.md) · [Русский](../ru/ACCESSIBILITY.md) · [Українська](../uk/ACCESSIBILITY.md) · [Türkçe](../tr/ACCESSIBILITY.md) · [日本語](../ja/ACCESSIBILITY.md) · [简体中文](../zh-CN/ACCESSIBILITY.md) · [繁體中文](../zh-TW/ACCESSIBILITY.md) · [한국어](../ko/ACCESSIBILITY.md) · [العربية](../ar/ACCESSIBILITY.md) · [हिन्दी](../hi/ACCESSIBILITY.md)

> ℹ️ Ceci est une traduction. La version anglaise fait foi.

Nous voulons que tout le monde puisse utiliser Steam Idle Automation.

## Ce que nous faisons
- **Couleurs :** thèmes sombres avec un fort contraste du texte ; le programme Flutter propose trois thèmes (Steam Neon, Arcade Trophy, Minimal Studio).
- **Clavier :** les fonctions principales sont accessibles au clavier (Tab, Entrée, Espace, flèches dans les tableaux).
- **Textes clairs :** langage court et simple, explications au survol.
- **Langues :** anglais et allemand dans les programmes ; documentation en 17 langues.
- **Mise à l'échelle :** les programmes suivent la mise à l'échelle de Windows, macOS et Linux.
- **Application mobile :** suit la taille du texte système d'Android et de l'iPhone.

## Environnements pris en charge
- Windows 10/11, macOS 12+ (Apple Silicon), Linux (x86_64, arm64).
- Android 7+ et iPhone (iOS 15+) pour l'application mobile.

## Limites connues
- Le programme Python/Tkinter n'a qu'un thème sombre et une prise en charge basique des lecteurs d'écran (NVDA, JAWS, Narrateur, VoiceOver), car Tkinter fournit peu d'informations d'accessibilité.
- Les grands tableaux sont difficiles avec un lecteur d'écran ; le programme Flutter fait mieux.
- Certaines couleurs d'état (vert/rouge) ont besoin du texte à côté pour être claires pour les daltoniens.

## Signaler un obstacle
Ouvre une issue avec le formulaire **Bug report** et ajoute le mot `accessibility`. Indique le programme, la technologie d'assistance et ce qui n'a pas marché. Nous traitons les obstacles comme des bugs.
