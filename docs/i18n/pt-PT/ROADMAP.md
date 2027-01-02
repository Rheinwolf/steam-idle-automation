# Roteiro

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · **Português (Portugal)** · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Voltar à página inicial](README.md)

Cada versão com o que ela trouxe. Os detalhes estão no [registo de alterações](CHANGELOG.md).

| Versão | Conteúdo | Estado |
|---|---|---|
| 0.0.1 | Primeiro commit: o repositório com o README | ✅ |
| 0.0.2 | Estrutura do projeto, licença, documentação, traduções | ✅ |
| 0.0.3 | Correção: fluxo de lançamento para o repositório SHA-256 | ✅ |
| 0.0.4 | Processo em segundo plano (`steam_api64.dll` via `ctypes`, várias versões do SDK, proezas opcionais) | ✅ |
| 0.0.5 | Interface Tkinter, carregamento da biblioteca, filtros, fila, ficheiro de progresso, `start.bat` | ✅ |
| 0.0.6 | Interface escura moderna com visão geral em direto: jogos em execução, tempo restante, barras de progresso | ✅ |
| 0.0.7 | Tempo de jogo alvo: cada jogo corre só até passar do alvo, os mais curtos primeiro | ✅ |
| 0.0.8 | Modo “Só proezas”: desbloquear proezas sem acumular tempo de jogo | ✅ |
| 0.0.9 | Biblioteca completa: licenças gratuitas, apps/ferramentas instalados, AppIDs próprios, filtros, progresso geral | ✅ |
| 0.1.0 | Biblioteca local completa do Steam (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), `steam_api64.dll` automática, `.exe` portátil e instalador | ✅ |
| 0.1.1 | Correção: teste rápido do lançamento para Windows no GitHub Actions | ✅ |
| 0.1.2 | Correção: proezas com DLLs do Steam SDK 1.35–1.49 (via ISteamClient) | ✅ |
| 0.1.3 | Ritmo de proezas (máx. por jogo + intervalo em seg.) e pasta de dados partilhada selecionável (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Visão geral completa de proezas (`desbloqueadas / total`, barras de progresso, jogos abertos e concluídos, atualizações em direto) | ✅ |
| 0.1.5 | Botão Iniciar que conhece o modo atual, pré-visualização do ritmo das proezas | ✅ |
| 0.1.6 | Limite próprio de jogos simultâneos para as proezas (`Games at once`, predefinição 1), independente do tempo de jogo | ✅ |
| 0.1.7 | Chave API opcional (modo Steam local imediato + comparativo prós/contras, modo híbrido com chave) | ✅ |
| 0.1.8 | Limpeza automática dos restos do Steam (cache de shaders vazia e registo órfão de jogos não instalados), dica na interface e reinício do Steam num clique | ✅ |
| 0.1.9 | **🎁 Free Packages e Pipeline automática:** pesquisa detalhada e filtros (TODOS / sem demos / proezas / importar SteamDB) → adicionar (loop 50/h em segundo plano) → recarregar → proezas → tempo de jogo | ✅ |
| 0.2.0 | **🎁 Visão em direto dos pacotes grátis e ordem por mais proezas:** tabela em direto de 6 colunas com cores, ordenação `🏆 Most Achievements first`, correção da sessão com CookieJar, `✔ Test session` e deteção fiável da espera das 50/h | ✅ |
| 0.2.1 | **🎁 Free Packages na Visão Geral, Definições limpas e auto-teste de cooldown:** Visão compacta na Visão Geral (`⏱` / `🏆` / `🎁`), sessão e pipeline movidos para Definições, teste automático a cada 60 s e reinício do começo sem perder jogos | ✅ |
| 0.2.2 | **Pool partilhado de 32 slots, iniciar/parar independentes, modo `0 = desligado` / infinito e stream em direto de TODOS os Free Packages + cache:** Controlo independente com aviso `32/32`, opção antiga removida de Extras e cache `free_cache.json` sem limite `x/50` | ✅ |
| 0.2.3 | **ETA adaptativa nos 3 modos (`eta_stats.json`):** Tempo restante e data/hora prevista em Tempo de jogo, Proezas e Free Packages (aprende o ritmo real ao longo de horas e dias e fica cada vez mais precisa) + ETA de digitalização | ✅ |
| 0.2.4 | **Tabelas virtualizadas com o catálogo completo (`VirtualTable`, 60 FPS para mais de 66 000 linhas):** acabou o limite de 450 linhas, e assim todos os pacotes grátis carregados se alcançam a deslizar, com coluna de posição `#` e indicação em direto do intervalo (`Rows 1–18 of 66,122`), além de tabelas de tempo de jogo/proezas virtualizadas e leitura do `packageinfo.vdf` em cache | ✅ |
| 0.2.5 | **Atualização auto (início & em direto) + Modo Standby:** Sempre recarrega ao iniciar, atualiza periodicamente (3 min por predefinição) e após Free Packages, e fica em **⏸ Standby** a aguardar novos jogos até clicar em Parar | ✅ |
| 0.2.6 | **Scanner Free Packages resiliente 100 %:** Retomada automática em `HTTP 429` com contagem decrescente e ritmo adaptativo, mais novas tentativas em `5xx` / `IncompleteRead` / páginas vazias para concluir 10.000–66.000+ pacotes sem parar | ✅ |
| 0.2.7 | **Realce da linha + duplo clique para o Steam, correção UTF-8 e análise 100 % determinística:** um clique realça a linha em todas as colunas, o duplo clique (`Enter`) abre a página na loja Steam; corrigida a falha `cp1252` dos processos com nomes de proezas em Unicode; análise determinística do catálogo com `Released_DESC` (sem os ~30 % de duplicados da ordem por relevância) + aviso de sessão expirada durante a noite que não bloqueia nada | ✅ |
| 0.2.8 | **Mininavegador Steam Início de sessão e renovação auto 24 h (`steam_login.py`):** Botão `🌐 Steam Login` que captura e valida `sessionid` + `steamLoginSecure` sem F12 + renovação silenciosa 24 h em segundo plano | ✅ |
| 0.2.9 | **Correção do relançamento do Edge no Windows 11 para o Mininavegador:** resolve o cancelamento precoce causado pelo relançador da camada de compatibilidade do Edge (`--edge-skip-compat-layer-relaunch`), verifica através do CDP se o navegador está vivo, fecha-o de forma limpa com `Browser.close` sem processos órfãos e leva à página inicial da loja Steam em vez de `/account/licenses/` | ✅ |
| 0.3.0 | **Registo de depuração contínuo (`debug_log.py`):** 3 níveis (**Desativado** / **Apenas importante** / **Tudo** incl. `worker --debug`, HTTP/CDP/pool/exceções) num `steam_idle.log` contínuo com linhas em branco a cada reinício, ocultação de segredos e barra rápida em **📜 Registo** | ✅ |
| 0.3.1 | **Salto automático após 3 rejeições fora de cooldown e diálogo «Saltados ↗» clicável:** Salta pacotes bloqueados/regionais após 3 rejeições confirmadas (sondas rotativas), guarda motivos em `claimed_free.json` e torna **`X saltados ↗`** clicável sob **Adicionados** (filtro, pesquisa, link Steam e **↻ Tentar novamente**) | ✅ |
| 0.3.2 | **Barras de deslocamento sempre visíveis, maiores e com muito contraste:** altura mínima do manípulo de 10 % (`virtual_table.py`), para que listas de 25 000 a mais de 100 000 linhas nunca o reduzam a 1 px; todas as barras têm agora um estilo permanente azul-aço de ~19 px com linhas de aderência, são colocadas primeiro para nunca ficarem cortadas e substituem a barra do separador Registo que se escondia sozinha | ✅ |
| 0.3.3 | **Menu do clique direito para saltar pacotes grátis manualmente:** clique direito em qualquer linha para saltar o pacote (ou desfazer o salto), abrir a página dele no Steam ou copiar o AppID/SubID — funciona em direto até durante uma espera ativa e aparece como **👤 Saltado manualmente** no diálogo clicável **`X skipped ↗`** | ✅ |
| 0.3.4 | **Teste aleatório em todo o catálogo contra 3+ pacotes bloqueados seguidos:** Antes do cooldown após 3 `HTTP 500`, testa até 2 novos pacotes aleatórios de toda a lista (sem bloquear mesmo com 10+ jogos bloqueados seguidos; sondas aleatórias) | ✅ |
| 0.3.5 | **Arrumação após testes aleatórios falhados e cores mais claras na tabela:** os testes aleatórios e de espera que falham voltam de imediato a `"waiting"` no seu lugar original (sem linhas verdes que ficam presas), com atualizações da interface sem conflitos; âmbar quente para pedidos em curso, verde só para pacotes realmente adicionados | ✅ |
| 0.3.6 | **Ordem de desbloqueio e apresentação das proezas à escolha (7 modos + baralhar de novo em direto):** lista pendente em **🏆 Proezas** e nas Definições (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`) que reordena a fila em direto | ✅ |
| 0.3.7 | **Tabela de proezas igual à fila, 1:1, e regresso à fila com o clique direito:** os títulos já verificados com proezas protegidas pelo servidor aparecem arrumados em `✔ checked (protected)` por baixo dos jogos realmente em aberto (sem saltos ao iniciar/parar), com **↻ Verificar proezas de novo** no clique direito | ✅ |
| 0.3.8 | **Versão estável multiplataforma (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 e ARM64):** Steamworks completo no macOS e no Linux (`libsteam_api.dylib` Universal2/ARM64 e `libsteam_api.so` ELF64), pastas do Steam (incl. Flatpak/Snap), retoques da interface no macOS/Linux, pacotes `.dmg` / `.tar.gz` / `.deb` e processo de CI e release em 4 sistemas | ✅ |
| 0.3.9 | **Barra de título do Windows escura mesmo sem foco, listas pendentes limpas e iniciar/resgatar um único item com o clique direito:** barra DWM nativa do Windows 10/11 que continua escura sem foco, sem realce azul colado nas listas pendentes, e iniciar ou resgatar um único jogo/pacote com o clique direito nos 3 modos (**⏱ Tempo de jogo**, **🏆 Proezas**, **🎁 Pacotes grátis**) | ✅ |
| 0.4.0 | Free Packages enviam jogos novos em direto para Tempo de jogo e Proezas | ✅ |
| 0.4.1 | Correção: fechar uma janela maximizada já não clica na janela de trás | ✅ |
| 0.4.2 | Nova edição: aplicação de desktop nativo Flutter/Dart | ✅ |
| 0.4.3 | Edição Flutter: todas as funções da app Python, mais testes de regressão | ✅ |
| 0.4.4 | Edição Flutter: todas as definições, cache de capas, registo de depuração completo e instalador para Windows | ✅ |
| 0.4.5 | Free Packages: estatísticas em direto, definições da análise no próprio lugar, 8 ordenações | ✅ |
| 0.4.6 | Lista de Free Packages corrigida: proezas, ordenação, motivos de pausa, nomes, AppID e seleção | ✅ |
| 0.4.7 | Flutter: definições que só eram guardadas agora funcionam de verdade, perguntas de segurança, «Mostrar lista» e «Testar sessão» | ✅ |
| 0.4.8 | Flutter: menus de clique direito, lista completa de saltados, explicações, pasta de dados própria, ordem da análise da loja | ✅ |
| 0.4.9 | App Flutter em inglês e alemão com seletor de idioma | ✅ |
| 0.5.0 | App Python: ordem da lista Free Packages, separadores de estado e blocos clicáveis | ✅ |
| 0.5.1 | Jogos recusados pelo Steam são saltados durante a ronda de Proezas | ✅ |
| 0.5.2 | Instaladores separados para Python e Flutter, números de versão corretos | ✅ |
| 0.5.3 | Python/Tkinter e Flutter/Dart passam a ser dois programas separados | ✅ |
| 0.5.4 | A biblioteca inteira é encontrada de novo (nova cache appinfo dividida do Steam) | ✅ |
| 0.5.5 | Ordem do tempo de jogo (menos tempo restante primeiro) e paragem fiável na meta | ✅ |
| 0.5.6 | Uma lista na ordem de início, separadores de Proezas, Flutter Portable como um único EXE | ✅ |
| 0.5.7 | 📱 Controlo remoto pelo telemóvel para os dois programas | ✅ |
| 0.5.8 | Setup combinado para os dois programas; cada Setup também atualiza | ✅ |
| 0.5.9 | Uma caixa de pesquisa em cada coluna da tabela | ✅ |
| 0.6.0 | O limite real de licenças gratuitas do Steam, correção do HTTP 403, todos os 84 códigos de resultado | ✅ |
| 0.6.1 | Versões portáteis para Linux (AppImage) e macOS (ZIP) | ✅ |
| 0.6.2 | Jogos da conta Steam, verificação antes de resgatar, filtros de ignorados/lista de desejos | ✅ |
| 0.6.3 | Proezas protegidas são saltadas, proteção do reembolso | ✅ |
| 0.6.4 | Cookies de início de sessão do Steam no Gestor de Credenciais do Windows | ✅ |
| 0.6.5 | 📱 App de telemóvel para Android e iPhone | ✅ |
| 0.6.6 | Free Packages: só brindes, demos realmente desligadas | ✅ |
| 0.6.7 | Visão de proezas por jogo: desbloquear ou bloquear proezas individuais | ✅ |
| 0.6.8 | Desbloqueio natural: as mais comuns primeiro, pausas aleatórias | ✅ |
| 0.6.9 | Modo vigia: resgata automaticamente brindes por tempo limitado | ✅ |
| 0.7.0 | Limpar licenças grátis | ✅ |
| 0.7.1 | Farmar cartas colecionáveis | ✅ |
| 0.7.2 | O farm pausa enquanto o próprio utilizador joga | ✅ |
| 0.7.3 | Usa o steamclient64.dll do próprio Steam | ✅ |
| 0.7.4 | Resgatar muitas chaves Steam de uma vez | ✅ |
| 0.7.5 | Lista de desejos e alerta de ofertas | ✅ |
| 0.7.6 | Espaço em disco e instalações | ✅ |
| 0.7.7 | Controlo remoto encriptado (TLS com fixação de certificado) | ✅ |
| 0.7.8 | Gestor de saves | ✅ |
| 0.7.9 | Jogos em execução já não mostram a ronda atual duas vezes | ✅ |
| 0.8.0 | Arrumação opcional da biblioteca, limpeza mais esperta de licenças gratuitas | ✅ |
| 0.8.1 | Estimativa de tempo restante em várias etapas que aprende o seu ritmo | ✅ |
| 0.8.2 | Certificados de bibliotecas comprovadas (sem encriptação própria) | ✅ |
| 0.8.3 | Meta de farm «preço por hora» | ✅ |
| 0.8.4 | Atualizações verificadas, controlo remoto mais seguro, análise de código revista | ✅ |
| 0.8.5 | Painel de estatísticas com o valor da conta | ✅ |
| 0.8.6 | Padrões da comunidade, modelos e wiki em 17 idiomas | ✅ |
| 0.8.7 | Wiki completo: 12 páginas em 17 idiomas | ✅ |
| 0.8.8 | Wiki retirado por enquanto | ✅ |
| 0.8.9 | Free Packages continuam após uma queda da internet | ✅ |
| 0.9.0 | Wiki completo: 12 páginas em 17 idiomas | ✅ |
| 0.9.1 | Início automático com o PC, retomada após reiniciar, alarme offline no telemóvel | ✅ |
| 0.9.2 | DLC e mods sem o jogo base são reconhecidos | ✅ |
| 0.9.3 | Jogos base gratuitos primeiro, jogos pagos saltados, «Tentar saltados de novo» corrigido | ✅ |
| 0.9.4 | Tentar de novo proezas protegidas, diálogo de recarregar Free Packages | ✅ |
| 0.9.5 | Cache dos Free Packages guardado legível (uma entrada por linha) | ✅ |
| 0.9.6 | Tentar de novo proezas protegidas por um menu no próprio separador | ✅ |
| 0.9.7 | Contadores honestos durante a pesquisa, diálogos abrem sobre a janela da app | ✅ |
| 0.9.8 | Um motivo claro para cada página da loja sem licença gratuita | ✅ |
| 0.9.9 | O Setup fecha primeiro o programa aberto, mantém o atalho na área de trabalho, visual Design Alpha | ✅ |
| 1.0.0 | Acesso Antecipado reconhecido, o Steam decide sobre o limite de ativação | ✅ |
| 1.0.1 | O Setup Design Alpha mostra uma lista em direto dos ficheiros copiados | ✅ |
| 1.0.2 | Gravação à prova de falhas nas duas apps, bloqueia de lançamento | ✅ |
| 1.0.3 | Os pacotes são resgatados na ordem que a lista mostra | ✅ |
| 1.0.4 | Cada versão compila exatamente o commit que a iniciou | ✅ |
| 1.0.5 | Sem falso «sessão expirada» no limite do Steam | ✅ |
| 1.0.6 | Página de definições em até três colunas em ecrãs largos | ✅ |
| 1.0.7 | Tempo restante total para os três modos | ✅ |
| 1.0.8 | Meta combinada, mudar a meta em direto durante uma ronda | ✅ |
| 1.0.9 | Contagem de proezas como no perfil Steam (desligável) | ✅ |
| 1.1.0 | 🤖 Assistentes de IA (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … podem ler e (opcionalmente) controlar o programa | ✅ |
| 1.1.1 | «Ligar Claude Desktop» encontra a nova pasta de dados do Claude | ✅ |
| 1.1.2 | Continua a correr ao lado do relógio (ícone com visão geral), lembra a janela | ✅ |
| 1.1.3 | Verificação do perfil Steam explicada nas definições e reiniciável; número do perfil corrigido | ✅ |
| 1.1.4 | Roadmap completo de novo, cada versão passa a ser um deployment no GitHub | ✅ |
| 1.1.5 | .exe do Windows com bootloader próprio e detalhes do ficheiro (editor Rheinwolf), menos alarmes falsos do Defender | ✅ |
| 1.1.6 | Cada versão também ganha o seu pacote; versões antigas registadas como deployments | ✅ |
| 1.1.7 | Cada ficheiro JSON legível e ordenado A–Z / 0–∞, novas entradas no seu lugar | ✅ |
| 1.1.8 | Downloads nativos para Windows ARM64 nos dois programas (o worker do Steam continua x64) | ✅ |
| 1.1.9 | Cache de todo o catálogo do Steam (atualizar / recriar) e pasta de cache própria | ✅ |
| 1.2.0 | O catálogo indexa cada app (demos, DLC, mods …) com dados da loja e janela de estatísticas | ✅ |
| 1.2.1 | Um registo comum: mudanças partilhadas escritas uma vez | ✅ |
| 1.2.2 | Emparelhamento encriptado com o Windows, códigos de uso único, PC encontrado de novo, palavra-passe TOTP própria, ecrã principal da app | ✅ |
| 1.2.3 | Correção Flutter: encriptar definições antigas já não bloqueia o config.json | ✅ |
| 1.2.4 | Um único Setup animado do Windows para os dois programas (x64/ARM64), ficheiros individuais num ZIP | ✅ |
| 1.2.5 | Atualização em segundos sem instalador: download em segundo plano, um clique, os jogos continuam | ✅ |
| 1.2.6 | Programa Flutter no Linux e macOS, um Setup para Linux (.run) e outro para macOS (.dmg) | ✅ |
| 1.2.7 | Início de sessão do Steam sobrevive a atualizações, fechar a janela de início de sessão já não bloqueia o botão | ✅ |
| 1.2.8 | Verificação do perfil Steam volta a cobrir todo o catálogo (números primeiro, 429 desacelera) | ✅ |
| 1.2.9 | O steamclient64.dll do próprio Steam é a predefinição em todo o lado (DLL do jogo = opção de depuração) | ✅ |
| 1.3.0 | Cada implantação mostra a sua versão, sem lacunas | ✅ |
| 1.3.1 | Todas as caches num único ficheiro SQLite (steam_cache.db), gestão de caches nas definições | ✅ |
| 1.3.2 | Versão completa da 1.3.1 para Windows (testes do Flutter também no Windows) | ✅ |
| 1.3.3 | Sempre o SQLite mais recente nos dois programas, versão na gestão de caches | ✅ |
| 1.3.4 | Gestão de caches em direto e correto, cache de Free Packages com todos os tipos | ✅ |
| 1.3.5 | Instalador de pré-visualização do Windows para cada pull request (testar antes do lançamento) | ✅ |
| 1.3.6 | Encriptação AES-256 de todos os segredos em cada sistema + pacote de mudança (Argon2id) | ✅ |
| 1.3.7 | Editor de estatísticas e proezas (alterar valores como SAM/SGI, backups, 20 opções) | ✅ |
| 1.3.8 | Agendas de idle: quando cada função pode correr (regras, por função, período) | ✅ |
| 1.3.9 | Locais de saves fora do Steam Cloud pelo banco Ludusavi | ✅ |
| 1.4.0 | Interface Python em 17 idiomas, segue o idioma do sistema | ✅ |
| 1.4.1 | Editor de saves (JSON/INI/XML/plist/SQLite/registo/hex, cópia antes de cada mudança, 22 opções) | ✅ |
| 1.4.2 | App nativa para iPhone com Liquid Glass (iOS 26), novos ícones, 26 opções de visual | ✅ |
| 1.4.3 | Interface Flutter em 17 idiomas, segue o idioma do sistema | ✅ |
| 1.4.4 | Correção: a janela do Python bloqueava em "Procurar atualização" | ✅ |
| 1.4.5 | Correção: Free Packages não lista mais jogos não lançados ("Em breve") | ✅ |
| 1.4.6 | Cache e catálogo do Steam num só lugar, verificação do perfil já não recomeça na biblioteca | ✅ |
| 1.4.7 | Separador Saves própria: procurar na biblioteca inteira, editar, fazer backup ou abrir saves com um clique; clique direito → Editar save | ✅ |
| 1.4.8 | Correção: a roda do rato também deslizava a janela atrás de um diálogo | ✅ |
| 1.4.9 | Separador Pesquisa na loja: todo o catálogo Steam, filtros, predefinições, ocultar jogos que já tem | ✅ |
| 1.5.0 | Janela de atualização mostra mudanças comuns; atualização com um clique em instalações para todos os utilizadores | ✅ |
| 1.5.1 | Free Packages: filtro fino por avaliação, tags e idioma, playtests, pausa enquanto joga | ✅ |
| 1.5.2 | O idle pausa enquanto joga noutro dispositivo (ex.: Steam Deck) | ✅ |
| 1.5.3 | As coleções enchem-se sozinhas por regras (demos, 100 %, género, tags, avaliação …), com pré-visualização e backup | ✅ |
| 1.5.4 | Ritmo de desbloqueio como uma sessão de jogo real: ordem e pausas pelas taxas mundiais ou pelo perfil público de um amigo | ✅ |
| 1.5.5 | Linha de comando e modo servidor sem janela, além de uma imagem Docker com Steam | ✅ |
| 1.5.6 | Assistentes de IA também no programa Flutter; plugin de verdade para o Claude em cada versão; janela de ligação com luzes | ✅ |
| 1.5.7 | Jogos guardados em texto claro, menu de batotas para 20 jogos, mods do próprio repositório no GitHub (só jogos offline) | ✅ |
| 1.5.8 | Nova janela Python (Qt) com designs, luz em movimento e deslocamento suave; a janela clássica continua disponível | ✅ |
| 1.5.9 | Trocar entre as suas próprias contas Steam sem palavra-passe; cada conta com as suas listas e definições | ✅ |
| 1.6.0 | Um Setup animado para Linux: os dois programas, x86_64 e ARM64 num único ficheiro | ✅ |
| 1.6.1 | Cartas colecionáveis, inventário e mercado da comunidade numa só janela: preços, valor em gemas, cartas que faltam, venda só depois do seu sim | ✅ |
| 1.6.2 | Ajudante para eventos do Steam: o que a promoção dá de graça, o que falta, datas e lembretes; lista de descoberta se quiser | ✅ |
| 1.6.3 | Gerir capturas (backup, restauração, exportação, adição) e ficheiros da Workshop, incluindo restos de jogos desinstalados | ✅ |
| 1.6.4 | Objetivo “tempo necessário para terminar o jogo” (IGDB ou tempos próprios) com coluna na biblioteca | ✅ |
| 1.6.5 | 100 % mais rápidos da biblioteca, pesquisa de guia para cada proeza, gráfico dos seus desbloqueios | ✅ |
| 1.6.6 | Usar vagas de proezas livres para tempo de jogo | ✅ |
| 1.6.7 | Programa Flutter: utilizável logo após uma atualização, jogos em execução sempre visíveis, janela no monitor certo | ✅ |
| 1.6.8 | Imagens de jogos que faltam do Steam e do SteamGridDB, imagens na lista da biblioteca Python | ✅ |
| 1.6.9 | Família Steam: jogos emprestados com o dono e regras cuidadosas para o idle | ✅ |
| 1.7.0 | Todas as novas funções testadas juntas: vagas partilhadas, janelas pequenas e restos de textos em alemão corrigidos | ✅ |
| 1.7.1 | Janela de atualização com todo o registo de alterações no seu idioma; versões incompletas são saltadas | ✅ |
| 1.7.2 | Janela nova: deslocamento fluido, filtros sem espera, imagens carregadas antes; os jogos continuam ao trocar de janela | ✅ |
| 1.7.3 | O Setup atualiza enquanto os jogos estão a correr | ✅ |
| 1.7.4 | Imagens de toda a loja Steam com antecedência, se quiser: tamanho medido antes, pausar e continuar | ✅ |
| 1.7.5 | Jogos sem licença contam como verificados em vez de ficarem abertos para sempre | ✅ |
| 1.7.6 | Números de linha à esquerda em cada lista de jogos, só como orientação ao deslizar | ✅ |
| 1.7.7 | Atualizações automáticas: desativadas, só transferir ou instalar sozinho, nos seus horários e sem pergunta do Windows | ✅ |
| 1.7.8 | As imagens da loja voltam a carregar depois da mudança do servidor de imagens do Steam, e os erros dizem o motivo real | ✅ |
| 1.7.9 | A janela nova está organizada e compacta: entradas de menu próprias, definições centralizadas, zoom das listas e da janela | ✅ |
| 1.8.0 | As atualizações automáticas já não esperam pelo Free Packages, que depois continua de onde estava | ✅ |
| 1.8.1 | O Free Packages também continua após uma atualização quando o início de sessão do Steam não está guardado | ✅ |
| 1.8.2 | O tempo de jogo é contado uma só vez: horas certas após atualizar, parar ou pausar | ✅ |
| 1.8.3 | Todas as pastas numa visão geral: mover cada uma para o seu próprio lugar, copiada e comparada em segurança | ✅ |
| 1.8.4 | Novos pacotes grátis chegam em direto da lista de mudanças do Steam e vão para o começo da fila | ✅ |
| 1.8.5 | As atualizações podem avisar por push em vez de serem procuradas; o horário fixo de pesquisa acabou | ✅ |
| 1.8.6 | Após uma atualização, a janela volta maximizada e no seu monitor, mesmo que estivesse minimizada | ✅ |
| 1.8.7 | O ícone ao lado do relógio fica lá enquanto o programa estiver aberto | ✅ |
| 1.8.8 | Mensagens push no telemóvel, mesmo com a app fechada, e um alarme quando o PC para de responder | ✅ |
| 1.8.9 | Mercado de cartas: maior ordem de compra, preços novos para as próprias ofertas, criar e abrir pacotes de cartas, início de sessão da comunidade reparado | ✅ |
| 1.9.0 | Duração, Steam Deck e ProtonDB na pesquisa da loja e nas regras de coleções, modelos “Dominados” e “Abandonados” | ✅ |
| 1.9.1 | As medalhas mostram quais cartas que faltam o bot do SteamCardExchange tem em reserva, com link (nenhuma proposta de troca é enviada) | ✅ |
| 1.9.2 | Steam Deck: um plugin do Decky mostra o estado do idle no Modo de Jogo e inicia ou para o PC | ✅ |
| 1.9.3 | Inventário como página principal: filtrar, proteger e vender tudo o que nunca usa | ✅ |
| 1.9.4 | Alarme: a aplicação percebe sozinha quando o Steam não soma tempo de jogo ou mostra outras horas | ✅ |
| 1.9.5 | Caçador de ranking na página de estatísticas: tempo de jogo total, contagem decrescente em direto até à próxima meta, título próprio | ✅ |
| 1.9.6 | Todas as manhãs um relatório no telemóvel: horas, novos jogos grátis, proezas e erros desde ontem | ✅ |
| 1.9.7 | Um botão para tudo, um segundo também fecha o programa de verdade | ✅ |
| 1.9.8 | Retrospetiva do ano: a ficha de funcionário do seu PC com horas, turnos e carta de referência, só com dados registados | ✅ |
| 1.9.9 | Aviso quando o próprio utilizador inicia um 33º jogo; um jogo em idle pode ceder a vaga | ✅ |
| 2.0.0 | O início de sessão do Steam renova-se a tempo; se expirar, só o Free Packages espera | ✅ |
| 2.0.1 | Caçador de ranking também na janela clássica, um único tempo de jogo total em todo o lado, o limite do Steam explicado no seu idioma | ✅ |
| 2.0.2 | Muito menos memória: o catálogo do Steam fica só uma vez na RAM, ou só a parte ativa se quiser | ✅ |
| 2.0.3 | Entrar no Steam pelo telemóvel: um toque abre a app do Steam e o Free Packages continua | ✅ |
| 2.0.4 | Início mais rápido do programa Python: primeiro janela, visão geral e jogos em execução, o resto um a um | ✅ |
| 2.0.5 | App do iPhone: cada cartão e cada jogo abre uma página, design iOS 27, atividade em direto, widgets, Siri; mesmas páginas no Android | ✅ |
| 2.0.6 | A app para iPhone chama-se agora *Idle Remote*, demo sem PC, preparado para TestFlight e AltStore PAL | ✅ |
| 2.0.7 | Nova janela fluida do programa Python: temas, páginas e listas respondem de imediato, jogos em execução ficam verdes | ✅ |
| 2.0.8 | Playlists com até 32 jogos favoritos que correm até parar, e um modo só para jogos pagos | ✅ |
| 2.0.9 | Iluminação do PC (RGB): teclado, rato e ventoinhas mostram a luz giratória da janela | ✅ |
| 2.1.0 | Lista de tempo de jogo com os separadores Todos, Abertos, Concluídos e Saltados, sempre em direto | ✅ |
| 2.1.1 | Pesquisa por pacotes de jogos baratos com o preço por jogo novo; os jogos marcados vão juntos para o carrinho do Steam | ✅ |
| 2.1.2 | Steam Ladder no caçador de ranking: a sua posição no mundo, na região e no país, e quem vai ultrapassar em seguida | ✅ |
| 2.1.3 | Mover pastas: a barra anda o tempo todo; as janelas abrem onde o programa está; registo de alterações completo offline | ✅ |
| 2.1.4 | Um só ficheiro de imagens para todas as janelas; jogos, lista de desejos, inventário e preços visíveis logo ao iniciar; todas as caches numa tabela | ✅ |
| 2.1.5 | Ligar uma pasta de dados antiga depois de um Windows novo: reconhecida e fundida, nada é substituído | ✅ |
| 2.1.6 | Controlo pelo telemóvel fora de casa sem VPN: por uma caixa de correio na sua própria conta gratuita da Cloudflare; o Tailscale continua como opção com ajuda passo a passo | ✅ |
| 2.1.7 | Jogos em idle cedem a vaga sozinhos quando inicia um jogo, e continuam 32; sem 33 jogos depois de uma atualização | ✅ |
| 2.1.8 | As proezas são contadas uma única vez durante uma execução; tempo de jogo e linha de estado continuam a visão aberta; a janela clássica redesenha-se sem bloquear | ✅ |
| 2.1.9 | Catálogo de pacotes: cada pacote do Steam na base de dados da cache, mantida em dia pela lista de mudanças do Steam | ✅ |
| 2.2.0 | Registo de mudanças: versões inacabadas são marcadas e qualquer versão antiga pode ser recuperada | ✅ |
| 2.2.1 | Tabela no separador Proezas: biblioteca, pacotes grátis e todos os jogos do Steam, com o que o perfil do Steam conta | ✅ |
| 2.2.2 | Controlo pelo telemóvel: a lista de endereços explica a Cloudflare e mostra se está configurada | ✅ |
| 2.2.3 | Controlo pelo telemóvel: um cartão para casa e fora, endereço fixo e caminho em uso | ✅ |
| 2.2.4 | App do telemóvel: abre diretamente no PC principal, lista de PCs desativável, caminho da ligação visível | ✅ |
| 2.2.5 | Novo README: Selos, ícone e imagens | ✅ |
| 2.2.6 | App do telemóvel: botão Ping com os milissegundos de ida e volta ao PC, novidades ao tocar na versão da app | ✅ |
| 2.2.7 | Vagas partilhadas: o jogo mais distante da meta pausa, um quase pronto já não espera depois de um reinício | ✅ |
| 2.2.8 | Uma só janela para o programa de PC, a de Qt; a janela clássica e o programa Flutter para PC ganham uma versão de despedida | ✅ |
| 2.2.9 | Um só programa para o PC, parte 1: O programa Flutter já não é compilado | ✅ |
| 2.3.0 | Um só programa para o PC, parte 2: Código-fonte removido | ✅ |
| 2.3.1 | Um só programa para o PC, parte 3: O resto foi removido | ✅ |
| 2.3.2 | Um só programa para o PC: o programa Flutter já não vem incluído, as apps de telemóvel ficam | ✅ |
| 2.3.3 | Histórico de pings: cada medição fica guardada no PC, nas duas direções, e aparece na app do telemóvel | ✅ |
| 2.3.4 | Novas imagens no README: Um só programa para o PC | ✅ |
| 2.3.5 | Atualizações bem visíveis: botões na barra de título, notificação do Windows com contagem decrescente e um cartão enquanto a janela desaparece | ✅ |
| 2.3.6 | Falhas do dia a dia: ficheiros em uso, jogos que o Steam recusa e o início de sessão do mercado | ✅ |
| 2.3.7 | Notificações diretamente da app do telemóvel, sem ntfy: de imediato no Android, preparadas para o iPhone | ✅ |
| 2.3.8 | Inventário guardado para sempre: conteúdo, preços, histórico e, se quiser, todo o mercado do Steam | ✅ |
| 2.3.9 | A janela já não bloqueia ao abrir o registo de alterações | ✅ |
| 2.4.0 | Histórico de cada item do inventário: quantos tinha, quanto custava e quando | ✅ |
| 2.4.1 | Restam só dois nomes: app para computador e app de telemóvel | ✅ |
| 2.4.2 | A janela já não bloqueia enquanto o inventário carrega; o mercado Steam diz o que está a esperar | ✅ |
| 2.4.3 | Todas as definições de cache da aplicação estão organizadas num só lugar nas definições | ✅ |
| 2.4.4 | Se quiser, o histórico de preços de todos os itens do mercado do Steam, e intervalos de atualização separados para os seus itens e todo o mercado | ✅ |
| 2.4.5 | As proezas de um DLC em falta já não bloqueiam a sessão, e o programa mostra qual DLC tem o resto e quanto custa | ✅ |
| 2.4.6 | O Free Packages procura os DLCs grátis de cada jogo e as adiciona logo depois dele | ✅ |
| 2.4.7 | O Free Packages voltou a contar certo: nada de pacotes “ainda não carregados” que já estão na lista | ✅ |
| 2.4.8 | App para telemóvel: o registo como mini terminal | ✅ |
| 2.4.9 | Caçador de rankings: comparar só jogos pagos, horas em direto no iPhone | ✅ |
| 2.5.0 | App Android: refeito do zero com o visual do Pixel | ✅ |
| 2.5.1 | Queda da internet: os jogos continuam, depois a aplicação compara com o Steam e um painel no telemóvel mostra o resultado | ✅ |
| 2.5.2 | A app Android atualiza-se sozinha, bem ao lado das novidades; a app do iPhone avisa quando há uma nova versão | ✅ |
| 2.5.3 | Menos bloqueios: Free Packages, inventário e estatísticas já não seguram a janela | ✅ |
| 2.5.4 | Ritmo de desbloqueio conforme perfis reais: vários perfis, pré-visualização e perfil próprio por jogo, noites tranquilas | ✅ |
| 2.5.5 | Saves de jogos que não são do Steam e backups mais seguros dos saves no registo do Windows | ✅ |
| 2.5.6 | Início relâmpago: a janela abre assim que a visão geral está pronta, as outras páginas vêm num momento calmo | ✅ |
| 2.5.7 | Gerir telemóveis: lista de todos os telemóveis emparelhados, permissões para cada um (só ver, controlar, admin), desligar um só | ✅ |
| 2.5.8 | Mensageiro entre o PC e os telemóveis: conversas individuais e em grupo, com encriptação de ponta a ponta | ✅ |
| 2.5.9 | Conjuntos de proezas com barras e meta própria; o desbloqueio à mão ignora o que está fora de alcance | ✅ |
| 2.6.0 | Avisos no Discord, Telegram, Home Assistant ou num endereço seu, cada um com a sua escolha de mensagens e um botão de teste | ✅ |
| 2.6.1 | Uma lista de observação para itens do mercado do Steam com alarme de preço no PC e no telemóvel | ✅ |
| 2.6.2 | Fim da falha rara ao abrir ou fechar a janela | ✅ |
| 2.6.3 | App para iPhone: o mensageiro funciona na demonstração e avisa quando as Chaves estão fechadas | ✅ |
| 2.6.4 | Mostra e avisa sobre jogos grátis na Epic, GOG e Prime Gaming, com data de término e link para a loja | ✅ |
| 2.6.5 | Trocar cartas repetidas uma por uma com amigos | ✅ |
| 2.6.6 | Modo autodestruição: a biblioteca inteira ao mesmo tempo | ✅ |
| 2.6.7 | Corrigido: Títulos errados nas definições | ✅ |
| 2.6.8 | Retrospetiva do ano com uma página Steam Replay: os números do Steam ao lado das da app | ✅ |
| 2.6.9 | Corrigido: Modo autodestruição no Mac | ✅ |
| 2.7.0 | Corrigido: Uma só entrada na barra de tarefas e no menu Iniciar do Windows | ✅ |
| 2.7.1 | Corrigido: O Setup já não desiste por causa de um programa que já terminou | ✅ |
| 2.7.2 | Emparelhar um telemóvel de qualquer lugar, com dados móveis e com uma VPN ligada | ✅ |
| 2.7.3 | O iPhone mostra o próprio nome, e as casas decimais escolhidas valem em todo o lado | ✅ |
| 2.7.4 | O registo no telemóvel é em direto e tão longo quanto quiser | ✅ |
| 2.7.5 | App Android: voltar para uma versão anterior, e um novo nome | ✅ |
| 2.7.6 | Tempo de jogo total com até 20 casas decimais, dividido até ao attossegundo | ✅ |
| 2.7.7 | A retrospetiva do ano agora também está no telemóvel | ✅ |
| 2.7.8 | Uma extensão do navegador mostra nas páginas do Steam como está um jogo aqui | ✅ |
| 2.7.9 | O PC fica acordado durante o idle e pode ir dormir quando tudo terminar | ✅ |
| 2.8.0 | Um dado escolhe da sua própria biblioteca o que joga hoje | ✅ |
| 2.8.1 | Um calendário de lançamentos mostra quando saem os jogos da sua lista de desejos | ✅ |
| 2.8.2 | App de telemóvel: o Android 7.0 volta a aceder ao GitHub | ✅ |
| 2.8.3 | App de telemóvel: O registo já não para no meio do carregamento | ✅ |
| 2.8.4 | Caçador de ranking: contagens simples, uma segunda meta e o total em dias | ✅ |
| 2.8.5 | Marcar as quedas da internet, consultá-las depois e ver todos os endereços IP | ✅ |
| 2.8.6 | Alarme: quanto falta, porquê e como resolver | ✅ |
| 2.8.7 | App de telemóvel: Telemóveis Android mostram o modelo | ✅ |
| 2.8.8 | Um telemóvel pode ligar outro telemóvel | ✅ |
| 2.8.9 | Controlo pelo telemóvel: tudo numa página clara, com um só Código QR | ✅ |
| 2.9.0 | App Android: demonstração sem PC, pronto para o Google Play | ✅ |
| 2.9.1 | Assistente de configuração: as definições mais importantes, passo a passo | ✅ |
| 2.9.2 | Caçador de ranking: cada próxima posição, mesmo bem abaixo do top 100 | ✅ |
| 2.9.3 | App de telemóvel: valores longos já não espremem o texto | ✅ |
| 2.9.4 | Lista de telemóveis: de quando é a atualização de segurança do Android? | ✅ |
| 2.9.5 | Mensageiro: as mesmas definições em todos os aparelhos | ✅ |
| 2.9.6 | Notificações: uma mensagem em vez de 29 e definições mais arrumadas | ✅ |
| 2.9.7 | As mesmas definições em todos os aparelhos, não só no mensageiro | ✅ |
| 2.9.8 | As definições do programa no telemóvel | ✅ |
| 2.9.9 | App de telemóvel: a demonstração já não se mistura com o seu PC de verdade | ✅ |
| 3.0.0 | Consultar o Steam Ladder de novo com um toque, no telemóvel e no PC | ✅ |
| 3.0.1 | Caçador de ranking: posições e horas numa só lista, cartões de números no topo | ✅ |
| 3.0.2 | Modo autodestruição: os jogos instalados de verdade, e nenhum telemóvel pode iniciá-lo | ✅ |
| 3.0.3 | Jogos gratuitos e pagos um após o outro, e pode escolher a primeira lista | ✅ |
| 3.0.4 | Todas as cartas restantes de uma vez, com uma mensagem quando uma chega | ✅ |
| 3.0.5 | Listas do mesmo tamanho em todos os modos, e só linhas inteiras | ✅ |
| 3.0.6 | Um número para cada mudança e uma página de ajuda e contacto | ✅ |
| 3.0.7 | Uma pequena festa quando o seu tempo total de jogo atinge uma meta, no PC e no telemóvel | ✅ |
| 3.0.8 | Calculadora para alcançar outros no ranking de tempo de um jogo | ✅ |
| 3.0.9 | Quanto o idle custa em eletricidade | ✅ |
| 3.1.0 | Android: um widget para o ecrã principal | ✅ |
| 3.1.1 | Diga ao seu PC o que fazer: comandos de voz na app do telemóvel | ✅ |
| 3.1.2 | Compare o seu tempo de jogo com o dos seus amigos do Steam | ✅ |
| 3.1.3 | iPhone: o widget alcança o Android | ✅ |
| 3.1.4 | Apps de Android e iPhone no mesmo nível | ✅ |
| 3.1.5 | Definições do telemóvel reorganizadas, iguais em todo o lado desde o início | ✅ |
| 3.1.6 | Um botão Guardar em vez de mudar tudo de imediato | ✅ |
| 3.1.7 | O tempo de jogo é montado com blocos, na própria página | ✅ |
| 3.1.8 | Alertas de segurança verificados e falhas corrigidas | ✅ |
| 3.1.9 | Correções para os planos de tempo de jogo e as apps de telemóvel | ✅ |
| 3.2.0 | 100 % perdidos: jogos terminados que ganharam novas proezas | ✅ |
| 3.2.1 | Compare o tempo de jogo com amigos também no telemóvel | ✅ |
| 3.2.2 | Ocultar jogos individuais em todas as listas | ✅ |
| 3.2.3 | Extensão do navegador: preço e menor preço na loja | ✅ |
| 3.2.4 | Novidades e notas de atualização dos seus próprios jogos | ✅ |
| 3.2.5 | Vender o inventário inteiro no seu ritmo | ✅ |
| 3.2.6 | Compare as suas proezas com as dos seus amigos do Steam | ✅ |
| 3.2.7 | Comprar as cartas que faltam num só pacote | ✅ |
| 3.2.8 | Correções para vendas, amigos, notícias e jogos ocultos | ✅ |
| 3.2.9 | Invisível para os amigos | ✅ |
| 3.3.0 | Preços pagos | ✅ |
| 3.3.1 | Vigia de cartas | ✅ |
| 3.3.2 | Correções para o vigia de cartas, a paragem e a troca de conta | ✅ |
| 3.3.3 | Preços desejados para a sua lista de desejos | ✅ |
| 3.3.4 | Os jogos guardados fazem backup sozinhos | ✅ |
| 3.3.5 | O seu nível Steam e o caminho mais barato para subir | ✅ |
| 3.3.6 | Jogos guardados mais seguros, correções para preços desejados e nível Steam | ✅ |
| 3.3.7 | A verificação do Steam percebe quando o Steam muda algo | ✅ |
| 3.3.8 | As capturas de ecrã vão sozinhas para a sua própria pasta | ✅ |
| 3.3.9 | Cópias de capturas mais seguras e uma verificação do Steam mais discreta | ✅ |
| 3.4.0 | Quais jogos podem sair quando um disco está cheio | ✅ |
| 3.4.1 | Um diário do que jogou de verdade | ✅ |
| 3.4.2 | “Libertar espaço” e “Diário de jogo” dizem o mesmo, e nada sai sem perguntar | ✅ |
| 3.4.3 | Uma estante com as suas proezas mais raras | ✅ |
| 3.4.4 | Dar conta da pilha da vergonha | ✅ |
| 3.4.5 | “Estante de troféus” preenche-se sem o modo de proezas, e “Pilha da vergonha” conhece o seu ritmo real | ✅ |
| 3.4.6 | Os downloads do Steam num relance | ✅ |
| 3.4.7 | Ver quais dos seus jogos já não dá para comprar | ✅ |
| 3.4.8 | O idle sempre volta depois de um download, e “Parar tudo” alcança cada pergunta ao Steam | ✅ |
| 3.4.9 | Ver quais DLCs faltam nos seus jogos e quanto custam | ✅ |
| 3.5.0 | Ver, mudar e recuperar as opções de arranque de todos os seus jogos | ✅ |
| 3.5.1 | As opções de arranque ficam inteiras, as palavras-passe escondidas e nenhum DLC falta | ✅ |
| 3.5.2 | Quantas pessoas estão a jogar os seus jogos agora | ✅ |
| 3.5.3 | Ver os jogos guardados na sua Nuvem Steam e copiá-los para o PC | ✅ |
| 3.5.4 | A Nuvem Steam é copiada de verdade, e o número de jogadores sabe o que é comum | ✅ |
| 3.5.5 | As suas próprias notas, avaliações e estados para cada jogo | ✅ |
| 3.5.6 | Os seus jogos de outras lojas, comparados com o Steam | ✅ |
| 3.5.7 | As notas nunca são sobrescritas, e nenhum launcher perde os seus jogos | ✅ |
| 3.5.8 | Programas que começam e terminam com os seus jogos | ✅ |
| 3.5.9 | Acompanhar e guardar os seus mods da Workshop | ✅ |
| 3.6.0 | Cada idioma é um ficheiro próprio | ✅ |
| 3.6.1 | A fonte que quiser: 60 incluídas e mais de 1.800 com um clique | ✅ |
| 3.6.2 | Os idiomas ficam, mods desligados não se perdem e os programas abrem sempre | ✅ |
| 3.6.3 | Cinco idiomas novos: indonésio, vietnamita, tailandês, bengali e urdu | ✅ |
| 3.6.4 | Extensão do navegador: valores do mercado nas páginas do Steam | ✅ |
| 3.6.5 | Idiomas e fontes dependem só das suas pastas | ✅ |
| 3.6.6 | O dado de fontes: outra fonte a cada poucos minutos, horas, dias, semanas ou meses | ✅ |
| 3.6.7 | Uma noite de jogos com os seus amigos do Steam | ✅ |
| 3.6.8 | Atualizações silenciosas mantêm o atalho da área de trabalho, e um Setup que falha avisa | ✅ |
| 3.6.9 | Três dialetos: bávaro, baixo-alemão e alemão suíço | ✅ |
| 3.7.0 | A noite de jogos conhece os novos amigos, o navegador pergunta com calma, sistemas em dialeto recebem alemão | ✅ |
| 3.7.1 | Toda a app do telemóvel em tempo real | ✅ |
| 3.7.2 | Os dois tempos no telemóvel: para os jogos atuais e com todos os pacotes grátis | ✅ |
| 3.7.3 | O início de sessão no Steam pelo telemóvel funciona de novo, com aviso antes de expirar | ✅ |
| 3.7.4 | Uma nova página inicial no GitHub, legível de relance | ✅ |
| 3.7.5 | O nível Steam e as cartas voltam a encontrar as suas medalhas | ✅ |
| 3.7.6 | Cada lista preenche a janela, seja qual for o tamanho | ✅ |
| 3.7.7 | O ecrã inteiro tem uma saída visível, e um segundo início não abre um segundo programa | ✅ |
| 3.7.8 | Um novo banner: um nó sem fim de fio de aço | ✅ |
| 3.7.9 | Os selos da página inicial voltaram à ordem | ✅ |
| 3.8.0 | O banner agora mexe-se | ✅ |
| 3.8.1 | Os dialetos saem da página inicial e vão para o wiki | ✅ |
| 3.8.2 | Novo idioma: espanhol (América Latina) | ✅ |
| 3.8.3 | Um pacote recusado já não atrasa todos os outros pacotes grátis | ✅ |
| 3.8.4 | Define quantos pacotes aleatórios são testados após uma recusa | ✅ |
| 3.8.5 | Doze pequenas coisas da janela antiga estão de volta | ✅ |
| 3.8.6 | Novo idioma: português (Portugal) | ✅ |
| 3.8.7 | Novo idioma: malaio | ✅ |
| 3.8.8 | Novo idioma: checo | ✅ |
| 3.8.9 | Novo idioma: húngaro | ✅ |
| 3.9.0 | Novo idioma: romeno | ✅ |
| 3.9.1 | Novo idioma: sueco | ✅ |
| 3.9.2 | Novo idioma: grego | ✅ |
| 3.9.3 | Novo idioma: búlgaro | ✅ |
| 3.9.4 | A janela continua ao alcance quando os monitores são desligados e ligados | ✅ |
| 3.9.5 | Novo idioma: dinamarquês | ✅ |
| 3.9.6 | Novo idioma: finlandês | ✅ |
| 3.9.7 | Novo idioma: norueguês bokmål | ✅ |
| 3.9.8 | Comprar cartas que faltam: o PC lê os preços de todos os conjuntos | ✅ |
| 3.9.9 | Só uma Atividade em direto por PC no iPhone | ✅ |
| 4.0.0 | Um nó vivo na vista geral e um novo ícone | ✅ |
| 4.0.1 | Comprar cartas que faltam: terminar os conjuntos começados e ver o que isso rende para o nível do Steam | ✅ |
| 4.0.2 | A app do telemóvel avisa sobre novas versões | ✅ |
| 4.0.3 | Rodar o telemóvel já não apaga nada | ✅ |
| 4.0.4 | 404: novidades não encontradas | ✅ |
| 4.0.5 | O programa já não bloqueia | ✅ |
| 4.0.6 | As demos ficam de fora e têm a sua própria caixa | ✅ |
| 4.0.7 | Steam Ladder: uma opção para apoiantes e o ranking completo | ✅ |
| 4.0.8 | Novo idioma: croata | ✅ |
| 4.0.9 | Novo idioma: eslovaco | ✅ |
| 4.1.0 | Novo idioma: lituano | ✅ |
| 4.1.1 | Novo idioma: esloveno | ✅ |
| 4.1.2 | Novo idioma: letão | ✅ |
| 4.1.3 | Novo idioma: estónio | ✅ |
| 4.1.4 | Novo idioma: irlandês | ✅ |
