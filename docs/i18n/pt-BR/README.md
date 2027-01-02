<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 jogos de uma vez. Esforço zero." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · **Português (BR)** · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Acumule tempo de jogo sem jogar

Este programa acumula tempo de jogo para os seus jogos da Steam, **até 32 ao mesmo tempo e sem iniciar nenhum deles**. Você clica em Iniciar, vai buscar um café e a sua biblioteca avança sozinha.

Além disso, há conquistas, jogos grátis, cartas colecionáveis, estatísticas e um app para o celular. Tudo em uma janela de verdade: sem terminal, sem arquivos de configuração, sem diploma de informática.

**[⬇️ Baixar](#baixar)** · **[🚀 Primeiros passos](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Leia uma vez antes de começar**
>
> **Quem fez isto.** Uma IA (Claude) escreve todo o código, nenhuma linha é minha. As ideias, as funções, o design e os testes são meus. Não sei programar e, mesmo assim, me divirto demais. Digo isso abertamente para que você decida se confia no programa. Todo o código-fonte está aqui e qualquer pessoa pode conferir.
>
> **Por que existe.** Muitas ferramentas parecidas são basicamente texto, terminal e arquivos de configuração. Eu queria uma interface que todo mundo entende na hora, com controle remoto pelo celular e tudo a que se tem direito.
>
> **O que a Steam acha disso.** Nada de bom. A seção 4 do [Acordo de Assinatura do Steam](https://store.steampowered.com/subscriber_agreement/) proíbe programas automatizados e cita o tempo de jogo simulado como exemplo. Por isso a Valve pode restringir ou encerrar uma conta, mesmo sem aviso. Alguns jogos também têm regras próprias. Use o programa somente com a **sua própria** conta e **nunca com jogos que têm proteção anti-cheat**: nesses, pode dar banimento. O desbloqueio de conquistas vem desativado de fábrica.
>
> **Responsabilidade e licença.** Você usa o programa por sua conta e risco, sem nenhuma garantia. O código-fonte está sob a [licença MIT](../../../LICENSE): você pode usar, modificar e compartilhar, desde que o texto da licença acompanhe. O programa pronto para PC está sob a GPLv3 por causa da biblioteca de janelas que contém. Este projeto não é afiliado à Valve Corporation. Steam e o logotipo da Steam são marcas da Valve Corporation.
>
> **Toda ajuda é muito bem-vinda.** Como não sei programar, cada dica vale em dobro: um erro, uma ideia ou uma frase torta, porque a IA também escreve as traduções. Todos os caminhos estão em [Comunidade](#comunidade).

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

## Baixar

| Seu aparelho | Este arquivo da [página de versões](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Depois inicie a Steam, abra o programa e clique em **Teste (2 min)**. Se a Steam mostrar um jogo em execução, está tudo funcionando, e **▶ Iniciar** faz o resto. O programa nunca pede a sua senha da Steam.

📖 [Instalação](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Installation)

# O que ele faz

<sub>Os jogos, nomes e números em todas as imagens são inventados.</sub>

## ⏱ Tempo de jogo

Você define a meta, o programa percorre a lista: horas fixas, o tempo normal para zerar um jogo ou até ele ter valido o preço. Se você mesmo iniciar um jogo, ele abre espaço.

<img src="../../../docs/screenshots/pt-BR/playtime.webp" alt="Tempo de jogo" width="100%">

📖 [Tempo de jogo](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Playtime)

## 🏆 Conquistas

Veja o que falta em cada jogo e desbloqueie, se quiser. O ritmo e a ordem são seus, se preferir com a calma de jogadores de verdade em vez de tudo em um segundo.

<img src="../../../docs/screenshots/pt-BR/achievements.webp" alt="Conquistas" width="100%">

📖 [Conquistas](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Achievements)

## 🎁 Jogos grátis e cartas colecionáveis

Encontra pacotes gratuitos da Steam e resgata em segundo plano, dentro do limite da Steam. Avisa sobre jogos grátis na Epic, GOG e Prime e, se quiser, também coleta as cartas colecionáveis.

<img src="../../../docs/screenshots/pt-BR/free-packages.webp" alt="Jogos grátis e cartas colecionáveis" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Free-Packages)

## 📚 Pilha da vergonha

Tudo o que você comprou e nunca tocou, com o tempo que precisaria para zerar. Só contam horas de verdade, o idling é descontado. Trapacear contra si mesmo seria bobagem.

<img src="../../../docs/screenshots/pt-BR/library.webp" alt="Pilha da vergonha" width="100%">

## 🎲 Noite de jogos

Marque quem joga hoje e veja quais jogos todos vocês têm, o que falta a quem e quanto custa. Se não chegarem a um acordo, o programa sorteia.

<img src="../../../docs/screenshots/pt-BR/friends.webp" alt="Noite de jogos" width="100%">

## 📊 Estatísticas

Seu tempo total de jogo, sua posição e o dia em que você alcança a próxima marca. Daqui você também abre a retrospectiva do ano, o diário de jogo, as DLCs que faltam e mais de uma dúzia de outras ferramentas.

<img src="../../../docs/screenshots/pt-BR/statistics.webp" alt="Estatísticas" width="100%">

📖 [Ferramentas extras](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Extra-Tools)

## 📱 App para Android

Ver e controlar tudo do sofá, em casa e na rua, criptografado e sem conta. Com widget, notificações e retrospectiva do ano; ele sabe se atualizar sozinho.

<img src="../../../docs/screenshots/pt-BR/android.webp" alt="App para Android" width="100%">

📖 [Controle pelo celular](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Phone-Remote)

## 🍏 iPhone, iPad e Mac

**iPhone e iPad:** um app próprio com o visual de vidro da Apple e tudo o que o app para Android mostra, mais Siri e Atividades ao Vivo. Ele não está na App Store. Você instala com o [Sideloadly](https://sideloadly.io/) e a sua Conta Apple gratuita; a Apple então o deixa funcionar 7 dias por vez, e o Sideloadly o renova pelo PC. Widgets e notificações push de verdade geralmente ficam desativados com uma Conta Apple gratuita.

<img src="../../../docs/screenshots/pt-BR/iphone.webp" alt="iPhone, iPad e Mac" width="100%">

**Mac:** o mesmo programa do Windows, para Macs com Apple Silicon. Na primeira vez, clique com o botão direito e escolha **Abrir**, porque a Apple não conhece o app. No Mac, a Steam não revela qual jogo você mesmo está jogando, por isso faltam ali as funções que esperam por isso.

## 🧭 Extensão do navegador

Mostra direto nas páginas da Steam como está um jogo, quanto ele vale e se está em execução. Dali também dá para iniciar e parar.

<img src="../../../docs/screenshots/pt-BR/browser.webp" alt="Extensão do navegador" width="100%">

## 🤖 Assistentes de IA

Pergunte ao Claude, ChatGPT ou outros: “Como está a minha biblioteca?” Eles só podem ler quando você ativa, e controlar só com um segundo sim.

<img src="../../../docs/screenshots/pt-BR/assistants.webp" alt="Assistentes de IA" width="100%">

📖 [Assistentes de IA (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-AI-Assistants) · [Linha de comando e modo servidor](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Command-Line-and-Server)

## 🎨 Aparência

Dez designs ou as suas próprias cores, mais de 1.800 fontes, 41 idiomas e 3 dialetos. Baixo-alemão incluído, porque dava.

<img src="../../../docs/screenshots/pt-BR/designs.webp" alt="Aparência" width="100%">

## 🔑 Preciso de uma chave de API?

Não. Sem chave, o programa lê a sua biblioteca direto da Steam. Com a [chave gratuita](https://steamcommunity.com/dev/apikey), ele conhece também as horas dos seus outros aparelhos, se os detalhes dos seus jogos forem públicos.

📖 [Com ou sem chave de API?](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Getting-Started#com-ou-sem-chave-de-api) · [Dados e privacidade](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Data-and-Privacy)

# Como tudo começou

A primeira versão era exatamente uma linha de texto. Foi em 13 de dezembro de 2026.

**0.0.6 · A primeira janela de verdade** · 13 de dezembro de 2026

<img src="../../../docs/history/v0.0.6.webp" alt="A primeira janela de verdade" width="100%">

**0.6.5 · O app para celular** · 19 de dezembro de 2026

<img src="../../../docs/history/v0.6.5.webp" alt="O app para celular" width="100%">

**1.5.8 · A nova janela** · 22 de dezembro de 2026

<img src="../../../docs/history/v1.5.8.webp" alt="A nova janela" width="100%">

**3.6.8 · O servidor do Discord conta tudo** · 31 de dezembro de 2026

<img src="../../../docs/history/v3.6.8.webp" alt="O servidor do Discord conta tudo" width="100%">

**📜 [A história completa com todas as grandes atualizações e imagens](HISTORY.md)** · [Roteiro](ROADMAP.md) · [Registro de alterações](CHANGELOG.md)

# Comunidade

**[💬 Entre no servidor do Discord](https://discord.gg/tMVYPW7TgJ)**: fóruns para perguntas, erros e pedidos, além de cada atualização no seu idioma.

| 🐞 [Relatar um bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Sugerir uma ideia](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Corrigir uma tradução](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Iniciar uma discussão](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ e solução de problemas](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-FAQ) | 🆘 [Ajuda e contato](SUPPORT.md) |

Vale o [código de conduta](CODE_OF_CONDUCT.md). Resumindo: seja legal.

# Para desenvolvedores

| 🛠️ [Como contribuir](CONTRIBUTING.md) | 📘 [Guia do desenvolvedor](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Política de segurança](SECURITY.md) |
| ✍️ [Política de assinatura de código](CODE_SIGNING.md) | ♿ [Acessibilidade](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Home) |

# Licença

[MIT](../../../LICENSE) – apenas o texto em inglês da licença tem validade jurídica.

O programa Python empacotado também contém PySide6 (LGPLv3) e PySide6-Fluent-Widgets (GPLv3) e, por isso, é distribuído sob os termos da GPLv3. O código-fonte deste repositório continua MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Esta é uma tradução. Vale a versão em inglês.</sub>
