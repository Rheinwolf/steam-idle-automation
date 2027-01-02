# Kā piedalīties

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · **Latviešu** · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Šis ir tulkojums. Noteicošā ir angļu versija.

Paldies, ka gribat palīdzēt! Gaidīts ir katrs kļūdas ziņojums, ideja un tulkojums.

## Ziņot par kļūdu vai lūgt funkciju
1. Aizpildiet veidlapu: [Ziņot par kļūdu](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) vai [Ieteikt ideju](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Nav GitHub konta? Rakstiet uz [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Pasakiet, kura programma (Python vai tālruņa lietotne), kura versija un kāda ir jūsu sistēma.
3. Ja varat, pievienojiet `steam_idle.log` no mapes `Documents/Steam Idle Automation` – **vispirms izņemiet API atslēgas, sīkfailus un paroles.**

Drošības problēmas nekad nerakstiet parastā ziņā vai publiskā ierakstā: skatiet [SECURITY.md](SECURITY.md).

## Veikt izmaiņu
Izmaiņu pieprasījumus šajā repozitorijā var atvērt tikai uzturētājs, jo katra pieprasījuma numurs ir versijas numurs. Kodu tik un tā varat mainīt savā kopijā un to parādīt:
1. Izveidojiet repozitorija atzarojumu (fork) un tajā zaru no `main`.
2. Palaidiet testus:
   - Python: `python -m unittest discover -s tests` (jaunus testus rakstiet kā `unittest.TestCase`).
   - Tālruņa lietotne: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Ievietojiet saiti uz savu zaru: [Sākt diskusiju](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Projekta noteikumi
- **Valoda:** kods, komentāri un dokumentācija angļu valodā. Lietotājiem domātie teksti un dokumentācija ir arī 40 tulkojumā (`docs/i18n/<lang>/`); lūdzu, atjauniniet tos vai ierakstā pasakiet, ka tas vēl jāizdara.
- **Versiju numuri:** katra izmaiņa zarā `main` ir viena versija, un tās numurs ir kārtas skaitlis: 306. ir 3.0.6, 1648. ir 16.4.8. Izmaiņu pieprasījumam ir tas pats numurs, tāpēc uzturētājs to atver tikai tad, kad ir tā kārta.
- **Tikai savs konts:** nekādu funkciju citu cilvēku kontiem, krāpšanai daudzspēlētāju spēlēs vai anti-cheat apiešanai.
- **Sasniegumi pēc noklusējuma paliek izslēgti.**
- **Nekādu noslēpumu repozitorijā:** nekad neiesniedziet atslēgas, sīkfailus, paroles vai parakstīšanas failus.

## Rīcības kodekss
Piedaloties jūs piekrītat [rīcības kodeksam](CODE_OF_CONDUCT.md).
