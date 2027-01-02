<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 cluiche ag an am céanna. Gan stró ar bith." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · **Gaeilge**

</div>

## Bailigh am imeartha gan imirt

Bailíonn an clár seo am imeartha do do chluichí Steam, **suas le 32 ag an am céanna agus gan ceann amháin acu a thosú**. Cliceálann tú Tosaigh, faigheann tú cupán caife, agus oibríonn do leabharlann a bealach tríthi féin.

Ina theannta sin tagann éachtaí, cluichí saor in aisce, cártaí trádála, staitisticí agus aip do d’fhón. Tá sé go léir i bhfuinneog cheart: gan teirminéal, gan comhaid chumraíochta, gan céim sa ríomheolaíocht.

**[⬇️ Íoslódáil](#íoslódáil)** · **[🚀 Chun tosú](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Getting-Started)** · **[📖 Vicí](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Léigh é seo uair amháin sula dtosaíonn tú**
>
> **Cé a thóg é seo.** Scríobhann AI (Claude) an cód go léir, ní liomsa líne amháin de. Uaimse a thagann na smaointe, na gnéithe, an dearadh agus an tástáil. Níl ríomhchlárú agam, agus bainim an-taitneamh as mar sin féin. Deirim é sin go hoscailte, ionas gur féidir leat féin a chinneadh an bhfuil muinín agat as an gclár. Tá an cód foinseach go léir anseo agus tá cead ag aon duine é a sheiceáil.
>
> **Cén fáth a bhfuil sé ann.** Is téacs den chuid is mó, teirminéal agus comhaid chumraíochta iad go leor uirlisí dá leithéid. Bhí comhéadan uaim a thuigeann gach duine láithreach, le cianrialtán ar an bhfón agus gach a mbaineann leis.
>
> **Cad a cheapann Steam de.** Dada maith. Toirmisceann alt 4 den [Steam Subscriber Agreement](https://store.steampowered.com/subscriber_agreement/) cláir uathoibrithe agus luann sé am imeartha bréige mar shampla. Mar sin d’fhéadfadh Valve srian a chur le cuntas nó é a dhúnadh, fiú gan rabhadh. Is féidir a rialacha féin a bheith ag cluichí aonair freisin. Mar sin ná húsáid an clár ach le **do chuntas féin** agus **riamh le cluichí a bhfuil cosaint fhrithchaimiléireachta acu**: d’fhéadfadh toirmeasc a bheith mar thoradh air ansin. Tá díghlasáil éachtaí múchta de réir réamhshocraithe.
>
> **Dliteanas agus ceadúnas.** Úsáideann tú an clár ar do phriacal féin, níl aon bharánta ann. Tá an cód foinseach faoin [gceadúnas MIT](../../../LICENSE): tá cead agat é a úsáid, a athrú agus a roinnt fad a fhanann téacs an cheadúnais leis. Tá an clár ríomhaire críochnaithe faoin GPLv3 mar gheall ar an leabharlann fuinneog istigh ann. Níl aon bhaint ag an tionscadal seo le Valve Corporation. Is trádmharcanna de chuid Valve Corporation iad Steam agus lógó Steam.
>
> **Tá fáilte mhór roimh chabhair.** Mar níl ríomhchlárú agam, is fiú a dhá oiread gach leid: fabht, smaoineamh nó abairt chiotach, mar is é an AI a scríobhann na haistriúcháin freisin. Tá gach bealach faoi [Pobal](#pobal).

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

## Íoslódáil

| Do ghléas | An comhad seo ón [leathanach eisiúintí](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Ansin tosaigh Steam, oscail an clár agus cliceáil **Tástáil (2 nóim)**. Má thaispeánann Steam cluiche ag rith, oibríonn gach rud, agus déanann **▶ Tosaigh** an chuid eile. Ní iarrann an clár do phasfhocal Steam riamh.

📖 [Suiteáil](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Installation)

# Cad is féidir leis a dhéanamh

<sub>Tá na cluichí, na hainmneacha agus na huimhreacha i ngach pictiúr cumtha.</sub>

## ⏱ Am imeartha

Socraíonn tusa an sprioc, oibríonn an clár tríd an liosta: uaireanta seasta, an gnáth-am chun cluiche a chríochnú, nó go dtí gurbh fhiú a phraghas é. Má thosaíonn tú féin cluiche, déanann sé spás.

<img src="../../screenshots/ga/playtime.webp" alt="Am imeartha" width="100%">

📖 [Am imeartha](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Playtime)

## 🏆 Éachtaí

Féach cad atá ar iarraidh fós ó gach cluiche, agus díghlasáil é más mian leat. Cinneann tusa an luas agus an t-ord, chomh réchúiseach le fíorimreoirí más mian leat, in ionad gach rud laistigh de shoicind amháin.

<img src="../../screenshots/ga/achievements.webp" alt="Éachtaí" width="100%">

📖 [Éachtaí](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Achievements)

## 🎁 Cluichí saor in aisce agus cártaí trádála

Aimsíonn sé pacáistí Steam saor in aisce agus éilíonn sé sa chúlra iad, laistigh de theorainn Steam. Insíonn sé duit faoi chluichí saor in aisce ag Epic, GOG agus Prime, agus bailíonn sé cártaí trádála ar an mbealach más mian leat.

<img src="../../screenshots/ga/free-packages.webp" alt="Cluichí saor in aisce agus cártaí trádála" width="100%">

📖 [Pacáistí saor in aisce](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Free-Packages)

## 📚 Carn na náire

Gach rud a cheannaigh tú agus nár bhain tú leis riamh, leis an am a theastódh chun é a chríochnú. Ní chomhairtear ach fíoruaireanta, baintear idláil díobh. Bheadh sé amaideach caimiléireacht a dhéanamh ort féin ar aon nós.

<img src="../../screenshots/ga/library.webp" alt="Carn na náire" width="100%">

## 🎲 Oíche chluichí

Cuir tic leo siúd atá ag imirt anocht agus feicfidh tú cé na cluichí atá agaibh go léir, cad atá ar iarraidh ó chách agus cad a chosnaíonn sé. Mura féidir libh teacht ar aontú, tarraingíonn an clár crainn.

<img src="../../screenshots/ga/friends.webp" alt="Oíche chluichí" width="100%">

## 📊 Staitisticí

D’am imeartha iomlán, do rangú agus an lá a shroicheann tú an chéad chloch mhíle eile. As seo osclaíonn tú freisin athbhreithniú na bliana, an dialann imeartha, DLCanna ar iarraidh agus os cionn dosaen uirlis eile.

<img src="../../screenshots/ga/statistics.webp" alt="Staitisticí" width="100%">

📖 [Uirlisí breise](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Extra-Tools)

## 📱 Aip Android

Féach agus rialaigh gach rud ón tolg, sa bhaile agus ar an mbóthar, criptithe agus gan chuntas. Le giuirléid, fógraí agus athbhreithniú na bliana; is féidir léi í féin a nuashonrú.

<img src="../../screenshots/ga/android.webp" alt="Aip Android" width="100%">

📖 [Cianrialtán fóin](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Phone-Remote)

## 🍏 iPhone, iPad agus Mac

**iPhone agus iPad:** aip dá gcuid féin i gcuma ghloine Apple le gach rud a thaispeánann an aip Android, móide Siri agus Live Activities. Níl sí san App Store. Suiteálann tú í le [Sideloadly](https://sideloadly.io/) agus d’Apple ID saor in aisce; ligeann Apple di rith ar feadh 7 lá an uair ansin, agus athnuann Sideloadly ón ríomhaire í. Fanann giuirléidí agus fíorfhógraí brú múchta den chuid is mó le Apple ID saor in aisce.

<img src="../../screenshots/ga/iphone.webp" alt="iPhone, iPad agus Mac" width="100%">

**Mac:** an clár céanna agus atá ar Windows, do Macanna le Apple Silicon. Don chéad tosú, deaschliceáil air uair amháin agus roghnaigh **Open**, mar níl an aip ar eolas ag Apple. Ar Mac ní nochtann Steam cén cluiche atá á imirt agat féin, mar sin tá na gnéithe a fhanann leis sin ar iarraidh ansin.

## 🧭 Eisínteacht brabhsálaí

Taispeánann sí díreach ar leathanaigh Steam cé chomh fada is atá cluiche, cad is fiú é agus an bhfuil sé ag rith. Is féidir leat tosú agus stopadh as sin freisin.

<img src="../../screenshots/ga/browser.webp" alt="Eisínteacht brabhsálaí" width="100%">

## 🤖 Cúntóirí AI

Fiafraigh de Claude, ChatGPT nó cinn eile: “Cé chomh fada is atá mo leabharlann?” Níl cead acu léamh ach nuair a chasann tú air é, agus rialú ach tar éis an dara cead.

<img src="../../screenshots/ga/assistants.webp" alt="Cúntóirí AI" width="100%">

📖 [Cúntóirí AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-AI-Assistants) · [Líne na n-orduithe & mód freastalaí](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Command-Line-and-Server)

## 🎨 Cuma

Deich ndearadh nó do dhathanna féin, os cionn 1,800 cló, 41 theanga agus 3 chanúint. An Ghearmáinis Íochtarach san áireamh, mar go bhféadfaimis.

<img src="../../screenshots/ga/designs.webp" alt="Cuma" width="100%">

## 🔑 An dteastaíonn eochair API uaim?

Ní theastaíonn. Gan eochair léann an clár do leabharlann díreach ó Steam. Leis an [eochair saor in aisce](https://steamcommunity.com/dev/apikey) tá na huaireanta ó do ghléasanna eile ar eolas aige freisin, má tá sonraí do chluichí poiblí.

📖 [Le heochair API nó gan í?](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Getting-Started#le-heochair-api-nó-gan-í) · [Sonraí agus príobháideachas](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Data-and-Privacy)

# Mar a thosaigh sé go léir

Ní raibh sa chéad leagan ach líne amháin téacs. Bhí sé sin ar 13 Nollaig 2026.

**0.0.6 · An chéad fhíorfhuinneog** · 13 Nollaig 2026

<img src="../../history/v0.0.6.webp" alt="An chéad fhíorfhuinneog" width="100%">

**0.6.5 · An aip fóin** · 19 Nollaig 2026

<img src="../../history/v0.6.5.webp" alt="An aip fóin" width="100%">

**1.5.8 · An fhuinneog nua** · 22 Nollaig 2026

<img src="../../history/v1.5.8.webp" alt="An fhuinneog nua" width="100%">

**3.6.8 · Tagann an freastalaí Discord isteach** · 31 Nollaig 2026

<img src="../../history/v3.6.8.webp" alt="Tagann an freastalaí Discord isteach" width="100%">

**📜 [An scéal iomlán le gach nuashonrú mór agus pictiúir](HISTORY.md)** · [Treochlár](ROADMAP.md) · [Loga athruithe](CHANGELOG.md)

# Pobal

**[💬 Bí páirteach sa fhreastalaí Discord](https://discord.gg/tMVYPW7TgJ)**: fóraim do cheisteanna, fabhtanna agus mianta, móide gach nuashonrú i do theanga.

| 🐞 [Tuairiscigh fabht](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Mol smaoineamh](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Ceartaigh aistriúchán](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Tosaigh plé](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Ceisteanna coitianta agus fabhtcheartú](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-FAQ) | 🆘 [Cabhair agus teagmháil](SUPPORT.md) |

Tá an [cód iompair](CODE_OF_CONDUCT.md) i bhfeidhm. An leagan gearr: bí go deas.

# D’fhorbróirí

| 🛠️ [Ag cur leis](CONTRIBUTING.md) | 📘 [Treoir d’fhorbróirí](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Developer-Guide) | 🔌 [API cianda](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [API an bhrabhsálaí](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Polasaí slándála](SECURITY.md) |
| ✍️ [Polasaí sínithe cóid](CODE_SIGNING.md) | ♿ [Inrochtaineacht](ACCESSIBILITY.md) | 📖 [Vicí](https://github.com/Rheinwolf/steam-idle-automation/wiki/ga-Home) |

# Ceadúnas

[MIT](../../../LICENSE) – cuirtear aistriúcháin den leathanach seo ar fáil mar áis; is é an leagan Béarla an ceann údarásach.

Tá PySide6 (LGPLv3) agus PySide6-Fluent-Widgets (GPLv3) sa chlár Python pacáistithe freisin agus mar sin dáiltear é faoi théarmaí an GPLv3. Fanann an cód foinseach sa stóras seo faoi MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
