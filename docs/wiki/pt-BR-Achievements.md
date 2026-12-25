# Conquistas 🏆

> As conquistas vêm **desligadas por padrão**. Desbloqueá-las é decisão sua – muitos jogadores consideram trapaça no próprio perfil, e alguns jogos reagem.

## Modos

- **Só conquistas:** o programa percorre jogos com conquistas e as desbloqueia, sem acumular tempo (sessão de 5 segundos por jogo).
- **Visão de conquistas por jogo** (3.1.0): clique direito num jogo › *Conquistas …* mostra cada conquista com sua taxa de desbloqueio. Desbloqueie ou **bloqueie de novo** conquistas individuais.
- **Desbloqueio natural** (3.1.1): primeiro as conquistas mais comuns (taxa mundial), com pausas aleatórias – parece jogo de verdade, e não 50 troféus em um segundo.

## Configurações

| Configuração | Significado |
|---|---|
| Jogos ao mesmo tempo (`achievements_max_parallel`) | separado do tempo de jogo, padrão 1 |
| Máximo por jogo (`achievements_max`) | `0` = todas |
| Pausa entre conquistas (`achievements_delay_seconds`) | segundos entre duas conquistas |
| Aleatório até (`achievements_delay_max_seconds`) | no desbloqueio natural: pausa aleatória entre os dois valores |
| Ordem natural (`achievements_natural`) | comuns primeiro |
| Ordem (`achievements_order`) | progresso, mais/menos conquistas, mais abertas, nome, aleatória |

## Ritmo de desbloqueio como uma jogatina real (3.9.7)

Para o modo Conquistas: a ordem e as pausas seguem uma jogatina real em vez de um número fixo de segundos. Cada jogo fica aberto o tempo todo e ocupa sua vaga. Feito para conquistas de um jogador na sua própria conta; a lista de exclusão (jogos multijogador e com anti-cheat) continua valendo.

- **Ordem e pausas pelas taxas mundiais de desbloqueio:** primeiro as conquistas comuns, e quanto mais rara a próxima, maior a pausa. Você define as horas por jogo ou a média de minutos por conquista.
- **Ou como o perfil público de um amigo:** a mesma ordem e as mesmas pausas das datas de desbloqueio dele, mais rápido se quiser. Conquistas que o amigo não tem e jogos que o perfil não mostra seguem as taxas mundiais ou continuam bloqueados – você escolhe.
- **Desligado por padrão, cada valor ajustável:** novo grupo *Ritmo de desbloqueio (como uma jogatina)* nas configurações com variação aleatória, menor e maior pausa e prévia ao vivo (`ach_pace_*` em `config.json`). A lista de exclusão continua valendo, uma execução parada continua depois e a Steam mostra como sempre a data real de desbloqueio.

## Ritmo de desbloqueio conforme perfis reais (4.9.2)

- **Vários perfis:** Até cinco perfis públicos podem servir de modelo. O aplicativo usa o primeiro que servir ou o que tiver mais conquistas. Ele ignora perfis privados, com poucos horários ou que receberam a maioria das conquistas no mesmo momento.
- **Cabe no seu tempo:** Aproveite a ordem e as pausas ou só a ordem, e estique ou encolha o modelo inteiro para as horas que quiser. As conquistas que faltam no perfil podem entrar no meio, onde a taxa mundial delas se encaixa. Se quiser, nada é desbloqueado à noite.
- **Prévia por jogo:** “Modelo de ritmo” nas conquistas de um jogo mostra ordem, pausa e horário previsto antes que algo aconteça. Cada jogo pode ter o próprio perfil.
- **Pouco fica guardado:** Só os nomes das conquistas e os segundos entre elas, nenhum nome, nenhum SteamID, nenhuma data. Um jogo pausado continua com o mesmo modelo, até sem internet (30 dias, ajustável, pode ser excluído na página do cache).

## 100 % mais rápidos, busca de guias e conquistas ao longo do tempo (4.0.8)

- **Qual jogo está quase pronto?** *100 % mais rápidos …* na visão geral e nas estatísticas ordena seus jogos inacabados pelo que ainda falta, com base nas taxas mundiais de desbloqueio das conquistas que você não tem. O esforço é uma pontuação para comparar jogos, não um número de horas.
- **Um guia para cada conquista:** *Procurar um guia* abre uma busca por essa conquista exata no Steam, Google, DuckDuckGo, Bing, YouTube ou em um endereço próprio.
- **Conquistas ao longo do tempo:** um gráfico de barras nas estatísticas mostra seus desbloqueios por dia, semana, mês ou ano, com o melhor dia e os dias seguidos. Com uma chave de API as datas vêm do Steam; sem ela, dos arquivos do cliente Steam neste PC. Todas as opções estão nas configurações (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Listas

Abas **Todas / Abertas / Concluídas / Verificadas / Puladas**. *Verificadas* são jogos em que nada pôde ser desbloqueado (ex.: conquistas protegidas pelo servidor).

- **Tentar protegidas de novo:** as abas de Conquistas têm um botão novo *🔁 Tentar protegidas de novo (n)*, como *Tentar ignorados de novo* em Free Packages. Ele manda cada título de *Verificados* de volta para *Abertos*, e a próxima rodada de Conquistas o verifica de novo com a lista atual da Steam. Conquistas que a Steam marca como protegidas (só servidor) continuam impossíveis de desbloquear por qualquer ferramenta – tentar de novo ajuda quando um jogo foi atualizado ou algo falhou antes. (3.3.7) Desde a 3.3.9 o botão *🔁 Tentar de novo ▾* só aparece na aba *Verificados*, afastado e sem número; o menu oferece todos os títulos protegidos, e um único título é tentado de novo com clique direito.
- **Sem licença:** Depois de um fim de semana gratuito, um reembolso ou um empréstimo, o jogo continua na lista, mas o Steam não o inicia mais. Esses jogos contam como verificados em vez de falhar em toda execução e voltam sozinhos assim que forem seus. (4.1.8)
- **A sessão continua:** a Steam não desbloqueia conquistas de uma DLC que não está na sua conta, e mesmo assim o programa batia em cada porta. Agora ele pergunta antes à Steam, pula essas conquistas, marca o jogo assim que o resto está pronto e passa a vaga ao próximo. Conquistas arquivadas pelo desenvolvedor também são puladas. (4.8.3)
- **“DLCs em falta”:** um botão acima da lista de conquistas mostra cada DLC com o jogo, o número de conquistas e o preço. Uma grátis abre na Steam com um clique; o programa nunca compra nem adiciona nada sozinho. (4.8.3)
- **Volta sozinho:** assim que a DLC está na conta, 10 minutos depois de abri-la na Steam ou após 7 dias, o jogo fica aberto de novo. Tudo pode ser ajustado ou desligado. (4.8.3)
- **Sem pausa após uma recusa:** se a Steam recusa uma conquista, o programa não espera mais antes da próxima. (4.8.3)
- **Números de linha:** o número bem à esquerda mostra o lugar na lista como ela aparece agora. Serve só de orientação ao rolar e não ordena nada; a ordem vem do menu. Pode ser desligado nas configurações. (4.1.9)

## Conquistas protegidas

Alguns jogos guardam conquistas nos próprios servidores. O programa lê o esquema da Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) e as pula em vez de tentar sem parar. Jogos que a Steam recusa (ex.: erro de inicialização) são pulados na rodada atual.

## Contagens antecipadas

Com chave de API você vê *desbloqueadas / total* de cada jogo na hora, e jogos com 100 % são pulados automaticamente. Sem chave, só mostram contagens os jogos que a Steam já tem em cache.

**Duas contagens de conquistas** (3.5.2): *Biblioteca inteira* conta cada conquista de cada jogo que você possui. *Como o perfil Steam* deixa de fora jogos marcados "Steam is learning about this game" na loja – a Steam não os conta na vitrine de conquistas nem nos jogos concluídos. Cada contagem liga ou desliga nas Configurações ao lado de *Desbloqueio natural*. A primeira verificação lê uma página da loja a cada 2 segundos e depois fica guardada (`profile_features_cache.json`). Jogos sem página na loja não podem ser verificados e são contados. Desde a 3.5.6, as configurações mostram o andamento dessa verificação (*x de y jogos verificados*), e *Recomeçar verificação …* apaga o cache totalmente e verifica todos os jogos de novo.

**Catálogo completo da Steam** (3.6.2): com *Fazer cache de todo o catálogo da Steam* o app verifica não só sua biblioteca, mas todo app da Steam – seus jogos primeiro, depois o resto. Jogos novos já são conhecidos quando chegam. *Atualizar catálogo* pergunta só por apps novos ou alterados (também sozinho uma vez por dia), *Recriar catálogo …* apaga `steam_catalog.json` e `profile_features_cache.json` e começa do zero. A primeira passagem completa leva cerca de dois dias em segundo plano. Precisa da chave Web API e do SteamID64.

**Tudo no catálogo** (3.6.3): o catálogo também guarda os dados da loja de cada app – tipo (jogo, demo, DLC, mod, software, trilha sonora …), preço, desconto e se tem conquistas ou cartas colecionáveis. O número de conquistas e a verificação do perfil só são pedidos para apps com conquistas. *Estatísticas do catálogo …* mostra os totais.

**Verificação do perfil Steam volta a cobrir todo o catálogo (números primeiro, 429 desacelera)** (3.7.1): jogos com *Conquistas Steam* na loja são verificados mesmo sem o número exato, e a verificação inclui todo o catálogo assim que os números chegam, sem esperar os detalhes da loja.

**Potencial de conquistas** (3.6.3): a aba Conquistas mostra também quantas conquistas você teria com todos os free packages resgatados e cada conquista desbloqueada (*Potencial …*: suas conquistas, os free packages que você ainda não tem, as conquistas deles, o total, o que falta e os free packages com mais conquistas). Apps que você já tem contam só uma vez.

**Tabela: o que é possível em toda a Steam** (4.6.4): **Tudo de relance:** uma pequena tabela na aba Conquistas tem três linhas: *Biblioteca*, *Com todos os pacotes grátis* e *Todos os jogos da Steam*. Cada uma mostra os jogos, suas conquistas, o que você já tem e, em *Conta para a Steam*, a parte que aparece no seu perfil. Cada linha contém a de cima. **Sem números inventados:** a última linha precisa do catálogo da Steam em cache; até lá, ela diz isso em vez de mostrar zero. Enquanto houver jogos não verificados, *≥* significa "pelo menos". Jogos que não são mais vendidos ficam de fora, e uma nota diz quantas conquistas são. **Ajustável:** o botão *Tabela* a recolhe; colunas, jogos fora de venda e demos podem ser trocados nas configurações. Em uma janela baixa a lista vem primeiro; um clique no botão mostra a tabela mesmo assim.

## Editor de estatísticas e conquistas (3.8.0)

Clique direito em um jogo → *Editar estatísticas (alterar valores) …* abre todas as estatísticas do jogo: nome, valor atual, valor padrão e os limites definidos pelo jogo. Toque em uma linha, digite um novo valor (`1 000`, `1,5` e `1.5` funcionam) e pressione *Salvar*. Antes de enviar algo à Steam, o programa verifica as regras do jogo: abaixo do mínimo, acima do máximo ou menor que antes em uma estatística que só pode aumentar é bloqueado; um salto maior do que o jogo permite ou uma mudança muito grande mostra um aviso. 🔒 marca estatísticas protegidas (só o servidor do jogo pode alterá-las), ⌀ médias (somente leitura).

Antes de cada salvamento os valores antigos vão para `stats_backups/<AppID>/` na pasta de dados; *Backup …* os traz de volta. *Redefinir tudo …* (ative antes nas configurações) redefine cada estatística e, se desejado, cada conquista – a Steam não pode desfazer isso. Todas as opções estão em *Configurações → Editor de estatísticas e conquistas*; veja a [referência de configurações](pt-BR-Settings-Reference).

## Conjuntos de conquistas com metas (4.9.7)

- **Aba “Conjuntos”:** Clique direito em um jogo → conquistas → “Conjuntos”. Cada atualização, DLC ou classe que a Steam lista como conjunto ganha uma linha com barra, o que falta e o que está fora de alcance.
- **Uma meta por conjunto:** 50%, um número ou 0 para não mexer. “Desbloquear até a meta” desbloqueia exatamente isso, por padrão as mais comuns primeiro.
- **O modo automático respeita:** Quando todos os conjuntos atingem a meta, o jogo é marcado e a vaga passa ao próximo. Uma meta nova o reabre.
- **À mão também:** Conquistas de uma DLC em falta e as arquivadas recebem 🧩 e são ignoradas no desbloqueio manual, como o modo automático já fazia.
- **Um resultado honesto:** Depois de salvar, o programa confere de novo e diz quantas a Steam ignorou, recusou ou desfez.
