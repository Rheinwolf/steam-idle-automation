# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

> [!IMPORTANT]
> **Como este app é feito**
>
> Todo o código foi escrito por uma IA (Claude). Eu não escrevi uma única linha. As ideias, os recursos e o design são meus.
>
> Não sei programar, mas me divirto muito desenvolvendo e testando este app.
>
> Por que ele existe? Muitas ferramentas parecidas são basicamente texto, terminal e arquivos de configuração. Eu queria uma interface de verdade, que qualquer pessoa entenda, com controle remoto pelo celular e tudo mais.
>
> **Sua ajuda é muito bem-vinda!** Encontrou um erro, tem uma ideia ou conhece uma forma melhor de dizer algo? A IA também escreve as traduções, então correções no seu idioma ajudam muito. Conte para mim no [servidor do Discord](https://discord.gg/tMVYPW7TgJ) ou por um dos caminhos em [Ajuda e contato](SUPPORT.md). Fico feliz com qualquer apoio.
>
> **🐞 [Relatar um bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) · 💡 [Sugerir uma ideia](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) · 🌍 [Corrigir uma tradução](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) · 💬 [Iniciar uma discussão](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)**

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-22-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · **Português (BR)** · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md)

> ℹ️ Esta é uma tradução. A versão em inglês é a que prevalece.

Uma caixa de ferramentas tudo-em-um com interface gráfica para a **sua própria** biblioteca Steam: acumula tempo de jogo, desbloqueia conquistas no seu ritmo (opcional, desativado por padrão), resgata pacotes gratuitos da Steam e oferece muitos outros utilitários para Steam – sem realmente iniciar nenhum jogo, sem terminal e sem editar arquivos de configuração à mão. É um só programa para Windows, macOS (Apple Silicon) e Linux, além de um controle remoto opcional pelo celular (Android/iOS).

> ✅ **Versão atual ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 e Linux ARM64.** Pacotes prontos para as 4 plataformas (Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), biblioteca local/API, tempo de jogo, conquistas (7 ordens), Free Packages com mini-navegador e pasta compartilhada `Documents/Steam Idle Automation`.

<!-- tour:start -->
## 📸 Uma olhada por dentro

<a href="../../../docs/screenshots/pt-BR/playtime.webp"><img src="../../../docs/screenshots/pt-BR/playtime.webp" alt="Tempo de jogo" width="100%"></a>

**Tempo de jogo:** Até 30 jogos rodam ao mesmo tempo. As linhas verdes estão em execução, a barra mostra quanto falta para a meta e os blocos no topo dizem quando tudo estará pronto.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/pt-BR/achievements.webp"><img src="../../../docs/screenshots/pt-BR/achievements.webp" alt="Conquistas" width="100%"></a><br>
<b>Conquistas</b><br>
Veja quantas conquistas ainda faltam em cada jogo. O desbloqueio vem desligado; você define o ritmo e a ordem.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/pt-BR/free-packages.webp"><img src="../../../docs/screenshots/pt-BR/free-packages.webp" alt="Pacotes grátis" width="100%"></a><br>
<b>Pacotes grátis</b><br>
Encontra pacotes grátis da Steam e os resgata em segundo plano, dentro do limite da Steam. Os filtros à direita decidem o que você recebe.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/pt-BR/statistics.webp"><img src="../../../docs/screenshots/pt-BR/statistics.webp" alt="Estatísticas" width="100%"></a><br>
<b>Estatísticas</b><br>
Seu tempo de jogo total com contagem regressiva até o próximo marco, sua posição e a data em que você deve alcançá-lo.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/pt-BR/designs.webp"><img src="../../../docs/screenshots/pt-BR/designs.webp" alt="Designs" width="100%"></a><br>
<b>Designs</b><br>
Dez designs prontos ou suas próprias cores. Um clique basta e a janela muda na hora.
</td>
</tr>
</table>

<sub>Clique em uma imagem para ampliá-la. Os jogos e números nas imagens são inventados.</sub>
<!-- tour:end -->

## Um só programa para o PC

O Steam Idle Automation é **um só programa** para Windows, macOS e Linux, com a mesma janela em todos.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Registro | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

Só os dois arquivos de atualização `…-Python-Tkinter-…-Update.zip` ainda têm o nome antigo, para que versões até a 2.7.0 encontrem a atualização. O Tkinter em si saiu na 2.2.8.

**🧩 Um Setup por sistema:** Windows `…-Windows-Setup.exe` (animado, escolhe x64 ou ARM64 sozinho), Linux `…-Linux-Setup.run` (animado, escolhe x86_64 ou ARM64 sozinho, abra com `sh <arquivo>`) e macOS `…-macOS-Setup.dmg`. Todos os arquivos avulsos da tabela acima (Setups, Portables, pacotes) estão no `…-All-Files.zip` na página da versão.

**🎒 Portátil no Linux e Mac:** `…-linux-x86_64-Portable.AppImage` (ou `-arm64-`) é UM arquivo só – torne-o executável (`chmod +x` ou *Propriedades → Permitir execução*) e dê um duplo clique, nada para instalar. No Mac, descompacte `…-macos-arm64-Portable.zip` e abra `SteamIdleAutomation.app` (na primeira vez: clique direito → **Abrir**, pois não é assinado pela Apple).

O programa procura atualizações sozinho. Desde a 1.2.5 ele se atualiza em segundos sem Setup: baixa `…-Update.zip` em segundo plano e **⟳ Update now** faz a troca enquanto os jogos continuam.

**O programa Flutter para PC foi encerrado:** a última versão é a v2.2.8 e continua disponível em [uma página própria](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Uma cópia instalada continua funcionando, mas não recebe mais atualizações. As configurações e o progresso são compartilhados: instale o programa desta versão e continue. Os apps de celular ficam e vêm em cada versão.

## O que ela faz

- Carrega toda a sua biblioteca Steam pela Steam Web API (`IPlayerService/GetOwnedGames`, incluindo jogos free-to-play já jogados).
- Inicia um processo invisível em segundo plano para cada jogo. O processo se registra no Steam com o AppID do jogo por meio da `steam_api64.dll` (Steamworks Flat API via `ctypes`), para que o Steam mostre o jogo como "em execução" e conte o tempo de jogo.
- **Opcional:** desbloqueia todas as conquistas do jogo (**desativado por padrão**).
- Mantém cada jogo rodando por um tempo ajustável (padrão: 12 horas) e depois o encerra corretamente.
- Até 30 jogos ao mesmo tempo (o limite do Steam é 32), ajustável.
- Pula jogos já concluídos (o progresso é salvo, então você pode parar e continuar depois), jogos acima de um limite de horas e uma lista de exclusão (por padrão, jogos multijogador/com antitrapaça como CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege e GTA V).
- Janela de log ao vivo, linha de status, configurações salvas em `config.json`, início com clique duplo em `start.bat`.

## Requisitos

- Windows 10 ou 11
- [Python 3.10 ou mais recente](https://www.python.org/downloads/) (marque **"Add python.exe to PATH"** durante a instalação)
- O cliente Steam, aberto e conectado
- Uma chave da Steam Web API e seu SteamID64 (veja abaixo)
- Uma cópia da `steam_api64.dll` (veja abaixo – ela **não** está incluída neste repositório porque pertence à Valve)

## Modo local (sem chave API) vs. chave Steam Web API

| Aspecto | ⚡ Apenas cliente Steam local (sem chave) | ✔ Chave Steam Web API + cache local *(recomendado)* |
|---|---|---|
| **Configuração** | Nenhuma – inicia na hora e detecta a conta via `loginusers.vdf` | Chave gratuita em <https://steamcommunity.com/dev/apikey> |
| **Perfil privado do Steam** | ✅ Funciona mesmo com *Detalhes dos jogos* privados | ❌ Exige *Detalhes dos jogos → Público* |
| **Biblioteca** | Todos os jogos, licenças gratuitas, apps e ferramentas no cache local (`packageinfo.vdf` / `appinfo.vdf`) | Web API completa + cache local combinados (nenhum título faltando) |
| **Precisão do tempo de jogo** | Tempos locais sincronizados **neste PC** (`localconfig.vdf`) | ✅ **Tempos exatos na nuvem** em todos os PCs / Steam Deck |
| **Contagem prévia de conquistas** | Apenas jogos já no cache `appcache/stats/*.bin` (outros mostram `?`) | ✅ `desbloqueadas / total` exatos para **todos** os jogos (~3 s), pula jogos em 100% |
| **Idling e desbloqueio** | ✅ 100% idêntico (via cliente Steam em execução + `steam_api64.dll`) | ✅ 100% idêntico (via cliente Steam em execução + `steam_api64.dll`) |

## Instalação (passo a passo)

1. **Baixar:** na página do projeto, clique no botão verde **Code** → **Download ZIP**, ou baixe o ZIP mais recente em [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases). Extraia para uma pasta de sua escolha.
2. **Obter a `steam_api64.dll`:** abra a pasta da sua biblioteca Steam (ex.: `C:\Program Files (x86)\Steam\steamapps\common`), procure `steam_api64.dll` na pasta de qualquer jogo instalado e **copie-a** para a pasta da ferramenta (ao lado de `start.bat`).
3. **Obter sua chave de API:** abra <https://steamcommunity.com/dev/apikey>, faça login, digite `localhost` como nome de domínio, aceite os termos e clique em **Registrar**. Mantenha a chave em segredo.
4. **Encontrar seu SteamID64:** no cliente Steam, clique no seu nome (canto superior direito) → **Detalhes da conta**. O número de 17 dígitos que começa com `7656119…` é o seu SteamID64.
5. **Iniciar:** clique duas vezes em `start.bat`. Digite sua chave de API e seu SteamID64, clique em **Test (2 min)** para verificar se o Steam mostra o jogo em execução, depois em **Show list** para ver quais jogos serão processados e quanto tempo levará, e por fim em **Start**. Você pode fechar a janela a qualquer momento – os jogos em execução são encerrados corretamente e o próximo início continua de onde parou. `test_worker.bat` continua disponível para um teste rápido sem interface.

## 📱 Controle remoto pelo celular (novo na 0.5.7)

Controle o programa pelo navegador do celular – sem loja de apps, sem conta, sem nuvem.

1. **No PC:** *Configurações → Controle remoto pelo celular → Ativar*. Aparecem um QR code e um código de pareamento de 8 caracteres.
2. **No celular (mesmo Wi-Fi):** escaneie o QR code com a câmera. Na primeira vez o Windows pergunta sobre o firewall – clique em *Permitir acesso*.
3. **Como um app:** iPhone: *Compartilhar → Adicionar à Tela de Início*; Android: *Instalar app*.

Você tem a visão geral com progresso e tempo restante, iniciar/parar ⏱ Tempo de jogo, 🏆 Conquistas e 🎁 Free Packages, as listas com busca, jogos avulsos com um toque, o número de jogos em paralelo, o log e avisos (jogo atingiu a meta, pacotes adicionados, execução concluída).

- **Fora de casa:** instale o [Tailscale](https://tailscale.com/) no PC e no celular e use o endereço marcado *Tailscale* (100.x.x.x).
- **Segurança:** desligado por padrão. Toda requisição exige o código de pareamento, 10 códigos errados bloqueiam o endereço por um minuto, *Novo código* desconecta todos os celulares. As conquistas só começam após confirmação no celular.
- **Criptografia (novo na 0.7.7):** a conexão é HTTPS com um certificado criado pelo próprio PC; o app confere a impressão digital do QR, então ninguém no meio consegue espionar ou se passar pelo PC. *Novo certificado*: *nunca*, *a cada início* ou *a cada X dias/semanas* – celulares pareados o adotam sozinhos. Um navegador avisa uma vez por certificado (autoassinado); é esperado.
- **Desenvolvedores:** a API para um futuro app nativo está em [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 App de celular para Android e iPhone (novo na 0.6.5)

Um app de verdade em vez da página do navegador – as mesmas funções, mais leitor de QR, vários PCs e notificações em segundo plano. Um app nativo em cada celular: Kotlin com o Material 3 Expressive do Google no Android, SwiftUI com Liquid Glass no iPhone (`mobile/`); cada release o traz com o mesmo número de versão do programa do PC.

- **Android:** baixe `SteamIdleAutomation-vX.Y.Z-Android.apk` do release, abra e permita *Instalar apps desconhecidos* uma vez. Atualizações instalam por cima da versão antiga.
- **iPhone:** baixe `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` e instale com o [Sideloadly](https://sideloadly.io/) e seu próprio Apple ID (grátis). A Apple deixa esses apps rodarem por 7 dias; o Sideloadly os renova automaticamente enquanto estiver rodando no PC.
- **Parear:** no PC ative *Configurações → Controle pelo celular*, no app toque em *Adicionar PC → Ler código QR*.
- **Notificações – direto do app do celular (2.3.7):** O app do celular mantém sua própria linha com o PC, em casa diretamente e na rua pela sua própria caixa postal. O Android mostra para isso um pequeno aviso silencioso, que você pode ocultar. Você escolhe o que é avisado. O push de verdade precisa de uma conta paga de desenvolvedor da Apple e de uma chave na sua própria caixa postal do Cloudflare. Até lá, o iOS decide quando o app pode verificar, então um aviso pode atrasar.
- **Mensagens push no celular (1.8.8):** um jogo atingiu a meta, tudo terminou, algo parou, novos pacotes grátis foram adicionados. A mensagem agora chega também fora de casa, sem o app estar aberto. a Apple não permite push em apps instalados com o Sideloadly, por isso o app gratuito *ntfy* (iPhone e Android) recebe as mensagens. Ative, digite o canal privado uma vez no ntfy e envie um teste.

## 🤖 Assistentes de IA (MCP) (novo na 1.1.0)

Pergunte a uma IA em vez de percorrer listas: *“Como está minha biblioteca?”*, *“Quais 10 jogos estão quase prontos?”*, *“Por que o Free Packages está pausado?”*, *“Como funciona a meta de preço?”* – e, se você permitir, *“Pare o tempo de jogo”*.

O programa fala **MCP** (Model Context Protocol), o padrão aberto que Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio e muitos outros entendem. Uma interface para todas as IAs – nenhuma precisa da sua própria.

1. *Configurações → Assistentes de IA (MCP) → Permitir assistentes de IA.*
2. Clique em **Conectar o Claude** → **Abrir a extensão no Claude** e confirme *Instalar* no Claude. Outro app de IA: **Outros apps de IA…**, escolha-o e copie o texto mostrado.
3. A janela mostra três luzes; a terceira fica verde assim que o Claude aparecer. Pergunte ao Claude: *"Como está o progresso da minha biblioteca Steam?"*

- **Sempre (somente leitura):** estado dos três modos com tempo restante · buscar nas listas grandes (milhares de jogos) por nome, estado, progresso, horas ou conquistas abertas · estatísticas de uma lista · achar um jogo em todo lugar · o log (segredos filtrados) · eventos (ciclo terminado, meta atingida, pacotes adicionados) · este manual em 22 idiomas.
- **Só com *Permitir controle*:** iniciar/parar Tempo de jogo, Conquistas e Free Packages · recarregar a biblioteca · jogos ao mesmo tempo · iniciar/parar um jogo. Conquistas precisam ainda do seu *sim* no chat: a IA tem de perguntar antes.
- **Desligado por padrão.** O controle é um segundo interruptor separado (pede confirmação).
- Escuta **apenas em 127.0.0.1** – nada na sua rede ou na internet consegue alcançá-lo.
- Nunca entrega a chave da Steam Web API, cookies de login, o código do celular nem seu segredo. Linhas do log são filtradas.
- 📖 [Wiki: Assistentes de IA (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Linha de comando e modo servidor (novo na 1.5.5)

Inicie, pare e acompanhe tudo com comandos de texto, ou deixe o programa rodando sem janela, por exemplo num servidor doméstico. O Steam precisa estar aberto e conectado lá. Só este computador e a sua conta de usuário podem usar isso.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Imagem Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` com Steam e uma janela de navegador para o login. O login é você quem faz. Login e acúmulo de tempo no contêiner ainda não foram testados com uma conta real.
- 📖 [Wiki: Linha de comando e modo servidor](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Command-Line-and-Server)

## Roteiro

| Versão | Conteúdo | Status |
|---|---|---|
| 0.0.1 | Primeiro commit: o repositório com o README | ✅ |
| 0.0.2 | Estrutura do projeto, licença, documentação, traduções | ✅ |
| 0.0.3 | Correção: fluxo de lançamento para o repositório SHA-256 | ✅ |
| 0.0.4 | Processo em segundo plano (`steam_api64.dll` via `ctypes`, várias versões do SDK, conquistas opcionais) | ✅ |
| 0.0.5 | Interface Tkinter, carregamento da biblioteca, filtros, fila, arquivo de progresso, `start.bat` | ✅ |
| 0.0.6 | Interface escura moderna com visão geral ao vivo: jogos em execução, tempo restante, barras de progresso | ✅ |
| 0.0.7 | Tempo de jogo alvo: cada jogo roda só até passar do alvo, os mais curtos primeiro | ✅ |
| 0.0.8 | Modo “Só conquistas”: desbloquear conquistas sem acumular tempo de jogo | ✅ |
| 0.0.9 | Biblioteca completa: licenças gratuitas, apps/ferramentas instalados, AppIDs próprios, filtros, progresso geral | ✅ |
| 0.1.0 | Biblioteca local completa do Steam (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), `steam_api64.dll` automática, `.exe` portátil e instalador | ✅ |
| 0.1.1 | Correção: teste rápido do lançamento para Windows no GitHub Actions | ✅ |
| 0.1.2 | Correção: conquistas com DLLs do Steam SDK 1.35–1.49 (via ISteamClient) | ✅ |
| 0.1.3 | Ritmo de conquistas (máx. por jogo + intervalo em seg.) e pasta de dados compartilhada selecionável (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Visão geral completa de conquistas (`desbloqueadas / total`, barras de progresso, jogos abertos e concluídos, atualizações ao vivo) | ✅ |
| 0.1.5 | Botão Iniciar que conhece o modo atual, prévia do ritmo das conquistas | ✅ |
| 0.1.6 | Limite separado de jogos simultâneos para conquistas (padrão 1), independente de horas | ✅ |
| 0.1.7 | Chave API opcional (modo Steam local imediato + comparativo prós/contras, modo híbrido com chave) | ✅ |
| 0.1.8 | Limpeza automática de resíduos do Steam (`shadercache` vazio e registro de jogos não instalados), aviso na interface e reinício do Steam com um clique | ✅ |
| 0.1.9 | **🎁 Free Packages e Pipeline automática:** busca detalhada e filtros (TODOS / sem demos / conquistas / importar SteamDB) → adicionar (loop 50/h em segundo plano) → recarregar → conquistas → tempo de jogo | ✅ |
| 0.2.0 | **🎁 Visão ao vivo de Free Packages e ordem por mais conquistas:** tabela ao vivo de 6 colunas com motivos, `🏆 Mais conquistas primeiro`, correção CookieJar, teste de sessão e detecção confiável de cooldown | ✅ |
| 0.2.1 | **🎁 Free Packages na Visão Geral, Configurações limpas e auto-teste de cooldown:** Visão compacta na Visão Geral (`⏱` / `🏆` / `🎁`), sessão e pipeline movidos para Configurações, teste automático a cada 60 s e reinício do começo sem perder jogos | ✅ |
| 0.2.2 | **Pool compartilhado de 32 slots, iniciar/parar independentes, modo `0 = desligado` / infinito e stream ao vivo de TODOS os Free Packages + cache:** Controle independente com aviso `32/32`, opção antiga removida de Extras e cache `free_cache.json` sem limite `x/50` | ✅ |
| 0.2.3 | **ETA adaptativa nos 3 modos (`eta_stats.json`):** Tempo restante e data/hora prevista em Tempo de jogo, Conquistas e Free Packages (aprende o ritmo real ao longo de horas e dias ficando cada vez mais precisa) + ETA de escaneamento | ✅ |
| 0.2.4 | **Tabelas virtualizadas completas (`VirtualTable`, 60 FPS para 66.000+ linhas):** Limite de 450 linhas removido – todos os Free Packages roláveis com coluna `#` e intervalo ao vivo + tabela da biblioteca virtualizada e cache `packageinfo.vdf` | ✅ |
| 0.2.5 | **Atualização auto (início & ao vivo) + Modo Standby:** Sempre recarrega ao iniciar, atualiza periodicamente (3 min padrão) e após Free Packages, ficando em **⏸ Standby** aguardando novos jogos até clicar em Parar | ✅ |
| 0.2.6 | **Scanner Free Packages resiliente 100 %:** Retomada automática em `HTTP 429` com contagem regressiva e ritmo adaptativo, mais retentativas em `5xx` / `IncompleteRead` / páginas vazias para concluir 10.000–66.000+ pacotes sem parar | ✅ |
| 0.2.7 | **Destaque + Duplo clique Steam, Fix UTF-8 worker e Varredura 100 %:** Clique destaca a linha, duplo clique abre Steam; corrigido crash `cp1252`; paginação determinística `Released_DESC` sem duplicados + aviso de sessão não bloqueante | ✅ |
| 0.2.8 | **Mini-Navegador Steam Login e renovação auto 24 h (`steam_login.py`):** Botão `🌐 Steam Login` que captura e valida `sessionid` + `steamLoginSecure` sem F12 + renovação silenciosa 24 h em segundo plano | ✅ |
| 0.2.9 | **Fix Edge Windows 11 para Mini-Navegador:** Corrige cancelamento precoce (`--edge-skip-compat-layer-relaunch`), monitoramento CDP, encerramento limpo `Browser.close` sem órfãos e redirecionamento à home Steam | ✅ |
| 0.3.0 | **Log de depuração contínuo (`debug_log.py`):** 3 níveis (**Desativado** / **Apenas importante** / **Tudo** incl. `worker --debug`, HTTP/CDP/pool/exceções) em um `steam_idle.log` contínuo com linhas em branco a cada reinício, ocultação de segredos e barra rápida em **📜 Log** | ✅ |
| 0.3.1 | **Pulo automático após 3 rejeições fora de cooldown e diálogo «Pulados ↗» clicável:** Pula pacotes bloqueados/regionais após 3 rejeições confirmadas (sondas rotativas), salva motivos em `claimed_free.json` e torna **`X pulados ↗`** clicável sob **Adicionados** (filtro, busca, link Steam e **↻ Tentar novamente**) | ✅ |
| 0.3.2 | **Barras de rolagem sempre visíveis e maiores:** Altura mínima de 10 % (`virtual_table.py`) mesmo em 25.000–100.000+ linhas, estilo azul-aço permanente de ~19 px com pegada, sem cortes e barra fixa em **📜 Log** | ✅ |
| 0.3.3 | **Menu de contexto para pular manualmente:** Botão direito em qualquer linha de **🎁 Free Packages** para pular/desfazer, abrir Steam ou copiar ID — funciona ao vivo mesmo em cooldown e aparece como **👤 Pulado manualmente** em **`X pulados ↗`** | ✅ |
| 0.3.4 | **Teste aleatório em todo o catálogo contra 3+ pacotes bloqueados seguidos:** Antes do cooldown após 3 `HTTP 500`, testa até 2 novos pacotes aleatórios de toda a lista (sem travar mesmo com 10+ jogos bloqueados seguidos; sondas aleatórias) | ✅ |
| 0.3.5 | Testes aleatórios com falha voltam ao lugar original (sem linhas verdes travadas), cores de tabela mais claras | ✅ |
| 0.3.6 | Ordem das conquistas à escolha (7 modos + reembaralhar ao vivo) | ✅ |
| 0.3.7 | A tabela de conquistas segue 1:1 a fila de início, clique direito «verificar de novo» | ✅ |
| 0.3.8 | Versão estável multiplataforma: Windows x64, macOS Apple Silicon, Linux x86_64 e ARM64 | ✅ |
| 0.3.9 | Barra de título do Windows escura, listas suspensas limpas, iniciar/resgatar itens individuais com clique direito | ✅ |
| 0.4.0 | Free Packages enviam jogos novos ao vivo para Tempo de jogo e Conquistas | ✅ |
| 0.4.1 | Correção: fechar uma janela maximizada não clica mais na janela de trás | ✅ |
| 0.4.2 | Nova edição: aplicativo de desktop nativo Flutter/Dart | ✅ |
| 0.4.3 | Edição Flutter: todas as funções do app Python, mais testes de regressão | ✅ |
| 0.4.4 | Edição Flutter: todas as configurações, cache de capas, log de depuração completo e instalador para Windows | ✅ |
| 0.4.5 | Free Packages: estatísticas ao vivo, configurações da varredura no próprio lugar, 8 ordenações | ✅ |
| 0.4.6 | Lista de Free Packages corrigida: conquistas, ordenação, motivos de pausa, nomes, AppID e seleção | ✅ |
| 0.4.7 | Flutter: configurações que só eram salvas agora funcionam de verdade, perguntas de segurança, «Mostrar lista» e «Testar sessão» | ✅ |
| 0.4.8 | Flutter: menus de clique direito, lista completa de pulados, explicações, pasta de dados própria, ordem da varredura da loja | ✅ |
| 0.4.9 | App Flutter em inglês e alemão com seletor de idioma | ✅ |
| 0.5.0 | App Python: ordem da lista Free Packages, abas de status e blocos clicáveis | ✅ |
| 0.5.1 | Jogos recusados pela Steam são pulados durante a rodada de Conquistas | ✅ |
| 0.5.2 | Instaladores separados para Python e Flutter, números de versão corretos | ✅ |
| 0.5.3 | Python/Tkinter e Flutter/Dart viram dois programas separados | ✅ |
| 0.5.4 | A biblioteca inteira é encontrada de novo (novo cache appinfo dividido da Steam) | ✅ |
| 0.5.5 | Ordem do tempo de jogo (menos tempo restante primeiro) e parada confiável na meta | ✅ |
| 0.5.6 | Uma lista na ordem de início, abas de Conquistas, Flutter Portable como um único EXE | ✅ |
| 0.5.7 | 📱 Controle remoto pelo celular para os dois programas | ✅ |
| 0.5.8 | Setup combinado para os dois programas; todo Setup também atualiza | ✅ |
| 0.5.9 | Uma caixa de pesquisa em cada coluna da tabela | ✅ |
| 0.6.0 | O limite real de licenças gratuitas da Steam, correção do HTTP 403, todos os 84 códigos de resultado | ✅ |
| 0.6.1 | Versões portáteis para Linux (AppImage) e macOS (ZIP) | ✅ |
| 0.6.2 | Jogos da conta Steam, verificação antes de resgatar, filtros de ignorados/lista de desejos | ✅ |
| 0.6.3 | Conquistas protegidas são puladas, proteção do reembolso | ✅ |
| 0.6.4 | Cookies de login da Steam no Gerenciador de Credenciais do Windows | ✅ |
| 0.6.5 | 📱 App de celular para Android e iPhone | ✅ |
| 0.6.6 | Free Packages: só brindes, demos realmente desligadas | ✅ |
| 0.6.7 | Visão de conquistas por jogo: desbloquear ou bloquear conquistas individuais | ✅ |
| 0.6.8 | Desbloqueio natural: as mais comuns primeiro, pausas aleatórias | ✅ |
| 0.6.9 | Modo vigia: resgata automaticamente brindes por tempo limitado | ✅ |
| 0.7.0 | Limpar licenças gratuitas | ✅ |
| 0.7.1 | Farmar cartas colecionáveis | ✅ |
| 0.7.2 | O farm pausa enquanto você mesmo joga | ✅ |
| 0.7.3 | Usa o steamclient64.dll da própria Steam | ✅ |
| 0.7.4 | Resgatar muitas chaves Steam de uma vez | ✅ |
| 0.7.5 | Lista de desejos e alarme de ofertas | ✅ |
| 0.7.6 | Espaço em disco e instalações | ✅ |
| 0.7.7 | Controle remoto criptografado (TLS com fixação de certificado) | ✅ |
| 0.7.8 | Gerenciador de saves | ✅ |
| 0.7.9 | Jogos em execução não mostram mais a rodada atual duas vezes | ✅ |
| 0.8.0 | Arrumação opcional da biblioteca, limpeza mais esperta de licenças gratuitas | ✅ |
| 0.8.1 | Estimativa de tempo restante em várias etapas que aprende o seu ritmo | ✅ |
| 0.8.2 | Certificados de bibliotecas comprovadas (sem criptografia própria) | ✅ |
| 0.8.3 | Meta de farm «preço por hora» | ✅ |
| 0.8.4 | Atualizações verificadas, controle remoto mais seguro, varredura de código revisada | ✅ |
| 0.8.5 | Painel de estatísticas com o valor da conta | ✅ |
| 0.8.6 | Padrões da comunidade, modelos e wiki em 17 idiomas | ✅ |
| 0.8.7 | Wiki completa: 12 páginas em 17 idiomas | ✅ |
| 0.8.8 | Wiki retirado por enquanto | ✅ |
| 0.8.9 | Free Packages continuam após uma queda da internet | ✅ |
| 0.9.0 | Wiki completa: 12 páginas em 17 idiomas | ✅ |
| 0.9.1 | Início automático com o PC, retomada após reiniciar, alarme offline no celular | ✅ |
| 0.9.2 | DLC e mods sem o jogo base são reconhecidos | ✅ |
| 0.9.3 | Jogos base gratuitos primeiro, jogos pagos pulados, «Tentar pulados de novo» corrigido | ✅ |
| 0.9.4 | Tentar de novo conquistas protegidas, diálogo de recarregar Free Packages | ✅ |
| 0.9.5 | Cache dos Free Packages salvo legível (uma entrada por linha) | ✅ |
| 0.9.6 | Tentar de novo conquistas protegidas por um menu na própria aba | ✅ |
| 0.9.7 | Contadores honestos durante a busca, diálogos abrem sobre a janela do app | ✅ |
| 0.9.8 | Um motivo claro para cada página da loja sem licença gratuita | ✅ |
| 0.9.9 | O Setup fecha primeiro o programa aberto, mantém o atalho na área de trabalho, visual Design Alpha | ✅ |
| 1.0.0 | Acesso Antecipado reconhecido, a Steam decide sobre o limite de ativação | ✅ |
| 1.0.1 | O Setup Design Alpha mostra uma lista ao vivo dos arquivos copiados | ✅ |
| 1.0.2 | Salvamento à prova de falhas nos dois apps, trava de lançamento | ✅ |
| 1.0.3 | Os pacotes são resgatados na ordem que a lista mostra | ✅ |
| 1.0.4 | Cada versão compila exatamente o commit que a iniciou | ✅ |
| 1.0.5 | Sem falso «sessão expirada» no limite da Steam | ✅ |
| 1.0.6 | Página de configurações em até três colunas em telas largas | ✅ |
| 1.0.7 | Tempo restante total para os três modos | ✅ |
| 1.0.8 | Meta combinada, mudar a meta ao vivo durante uma rodada | ✅ |
| 1.0.9 | Contagem de conquistas como no perfil Steam (desligável) | ✅ |
| 1.1.0 | 🤖 Assistentes de IA (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … podem ler e (opcionalmente) controlar o programa | ✅ |
| 1.1.1 | «Conectar Claude Desktop» encontra a nova pasta de dados do Claude | ✅ |
| 1.1.2 | Continua rodando ao lado do relógio (ícone com visão geral), lembra a janela | ✅ |
| 1.1.3 | Verificação do perfil Steam explicada nas configurações e reiniciável; número do perfil corrigido | ✅ |
| 1.1.4 | Roadmap completo de novo, cada versão vira um deployment no GitHub | ✅ |
| 1.1.5 | .exe do Windows com bootloader próprio e detalhes do arquivo (editor Rheinwolf), menos alarmes falsos do Defender | ✅ |
| 1.1.6 | Cada versão também ganha seu pacote; versões antigas registradas como deployments | ✅ |
| 1.1.7 | Todo arquivo JSON legível e ordenado A–Z / 0–∞, novas entradas no seu lugar | ✅ |
| 1.1.8 | Downloads nativos para Windows ARM64 nos dois programas (o worker do Steam continua x64) | ✅ |
| 1.1.9 | Cache de todo o catálogo da Steam (atualizar / recriar) e pasta de cache própria | ✅ |
| 1.2.0 | O catálogo indexa cada app (demos, DLC, mods …) com dados da loja e janela de estatísticas | ✅ |
| 1.2.1 | Um registro comum: mudanças compartilhadas escritas uma vez | ✅ |
| 1.2.2 | Pareamento criptografado com o Windows, códigos de uso único, PC encontrado de novo, senha TOTP própria, tela inicial do app | ✅ |
| 1.2.3 | Correção Flutter: criptografar configurações antigas não bloqueia mais o config.json | ✅ |
| 1.2.4 | Um único Setup animado do Windows para os dois programas (x64/ARM64), arquivos avulsos em um ZIP | ✅ |
| 1.2.5 | Atualização em segundos sem instalador: download em segundo plano, um clique, os jogos continuam | ✅ |
| 1.2.6 | Programa Flutter no Linux e macOS, um Setup para Linux (.run) e outro para macOS (.dmg) | ✅ |
| 1.2.7 | Login da Steam sobrevive a atualizações, fechar a janela de login não trava mais o botão | ✅ |
| 1.2.8 | Verificação do perfil Steam volta a cobrir todo o catálogo (números primeiro, 429 desacelera) | ✅ |
| 1.2.9 | O steamclient64.dll da própria Steam é o padrão em todo lugar (DLL do jogo = opção de depuração) | ✅ |
| 1.3.0 | Cada implantação mostra sua versão, sem lacunas | ✅ |
| 1.3.1 | Todos os caches em um único arquivo SQLite (steam_cache.db), gerenciamento de caches nas configurações | ✅ |
| 1.3.2 | Versão completa da 1.3.1 para Windows (testes do Flutter também no Windows) | ✅ |
| 1.3.3 | Sempre o SQLite mais recente nos dois programas, versão no gerenciamento de caches | ✅ |
| 1.3.4 | Gerenciamento de caches ao vivo e correto, cache de Free Packages com todos os tipos | ✅ |
| 1.3.5 | Instalador de prévia do Windows para cada pull request (testar antes do lançamento) | ✅ |
| 1.3.6 | Criptografia AES-256 de todos os segredos em todo sistema + pacote de mudança (Argon2id) | ✅ |
| 1.3.7 | Editor de estatísticas e conquistas (alterar valores como SAM/SGI, backups, 20 opções) | ✅ |
| 1.3.8 | Agendas de idle: quando cada função pode rodar (regras, por função, período) | ✅ |
| 1.3.9 | Locais de saves fora do Steam Cloud pelo banco Ludusavi | ✅ |
| 1.4.0 | Interface Python em 17 idiomas, segue o idioma do sistema | ✅ |
| 1.4.1 | Editor de saves (JSON/INI/XML/plist/SQLite/registro/hex, cópia antes de cada mudança, 22 opções) | ✅ |
| 1.4.2 | App nativo para iPhone com Liquid Glass (iOS 26), novos ícones, 26 opções de visual | ✅ |
| 1.4.3 | Interface Flutter em 17 idiomas, segue o idioma do sistema | ✅ |
| 1.4.4 | Correção: a janela do Python travava em "Procurar atualização" | ✅ |
| 1.4.5 | Correção: Free Packages não lista mais jogos não lançados ("Em breve") | ✅ |
| 1.4.6 | Cache e catálogo da Steam em um só lugar, verificação do perfil não recomeça mais na biblioteca | ✅ |
| 1.4.7 | Aba Saves própria: buscar na biblioteca inteira, editar, fazer backup ou abrir saves com um clique; clique direito → Editar save | ✅ |
| 1.4.8 | Correção: a roda do mouse também rolava a janela atrás de um diálogo | ✅ |
| 1.4.9 | Aba Busca na loja: todo o catálogo Steam, filtros, predefinições, ocultar jogos que você já tem | ✅ |
| 1.5.0 | Janela de atualização mostra mudanças comuns; atualização com um clique em instalações para todos os usuários | ✅ |
| 1.5.1 | Free Packages: filtro fino por avaliação, tags e idioma, playtests, pausa enquanto você joga | ✅ |
| 1.5.2 | O idle pausa enquanto você joga em outro dispositivo (ex.: Steam Deck) | ✅ |
| 1.5.3 | As coleções se enchem sozinhas por regras (demos, 100 %, gênero, tags, avaliação …), com prévia e backup | ✅ |
| 1.5.4 | Ritmo de desbloqueio como uma jogatina real: ordem e pausas pelas taxas mundiais ou pelo perfil público de um amigo | ✅ |
| 1.5.5 | Linha de comando e modo servidor sem janela, além de uma imagem Docker com Steam | ✅ |
| 1.5.6 | Assistentes de IA também no programa Flutter; plugin de verdade para o Claude em cada versão; janela de conexão com luzes | ✅ |
| 1.5.7 | Jogos salvos em texto claro, menu de trapaças para 20 jogos, mods do próprio repositório no GitHub (somente jogos offline) | ✅ |
| 1.5.8 | Nova janela Python (Qt) com designs, luz em movimento e rolagem suave; a janela clássica continua disponível | ✅ |
| 1.5.9 | Trocar entre suas próprias contas Steam sem senha; cada conta com suas listas e configurações | ✅ |
| 1.6.0 | Um Setup animado para Linux: os dois programas, x86_64 e ARM64 em um único arquivo | ✅ |
| 1.6.1 | Cartas colecionáveis, inventário e mercado da comunidade em uma só janela: preços, valor em gemas, cartas que faltam, venda só depois do seu sim | ✅ |
| 1.6.2 | Ajudante para eventos do Steam: o que a promoção dá de graça, o que falta, datas e lembretes; lista de descoberta se você quiser | ✅ |
| 1.6.3 | Gerenciar capturas (backup, restauração, exportação, adição) e arquivos da Oficina, incluindo restos de jogos desinstalados | ✅ |
| 1.6.4 | Objetivo “tempo necessário para zerar o jogo” (IGDB ou tempos próprios) com coluna na biblioteca | ✅ |
| 1.6.5 | 100 % mais rápidos da biblioteca, busca de guia para cada conquista, gráfico dos seus desbloqueios | ✅ |
| 1.6.6 | Usar vagas de conquistas livres para tempo de jogo | ✅ |
| 1.6.7 | Programa Flutter: utilizável logo após uma atualização, jogos em execução sempre visíveis, janela no monitor certo | ✅ |
| 1.6.8 | Imagens de jogos que faltam da Steam e do SteamGridDB, imagens na lista da biblioteca Python | ✅ |
| 1.6.9 | Família Steam: jogos emprestados com o dono e regras cuidadosas para o idle | ✅ |
| 1.7.0 | Todas as novas funções testadas juntas: vagas compartilhadas, janelas pequenas e restos de textos em alemão corrigidos | ✅ |
| 1.7.1 | Janela de atualização com todo o registro de alterações no seu idioma; versões incompletas são puladas | ✅ |
| 1.7.2 | Janela nova: rolagem fluida, filtros sem espera, imagens carregadas antes; os jogos continuam ao trocar de janela | ✅ |
| 1.7.3 | O Setup atualiza enquanto os jogos estão rodando | ✅ |
| 1.7.4 | Imagens de toda a loja Steam com antecedência, se você quiser: tamanho medido antes, pausar e continuar | ✅ |
| 1.7.5 | Jogos sem licença contam como verificados em vez de ficarem abertos para sempre | ✅ |
| 1.7.6 | Números de linha à esquerda em cada lista de jogos, só como orientação ao rolar | ✅ |
| 1.7.7 | Atualizações automáticas: desativadas, só baixar ou instalar sozinho, nos seus horários e sem pergunta do Windows | ✅ |
| 1.7.8 | As imagens da loja voltam a carregar depois da mudança do servidor de imagens da Steam, e os erros dizem o motivo real | ✅ |
| 1.7.9 | A janela nova está organizada e compacta: entradas de menu próprias, configurações centralizadas, zoom das listas e da janela | ✅ |
| 1.8.0 | As atualizações automáticas não esperam mais pelo Free Packages, que depois continua de onde estava | ✅ |
| 1.8.1 | O Free Packages também continua após uma atualização quando o login da Steam não está salvo | ✅ |
| 1.8.2 | O tempo de jogo é contado uma só vez: horas certas após atualizar, parar ou pausar | ✅ |
| 1.8.3 | Todas as pastas em uma visão geral: mover cada uma para seu próprio lugar, copiada e comparada com segurança | ✅ |
| 1.8.4 | Novos pacotes grátis chegam ao vivo da lista de mudanças da Steam e vão para o começo da fila | ✅ |
| 1.8.5 | As atualizações podem avisar por push em vez de serem procuradas; o horário fixo de busca acabou | ✅ |
| 1.8.6 | Após uma atualização, a janela volta maximizada e no seu monitor, mesmo que estivesse minimizada | ✅ |
| 1.8.7 | O ícone ao lado do relógio fica lá enquanto o programa estiver aberto | ✅ |
| 1.8.8 | Mensagens push no celular, mesmo com o app fechado, e um alarme quando o PC para de responder | ✅ |
| 1.8.9 | Mercado de cartas: maior ordem de compra, preços novos para as próprias ofertas, criar e abrir pacotes de cartas, login da comunidade reparado | ✅ |
| 1.9.0 | Duração, Steam Deck e ProtonDB na busca da loja e nas regras de coleções, modelos “Dominados” e “Abandonados” | ✅ |
| 1.9.1 | As insígnias mostram quais cartas que faltam o bot do SteamCardExchange tem em estoque, com link (nenhuma proposta de troca é enviada) | ✅ |
| 1.9.2 | Steam Deck: um plugin do Decky mostra o status do idle no Modo de Jogo e inicia ou para o PC | ✅ |
| 1.9.3 | Inventário como página principal: filtrar, proteger e vender tudo o que você nunca usa | ✅ |
| 1.9.4 | Alarme: o aplicativo percebe sozinho quando a Steam não soma tempo de jogo ou mostra outras horas | ✅ |
| 1.9.5 | Caçador de ranking na página de estatísticas: tempo de jogo total, contagem regressiva ao vivo até a próxima meta, título próprio | ✅ |
| 1.9.6 | Toda manhã um relatório no celular: horas, novos jogos grátis, conquistas e erros desde ontem | ✅ |
| 1.9.7 | Um botão para tudo, um segundo também fecha o programa de verdade | ✅ |
| 1.9.8 | Retrospectiva do ano: a ficha funcional do seu PC com horas, turnos e carta de referência, só com dados registrados | ✅ |
| 1.9.9 | Aviso quando você mesmo inicia um 33º jogo; um jogo em idle pode ceder a vaga | ✅ |
| 2.0.0 | O login da Steam se renova a tempo; se expirar, só o Free Packages espera | ✅ |
| 2.0.1 | Caçador de ranking também na janela clássica, um único tempo de jogo total em todo lugar, o limite do Steam explicado no seu idioma | ✅ |
| 2.0.2 | Muito menos memória: o catálogo da Steam fica só uma vez na RAM, ou só a parte ativa se você quiser | ✅ |
| 2.0.3 | Entrar na Steam pelo celular: um toque abre o app da Steam e o Free Packages continua | ✅ |
| 2.0.4 | Início mais rápido do programa Python: primeiro janela, visão geral e jogos em execução, o resto um a um | ✅ |
| 2.0.5 | App do iPhone: cada cartão e cada jogo abre uma página, design iOS 27, atividade ao vivo, widgets, Siri; mesmas páginas no Android | ✅ |
| 2.0.6 | O app para iPhone agora se chama *Idle Remote*, demo sem PC, preparado para TestFlight e AltStore PAL | ✅ |
| 2.0.7 | Nova janela fluida do programa Python: temas, páginas e listas respondem na hora, jogos em execução ficam verdes | ✅ |
| 2.0.8 | Playlists com até 32 jogos favoritos que rodam até você parar, e um modo só para jogos pagos | ✅ |
| 2.0.9 | Iluminação do PC (RGB): teclado, mouse e ventoinhas mostram a luz giratória da janela | ✅ |
| 2.1.0 | Lista de tempo de jogo com as abas Todos, Abertos, Concluídos e Pulados, sempre ao vivo | ✅ |
| 2.1.1 | Busca por pacotes de jogos baratos com o preço por jogo novo; os jogos marcados vão juntos para o carrinho da Steam | ✅ |
| 2.1.2 | Steam Ladder no caçador de ranking: sua posição no mundo, na região e no país, e quem você vai ultrapassar em seguida | ✅ |
| 2.1.3 | Mover pastas: a barra anda o tempo todo; as janelas abrem onde o programa está; registro de alterações completo offline | ✅ |
| 2.1.4 | Um só arquivo de imagens para todas as janelas; jogos, lista de desejos, inventário e preços visíveis logo ao iniciar; todos os caches em uma tabela | ✅ |
| 2.1.5 | Conectar uma pasta de dados antiga depois de um Windows novo: reconhecida e mesclada, nada é sobrescrito | ✅ |
| 2.1.6 | Controle pelo celular fora de casa sem VPN: por uma caixa postal na sua própria conta gratuita da Cloudflare; o Tailscale continua como opção com ajuda passo a passo | ✅ |
| 2.1.7 | Jogos em idle cedem a vaga sozinhos quando você inicia um jogo, e continuam 32; sem 33 jogos depois de uma atualização | ✅ |
| 2.1.8 | As conquistas são contadas uma única vez durante uma execução; tempo de jogo e linha de status seguem a visão aberta; a janela clássica se redesenha sem travar | ✅ |
| 2.1.9 | Catálogo de pacotes: cada pacote da Steam no banco de dados do cache, mantido em dia pela lista de mudanças da Steam | ✅ |
| 2.2.0 | Registro de mudanças: versões inacabadas são marcadas e qualquer versão antiga pode ser recuperada | ✅ |
| 2.2.1 | Tabela na aba Conquistas: biblioteca, pacotes grátis e todos os jogos da Steam, com o que o perfil da Steam conta | ✅ |
| 2.2.2 | Controle pelo celular: a lista de endereços explica a Cloudflare e mostra se está configurada | ✅ |
| 2.2.3 | Controle pelo celular: um cartão para casa e fora, endereço fixo e caminho em uso | ✅ |
| 2.2.4 | App do celular: abre direto no PC principal, lista de PCs desativável, caminho da conexão visível | ✅ |
| 2.2.5 | Novo README: Selos, ícone e imagens | ✅ |
| 2.2.6 | App do celular: botão Ping com os milissegundos de ida e volta ao PC, novidades ao tocar na versão do app | ✅ |
| 2.2.7 | Vagas compartilhadas: o jogo mais distante da meta pausa, um quase pronto não espera mais depois de um reinício | ✅ |
| 2.2.8 | Uma só janela para o programa de PC, a de Qt; a janela clássica e o programa Flutter para PC ganham uma versão de despedida | ✅ |
| 2.2.9 | Um só programa para o PC, parte 1: O programa Flutter não é mais compilado | ✅ |
| 2.3.0 | Um só programa para o PC, parte 2: Código-fonte removido | ✅ |
| 2.3.1 | Um só programa para o PC, parte 3: O resto foi removido | ✅ |
| 2.3.2 | Um só programa para o PC: o programa Flutter não vem mais incluído, os apps de celular ficam | ✅ |
| 2.3.3 | Histórico de pings: cada medição fica guardada no PC, nas duas direções, e aparece no app do celular | ✅ |
| 2.3.4 | Novas imagens no README: Um só programa para o PC | ✅ |
| 2.3.5 | Atualizações bem visíveis: botões na barra de título, notificação do Windows com contagem regressiva e um cartão enquanto a janela some | ✅ |
| 2.3.6 | Falhas do dia a dia: arquivos em uso, jogos que a Steam recusa e o login do mercado | ✅ |
| 2.3.7 | Notificações direto do app do celular, sem ntfy: na hora no Android, preparadas para o iPhone | ✅ |
| 2.3.8 | Inventário guardado para sempre: conteúdo, preços, histórico e, se quiser, todo o mercado da Steam | ✅ |
| 2.3.9 | A janela não trava mais ao abrir o registro de alterações | ✅ |
| 2.4.0 | Histórico de cada item do inventário: quantos você tinha, quanto custava e quando | ✅ |
| 2.4.1 | Restam só dois nomes: app para computador e app de celular | ✅ |
| 2.4.2 | A janela não trava mais enquanto o inventário carrega; o mercado Steam diz o que está esperando | ✅ |
| 2.4.3 | Todas as configurações de cache do aplicativo estão organizadas em um só lugar nas configurações | ✅ |
| 2.4.4 | Se quiser, o histórico de preços de todos os itens do mercado da Steam, e intervalos de atualização separados para os seus itens e todo o mercado | ✅ |
| 2.4.5 | As conquistas de uma DLC em falta não travam mais a sessão, e o programa mostra qual DLC tem o resto e quanto custa | ✅ |
| 2.4.6 | O Free Packages procura as DLCs grátis de cada jogo e as adiciona logo depois dele | ✅ |
| 2.4.7 | O Free Packages voltou a contar certo: nada de pacotes “ainda não carregados” que já estão na lista | ✅ |
| 2.4.8 | App para celular: o registro como mini terminal | ✅ |
| 2.4.9 | Caçador de rankings: comparar só jogos pagos, horas ao vivo no iPhone | ✅ |
| 2.5.0 | App Android: refeito do zero com o visual do Pixel | ✅ |
| 2.5.1 | Queda da internet: os jogos continuam, depois o aplicativo compara com a Steam e um painel no celular mostra o resultado | ✅ |
| 2.5.2 | O app Android se atualiza sozinho, bem ao lado das novidades; o app do iPhone avisa quando há uma nova versão | ✅ |
| 2.5.3 | Menos travamentos: Free Packages, inventário e estatísticas não seguram mais a janela | ✅ |
| 2.5.4 | Ritmo de desbloqueio conforme perfis reais: vários perfis, prévia e perfil próprio por jogo, noites tranquilas | ✅ |
| 2.5.5 | Saves de jogos que não são da Steam e backups mais seguros dos saves no registro do Windows | ✅ |
| 2.5.6 | Início relâmpago: a janela abre assim que a visão geral está pronta, as outras páginas vêm num momento calmo | ✅ |
| 2.5.7 | Gerenciar celulares: lista de todos os celulares pareados, permissões para cada um (só ver, controlar, admin), desconectar um só | ✅ |
| 2.5.8 | Mensageiro entre o PC e os celulares: conversas individuais e em grupo, com criptografia de ponta a ponta | ✅ |
| 2.5.9 | Conjuntos de conquistas com barras e meta própria; o desbloqueio à mão ignora o que está fora de alcance | ✅ |
| 2.6.0 | Avisos no Discord, Telegram, Home Assistant ou em um endereço seu, cada um com sua escolha de mensagens e um botão de teste | ✅ |
| 2.6.1 | Uma lista de observação para itens do mercado da Steam com alarme de preço no PC e no celular | ✅ |
| 2.6.2 | Fim da falha rara ao abrir ou fechar a janela | ✅ |
| 2.6.3 | App para iPhone: o mensageiro funciona na demonstração e avisa quando as Chaves estão fechadas | ✅ |
| 2.6.4 | Mostra e avisa sobre jogos grátis na Epic, GOG e Prime Gaming, com data de término e link para a loja | ✅ |
| 2.6.5 | Trocar cartas repetidas uma por uma com amigos | ✅ |
| 2.6.6 | Modo autodestruição: a biblioteca inteira ao mesmo tempo | ✅ |
| 2.6.7 | Corrigido: Títulos errados nas configurações | ✅ |
| 2.6.8 | Retrospectiva do ano com uma página Steam Replay: os números da Steam ao lado dos do app | ✅ |
| 2.6.9 | Corrigido: Modo autodestruição no Mac | ✅ |
| 2.7.0 | Corrigido: Uma só entrada na barra de tarefas e no menu Iniciar do Windows | ✅ |
| 2.7.1 | Corrigido: O Setup não desiste mais por causa de um programa que já terminou | ✅ |
| 2.7.2 | Parear um celular de qualquer lugar, com dados móveis e com uma VPN ligada | ✅ |
| 2.7.3 | O iPhone mostra o próprio nome, e as casas decimais escolhidas valem em todo lugar | ✅ |
| 2.7.4 | O log no celular é ao vivo e tão longo quanto você quiser | ✅ |
| 2.7.5 | App Android: voltar para uma versão anterior, e um novo nome | ✅ |
| 2.7.6 | Tempo de jogo total com até 20 casas decimais, dividido até o attossegundo | ✅ |
| 2.7.7 | A retrospectiva do ano agora também está no celular | ✅ |
| 2.7.8 | Uma extensão do navegador mostra nas páginas da Steam como está um jogo aqui | ✅ |
| 2.7.9 | O PC fica acordado durante o idle e pode ir dormir quando tudo terminar | ✅ |
| 2.8.0 | Um dado escolhe da sua própria biblioteca o que você joga hoje | ✅ |
| 2.8.1 | Um calendário de lançamentos mostra quando saem os jogos da sua lista de desejos | ✅ |
| 2.8.2 | App de celular: o Android 7.0 volta a acessar o GitHub | ✅ |
| 2.8.3 | App de celular: O log não para mais no meio do carregamento | ✅ |
| 2.8.4 | Caçador de ranking: contagens simples, uma segunda meta e o total em dias | ✅ |
| 2.8.5 | Marcar as quedas da internet, consultá-las depois e ver todos os endereços IP | ✅ |
| 2.8.6 | Alarme: quanto falta, por quê e como resolver | ✅ |
| 2.8.7 | App de celular: Celulares Android mostram o modelo | ✅ |
| 2.8.8 | Um celular pode conectar outro celular | ✅ |
| 2.8.9 | Controle pelo celular: tudo em uma página clara, com um só QR code | ✅ |
| 2.9.0 | App Android: demonstração sem PC, pronto para o Google Play | ✅ |
| 2.9.1 | Assistente de configuração: as configurações mais importantes, passo a passo | ✅ |
| 2.9.2 | Caçador de ranking: cada próxima posição, mesmo bem abaixo do top 100 | ✅ |
| 2.9.3 | App de celular: valores longos não espremem mais o texto | ✅ |
| 2.9.4 | Lista de celulares: de quando é a atualização de segurança do Android? | ✅ |
| 2.9.5 | Mensageiro: as mesmas configurações em todos os aparelhos | ✅ |
| 2.9.6 | Notificações: uma mensagem em vez de 29 e configurações mais arrumadas | ✅ |
| 2.9.7 | As mesmas configurações em todos os aparelhos, não só no mensageiro | ✅ |
| 2.9.8 | As configurações do programa no celular | ✅ |
| 2.9.9 | App de celular: a demonstração não se mistura mais com o seu PC de verdade | ✅ |
| 3.0.0 | Consultar o Steam Ladder de novo com um toque, no celular e no PC | ✅ |
| 3.0.1 | Caçador de ranking: posições e horas em uma só lista, cartões de números no topo | ✅ |
| 3.0.2 | Modo autodestruição: os jogos instalados de verdade, e nenhum celular pode iniciá-lo | ✅ |
| 3.0.3 | Jogos gratuitos e pagos um após o outro, e você escolhe a primeira lista | ✅ |
| 3.0.4 | Todas as cartas restantes de uma vez, com uma mensagem quando uma chega | ✅ |
| 3.0.5 | Listas do mesmo tamanho em todos os modos, e só linhas inteiras | ✅ |
| 3.0.6 | Um número para cada mudança e uma página de ajuda e contato | ✅ |
| 3.0.7 | Uma pequena festa quando seu tempo total de jogo atinge uma meta, no PC e no celular | ✅ |
| 3.0.8 | Calculadora para alcançar outros no ranking de tempo de um jogo | ✅ |
| 3.0.9 | Quanto o idle custa em eletricidade | ✅ |
| 3.1.0 | Android: um widget para a tela inicial | ✅ |
| 3.1.1 | Diga ao seu PC o que fazer: comandos de voz no app do celular | ✅ |
| 3.1.2 | Compare seu tempo de jogo com o dos seus amigos do Steam | ✅ |
| 3.1.3 | iPhone: o widget alcança o Android | ✅ |
| 3.1.4 | Apps de Android e iPhone no mesmo nível | ✅ |
| 3.1.5 | Configurações do celular reorganizadas, iguais em todo lugar desde o início | ✅ |
| 3.1.6 | Um botão Salvar em vez de mudar tudo na hora | ✅ |
| 3.1.7 | O tempo de jogo é montado com blocos, na própria página | ✅ |
| 3.1.8 | Alertas de segurança verificados e falhas corrigidas | ✅ |
| 3.1.9 | Correções para os planos de tempo de jogo e os apps de celular | ✅ |
| 3.2.0 | 100 % perdidos: jogos terminados que ganharam novas conquistas | ✅ |
| 3.2.1 | Compare o tempo de jogo com amigos também no celular | ✅ |
| 3.2.2 | Ocultar jogos avulsos em todas as listas | ✅ |
| 3.2.3 | Extensão do navegador: preço e menor preço na loja | ✅ |
| 3.2.4 | Novidades e notas de atualização dos seus próprios jogos | ✅ |
| 3.2.5 | Vender o inventário inteiro no seu ritmo | ✅ |
| 3.2.6 | Compare suas conquistas com as dos seus amigos do Steam | ✅ |
| 3.2.7 | Comprar as cartas que faltam em um só pacote | ✅ |
| 3.2.8 | Correções para vendas, amigos, notícias e jogos ocultos | ✅ |
| 3.2.9 | Invisível para os amigos | ✅ |
| 3.3.0 | Preços pagos | ✅ |
| 3.3.1 | Vigia de cartas | ✅ |
| 3.3.2 | Correções para o vigia de cartas, a parada e a troca de conta | ✅ |
| 3.3.3 | Preços desejados para sua lista de desejos | ✅ |
| 3.3.4 | Os jogos salvos fazem backup sozinhos | ✅ |
| 3.3.5 | Seu nível Steam e o caminho mais barato para subir | ✅ |
| 3.3.6 | Jogos salvos mais seguros, correções para preços desejados e nível Steam | ✅ |
| 3.3.7 | A verificação do Steam percebe quando o Steam muda algo | ✅ |
| 3.3.8 | As capturas de tela vão sozinhas para a sua própria pasta | ✅ |
| 3.3.9 | Cópias de capturas mais seguras e uma verificação do Steam mais discreta | ✅ |
| 3.4.0 | Quais jogos podem sair quando um disco está cheio | ✅ |
| 3.4.1 | Um diário do que você jogou de verdade | ✅ |
| 3.4.2 | “Liberar espaço” e “Diário de jogo” dizem o mesmo, e nada sai sem perguntar | ✅ |
| 3.4.3 | Uma estante com as suas conquistas mais raras | ✅ |
| 3.4.4 | Dar conta da pilha da vergonha | ✅ |
| 3.4.5 | “Estante de troféus” se preenche sem o modo de conquistas, e “Pilha da vergonha” conhece seu ritmo real | ✅ |
| 3.4.6 | Os downloads do Steam num relance | ✅ |
| 3.4.7 | Ver quais dos seus jogos não dá mais para comprar | ✅ |
| 3.4.8 | O idle sempre volta depois de um download, e “Parar tudo” alcança cada pergunta ao Steam | ✅ |
| 3.4.9 | Ver quais DLCs faltam nos seus jogos e quanto custam | ✅ |
| 3.5.0 | Ver, mudar e recuperar as opções de inicialização de todos os seus jogos | ✅ |
| 3.5.1 | As opções de inicialização ficam inteiras, as senhas escondidas e nenhum DLC falta | ✅ |
| 3.5.2 | Quantas pessoas estão jogando os seus jogos agora | ✅ |
| 3.5.3 | Ver os jogos salvos na sua Nuvem Steam e copiá-los para o PC | ✅ |
| 3.5.4 | A Nuvem Steam é copiada de verdade, e o número de jogadores sabe o que é comum | ✅ |
| 3.5.5 | Suas próprias notas, avaliações e estados para cada jogo | ✅ |
| 3.5.6 | Seus jogos de outras lojas, comparados com a Steam | ✅ |
| 3.5.7 | As notas nunca são sobrescritas, e nenhum launcher perde seus jogos | ✅ |
| 3.5.8 | Programas que começam e terminam com seus jogos | ✅ |
| 3.5.9 | Acompanhar e guardar seus mods da Oficina | ✅ |
| 3.6.0 | Cada idioma é um arquivo próprio | ✅ |
| 3.6.1 | A fonte que você quiser: 60 incluídas e mais de 1.800 com um clique | ✅ |
| 3.6.2 | Os idiomas ficam, mods desconectados não se perdem e os programas abrem sempre | ✅ |
| 3.6.3 | Cinco idiomas novos: indonésio, vietnamita, tailandês, bengali e urdu | ✅ |
| 3.6.4 | Extensão do navegador: valores do mercado nas páginas da Steam | ✅ |
| 3.6.5 | Idiomas e fontes dependem só das suas pastas | ✅ |
| 3.6.6 | O dado de fontes: outra fonte a cada poucos minutos, horas, dias, semanas ou meses | ✅ |
| 3.6.7 | Uma noite de jogos com seus amigos da Steam | ✅ |
| 3.6.8 | Atualizações silenciosas mantêm o atalho da área de trabalho, e um Setup que falha avisa | ✅ |
| 3.6.9 | Três dialetos: bávaro, baixo-alemão e alemão suíço | ✅ |
| 3.7.0 | A noite de jogos conhece os novos amigos, o navegador pergunta com calma, sistemas em dialeto recebem alemão | ✅ |
| 3.7.1 | O app de celular inteiro em tempo real | ✅ |
| 3.7.2 | Os dois tempos no celular: para os jogos atuais e com todos os pacotes grátis | ✅ |
| 3.7.3 | O login na Steam pelo celular funciona de novo, com aviso antes de expirar | ✅ |

## Comunidade

[Código de conduta](CODE_OF_CONDUCT.md) · [Como contribuir](CONTRIBUTING.md) · [Política de segurança](SECURITY.md) · [Assinatura de código](CODE_SIGNING.md) · [Acessibilidade](ACCESSIBILITY.md) · [Suporte](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/pt-BR-Home)

## Aviso legal

Este projeto destina-se apenas à **sua própria** conta Steam. Acumular tempo de jogo em segundo plano e desbloquear conquistas pode ir contra o espírito do Acordo de Assinatura do Steam e as regras de alguns jogos. Nunca use com jogos que tenham proteção antitrapaça. Use por sua conta e risco. Este projeto não é afiliado à Valve Corporation. Steam e o logotipo Steam são marcas registradas da Valve Corporation.

## Licença

[MIT](../../../LICENSE) – apenas o texto em inglês da licença tem validade jurídica.

O programa Python empacotado também contém PySide6 (LGPLv3) e PySide6-Fluent-Widgets (GPLv3) e, por isso, é distribuído sob os termos da GPLv3. O código-fonte deste repositório continua MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
