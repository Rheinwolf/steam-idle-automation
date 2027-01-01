# Free Packages 🎁

A Steam distribui com frequência jogos, DLCs e ferramentas de graça («licenças gratuitas»). O programa encontra e adiciona à sua conta – como um colecionador que passa pela loja pegando cada amostra grátis.

## Login

Para resgatar é preciso login na loja Steam (cookies `sessionid` + `steamLoginSecure`).

1. Aba 🎁 → **🌐 Login Steam**. Abre uma pequena janela de navegador (Edge/Chrome/Brave).
2. Faça login normalmente (com Steam Guard). A janela fecha sozinha.
3. Os cookies ficam em `config.json`, criptografados com AES-256-GCM em todo sistema (desde a 1.3.6; antes, o Windows os guardava no Gerenciador de Credenciais), nunca em texto puro. *Lembrar de mim* os renova a cada 24 horas em segundo plano.
4. **Desde a 1.2.7** o login também sobrevive a atualizações e reinícios: se o programa iniciar sem cookies, ele os lê em segundo plano do mininavegador (que mantém seu próprio login da Steam). Fechar a janela conta como *cancelado*.
5. **Renovado a tempo:** até três horas antes de o login da Steam expirar, o programa busca um novo em segundo plano, sem interromper o Free Packages. Para isso, marque uma vez *Lembrar de mim* ao entrar. A pequena janela do navegador agora é fechada corretamente, então o login é mesmo mantido. **Só o Free Packages espera:** se você precisar entrar de novo, o tempo de jogo e as conquistas continuam. Depois do login, o Free Packages segue no mesmo pacote. Nenhuma mensagem trava mais o programa inteiro. (2.0.0)

## Busca e filtros

- Tipos: jogos, demos (desligadas por padrão), DLC, software, trilhas sonoras, mods.
- Só com conquistas (ligado), só com cartas, termo de busca.
- **Só brindes** (`free_only_promos`): só ofertas -100 % por tempo limitado, sem free-to-play.
- **Só lista de desejos**, pular ignorados, pular o que você já tem.
- Colar uma lista de SubIDs do **SteamDB**.

### Filtro fino para Free Packages (1.5.1)

- **Filtrar por avaliação, tags e idioma:** O Free Packages pode ser refinado por avaliação mínima (parcela de análises positivas, número mínimo de análises), tags desejadas e indesejadas e idiomas, se quiser só com dublagem completa. Em DLC e demos sem análises próprias vale a avaliação do jogo base. Nada é jogado fora: afrouxe o filtro e os títulos voltam na hora.
- **Playtests são um tipo próprio:** desligado por padrão. O programa entra direto nos playtests abertos; nos fechados só pede acesso se você permitir. Eles não contam para o limite de ativações da Steam.
- **O resgate pausa enquanto você joga:** quando roda um jogo que o programa não iniciou, o resgate espera e continua assim que você o fecha, se quiser só depois de alguns minutos extras. Ligado por padrão.
- **Depois de atualizar:** o catálogo pergunta uma vez à Steam os idiomas de todos os títulos (cerca de 25 minutos em segundo plano). Todas as opções ficam em `config.json` (`free_*`).

### Novos pacotes grátis ao vivo da Steam (1.8.4)

- **Minutos em vez da próxima busca:** a Steam mantém uma lista pública de tudo o que muda na loja. O programa agora a lê a cada cinco minutos, e um novo pacote grátis vai para o começo da fila no Free Packages, antes dos milhares que já esperam. Até agora ele só aparecia quando a lista inteira era pesquisada de novo.
- **Sem login:** a lista é lida de forma anônima, sem sua conta, seu nome ou sua senha. Só para resgatar é preciso o login da Steam, como antes.
- **Grátis, mas ainda não lançado:** esses pacotes são lembrados e adicionados assim que saem. O que aconteceu com o programa fechado é recuperado na próxima vez que ele abrir.
- **O catálogo da Steam também fica em dia:** a mesma lista cita cada jogo, DLC e demo que acabou de mudar. Com o catálogo da Steam ligado, o programa os consulta na loja e grava as respostas direto no cache: preço, desconto, data de lançamento, análises, novos títulos. A atualização normal do catálogo continua para o que a lista da Steam não cobre mais.
- **Você decide:** nove opções no novo quadro *Ao vivo da Steam* do Free Packages: com que frequência, o que vai para o começo, o que é avisado, se os achados são resgatados na hora mesmo com o Free Packages parado (desligado por padrão) e por quanto tempo tudo é lembrado.

### Cada jogo traz suas DLCs grátis (2.4.6)

- **Primeiro o jogo, logo atrás as DLCs:** sempre que um jogo é adicionado, o programa pergunta à Steam quais das suas DLCs são grátis e as coloca em seguida. O jogo base já está lá, e “precisa do jogo base” não acontece mais com elas.
- **Jogos que você já tem:** são verificados em segundo plano, e de novo após 14 dias. O que for encontrado fica na lista com o número de conquistas. O que custa dinheiro é descartado.
- **Grátis, mas só pela Steam:** algumas DLCs grátis não têm pacote na web, então só a própria Steam pode adicioná-las. Elas ficam entre as ignoradas, um clique direito as abre na Steam e, se você quiser, o programa faz isso sozinho.
- **Você decide:** nove opções no novo quadro *DLCs grátis dos seus jogos*: quais jogos, o que vai para a frente, o que é adicionado sem iniciar, avisos e de quanto em quanto tempo verificar de novo.

### “19 ainda não carregados”, embora tudo estivesse lá (2.4.7)

- **Contagem certa:** Os pacotes do fluxo ao vivo e as DLCs gratuitas estavam na lista, mas não no número de *carregados*. A página pedia pacotes que nenhum clique conseguia carregar. Agora conta tudo o que está na lista, e só falta algo enquanto a busca realmente não terminou.
- ***Carregar TUDO* responde:** Enquanto pacotes eram adicionados ou o programa esperava pela Steam, um clique não mostrava nada. Agora uma mensagem curta informa o resultado.

### A janela ficava parada embora só o segundo plano estivesse trabalhando (2.5.3)

- **Free Packages:** A página relia sem parar a longa lista de pacotes da Steam na própria janela. Agora isso acontece em segundo plano e só quando a Steam alterou a lista.
- **Inventário e estatísticas:** Os preços após as taxas são calculados uma vez por preço em vez de uma vez por linha. As estatísticas são contadas ao lado da janela.
- **Nenhum jogo perdido na atualização:** Se o Windows ou um programa de limpeza tivesse esvaziado a pasta temporária, alguns jogos não podiam ser passados para a nova versão. Agora a pasta é simplesmente criada de novo.
- **O registro aponta o culpado:** Se a janela não responder por mais de 1,5 segundo, o registro também anota qual outra parte do programa estava ocupada.

## Verificações antes de resgatar (0.6.2)

O programa pergunta à Steam o que você já tem, o que está na lista de desejos e de ignorados, e pula pacotes que a Steam recusaria de qualquer jeito (DLC sem jogo base, sem página na loja). Economiza tempo e ativações.

**DLC, trilhas sonoras e mods (0.9.2):** o jogo base vem dos dados da loja Steam ou, para mods da comunidade, da página da loja. A Steam recusa um pacote assim sem o jogo base com um HTTP 500 vazio; o programa então verifica a loja, pula o pacote de vez (*needs the base game …*) e não o conta como sinal de cooldown.

**Do catálogo** (1.2.0): com *Fazer cache de todo o catálogo da Steam*, o jogo base e a verificação pago/grátis vêm primeiro do catálogo, e apps grátis do catálogo que você ainda não tem (0 € com pacote, free to play) entram na lista.

**Free Packages: jogos base gratuitos, jogos pagos, botão Tentar de novo (0.9.3):**

- **Primeiro o jogo base gratuito:** quando um DLC precisa de um jogo base que é gratuito (free-to-play ou brinde a -100 %), o programa adiciona primeiro o jogo base e depois o DLC, em vez de pular o DLC para sempre. Alguns free-to-play (ex.: *Simutrans*) só podem ser adicionados no cliente Steam – aí o DLC avisa, e clique direito › *Adicionar jogo base no Steam (cliente)* abre a janela de instalação do Steam (feche-a, o jogo fica na biblioteca).
- **Pulados voltam sozinhos:** DLCs que esperam um jogo base voltam para *Abertos* assim que você tiver o jogo base.
- **Jogos pagos não são mais tentados:** a busca "grátis" do Steam também lista jogos em fim de semana grátis ou teste (ex.: *Battlefield 6* por 17,49 €). Agora são pulados como *Custa dinheiro* antes mesmo de procurar uma licença.
- **Botão Tentar de novo consertado:** *Tentar pulados de novo ▾* abre um menu: todos os pacotes pulados (exceto os já seus e os pulados à mão) ou um tipo de motivo, cada um com a contagem. Antes só recuperava os "recusados" e parecia não fazer nada. "Custa dinheiro" é verificado de novo após uma semana.

**Tentar de novo conquistas protegidas, recarga real dos Free Packages, destaque (0.9.4):**

- **🔄 Recarregar começa mesmo do zero:** uma pequena janela pergunta o que apagar: cache de busca (lista, total, número de conquistas), cache de detalhes do app (preços, jogos base), ignorados automáticos (custa dinheiro, falta o jogo base, sem pacote grátis …) e, se quiser, seus próprios ignorados. A escolha é lembrada. Títulos já adicionados sempre ficam. Os contadores começam em 0 e crescem de novo enquanto toda a Loja é percorrida. *⚡ Carregar TUDO*, ao contrário, mantém tudo e só continua de onde a última busca parou.
- **O destaque some:** um clique fora de uma lista (acima, num botão, em outra lista) ou numa parte vazia da lista agora remove a linha destacada. Escolher um item do menu do clique direito a mantém.

**Contadores durante a busca, janelas no monitor certo (0.9.7):**

- **Contadores durante a busca:** *Carregados / Total* mostra o total da Steam com um *~* até todas as páginas serem carregadas (a Steam só estima esse número), e *abertos* conta só títulos já carregados – o mesmo número da aba *Abertos*, por ex. *10.530 abertos · ~13.104 ainda não carregados*. Antes, títulos ainda não carregados contavam como abertos (23.634 em vez de 10.530). A linha de progresso diz *Carregados: 11.600 / ~24.704*.
- **Janelas abrem no monitor certo:** janelas extras (janela Recarregar, histórico, limpeza de licenças …) e mensagens abrem centralizadas sobre a janela do programa, no mesmo monitor. Antes, o Windows as colocava no canto superior esquerdo do monitor principal – com o programa em tela cheia num segundo monitor, parecia que tinha travado.

**Um motivo claro em vez de "sem SubID gratuito" (0.9.8):**

- **Motivos claros em vez de "sem SubID gratuito":** quando uma página da loja não oferece nada para adicionar, a lista agora diz por quê: *custa dinheiro (17,49€, -75%)* para jogos só em promoção ou em fim de semana grátis, *Acesso Antecipado sem opção de compra – não é mais vendido a novos jogadores*, *retirado da venda*, *ainda não lançado (em breve)*, *free-to-play só pelo cliente Steam* ou *sem opção de compra na página – removido ou não vendido na sua região*. Títulos pagos vão para o grupo *custa dinheiro* e são verificados de novo após uma semana.
- Entradas puladas antes mantêm o texto antigo até você usar *Tentar pulados de novo*.

**Acesso Antecipado, playtests fechados, a Steam decide o limite (1.0.0):**

- **Acesso Antecipado agora é reconhecido:** a 0.9.8 ainda escrevia "sem SubID gratuito" para Idle Medieval Tavern. O motivo: toda página da loja Steam tem uma regra de estilo que cita a caixa de compra, mesmo quando a página não tem nenhuma, e a verificação achava que era uma. Agora só conta uma caixa de compra de verdade, então a lista diz *Acesso Antecipado sem opção de compra – não é mais vendido a novos jogadores*. Quando `/api/appdetails` não sabe nada de um app (jogos retirados), a própria página da loja também é lida em vez de "sem página da loja para sua conta".
- **Playtests fechados:** Gridiron, NightSpawn e páginas parecidas só oferecem *Solicitar acesso* – a lista agora diz *playtest fechado – só por "Solicitar acesso" na página da loja*.
- **A Steam decide o limite, não nosso contador:** o contador próprio (cerca de 30 a cada 90 minutos) só estima o limite da Steam; adições manuais e o outro app podem adiantá-lo (mostrava 32/30 enquanto adicionar à mão ainda funcionava). Quando ele diz "cheio", o próximo pacote é tentado mesmo assim: se a Steam aceitar, a Steam decide a partir daí até ela mesma informar o limite – só então começa o cooldown.

**Ordem de resgate = ordem da lista (1.0.3):**

- **O topo visível vem primeiro:** com *busca na loja: mais recentes* e a lista ordenada por conquistas, o app pegava os títulos mais novos (muitas vezes sem número de conquistas conhecido, ou seja, bem abaixo na lista) enquanto o topo não se mexia. Agora ele pega os pacotes exatamente na ordem da lista: o primeiro título é verificado, adicionado e sai de *Abertos*, e o próximo sobe.

**Página de login mesmo logado = limite de ativações (1.0.5):**

- **Chega de falso “sessão expirada”:** depois de uns 30 pacotes em poucos minutos, a Steam passava a mandar os seguintes para a página de login, embora o login estivesse certo (a verificação dizia *logado* toda vez). O app achava que a sessão tinha expirado, renovava de novo e de novo e no fim pedia cookies novos. Agora ele confere o login: logado, mas mandado para a página de login = limite de ativações da Steam, então começa a espera normal e a sessão fica como está.

## O limite da Steam

A Steam permite cerca de **30 ativações a cada 90 minutos** (janela móvel). O programa conta sozinho (`free_window_limit` / `free_window_minutes`, ajustáveis) e espera durante a pausa (91 minutos por padrão) em vez de bombardear a Steam.

## Erros explicados

Cada resposta da Steam (os 84 códigos de resultado de compra) aparece em linguagem simples, agrupada (limite, já possui, bloqueio regional, …). **HTTP 403 com login válido** = pacote bloqueado, é pulado. Se um pacote é recusado, outros aleatórios decidem (`free_random_checks`, padrão 2): se um passar, o recusado é pulado; se não, o programa faz uma pausa. Clique direito › *Pular* / *Tentar de novo* à mão.

**Sem internet (0.8.9):** se a Steam não puder ser alcançada, isso não conta como recusa. O programa mostra *Sem internet*, espera a conexão voltar e tenta o mesmo pacote de novo. Uma queda nunca causa pausa nem pulo automático.

## Só adicionar pacotes (desde 1.0.5)

*Iniciar* só adiciona pacotes. Com o loop contínuo (`pipeline_loop`) ligado, os próximos pacotes são buscados automaticamente depois da espera. Conquistas e Tempo de jogo são iniciados separadamente nas próprias abas; a antiga cadeia automática (recarregar biblioteca → conquistas → tempo de jogo) foi removida na 1.0.5.

## Vigia (0.6.9)

Procura a cada N horas novos brindes (`free_watch_hours`, 0 = desligado) e os resgata (ou só avisa).

## Limpar licenças gratuitas (0.7.0)

Lista as licenças grátis da sua conta com tipo (jogo, demo, DLC, software) e conquistas. Remova as que não quiser (ex.: todas as demos). **Jogos com conquistas ficam protegidos** por padrão.

**Por que o Free Packages mostrou de repente ~29.000 entradas em vez de ~24.700?** Até a 1.4.4 o catálogo completo da Steam adicionava cerca de 4.600 jogos anunciados mas não lançados (*Em breve*) que a Steam chama de grátis. Não eram demos. Desde a 1.4.5 eles ficam no cache e só aparecem quando lançados.

## Jogos grátis de outras lojas (2.6.4)

Vê o que a Epic, a GOG e o Prime Gaming estão dando de graça e avisa você. Não é preciso entrar nessas lojas e nada é resgatado por você: o botão abre a página da loja, o resto é com você. O Prime exige uma assinatura paga do Amazon Prime, e a Amazon não informa data de término.

- **Uma lista para três lojas:** *Pacotes grátis → Epic, GOG, Prime* mostra o que a Epic, a GOG e o Prime Gaming estão dando agora, até quando, e o que foi anunciado. Um clique abre a página da loja.
- **Avisa a tempo:** novos jogos grátis são avisados no PC, no celular e, se quiser, no Discord e afins. Em “Avançado” dá para incluir um lembrete antes do fim e os jogos anunciados. O que você marcar nunca mais é mencionado.
- **Sem login, sem resgate:** o app só lê páginas públicas. Pegar o jogo é com você; ele é o amigo que grita “pizza grátis!”, mas não leva até a sua casa.
- **Honesto com o Prime:** a Amazon só informa o dia de início, nunca o fim, por isso a lista diz “fim não informado”. Jogos do Prime exigem uma assinatura paga do Amazon Prime.
