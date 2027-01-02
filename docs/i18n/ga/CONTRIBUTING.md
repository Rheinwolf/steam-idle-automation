# Ag cur leis

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · **Gaeilge**

> ℹ️ Is aistriúchán é seo. Is é an leagan Béarla an ceann údarásach.

Go raibh maith agat as cabhair a thairiscint! Tá fáilte roimh gach tuairisc fabhta, smaoineamh agus aistriúchán.

## Tuairiscigh fabht nó iarr gné
1. Líon an fhoirm: [Tuairiscigh fabht](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) nó [Mol smaoineamh](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Gan cuntas GitHub? Scríobh chuig [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Inis dúinn cén clár (Python nó aip fóin), an leagan agus do chóras.
3. Ceangail `steam_idle.log` ó `Documents/Steam Idle Automation` más féidir leat – **bain eochracha API, fianáin agus pasfhocail ar dtús.**

Ní théann fadhbanna slándála isteach i ngnáth-theachtaireacht ná i bpostáil phoiblí riamh: féach [SECURITY.md](SECURITY.md).

## Déan athrú
Níl pull requests sa stóras seo oscailte ach don chothaitheoir, mar is uimhir leagain gach uimhir pull request. Is féidir leat an cód a athrú i do chóip féin agus é a thaispeáint fós:
1. Déan fork den stóras agus cruthaigh brainse ó `main`.
2. Rith na tástálacha:
   - Python: `python -m unittest discover -s tests` (scríobh tástálacha nua mar `unittest.TestCase`).
   - Aip fóin: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Postáil an nasc chuig do bhrainse: [Tosaigh plé](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Rialacha an tionscadail
- **Teanga:** cód, tráchtanna agus doiciméid i mBéarla. Tá téacsanna agus doiciméid d’úsáideoirí ann i 40 aistriúchán freisin (`docs/i18n/<lang>/`); nuashonraigh iad nó abair i do phostáil go bhfuil gá leis fós.
- **Uimhreacha leagain:** is leagan amháin gach athrú ar `main`, agus is é an comhaireamh a uimhir: is é an 306ú ceann 3.0.6, an 1648ú ceann 16.4.8. Tá an uimhir chéanna ag an pull request, mar sin ní osclaíonn an cothaitheoir é ach nuair is é an chéad cheann eile é.
- **Do chuntas féin amháin:** gan gnéithe do chuntais daoine eile, do chaimiléireacht ilimreora ná chun frithchaimiléireacht a sheachaint.
- **Fanann éachtaí múchta de réir réamhshocraithe.**
- **Gan rúin sa stóras:** ná déan commit d’eochracha, d’fhianáin, de phasfhocail ná de chomhaid sínithe riamh.

## Cód iompair
Trí pháirt a ghlacadh aontaíonn tú leis an [gcód iompair](CODE_OF_CONDUCT.md).
