# Registro de alterações

> 🌍 [English](../../../CHANGELOG.md) · Português (BR)

Todas as alterações relevantes deste projeto são documentadas neste arquivo. O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o projeto usa [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [2.7.2] – 2026-12-16

### Corrigido – pacotes Windows limpos, contagens reais de conquistas e número de versão certo
- **Python e Flutter não se sobrescrevem mais:** os dois instaladores usavam o mesmo AppId, pasta e nome de atalho; instalar um substituía o outro e o atalho podia abrir o app errado. A edição Python agora tem AppId, pasta e atalho próprios *Steam Idle Automation (Python)*; a edição Flutter instala como *Steam Idle Automation (Flutter)* e remove restos do Python da sua pasta.
- **Nomes de arquivo claros:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` e `…-Python-Portable.exe`.
- **Contagens de conquistas carregam para toda a biblioteca:** o app Flutter consultava a Steam jogo por jogo (cerca de 1.800 pedidos de uma vez); a Steam limitava a maioria e esses jogos ficavam *aberto (?)*. Agora pede 100 jogos por pedido como o app Python, repete pedidos limitados com pausa e reconhece jogos sem conquistas (servidores dedicados, ferramentas).
- **Versão certa em todo lugar:** título da janela e barra lateral mostravam *v2.2* / *v2.3* fixos; a versão agora vem de uma única constante.
- **Testes:** 2 novos testes Flutter (`ach_counts_test.dart`), 43 no total.

## [2.7.1] – 2026-12-16

### Corrigido – a execução de conquistas travava em um jogo recusado pela Steam
- Se a Steam recusar iniciar um jogo para conquistas (ex.: *SteamAPI_InitFlat failed (code=1)*), o app Flutter não tenta mais esse jogo sem parar. Ele é ignorado no resto da execução, a fila segue para o próximo jogo e uma mensagem clara explica os motivos comuns (jogo aberto, emprestado pelo Compartilhamento Familiar ou licença não possuída).

## [2.7.0] – 2026-12-15

### Adicionado – App Python: ordem da lista, abas de status e blocos clicáveis nos Free Packages
- **Ordem da lista** com as mesmas 8 opções do app Flutter: conquistas (mais/menos primeiro), nome A–Z / Z–A, AppID (mais novo/mais antigo primeiro), status e aleatório. Só reordena o que já foi carregado – sem nova varredura da loja.
- **Abas de status** acima da tabela Free Packages: *Todos*, *Abertos*, *Adicionados* e *Ignorados*, cada uma com sua contagem.
- **Blocos clicáveis:** *Resultados* mostra tudo, *Adicionados* vai para os adicionados, *Tempo restante* para os abertos.
- **Ordem de varredura da loja separada** (relevância, mais novos, melhores avaliações), salva como `free_store_sort_by`. Configurações antigas são migradas automaticamente, então os dois apps entendem `free_sort_by` igual (ordem da lista).
- **Salvar mantém as configurações do outro app:** o app Python não descarta mais chaves que só o app Flutter conhece ao salvar `config.json`.
- **Testes:** 8 testes novos (`test_free_view.py`), 154 testes Python no total.

## [2.6.0] – 2026-12-15

### Adicionado – app Flutter em inglês e alemão com seleção de idioma
- **Seleção de idioma** em Configurações › Temas: *Automático (sistema)*, *Deutsch* ou *English*. A troca vale na hora, sem reiniciar, e é salva como `language` no `config.json` (mesma chave do app Python).
- **Automático** segue o idioma do sistema como o app Python: sistema em alemão → alemão, qualquer outro idioma → inglês.
- **Tudo traduzido:** cerca de 430 textos – menus, botões, tabelas, diálogos, mensagens, linhas de status, textos explicativos e a janela de prós e contras. Status de pacotes salvos em alemão e as mensagens do scan da loja também aparecem no idioma escolhido.
- **Testes:** 6 testes novos (`l10n_test.dart`), incluindo o app inteiro em inglês em todas as abas sem estouro de layout e a volta para o alemão nas configurações.

## [2.5.0] – 2026-12-15

### Adicionado – Flutter: menus de clique direito, lista completa de ignorados, textos explicativos, pasta de dados própria e ordem do scan da loja
- **Menus de clique direito** nas tabelas de tempo de jogo, conquistas e Free Packages: idlear agora / parar, desbloquear conquistas agora (com confirmação), voltar para a fila, resgatar agora, ignorar / deixar de ignorar, abrir página da Steam, copiar AppID/SubID.
- **Lista de ignorados como no app Python:** categorias (manual, recusado, jogo base ausente, sem SubID grátis, já possui), busca por nome/AppID/SubID, abrir página da Steam, desbloquear e **Tentar de novo todos os recusados**.
- **Textos explicativos:** modo de biblioteca ativo (chave de API ou local), janela de **Prós e contras** dos dois modos, texto ao vivo do modo de tempo de jogo (meta / por rodada / sem fim) e prévia do ritmo das conquistas.
- **Pasta de dados própria:** a escolha do local (Documentos, AppData, Portátil, **pasta própria**) agora vale de verdade e é compartilhada com o app Python (`location.json`). Ao trocar, configuração, progresso, histórico de Free Packages e cache são copiados; os originais ficam.
- **Scan da loja:** ordem separada (relevância, mais novos, mais bem avaliados) e termo de busca opcional (`free_search_term`, mesma chave do app Python).
- **Testes:** 8 testes novos (`stage2_test.dart`) mais verificações de interface para o menu de clique direito, a lista de ignorados e a janela de prós e contras.

## [2.4.0] – 2026-12-15

### Corrigido – Flutter: configurações que só eram salvas agora funcionam de verdade (pipeline, lote, pausas, espera, atualização automática, limpeza) + confirmações, "Mostrar lista" e "Testar sessão"
- **A fila de tempo de jogo continua:** quando jogos terminam, os próximos da fila começam automaticamente até a fila esvaziar (antes a execução podia parar após a primeira rodada). Jogos que já atingiram a meta são marcados como concluídos em vez de rodar sem fim.
- **"Espera / aguardar novos jogos"** agora é respeitado: ligado = aguarda novos jogos, desligado = a execução termina quando tudo estiver pronto.
- **Atualização automática (min)** recarrega a biblioteca da Steam em segundo plano durante uma execução; jogos novos entram na fila e os que estão rodando nunca são interrompidos (nem ao salvar as configurações).
- **Limpar restos da Steam automaticamente** agora roda ao fim de uma execução de tempo de jogo ou de conquistas.
- **Pipeline de Free Packages:** Resgatar → Recarregar → Conquistas → Tempo de jogo → Loop agora segue os 5 interruptores; **Tamanho do lote** (0 = sem parar), **Pausa entre pedidos** e **Cooldown (min)** substituem valores fixos; a linha de informação mostra o motivo e a contagem regressiva entre rodadas.
- **Confirmações** antes de desbloquear conquistas, redefinir o progresso, reiniciar a Steam e fechar o app com jogos rodando.
- **"Mostrar lista"** (abas tempo de jogo e conquistas) mostra todos os jogos pendentes com tempo de jogo/duração ou conquistas pendentes e a duração total estimada.
- **"Testar sessão"** nas configurações de Free Packages verifica se os cookies de login da Steam ainda são válidos.
- **Testes:** 10 testes novos (`run_control_test.dart`) mais verificações de interface para a lista e a confirmação.

## [2.3.1] – 2026-12-15

### Corrigido – lista de Free Packages: conquistas, ordenação, motivo da pausa, nomes, AppID e seleção
- **Número de conquistas em vez de traços:** números desconhecidos são preenchidos automaticamente em segundo plano – com chave de API pela consulta em lote rápida, sem chave pelo endpoint público da Steam por jogo. Jogos sem resposta são verificados de novo em vez de serem salvos com um `0` falso. `…` = carregando, `—` = realmente sem conquistas.
- **Ordenação estrita:** as 8 opções ordenam exatamente como escolhido (sem reordenação oculta "abertos primeiro"); nomes ignoram maiúsculas e aspas/símbolos iniciais; números desconhecidos sempre ficam no fim.
- **Motivo da pausa:** a linha de informação acima da lista explica por que o scan da loja (limite HTTP 429, erro de servidor ou rede) ou o Auto-Claim (limite da Steam de ~50 novas licenças grátis por hora, login expirado) está pausado, com contagem regressiva.
- **Nomes limpos:** entidades HTML como `&amp;`, `&quot;` e `&#39;` são decodificadas e corrigidas uma vez no `free_cache.json`.
- **Coluna AppID e seleção:** nova coluna AppID (SubID como dica); um clique destaca a linha na hora, clique duplo abre a página da Steam Store e um clique na barra lateral, barra superior ou configurações remove o destaque.
- **CI:** os testes Flutter agora também rodam em cada pull request (finais de linha dos fontes Flutter de volta para LF).

## [2.3.0] – 2026-12-15

### Adicionado – Estatísticas ao vivo de Free Packages, filtros de varredura acima da lista e 8 ordenações
- **Configurações de varredura e presets acima da lista (`main.dart`, `free_packages.dart`):** Presets rápidos, 6 tipos de conteúdo e 3 filtros de recursos em uma barra recolhível salva em tempo real e usada diretamente na busca da Steam Store.
- **Visão geral e estatísticas ao vivo:** Cartões KPI clicáveis (**Carregados**, **Abertos**, **Adicionados**, **Pulados**, **ETA**), barra de progresso global (`%` + fase) e abas de status.
- **8 opções de ordenação + destaque de linha:** Ordenação ao vivo (Conquistas ↓/↑, Nome A–Z/Z–A, AppID ↓/↑, Status, Aleatório + embaralhar), salva em `free_sort_by`.

## [2.2.0] – 2026-12-15

### Adicionado – Cache de capas em Documentos, log de depuração completo, todas as configurações e instalador Windows Flutter
- **Cache persistente de capas em `Documents/Steam Idle Automation/cover_cache/`:** 3 modos (**Desativado** · **Apenas jogos próprios** · **Todos incl. Pacotes Grátis**), estatísticas ao vivo e botão **🔄 Atualizar imagens travadas**.
- **Log de depuração completo de 3 níveis (`debug_log.dart`):** captura global de falhas com ocultação de segredos, resumo das configurações no cabeçalho, opção **DEBUG na janela**, abrir pasta e copiar.
- **100 % das configurações clássicas + instalador Windows (`flutter-setup.exe`) e ZIP portátil automatizados no GitHub Releases.**

## [2.1.0] – 2026-12-15

### 100 % de paridade de recursos e suíte completa de testes de regressão para Flutter + Dart
- **Parada independente + ⏸ Standby + aviso de pool 32/32:** `stopOwner()` isola Tempo de jogo e Conquistas, acordando automaticamente após 2,5 s.
- **Suporte VDF local completo sem chave de API (`appinfo.vdf`, `loginusers.vdf`, `localconfig.vdf`):** nomes reais e tempos locais.
- **Todas as 7 ordenações de Conquistas + motor completo de Pacotes Grátis + ETA adaptativo + Log de 3 níveis + Limpeza/Reinício do Steam + Barra de título sempre escura no Win11:** sonda aleatória profunda + auto-skip 3×, importação de SubIDs do SteamDB, desbloqueio de pulados, renovação headless 24h, ocultação de segredos e 12 testes de regressão automatizados.

## [2.0.0] – 2026-12-15

### Adicionado – Edição Desktop nativa 100 % Flutter + Dart (`flutter_preview/`)
- **Interface Flutter moderna com 3 temas alternáveis ao vivo:** **Steam Neon**, **Arcade Trophy** e **Minimal Studio**, tabelas compactas de 38 px com cache em disco de capas Steam (`cover_cache.dart`), **MSI Afterburner OSD-Safe-Zone** e animações sutis pausadas automaticamente em segundo plano.
- **Motor Steam 100 % Dart (`steam_worker.exe`):** Worker nativo `dart:ffi` para tempo de jogo e conquistas (`ISteamUserStats`) com pool compartilhado de 32 slots, biblioteca Steam Web API + `packageinfo.vdf` com contagens reais, Pacotes Grátis com varredura ao vivo, push em tempo real, login Mini-Browser CDP e limpeza do Steam.

## [1.2.1] – 2026-12-14

### Corrigido
- **Clique vazando para a janela maximizada atrás ao fechar (X) no Windows 10/11 HiDPI e multimonitor (`src/steam_idle/app.py`):**
  - Ativado o **Per-Monitor V2 DPI Awareness** nativo do Windows antes de `tk.Tk()` com escalonamento de geometria e altura de linhas (`get_ui_scale()`), corrigindo o bug de hit-test no canto superior direito que podia fechar a janela maximizada atrás (ex.: navegador) e deixando a interface nítida em 4K.
  - Adicionada proteção contra reentrada (`_closing`) e `root.destroy()` adiado em 50 ms no `on_close()` para o Windows concluir `WM_NCLBUTTONUP` antes de encerrar a janela.

## [1.2.0] – 2026-12-14

### Adicionado e melhorado
- **Envio em tempo real de Pacotes Grátis para Tempo de jogo e Conquistas (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Cada pacote resgatado com sucesso pela thread **🎁 Free Packages** (pipeline contínuo, sonda antecipada de cooldown ou resgate individual com botão direito) é enviado **imediatamente em tempo real (0 ms)** para as listas, contadores e ETAs de **⏱ Playtime** e **🏆 Achievements**, mesmo em repouso e sem esperar o cache da API Web do Steam.
  - Agendadores ativos inserem o novo jogo direto nas filas ao vivo (respeitando a ordenação ativa de Conquistas), enquanto agendadores em **⏸ Standby** acordam automaticamente após um breve intervalo de 2,5 s para o cliente Steam local registrar a licença.
  - `_merge_live_library()` preserva jogos recém-adicionados mesmo com atraso da API Web do Steam, e importações somente por SubID agendam reconciliação automática em segundo plano.

## [1.1.0] – 2026-12-14

### Adicionado e Melhorado
- **Barra de título escura no Windows 10/11 mesmo sem foco (`src/steam_idle/app.py`):** Atributos DWM nativos (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`) na janela principal e em todos os diálogos.
- **Menus suspensos limpos sem destaque azul preso (`src/steam_idle/app.py`):** Cores de seleção `TCombobox` ajustadas ao tema escuro e limpeza automática da seleção.
- **Iniciar / adicionar item individual com botão direito nos 3 modos (`app.py`, `scheduler.py`):** **⏱ Tempo de jogo**, **🏆 Conquistas** e **🎁 Free Packages** (*Adicionar este pacote agora*).

## [1.0.0] – 2026-12-14

### Adicionado – Primeira versão estável multiplataforma (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 e ARM64)
- **Suporte completo a macOS Apple Silicon (ARM64) e Linux (x86_64 + ARM64):**
  - **Detecção multiplataforma do Steamworks (`steamworks.py`):** encontra e valida automaticamente `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2, inclusive em pacotes `.app`/`.bundle`) e `libsteam_api.so` (Linux ELF64 `x86_64` e `aarch64`).
  - **Pastas do Steam, configurações, limpeza e login (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** detecção automática no macOS (`~/Library/Application Support/Steam`) e Linux (nativo, Flatpak e Snap), reinício do Steam no macOS/Linux e limpeza POSIX do mini-navegador.
  - **Polimento de interface para macOS e Linux (`virtual_table.py`, `app.py`, `start.sh`):** clique direito no macOS (`<Button-2>` / `Ctrl+Clique`), rolagem suave de trackpad e X11, ícone PNG e lançador `start.sh`.
- **Empacotamento multiplataforma e CI em 4 sistemas:** gera `.ico`/`.png`/`.icns` e publica automaticamente **8 artefatos**: Windows (`.exe` portátil e instalador), macOS ARM64 (`.dmg`), Linux x86_64 e ARM64 (`.tar.gz` + `install.sh` e `.deb`), ZIP fonte e pacote GHCR.

## [0.27.1] – 2026-12-14

### Corrigido
- **Tabela de Conquistas e fila de início agora coincidem 1:1 (sem pulos ao iniciar) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Antes, jogos já gravados em `achievements_done.json` mas com conquistas protegidas/DLC apareciam no topo como **`○ aberto`** antes de iniciar e eram pulados ao começar, fazendo a lista mudar abruptamente.
  - Agora esses jogos recebem o status **`✔ verificado (protegido)`** (`ROW_CHECKED`) abaixo dos jogos realmente abertos, mantendo a ordem idêntica ao iniciar e parar.
- **Menu de contexto com botão direito na tabela (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Clicar com o botão direito em um jogo verificado/concluído em **🏆 Conquistas** oferece **↻ Verificar conquistas novamente** (recolocando na fila ao vivo), além de abrir a página Steam e copiar o AppID.

## [0.27.0] – 2026-12-14

### Adicionado
- **Ordem configurável para a visão geral e desbloqueio de conquistas (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Novo seletor **Ordem** logo acima da tabela **🏆 Conquistas** (sincronizado em **Configurações → Extras**), salvo como `achievements_order` em `config.json`, com **7 modos**:
    - **📈 Progresso (mais perto de 100 %)** *(padrão)*
    - **🏆 Mais conquistas primeiro (maior → menor)**
    - **🏆 Menos conquistas primeiro (menor → maior)**
    - **🎯 Mais conquistas abertas primeiro**
    - **🔤 Nome (A → Z)** e **🔤 Nome (Z → A)**
    - **🎲 Aleatório** – estável nas atualizações com botão **🔀 Embaralhar novamente**
  - **Reordenação ao vivo e sincronização exata:** Mudar a ordem atualiza na hora a tabela, a pré-visualização e qualquer fila de conquistas **em execução** (`Scheduler.reorder_pending`) sem interromper jogos ativos.

## [0.26.2] – 2026-12-14

### Corrigido
- **Sondas aleatórias e de cooldown que falham retornam imediatamente à posição original (sem linhas verdes presas) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Antes, as sondas aleatórias em `run_deep_sanity_probe()` definiam `CLAIM_CLAIMING` (fixadas no topo em verde) sem redefinir o estado ao falhar, acumulando linhas presas no topo da lista.
  - Agora, sondas aleatórias que falham (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) e sondas de cooldown em segundo plano emitem `waiting` imediatamente, devolvendo cada pacote à sua posição ordenada original (`○ Aguardando`).
  - Corrigida uma condição de corrida entre worker e UI em `_upsert_free_row(..., update_state=False)`, além de limpar qualquer estado `CLAIM_CHECKING` / `CLAIM_CLAIMING` restante ao reiniciar após o cooldown ou ao parar.
- **Cores de status mais claras na tabela Free Packages (`src/steam_idle/app.py`):**
  - **Âmbar (`#f0b429`)** indica agora requisições em andamento (`⏳ Verificando…` / `▶ Adicionando…`), enquanto o **Verde (`#a4d007`)** fica reservado apenas para pacotes **realmente adicionados** (`✔ Adicionado`).

## [0.26.1] – 2026-12-14

### Melhorado
- **Teste aleatório em todo o catálogo contra blocos de 3+ pacotes bloqueados (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Antes de declarar cooldown após 3 rejeições `HTTP 500` seguidas, testa até **2 novos pacotes aleatórios de toda a lista** (se um funcionar, prova que não há cooldown e avança o pulo automático 3×); as sondas de cooldown também escolhem pacotes aleatórios.

## [0.26.0] – 2026-12-14

### Adicionado
- **Menu de contexto com botão direito para pular pacotes manualmente (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`):**
  - Botão direito em qualquer linha de **🎁 Free Packages** para **⏭ Pular pacote** (ou desfazer), abrir a página Steam ou copiar AppID/SubID; funciona ao vivo mesmo durante um cooldown e aparece em **👤 Pulado manualmente** dentro de **`X pulados ↗`**.

## [0.25.1] – 2026-12-14

### Melhorado
- **Barras de rolagem sempre visíveis, maiores e com alto contraste (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - Altura mínima de 10 % para o controle mesmo com 25.000–100.000+ linhas, largura permanente de ~19 px azul-aço com linhas de pegada, ancoragem prioritária à direita e substituição da barra ocultável na aba **📜 Log**.

## [0.25.0] – 2026-12-14

### Adicionado
- **Pulo automático de pacotes gratuitos bloqueados após 3 rejeições confirmadas (`src/steam_idle/freepackages.py`):**
  - Se um pacote individual falhar 3 vezes fora de um cooldown real (confirmado por outro resgate bem-sucedido, ex. bloqueio regional `HTTP 500`, configurável em **Configurações → Free Packages**), ele é pulado automaticamente e as sondas de cooldown alternam para não travar.
- **Link clicável «X pulados ↗» abaixo de «Adicionados» (`src/steam_idle/app.py`):**
  - Abre a lista completa de pacotes pulados com motivo, categoria, busca, clique duplo para a página Steam e botões **↻ Tentar novamente**.

## [0.24.0] – 2026-12-14

### Adicionado
- **Log de depuração contínuo configurável (`src/steam_idle/debug_log.py`):**
  - **Três níveis de log** configuráveis em **Configurações → Extras** e diretamente na barra da aba **📜 Log** (`off` sem arquivo, `important` padrão para eventos importantes/erros, e `all` com rastreamento completo de todos os subsistemas incluindo `worker --debug`, HTTP, CDP, pool de 32 slots e exceções).
  - **Arquivo único contínuo com linhas em branco a cada reinício:** Tudo é anexado continuamente em `steam_idle.log` (nunca sobrescrito), inserindo **3 linhas em branco** e um cabeçalho de sessão a cada abertura.
  - **Ocultação automática de segredos** (chave API, `sessionid`, `steamLoginSecure`) e nova barra na aba **📜 Log** (abrir arquivo/pasta, mostrar debug na janela, tamanho em tempo real e limpar).

## [0.23.1] – 2026-12-14

### Corrigido
- **Captura de cookies do Mini-Navegador com Microsoft Edge no Windows 11 (`src/steam_idle/steam_login.py`):**
  - Corrige o cancelamento prematuro causado pelo relauncher de compatibilidade do Edge (`--edge-skip-compat-layer-relaunch`), monitora a janela via CDP, encerra com `Browser.close` (zero processos órfãos) e redireciona para a página inicial da Steam em vez de `/account/licenses/`.

## [0.23.0] – 2026-12-14

### Adicionado
- **Mini-Navegador integrado de login Steam e renovação automática de 24 h (`src/steam_idle/steam_login.py`):**
  - **Botão de um clique `🌐 Steam Login`** em **🎁 Free Packages** e **Configurações** – chega de copiar `sessionid` e `steamLoginSecure` manualmente no F12!
  - Abre um mini-navegador limpo (Edge/Chrome/Brave) direto em `store.steampowered.com/login/` com perfil isolado (`steam_login_profile`), captura e valida os dois cookies automaticamente e fecha sozinho.
  - **Renovação automática noturna de 24 h:** Marcando «Lembrar de mim», a pipeline renova silenciosamente cookies expirados em segundo plano (`--headless=new`). Inclui botão para apagar o perfil.

## [0.22.0] – 2026-12-14

### Adicionado
- **Destaque de linha ao clicar e duplo clique para abrir a página da Steam (`VirtualTable`):**
  - Clicar em qualquer linha em **🎁 Free Packages**, **⏱ Tempo de jogo** ou **🏆 Conquistas** destaca a linha inteira (`#2e5c8a`) acompanhando o item ao rolar ou reordenar.
  - Duplo clique (ou `Enter`) abre diretamente a página da Steam Store (`/app/<appid>/` ou `/sub/<subid>/`).

### Corrigido
- **Crash `UnicodeEncodeError: 'charmap'` do worker no `.exe` (`entry.py` e `worker.py`):** Força UTF-8 (`errors="replace"`) em `stdout`/`stderr` para que conquistas com Unicode/emojis nunca mais exibam popup de erro.
- **Cobertura completa de 100 % na varredura Free Packages:** Usa ordenação determinística `Released_DESC` eliminando os 15–35 % de duplicados da ordenação por Relevância e atualiza caches antigos incompletos automaticamente.
- **Aviso não bloqueante de sessão expirada à noite e renovação automática de `sessionid`:** Revalida `verify_session()` antes de parar e exibe aviso inline sem travar a janela.

## [0.21.0] – 2026-12-14

### Corrigido
- **A varredura de Free Packages não para mais após alguns milhares de itens (`src/steam_idle/freepackages.py`):**
  - **Retomada automática após `HTTP 429` com contagem regressiva:** Salva o cache imediatamente, ajusta o ritmo adaptativamente (`0,4 s` base), aguarda o limite do Steam (`15 s → 30 s → 60 s …`) com contagem regressiva ao vivo e continua até 100 %.
  - **Recuperação de `5xx`, `IncompleteRead` e páginas vazias:** Captura `http.client.HTTPException`, repete automaticamente falhas temporárias de rede/JSON e páginas vazias no meio do catálogo sem encerrar a varredura silenciosamente.

## [0.20.0] – 2026-12-14

### Adicionado
- **Atualização automática (ao iniciar e em execução) + Modo Standby / Pausa para novos jogos:**
  - **Biblioteca atualizada ao iniciar:** Clicar em **▶ Iniciar** em **⏱ Tempo de jogo** ou **🏆 Conquistas** sempre recarrega sua biblioteca Steam (incluindo o progresso de conquistas).
  - **Atualização periódica ao vivo (`auto_refresh_minutes`, padrão `3 min`, `0 = desativado`):** Enquanto ativo ou em standby, atualiza a biblioteca em segundo plano e enfileira novos jogos automaticamente.
  - **Despertar imediato pelo Free Packages:** Quando **🎁 Free Packages** adiciona novos jogos, uma atualização automática desperta **🏆 Conquistas** e **⏱ Tempo de jogo** na hora.
  - **Modo Standby / Pausa (`watch_for_new_games`, ativo por padrão):** Ao concluir todos os jogos abertos, permanece em **⏸ Standby** (selo âmbar + contagem regressiva) aguardando novos jogos até clicar em **■ Parar**. **Recarregar** agora também funciona ao vivo.

## [0.19.0] – 2026-12-14

### Adicionado
- **Tabelas virtualizadas completas (`src/steam_idle/virtual_table.py`) – TODOS os pacotes roláveis a 60 FPS:**
  - **🎁 Free Packages:** Removido completamente o antigo limite de 450 linhas exibidas. Todos os pacotes carregados e importados (10.000–66.000+ itens) ficam agora na lista rolável – Ativos → todos Pendentes → todos Adicionados/Pulados → todos Já possuídos – com nova coluna de posição **`#`** e indicador ao vivo do intervalo visível.
  - **⏱ Tempo de jogo e 🏆 Conquistas:** A tabela geral da biblioteca agora também usa `VirtualTable`, mantendo fluidez com mais de 10.000 jogos.
  - **Cache de propriedade local:** Consultas a `packageinfo.vdf` são armazenadas em cache por 30 s para que o streaming em tempo real de mais de 66.000 pacotes nunca trave a interface.

## [0.18.0] – 2026-12-14

### Adicionado
- **ETA adaptativa nos 3 modos (`eta.py` + `eta_stats.json`):**
  - **⏱ Tempo de jogo:** Duração restante e data/hora prevista antes e durante a execução, considerando o pool de 32 slots (ou `∞` no modo infinito).
  - **🏆 Conquistas:** Usa conquistas abertas, atraso configurado e tempo real aprendido por jogo (`aprox.` → `aprendendo` → `precisa`).
  - **🎁 Free Packages:** Cartão **ETA** com estimativa inicial, proteção contra pico nos primeiros 90 s e aprendizado de ritmo ao longo de horas/dias salvo em `eta_stats.json` + ETA de escaneamento ao vivo.

## [0.17.0] – 2026-12-13

### Adicionado
- **Pool compartilhado de 32 slots (`SteamSlotPool`) e iniciar/parar independentes:** **⏱ Tempo de jogo**, **🏆 Conquistas** e **🎁 Free Packages** agora podem ser iniciados e parados separadamente, com aviso ao vivo em `32 / 32` de que jogos reais extras não registrarão tempo.
- **Máx. horas por ciclo `0 = desligado` e modo infinito (`∞`):** Em `0` vale apenas o tempo alvo; com ambos em `0` roda infinitamente até parar (com aviso claro).
- **Stream ao vivo de TODOS os Free Packages + cache em disco (`free_cache.json`):** Sem limite de 250 nem `x/50`: carrega, ordena em tempo real e salva o catálogo em Documentos.

### Alterado
- **Removida a antiga caixa «Desbloquear conquistas» de Configurações → Extras.**

## [0.16.0] – 2026-12-13

### Adicionado
- **Auto-teste de cooldown configurável (`free_cooldown_probe_enabled`, padrão a cada 60 s):**
  - Testa periodicamente o primeiro pacote rejeitado durante o limite móvel de 50/hora do Steam para retomar imediatamente se houver vaga antes dos 61 minutos.
- **Reinício do início sem perdas após o cooldown:** Todos os jogos rejeitados durante o cooldown são preservados e tentados novamente desde o início da lista em ordem decrescente de conquistas.

### Alterado
- **🎁 Free Packages movido para dentro da Visão Geral (`⏱` / `🏆` / `🎁`):** Visão geral e filtros mais compactos; sessão web e configurações da pipeline movidos para **Configurações** (com atalho **⚙ Session & Pipeline**).

## [0.15.0] – 2026-12-13

### Adicionado
- **Visão ao vivo detalhada em 🎁 Free Packages:** tabela colorida de 6 colunas com motivo/detalhe, barra de progresso e banner de cooldown.
- **Ordenação `🏆 Mais conquistas primeiro`:** busca a contagem exata de conquistas e ordena em ordem decrescente.
- **Botão ✔ Testar sessão:** valida `sessionid` e `steamLoginSecure` em `store.steampowered.com/account/licenses/`.

### Corrigido
- **Sessão real com `CookieJar`:** corrige o loop 302 que fazia todas as páginas serem puladas.
- **Detecção confiável do cooldown (50/h):** reconhece HTTP 429, códigos 53/84 e 3 rejeições seguidas sem gravar falhas em `claimed_free.json`.

## [0.14.0] – 2026-12-13

### Adicionado
- **Aba 🎁 Free Packages e Pipeline automática (roda em segundo plano sem pausar como abas do navegador):**
  - Busca detalhada na loja Steam com predefinições (**TODOS**, **Todos sem demos**, **Sem demos + conquistas**, **Jogos + conquistas**), filtros por tipo, palavra-chave e pré-visualização.
  - Importação de listas/scripts do **SteamDB** (`steamdb.info/freepackages/`) pulando pacotes já possuídos via `packageinfo.vdf`.
  - Encadeia **1. Adicionar Free Packages (limite 50/h + cooldown automático) → 2. Recarregar biblioteca → 3. Conquistas → 4. Tempo de jogo** com loop contínuo opcional; cookies ficam apenas na RAM por padrão.

## [0.13.0] – 2026-12-13

### Adicionado
- **Limpeza automática de resíduos do Steam (`cleanup_steam_leftovers`, ativada por padrão):** remove após cada jogo não instalado a pasta vazia `steamapps/shadercache/<appid>` (0 arquivos) e a chave órfã do registro `HKCU\Software\Valve\Steam\Apps\<appid>`, sem tocar em jogos realmente instalados.
- **Botões de manutenção em Configurações:** **🧹 Limpar resíduos do Steam agora** e **🔄 Reiniciar o Steam** (reinício limpo sem desconectar a conta para redefinir imediatamente o status temporário de «instalado»).
- Aviso claro no painel, nas configurações e no log explicando que jogos não instalados ocupam 0 bytes e voltam ao normal ao reiniciar o Steam.

### Alterado
- Os workers não definem mais `SteamOverlayGameId`, evitando o hook desnecessário do Steam Overlay.

## [0.12.0] – 2026-12-13

### Adicionado
- **Chave de API e SteamID64 opcionais (funciona imediatamente sem configuração):**
  - Sem chave da Steam Web API, o app detecta automaticamente a conta ativa em `config/loginusers.vdf` (ou `userdata/`), carrega toda a biblioteca do cliente Steam local e lê conquistas em cache de `appcache/stats/*.bin` em <1 s.
  - Com chave de API preenchida, o **modo híbrido** (Web API + cache local) continua ativo para horas na nuvem em todos os dispositivos e contagem completa de conquistas.
- Indicador de **Modo ativo**, janela **ℹ️ Prós e contras** nas Configurações e tabela comparativa no `README.md`.

### Alterado
- A primeira execução sem chave de API não força mais a aba Configurações – a biblioteca local carrega imediatamente.

## [0.11.0] – 2026-12-13

### Adicionado
- Configuração separada **Jogos ao mesmo tempo (1–32)** para o modo de conquistas (`achievements_max_parallel`, padrão: **1**), totalmente independente do limite de tempo de jogo.
- A prévia ao vivo, a caixa de confirmação e o cartão **Em execução** agora refletem o limite dedicado às conquistas.

## [0.10.1] – 2026-12-13

### Corrigido
- Clicar em **Iniciar (Start)** na visão **🏆 Conquistas** agora inicia diretamente o modo de conquistas (em vez de voltar para tempo de jogo) e o texto do botão se adapta automaticamente.
- Adicionada prévia ao vivo em **Configurações → Ritmo de conquistas** para deixar claro de imediato `Máx. por jogo (0 = todas)` e `Intervalo (seg.)`.
- O modo de tempo de jogo com conquistas ativadas agora pula jogos sem conquistas abertas e conquistas protegidas pelo servidor não impedem mais a conclusão.

## [0.10.0] – 2026-12-13

### Adicionado
- **Visão geral completa de conquistas** ao lado da visão de horas, alternável diretamente (**⏱ Tempo de jogo** | **🏆 Conquistas**):
  - Mostra toda a sua biblioteca (em execução, com conquistas abertas, concluídos 100%, sem conquistas, excluídos e filtrados) com `desbloqueadas / total`, barra de progresso e status.
  - Barra de progresso geral de conquistas carregada em segundo plano pela API em lote do Steam (`GetTopAchievementsForGames`), com atualizações ao vivo a cada desbloqueio.
- **Mostrar lista** agora se adapta ao modo ativo (fila de horas ou jogos com conquistas abertas).

### Alterado
- **🏆 Somente conquistas** pula automaticamente jogos já em 100% (e jogos com 0 conquistas) sem abrir workers desnecessários e alterna para **🏆 Conquistas**.

## [0.9.0] – 2026-12-13

### Adicionado
- Ritmo configurável para conquistas (tanto em **Somente conquistas** quanto ao acumular horas):
  - **Máx. por jogo** (`--achievements-max`, `0 = todas`): limita quantas conquistas são desbloqueadas por jogo por execução; jogos com conquistas restantes não são marcados como concluídos em `achievements_done.json`.
  - **Intervalo (seg.)** (`--achievements-delay`, `0 = imediato`): aguarda os segundos definidos entre cada conquista e chama `StoreStats()` a cada desbloqueio para gerar horários distintos, respondendo imediatamente ao botão Parar.
- **Pasta de dados** compartilhada e selecionável nas Configurações (padrão: `Documents\Steam Idle Automation`, compartilhada entre Instalador, `.exe` portátil e código-fonte), alternável entre **Documentos (compartilhada)**, **Ao lado do programa (portátil)**, **AppData** e **Pasta personalizada…** com botões **Procurar** e **Abrir** e importação automática inicial.

### Alterado
- A aba Configurações agora possui rolagem para manter Salvar e Redefinir sempre acessíveis em telas menores ou com alto DPI.

## [0.8.2] – 2026-12-13

### Corrigido
- As conquistas agora funcionam também com cópias de `steam_api64.dll` do SDK 1.35–1.49 que não exportam `SteamAPI_SteamUserStats_v011` nem `SteamUserStats()`: o wrapper agora obtém `ISteamUserStats` via `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` usando a versão ABI exata detectada nos exports da DLL.
- `load_stats()` agora aguarda o recebimento do estado real de conquistas do usuário no Steam (não apenas a contagem), tenta `StoreStats()` mais uma vez se necessário e ignora DLLs muito antigas sem API plana na busca automática.

## [0.8.1] – 2026-12-13

### Corrigido
- O fluxo de release do Windows agora executa o teste rápido dos executáveis via `python packaging/build.py --smoke-test` (`subprocess.run`) em vez do PowerShell, garantindo o envio confiável do `.exe` portátil e do `Setup.exe` para o GitHub Releases.

## [0.8.0] – 2026-12-13

### Adicionado
- Leitor local do cache do cliente Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` e `userdata/<id>/config/localconfig.vdf`): encontra licenças gratuitas, jogos não jogados ou com poucos minutos e apps/ferramentas que a Steam Web API omite, com tempo de jogo local real e dados de conquistas.
- Executáveis Windows prontos para uso – sem precisar instalar Python:
  - **Portátil (Portable)** (`SteamIdleAutomation-v0.8.0-portable.exe`): um único `.exe` independente que salva configurações, progresso e log na mesma pasta.
  - **Instalador (Installer)** (`SteamIdleAutomation-v0.8.0-setup.exe`): instalador Inno Setup com atalho no Menu Iniciar, atalho opcional na área de trabalho, desinstalador e dados salvos em `%APPDATA%\Steam Idle Automation`.
- Descoberta automática de `steam_api64.dll` nos seus jogos instalados do Steam (preferindo uma DLL moderna de 64 bits com suporte a conquistas; uma DLL copiada manualmente ao lado do programa continua tendo prioridade).
- Ícone do aplicativo (`assets/icon.ico`), script de build local (`packaging/build.py`) e builds automáticos de Windows no GitHub Actions.

### Alterado
- Os executáveis empacotados iniciam os workers em segundo plano com `--worker` em vez de `python -m steam_idle.worker`.
- O resumo da biblioteca no log agora conta todos os apps e ferramentas encontrados localmente, não apenas os instalados.

## [0.7.0] – 2026-12-13

### Adicionado
- Mais fontes: licenças gratuitas (`include_free_sub`), títulos ainda não revisados pela Valve, todos os apps/ferramentas/programas instalados em qualquer pasta de biblioteca da Steam e seus próprios AppIDs.
- Filtros na visão geral: Jogos, Grátis, Apps e ferramentas, AppIDs próprios, além de uma busca por nome. Só rodam os títulos que passam pelos filtros.
- Botão 🔄 Recarregar; a biblioteca carrega automaticamente ao abrir a janela.

### Alterado
- A visão geral sempre mostra a biblioteca inteira: tipo, horas (jogadas / alvo), progresso em porcentagem e status (rodando, aguardando, aberto, concluído, excluído, filtrado) de cada título. Os títulos em execução aparecem primeiro.
- A barra de progresso geral agora abrange a biblioteca inteira (títulos excluídos e filtrados não contam).

### Corrigido
- Uma mensagem de erro ao carregar a biblioteca podia derrubar a janela em vez de ser exibida.

## [0.6.0] – 2026-12-13

### Adicionado
- Botão “🏆 Só conquistas”: desbloqueia todas as conquistas de cada jogo que as tenha, sem acumular tempo de jogo. Cada jogo fica aberto só alguns segundos, até o número definido ao mesmo tempo. A lista de exclusão continua valendo; jogos sem conquistas são pulados.
- Arquivo de progresso próprio `achievements_done.json`; a lista de concluídos mostra as conquistas desbloqueadas por jogo e o registro o total da rodada.
- Opção do worker `--achievements-only`.

## [0.5.0] – 2026-12-13

### Alterado
- “Pular acima de” agora é o **tempo de jogo alvo**: cada jogo roda só até passar um pouco do alvo (+6 minutos de margem), ex.: 12,5 h jogadas e alvo 13 h → roda 0,6 h. “Horas por jogo” agora é o limite de uma rodada.
- A fila começa pelos jogos mais próximos do alvo. A lista mostra quanto tempo cada jogo vai rodar, e a estimativa do tempo restante usa a duração de cada jogo.
- Um jogo interrompido pelo limite não é marcado como concluído e continua na próxima rodada.

## [0.4.0] – 2026-12-13

### Adicionado
- Visão geral ao vivo: tabela dos jogos em execução com status, tempo decorrido, tempo restante e barra de progresso; cartões para em execução, aguardando, concluídos e tempo restante total; barra de progresso geral; listas “A seguir” e “Concluídos nesta rodada”.
- Design escuro moderno com abas (Visão geral, Configurações, Registro).

### Alterado
- As configurações estão agrupadas e explicadas; o campo AppID de teste está claramente marcado como apenas para o botão Teste, e a visão geral explica que Iniciar carrega toda a biblioteca automaticamente.

## [0.3.0] – 2026-12-13

### Adicionado
- Interface gráfica (`start.bat`): campos para chave de API (oculta), SteamID64, horas por jogo, jogos simultâneos, limite de horas, lista de exclusão, conquistas e idioma; botões Testar, Mostrar lista, Iniciar, Parar e Redefinir lista de concluídos; log ao vivo e linha de status.
- Carregamento da biblioteca via `IPlayerService/GetOwnedGames`, incluindo jogos free-to-play jogados, com mensagens claras para chave errada ou perfil privado.
- Fila com até 32 jogos simultâneos, pulando jogos concluídos, excluídos e muito jogados; progresso salvo em `done.json`, configurações em `config.json`.
- Duração total estimada na visualização da lista.
- Encerramento correto de todos os jogos ao parar e ao fechar a janela.
- Arquivos de log `steam_idle.log` (interface) e `test_worker.log` (script de teste).

## [0.2.0] – 2026-12-13

### Adicionado
- Processo em segundo plano `steam_idle.worker`: registra-se no Steam com o AppID de um jogo via `steam_api64.dll` (ctypes), roda por um tempo definido e encerra corretamente.
- Suporte a várias versões do SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 e o acesso antigo; `RequestCurrentStats` opcional).
- Desbloqueio opcional de todas as conquistas (`--achievements`, desativado por padrão).
- Parada por arquivo de parada, monitoramento do processo pai ou Ctrl+C.
- `test_worker.bat`: teste com clique duplo usando o AppID 480 (Spacewar) por 2 minutos.
- Testes automatizados com bibliotecas Steam simuladas e um fluxo de testes.

## [0.1.1] – 2026-12-13

### Corrigido
- O fluxo de lançamento agora baixa o código com git diretamente, porque `actions/checkout` não suporta repositórios SHA-256.

## [0.1.0] – 2026-12-13

### Adicionado
- Estrutura do projeto: README, licença MIT, `.gitignore`, registro de alterações.
- Fluxo automático de lançamento e pacote (GitHub Actions).
- Guia de instalação e roteiro.
- Traduções do README e do registro de alterações para 16 idiomas (`docs/i18n/`).
