<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 jogos de uma vez. Esforço zero." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · **Português (Portugal)** · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Acumule tempo de jogo sem jogar

Este programa acumula tempo de jogo para os seus jogos do Steam, **até 32 ao mesmo tempo e sem iniciar nenhum deles**. Clique em Iniciar, vá buscar um café e a sua biblioteca avança sozinha.

Além disso, há proezas, jogos grátis, cartas colecionáveis, estatísticas e uma app para o telemóvel. Tudo numa janela de verdade: sem terminal, sem ficheiros de configuração, sem diploma de informática.

**[⬇️ Transferir](#transferir)** · **[🚀 Primeiros passos](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Leia uma vez antes de começar**
>
> **Quem fez isto.** Uma IA (Claude) escreve todo o código, nem uma linha é minha. As ideias, as funções, o design e os testes são meus. Não sei programar e, mesmo assim, divirto-me à grande. Digo-o abertamente para que possa decidir se confia no programa. Todo o código-fonte está aqui e qualquer pessoa o pode verificar.
>
> **Porque existe.** Muitas ferramentas parecidas são sobretudo texto, terminal e ficheiros de configuração. Eu queria uma interface que toda a gente percebesse de imediato, com controlo remoto pelo telemóvel e tudo a que se tem direito.
>
> **O que o Steam acha disto.** Nada de bom. A secção 4 do [Acordo de Subscrição do Steam](https://store.steampowered.com/subscriber_agreement/) proíbe programas automatizados e dá o tempo de jogo simulado como exemplo. Por isso, a Valve pode restringir ou encerrar uma conta, mesmo sem aviso. Alguns jogos têm ainda regras próprias. Use o programa apenas com **a sua própria** conta e **nunca com jogos que têm proteção anti-cheat**: nesses, pode ser banido. O desbloqueio de proezas vem desativado de fábrica.
>
> **Responsabilidade e licença.** Usa o programa por sua conta e risco, sem qualquer garantia. O código-fonte está sob a [licença MIT](../../../LICENSE): pode usá-lo, modificá-lo e partilhá-lo, desde que o texto da licença o acompanhe. O programa pronto para PC está sob a GPLv3, por causa da biblioteca de janelas que contém. Este projeto não está ligado à Valve Corporation. Steam e o logótipo do Steam são marcas da Valve Corporation.
>
> **Toda a ajuda é muito bem-vinda.** Como não sei programar, cada dica vale a dobrar: um erro, uma ideia ou uma frase torta, porque a IA também escreve as traduções. Todos os caminhos estão em [Comunidade](#comunidade).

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

## Transferir

| O seu aparelho | Este ficheiro da [página de versões](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Depois inicie o Steam, abra o programa e clique em **Teste (2 min)**. Se o Steam mostrar um jogo em execução, está tudo a funcionar, e **▶ Iniciar** trata do resto. O programa nunca pede a sua palavra-passe do Steam.

📖 [Instalação](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Installation)

# O que ele permite

<sub>Os jogos, nomes e números em todas as imagens são inventados.</sub>

## ⏱ Tempo de jogo

Define a meta e o programa percorre a lista: horas fixas, o tempo normal para acabar um jogo ou até o jogo ter valido o que custou. Se iniciar um jogo por si, o programa dá-lhe lugar.

<img src="../../screenshots/pt-PT/playtime.webp" alt="Tempo de jogo" width="100%">

📖 [Tempo de jogo](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Playtime)

## 🏆 Proezas

Veja o que falta em cada jogo e desbloqueie-o, se quiser. O ritmo e a ordem são consigo, se preferir com a calma de jogadores de verdade em vez de tudo num segundo.

<img src="../../screenshots/pt-PT/achievements.webp" alt="Proezas" width="100%">

📖 [Proezas](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Achievements)

## 🎁 Jogos grátis e cartas colecionáveis

O programa encontra pacotes gratuitos do Steam e resgata-os em segundo plano, dentro do limite do Steam. Avisa sobre jogos grátis na Epic, na GOG e no Prime e, se quiser, recolhe também as cartas colecionáveis.

<img src="../../screenshots/pt-PT/free-packages.webp" alt="Jogos grátis e cartas colecionáveis" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Free-Packages)

## 📚 Pilha da vergonha

Tudo o que comprou e nunca tocou, com o tempo de que precisaria para acabar. Só contam horas de verdade, o idling é descontado. Fazer batota contra si próprio seria um disparate.

<img src="../../screenshots/pt-PT/library.webp" alt="Pilha da vergonha" width="100%">

## 🎲 Noite de jogos

Marque quem joga hoje e veja que jogos todos têm, o que falta a quem e quanto custa. Se não chegarem a acordo, o programa tira à sorte.

<img src="../../screenshots/pt-PT/friends.webp" alt="Noite de jogos" width="100%">

## 📊 Estatísticas

O seu tempo total de jogo, a sua posição e o dia em que alcança a próxima marca. A partir daqui abrem-se também a retrospetiva do ano, o diário de jogo, os DLC que faltam e mais de uma dúzia de outras ferramentas.

<img src="../../screenshots/pt-PT/statistics.webp" alt="Estatísticas" width="100%">

📖 [Ferramentas extras](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Extra-Tools)

## 📱 App para Android

Ver e controlar tudo a partir do sofá, em casa e fora dela, encriptado e sem conta. Com widget, notificações e retrospetiva do ano, e atualiza-se sozinha.

<img src="../../screenshots/pt-PT/android.webp" alt="App para Android" width="100%">

📖 [Controlo pelo telemóvel](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Phone-Remote)

## 🍏 iPhone, iPad e Mac

**iPhone e iPad:** uma app própria com o visual de vidro da Apple e tudo o que a app para Android mostra, mais Siri e Atividades em direto. Não está na App Store. Instala-se com o [Sideloadly](https://sideloadly.io/) e a sua Conta Apple gratuita; a Apple deixa-a então funcionar 7 dias de cada vez, e o Sideloadly renova-a a partir do PC. Widgets e notificações push de verdade ficam normalmente desativados com uma Conta Apple gratuita.

<img src="../../screenshots/pt-PT/iphone.webp" alt="iPhone, iPad e Mac" width="100%">

**Mac:** o mesmo programa do Windows, para Macs com Apple Silicon. Na primeira vez, clique com o botão direito e escolha **Abrir**, porque a Apple não conhece a app. No Mac, o Steam não revela que jogo está a jogar, por isso faltam ali as funções que dependem disso.

## 🧭 Extensão do navegador

Mostra diretamente nas páginas do Steam em que ponto está um jogo, quanto vale e se está em execução. Dali também o pode iniciar e parar.

<img src="../../screenshots/pt-PT/browser.webp" alt="Extensão do navegador" width="100%">

## 🤖 Assistentes de IA

Pergunte ao Claude, ao ChatGPT ou a outros: “Como está a minha biblioteca?” Só podem ler quando o ativar, e controlar só com um segundo sim.

<img src="../../screenshots/pt-PT/assistants.webp" alt="Assistentes de IA" width="100%">

📖 [Assistentes de IA (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-AI-Assistants) · [Linha de comando e modo servidor](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Command-Line-and-Server)

## 🎨 Aparência

Dez designs ou as suas próprias cores, mais de 1800 fontes, 41 idiomas e 3 dialetos. Baixo-alemão incluído, porque podíamos.

<img src="../../screenshots/pt-PT/designs.webp" alt="Aparência" width="100%">

## 🔑 Preciso de uma chave de API?

Não. Sem chave, o programa lê a sua biblioteca diretamente do Steam. Com a [chave gratuita](https://steamcommunity.com/dev/apikey), fica a conhecer também as horas dos seus outros aparelhos, se os detalhes dos seus jogos forem públicos.

📖 [Com ou sem chave de API?](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Getting-Started#com-ou-sem-chave-de-api) · [Dados e privacidade](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Data-and-Privacy)

# Como tudo começou

A primeira versão era exatamente uma linha de texto. Foi a 13 de dezembro de 2026.

**0.0.6 · A primeira janela de verdade** · 13 de dezembro de 2026

<img src="../../history/v0.0.6.webp" alt="A primeira janela de verdade" width="100%">

**0.6.5 · A app para telemóvel** · 19 de dezembro de 2026

<img src="../../history/v0.6.5.webp" alt="A app para telemóvel" width="100%">

**1.5.8 · A nova janela** · 22 de dezembro de 2026

<img src="../../history/v1.5.8.webp" alt="A nova janela" width="100%">

**3.6.8 · O servidor do Discord conta tudo** · 31 de dezembro de 2026

<img src="../../history/v3.6.8.webp" alt="O servidor do Discord conta tudo" width="100%">

**📜 [A história completa com todas as grandes atualizações e imagens](HISTORY.md)** · [Roteiro](ROADMAP.md) · [Registo de alterações](CHANGELOG.md)

# Comunidade

**[💬 Entre no servidor do Discord](https://discord.gg/tMVYPW7TgJ)**: fóruns para perguntas, erros e pedidos, e cada atualização no seu idioma.

| 🐞 [Comunicar um erro](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Sugerir uma ideia](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Corrigir uma tradução](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Iniciar uma discussão](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ e resolução de problemas](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-FAQ) | 🆘 [Ajuda e contacto](SUPPORT.md) |

Aplica-se o [código de conduta](CODE_OF_CONDUCT.md). Em resumo: seja simpático.

# Para programadores

| 🛠️ [Como contribuir](CONTRIBUTING.md) | 📘 [Guia do programador](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Política de segurança](SECURITY.md) |
| ✍️ [Política de assinatura de código](CODE_SIGNING.md) | ♿ [Acessibilidade](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-PT-Home) |

# Licença

[MIT](../../../LICENSE) – as traduções desta página são fornecidas por comodidade; prevalece a versão em inglês.

O programa Python empacotado também contém PySide6 (LGPLv3) e PySide6-Fluent-Widgets (GPLv3), pelo que é distribuído nos termos da GPLv3. O código-fonte neste repositório continua MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
