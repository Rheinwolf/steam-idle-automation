# Proezas 🏆

> As proezas vêm **desligadas por predefinição**. Desbloqueá-las é decisão sua – muitos jogadores consideram batota no próprio perfil, e alguns jogos reagem.

## Modos

- **Só proezas:** o programa percorre jogos com proezas e desbloqueia-as, sem acumular tempo (sessão de 5 segundos por jogo).
- **Visão de proezas por jogo** (0.6.7): clique direito num jogo › *Proezas …* mostra cada proeza com a sua taxa de desbloqueio. Desbloqueie ou **bloqueie de novo** proezas individuais.
- **Desbloqueio natural** (0.6.8): primeiro as proezas mais comuns (taxa mundial), com pausas aleatórias – parece jogo de verdade, e não 50 troféus num segundo.

## Definições

| Configuração | Significado |
|---|---|
| Jogos ao mesmo tempo (`achievements_max_parallel`) | separado do tempo de jogo, predefinição 1 |
| Máximo por jogo (`achievements_max`) | `0` = todas |
| Pausa entre proezas (`achievements_delay_seconds`) | segundos entre duas proezas |
| Aleatório até (`achievements_delay_max_seconds`) | no desbloqueio natural: pausa aleatória entre os dois valores |
| Ordem natural (`achievements_natural`) | comuns primeiro |
| Ordem (`achievements_order`) | progresso, mais/menos proezas, mais abertas, nome, aleatória |

## Ritmo de desbloqueio como uma sessão de jogo real (1.5.4)

Para o modo Proezas: a ordem e as pausas continuam uma sessão de jogo real em vez de um número fixo de segundos. Cada jogo fica aberto o tempo todo e ocupa a sua vaga. Feito para proezas de um jogador na sua própria conta; a lista de exclusão (jogos multijogador e com anti-cheat) continua a valer.

- **Ordem e pausas pelas taxas mundiais de desbloqueio:** primeiro as proezas comuns, e quanto mais rara a próxima, maior a pausa. Define as horas por jogo ou a média de minutos por proeza.
- **Ou como o perfil público de um amigo:** a mesma ordem e as mesmas pausas das datas de desbloqueio dele, mais rápido se quiser. Proezas que o amigo não tem e jogos que o perfil não mostra continuam as taxas mundiais ou continuam bloqueados – pode escolher.
- **Desligado por predefinição, cada valor ajustável:** novo grupo *Ritmo de desbloqueio (como uma sessão de jogo)* nas definições com variação aleatória, menor e maior pausa e pré-visualização em direto (`ach_pace_*` em `config.json`). A lista de exclusão continua a valer, uma execução parada continua depois e o Steam mostra como sempre a data real de desbloqueio.

## Ritmo de desbloqueio conforme perfis reais (2.5.4)

- **Vários perfis:** Até cinco perfis públicos podem servir de modelo. A aplicação usa o primeiro que servir ou o que tiver mais proezas. Ignora perfis privados, com poucos horários ou que receberam a maioria das proezas no mesmo momento.
- **Cabe no seu tempo:** Aproveite a ordem e as pausas ou só a ordem, e estique ou encolha o modelo inteiro para as horas que quiser. As proezas que faltam no perfil podem entrar no meio, onde a taxa mundial delas se encaixa. Se quiser, nada é desbloqueado à noite.
- **Pré-visualização por jogo:** “Modelo de ritmo” nas proezas de um jogo mostra ordem, pausa e horário previsto antes que algo aconteça. Cada jogo pode ter o próprio perfil.
- **Pouco fica guardado:** Só os nomes das proezas e os segundos entre elas, nenhum nome, nenhum SteamID, nenhuma data. Um jogo pausado continua com o mesmo modelo, até sem internet (30 dias, ajustável, pode ser apagado na página da cache).

## 100 % perdidos: jogos terminados que ganharam novas proezas (3.2.0)

Um programador adiciona proezas a um jogo que terminou há muito tempo, e o jogo cai abaixo de 100 % sem aviso. O programa lembra os seus jogos perfeitos, compara com o Steam e avisa-o. Com uma chave Web API o próprio Steam é consultado; sem ela, só os ficheiros do cliente Steam neste PC são lidos, e algumas mudanças aparecem tarde.

- **O programa acompanha os seus jogos perfeitos:** quando um programador adiciona proezas a um jogo que terminou há muito tempo, ou algumas são repostas a zero, o jogo cai abaixo de 100 % sem aviso. Agora recebe uma mensagem, e uma lista mostra qual foi o jogo, quando aconteceu e quantas proezas faltam.
- **De volta aos 100 %:** pode escolher se o modo Proezas obtém esses jogos de imediato, espera alguns dias ou deixa consigo. Um botão na lista entrega um jogo ou todos, depois de uma pergunta.
- **Corrigido:** o modo Proezas nunca mais olhava um jogo já terminado, por isso as proezas adicionadas depois ficavam bloqueadas para sempre.
- **Tudo ajustável:** com que frequência verifica, o que é avisado e a partir de quantas proezas novas, jogos da família Steam, mensagens no PC e no telemóvel.
- **Android e iPhone:** a mesma lista com os mesmos botões, na página Proezas e na primeira página assim que houver um jogo aberto.

## 100 % mais rápidos, pesquisa de guias e proezas ao longo do tempo (1.6.5)

- **Qual jogo está quase pronto?** *100 % mais rápidos …* na visão geral e nas estatísticas ordena os seus jogos inacabados pelo que ainda falta, com base nas taxas mundiais de desbloqueio das proezas que não tem. O esforço é uma pontuação para comparar jogos, não um número de horas.
- **Um guia para cada proeza:** *Procurar um guia* abre uma pesquisa por essa proeza exata no Steam, Google, DuckDuckGo, Bing, YouTube ou num endereço próprio.
- **Proezas ao longo do tempo:** um gráfico de barras nas estatísticas mostra os seus desbloqueios por dia, semana, mês ou ano, com o melhor dia e os dias seguidos. Com uma chave de API as datas vêm do Steam; sem ela, dos ficheiros do cliente Steam neste PC. Todas as opções estão nas definições (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Listas

Separadores **Todas / Abertas / Concluídas / Verificadas / Saltadas**. *Verificadas* são jogos em que nada pôde ser desbloqueado (ex.: proezas protegidas pelo servidor).

- **Tentar protegidas de novo:** os separadores de Proezas têm um botão novo *🔁 Tentar protegidas de novo (n)*, como *Tentar ignorados de novo* em Free Packages. Manda cada título de *Verificados* de volta para *Abertos*, e a próxima ronda de Proezas verifica-o de novo com a lista atual do Steam. Proezas que o Steam marca como protegidas (só servidor) continuam impossíveis de desbloquear por qualquer ferramenta – tentar de novo ajuda quando um jogo foi atualizado ou algo falhou antes. (0.9.4) Desde a 0.9.6 o botão *🔁 Tentar de novo ▾* só aparece no separador *Verificados*, afastado e sem número; o menu oferece todos os títulos protegidos, e um único título é tentado de novo com clique direito.
- **Sem licença:** Depois de um fim de semana gratuito, um reembolso ou um empréstimo, o jogo continua na lista, mas o Steam já não o inicia. Esses jogos contam como verificados em vez de falhar em cada execução e voltam sozinhos assim que forem seus. (1.7.5)
- **A sessão continua:** o Steam não desbloqueia proezas de um DLC que não está na sua conta, e mesmo assim o programa batia em cada porta. Agora ele pergunta antes ao Steam, salta essas proezas, marca o jogo assim que o resto está pronto e passa a vaga ao próximo. Proezas arquivadas pelo programador também são saltadas. (2.4.5)
- **“DLCs em falta”:** um botão acima da lista de proezas mostra cada DLC com o jogo, o número de proezas e o preço. Uma grátis abre no Steam com um clique; o programa nunca compra nem adiciona nada sozinho. (2.4.5)
- **Volta sozinho:** assim que o DLC está na conta, 10 minutos depois de abri-la no Steam ou após 7 dias, o jogo fica aberto de novo. Tudo pode ser ajustado ou desligado. (2.4.5)
- **Sem pausa após uma recusa:** se o Steam recusa uma proeza, o programa já não espera antes da próxima. (2.4.5)
- **Números de linha:** o número bem à esquerda mostra o lugar na lista como ela aparece agora. Serve só de orientação ao deslizar e não ordena nada; a ordem vem do menu. Pode ser desligado nas definições. (1.7.6)

## Proezas protegidas

Alguns jogos guardam proezas nos próprios servidores. O programa lê o esquema do Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) e salta-as em vez de tentar sem parar. Jogos que o Steam recusa (ex.: erro de arranque) são saltados na ronda atual.

## Contagens antecipadas

Com chave de API vê *desbloqueadas / total* de cada jogo de imediato, e jogos com 100 % são saltados automaticamente. Sem chave, só mostram contagens os jogos que o Steam já tem em cache.

**Duas contagens de proezas** (1.0.9): *Biblioteca inteira* conta cada proeza de cada jogo que possui. *Como o perfil Steam* deixa de fora jogos marcados "Steam is learning about this game" na loja – o Steam não os conta na montra de proezas nem nos jogos concluídos. Cada contagem liga ou desliga nas Definições ao lado de *Desbloqueio natural*. A primeira verificação lê uma página da loja a cada 2 segundos e depois fica guardada (`profile_features_cache.json`). Jogos sem página na loja não podem ser verificados e são contados. Desde a 1.1.3, as definições mostram o andamento dessa verificação (*x de y jogos verificados*), e *Recomeçar verificação …* apaga a cache totalmente e verifica todos os jogos de novo.

**Catálogo completo do Steam** (1.1.9): com *Fazer cache de todo o catálogo do Steam* a app verifica não só a sua biblioteca, mas cada app do Steam – os seus jogos primeiro, depois o resto. Jogos novos já são conhecidos quando chegam. *Atualizar catálogo* pergunta só por apps novas ou alterados (também sozinho uma vez por dia), *Recriar catálogo …* apaga `steam_catalog.json` e `profile_features_cache.json` e começa do zero. A primeira passagem completa leva cerca de dois dias em segundo plano. Precisa da chave Web API e do SteamID64.

**Tudo no catálogo** (1.2.0): o catálogo também guarda os dados da loja de cada app – tipo (jogo, demo, DLC, mod, software, banda sonora …), preço, desconto e se tem proezas ou cartas colecionáveis. O número de proezas e a verificação do perfil só são pedidos para apps com proezas. *Estatísticas do catálogo …* mostra os totais.

**Verificação do perfil Steam volta a cobrir todo o catálogo (números primeiro, 429 desacelera)** (1.2.8): jogos com *Proezas Steam* na loja são verificados mesmo sem o número exato, e a verificação inclui todo o catálogo assim que os números chegam, sem esperar os detalhes da loja.

**Potencial de proezas** (1.2.0): o separador Proezas mostra também quantas proezas teria com todos os free packages resgatados e cada proeza desbloqueada (*Potencial …*: as suas proezas, os free packages que ainda não tem, as proezas deles, o total, o que falta e os free packages com mais proezas). Apps que já tem contam só uma vez.

**Tabela: o que é possível em todo o Steam** (2.2.1): **Tudo de relance:** uma pequena tabela no separador Proezas tem três linhas: *Biblioteca*, *Com todos os pacotes grátis* e *Todos os jogos do Steam*. Cada uma mostra os jogos, as suas proezas, o que já tem e, em *Conta para o Steam*, a parte que aparece no seu perfil. Cada linha contém a de cima. **Sem números inventados:** a última linha precisa do catálogo do Steam em cache; até lá, ela diz isso em vez de mostrar zero. Enquanto houver jogos não verificados, *≥* significa "pelo menos". Jogos que já não são vendidos ficam de fora, e uma nota diz quantas proezas são. **Ajustável:** o botão *Tabela* a recolhe; colunas, jogos fora de venda e demos podem ser trocados nas definições. Numa janela transfere a lista vem primeiro; um clique no botão mostra a tabela mesmo assim.

## Editor de estatísticas e proezas (1.3.7)

Clique direito num jogo → *Editar estatísticas (alterar valores) …* abre todas as estatísticas do jogo: nome, valor atual, valor predefinido e os limites definidos pelo jogo. Toque numa linha, escreva um novo valor (`1 000`, `1,5` e `1.5` funcionam) e prima *Guardar*. Antes de enviar algo ao Steam, o programa verifica as regras do jogo: abaixo do mínimo, acima do máximo ou menor que antes numa estatística que só pode aumentar é bloqueado; um salto maior do que o jogo permite ou uma mudança muito grande mostra um aviso. 🔒 marca estatísticas protegidas (só o servidor do jogo pode alterá-las), ⌀ médias (só de leitura).

Antes de cada gravação os valores antigos vão para `stats_backups/<AppID>/` na pasta de dados; *Backup …* os traz de volta. *Redefinir tudo …* (ative antes nas definições) redefine cada estatística e, se desejado, cada proeza – o Steam não pode desfazer isso. Todas as opções estão em *Definições → Editor de estatísticas e proezas*; veja a [referência de definições](pt-PT-Settings-Reference).

## Conjuntos de proezas com metas (2.5.9)

- **Separador “Conjuntos”:** Clique direito num jogo → proezas → “Conjuntos”. Cada atualização, DLC ou classe que o Steam lista como conjunto ganha uma linha com barra, o que falta e o que está fora de alcance.
- **Uma meta por conjunto:** 50%, um número ou 0 para não mexer. “Desbloquear até à meta” desbloqueia exatamente isso, por predefinição as mais comuns primeiro.
- **O modo automático respeita:** Quando todos os conjuntos atingem a meta, o jogo é marcado e a vaga passa ao próximo. Uma meta nova o reabre.
- **À mão também:** Proezas de um DLC em falta e as arquivadas recebem 🧩 e são ignoradas no desbloqueio manual, como o modo automático já fazia.
- **Um resultado honesto:** Depois de guardar, o programa verifica de novo e diz quantos o Steam ignorou, recusou ou desfez.
