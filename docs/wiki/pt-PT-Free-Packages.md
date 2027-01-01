# Free Packages 🎁

O Steam distribui com frequência jogos, DLCs e ferramentas de graça («licenças gratuitas»). O programa encontra e adiciona à sua conta – como um colecionador que passa pela loja a levar cada amostra grátis.

## Início de sessão

Para resgatar é preciso início de sessão na loja Steam (cookies `sessionid` + `steamLoginSecure`).

1. Separador 🎁 → **🌐 Início de sessão Steam**. Abre uma pequena janela de navegador (Edge/Chrome/Brave).
2. Inicie sessão normalmente (com Steam Guard). A janela fecha sozinha.
3. Os cookies ficam em `config.json`, encriptados com AES-256-GCM em cada sistema (desde a 1.3.6; antes, o Windows guardava-os no Gestor de Credenciais), nunca em texto puro. *Lembrar de mim* os renova a cada 24 horas em segundo plano.
4. **Desde a 1.2.7** o início de sessão também sobrevive a atualizações e reinícios: se o programa iniciar sem cookies, ele lê-os em segundo plano do mininavegador (que mantém o seu próprio início de sessão do Steam). Fechar a janela conta como *cancelado*.
5. **Renovado a tempo:** até três horas antes de o início de sessão do Steam expirar, o programa pesquisa um novo em segundo plano, sem interromper o Free Packages. Para isso, marque uma vez *Lembrar de mim* ao entrar. A pequena janela do navegador agora é fechada corretamente, por isso o início de sessão é mesmo mantido. **Só o Free Packages espera:** se precisar de entrar de novo, o tempo de jogo e as proezas continuam. Depois do início de sessão, o Free Packages segue no mesmo pacote. Nenhuma mensagem bloqueia mais o programa inteiro. (2.0.0)

## Pesquisa e filtros

- Tipos: jogos, demos (desligadas por predefinição), DLC, software, banda sonora, mods.
- Só com proezas (ligado), só com cartas, termo de pesquisa.
- **Só brindes** (`free_only_promos`): só ofertas -100 % por tempo limitado, sem grátis para jogar.
- **Só lista de desejos**, saltar ignorados, saltar o que já tem.
- Colar uma lista de SubIDs do **SteamDB**.

### Filtro fino para Free Packages (1.5.1)

- **Filtrar por avaliação, tags e idioma:** O Free Packages pode ser refinado por avaliação mínima (parte de análises positivas, número mínimo de análises), tags desejadas e indesejadas e idiomas, se quiser só com dobragem completa. Em DLC e demos sem análises próprias vale a avaliação do jogo base. Nada é deitado fora: afrouxe o filtro e os títulos voltam de imediato.
- **Playtests são um tipo próprio:** desligado por predefinição. O programa entra diretamente nos playtests abertos; nos fechados só pede acesso se permitir. Não contam para o limite de ativações do Steam.
- **O resgate pausa enquanto joga:** quando corre um jogo que o programa não iniciou, o resgate espera e continua assim que o fecha, se quiser só depois de alguns minutos extras. Ligado por predefinição.
- **Depois de atualizar:** o catálogo pergunta uma vez ao Steam os idiomas de todos os títulos (cerca de 25 minutos em segundo plano). Todas as opções ficam em `config.json` (`free_*`).

### Novos pacotes grátis em direto do Steam (1.8.4)

- **Minutos em vez da próxima pesquisa:** o Steam mantém uma lista pública de tudo o que muda na loja. O programa lê-a agora a cada cinco minutos, e um novo pacote grátis vai para o começo da fila no Free Packages, antes dos milhares que já esperam. Até agora ele só aparecia quando a lista inteira era pesquisada de novo.
- **Sem início de sessão:** a lista é lida de forma anónima, sem a sua conta, o seu nome ou a sua palavra-passe. Só para resgatar é preciso o início de sessão do Steam, como antes.
- **Grátis, mas ainda não lançado:** esses pacotes são lembrados e adicionados assim que saem. O que aconteceu com o programa fechado é recuperado na próxima vez que ele abrir.
- **O catálogo do Steam também fica em dia:** a mesma lista cita cada jogo, DLC e demo que acabou de mudar. Com o catálogo do Steam ligado, o programa consulta-os na loja e grava as respostas diretamente na cache: preço, desconto, data de lançamento, análises, novos títulos. A atualização normal do catálogo continua para o que a lista do Steam já não cobre.
- **Pode decidir:** nove opções no novo quadro *Em direto do Steam* do Free Packages: com que frequência, o que vai para o começo, o que é avisado, se os encontrados são resgatados de imediato mesmo com o Free Packages parado (desligado por predefinição) e por quanto tempo tudo é lembrado.

### Cada jogo traz os seus DLCs grátis (2.4.6)

- **Primeiro o jogo, logo atrás os DLCs:** sempre que um jogo é adicionado, o programa pergunta ao Steam quais dos seus DLCs são grátis e coloca-as em seguida. O jogo base já está lá, e “precisa do jogo base” já não acontece com elas.
- **Jogos que já tem:** são verificados em segundo plano, e de novo após 14 dias. O que for encontrado fica na lista com o número de proezas. O que custa dinheiro é descartado.
- **Grátis, mas só pelo Steam:** alguns DLCs grátis não têm pacote na web, por isso só o próprio Steam pode adicioná-las. Ficam entre as ignoradas, um clique direito abre-as no Steam e, se quiser, o programa faz isso sozinho.
- **Pode decidir:** nove opções no novo quadro *DLCs grátis dos seus jogos*: quais jogos, o que vai para a frente, o que é adicionado sem iniciar, avisos e de quanto em quanto tempo verificar de novo.

### “19 ainda não carregados”, embora tudo estivesse lá (2.4.7)

- **Contagem certa:** Os pacotes do fluxo em direto e os DLCs gratuitos estavam na lista, mas não no número de *carregados*. A página pedia pacotes que nenhum clique conseguia carregar. Agora conta tudo o que está na lista, e só falta algo enquanto a pesquisa realmente não terminou.
- ***Carregar TUDO* responde:** Enquanto pacotes eram adicionados ou o programa esperava pelo Steam, um clique não mostrava nada. Agora uma mensagem curta informa o resultado.

### A janela ficava parada embora só o segundo plano estivesse a trabalhar (2.5.3)

- **Free Packages:** A página relia sem parar a longa lista de pacotes do Steam na própria janela. Agora isso acontece em segundo plano e só quando o Steam alterou a lista.
- **Inventário e estatísticas:** Os preços após as taxas são calculados uma vez por preço em vez de uma vez por linha. As estatísticas são contadas ao lado da janela.
- **Nenhum jogo perdido na atualização:** Se o Windows ou um programa de limpeza tivesse esvaziado a pasta temporária, alguns jogos não podiam ser passados para a nova versão. Agora a pasta é simplesmente criada de novo.
- **O registo aponta o culpado:** Se a janela não responder por mais de 1,5 segundo, o registo também anota qual outra parte do programa estava ocupada.

## Verificações antes de resgatar (0.6.2)

O programa pergunta ao Steam o que já tem, o que está na lista de desejos e de ignorados, e salta pacotes que o Steam recusaria de qualquer forma (DLC sem jogo base, sem página na loja). Poupa tempo e ativações.

**DLC, banda sonora e mods (0.9.2):** o jogo base vem dos dados da loja Steam ou, para mods da comunidade, da página da loja. O Steam recusa um pacote assim sem o jogo base com um HTTP 500 vazio; o programa então verifica a loja, salta o pacote de vez (*needs the base game …*) e não o conta como sinal de cooldown.

**Do catálogo** (1.2.0): com *Fazer cache de todo o catálogo do Steam*, o jogo base e a verificação pago/grátis vêm primeiro do catálogo, e apps grátis do catálogo que ainda não tem (0 € com pacote, free to play) entram na lista.

**Free Packages: jogos base gratuitos, jogos pagos, botão Tentar de novo (0.9.3):**

- **Primeiro o jogo base gratuito:** quando um DLC precisa de um jogo base que é gratuito (grátis para jogar ou brinde a -100 %), o programa adiciona primeiro o jogo base e depois o DLC, em vez de saltar o DLC para sempre. Alguns grátis para jogar (ex.: *Simutrans*) só podem ser adicionados no cliente Steam – aí o DLC avisa, e clique direito › *Adicionar jogo base no Steam (cliente)* abre a janela de instalação do Steam (feche-a, o jogo fica na biblioteca).
- **Saltados voltam sozinhos:** DLCs que esperam um jogo base voltam para *Abertos* assim que tiver o jogo base.
- **Jogos pagos já não são tentados:** a pesquisa "grátis" do Steam também lista jogos em fim de semana grátis ou teste (ex.: *Battlefield 6* por 17,49 €). Agora são saltados como *Custa dinheiro* antes mesmo de procurar uma licença.
- **Botão Tentar de novo corrigido:** *Tentar saltados de novo ▾* abre um menu: todos os pacotes saltados (exceto os já os seus e os saltados à mão) ou um tipo de motivo, cada um com a contagem. Antes só recuperava os "recusados" e parecia não fazer nada. "Custa dinheiro" é verificado de novo após uma semana.

**Tentar de novo proezas protegidas, recarga real dos Free Packages, destaque (0.9.4):**

- **🔄 Recarregar começa mesmo do zero:** uma pequena janela pergunta o que apagar: cache de pesquisa (lista, total, número de proezas), cache de detalhes da app (preços, jogos base), ignorados automáticos (custa dinheiro, falta o jogo base, sem pacote grátis …) e, se quiser, os seus próprios ignorados. A escolha é lembrada. Títulos já adicionados sempre ficam. Os contadores começam em 0 e crescem de novo enquanto toda a Loja é percorrida. *⚡ Carregar TUDO*, ao contrário, mantém tudo e só continua de onde a última pesquisa parou.
- **O destaque desaparece:** um clique fora de uma lista (acima, num botão, noutra lista) ou numa parte vazia da lista agora remove a linha destacada. Escolher um item do menu do clique direito mantém-na.

**Contadores durante a pesquisa, janelas no monitor certo (0.9.7):**

- **Contadores durante a pesquisa:** *Carregados / Total* mostra o total do Steam com um *~* até todas as páginas serem carregadas (o Steam só estima esse número), e *abertos* conta só títulos já carregados – o mesmo número do separador *Abertos*, por ex. *10.530 abertos · ~13.104 ainda não carregados*. Antes, títulos ainda não carregados contavam como abertos (23.634 em vez de 10.530). A linha de progresso diz *Carregados: 11.600 / ~24.704*.
- **Janelas abrem no monitor certo:** janelas extras (janela Recarregar, histórico, limpeza de licenças …) e mensagens abrem centralizadas sobre a janela do programa, no mesmo monitor. Antes, o Windows colocava-as no canto superior esquerdo do monitor principal – com o programa em ecrã inteiro num segundo monitor, parecia que tinha bloqueado.

**Um motivo claro em vez de "sem SubID gratuito" (0.9.8):**

- **Motivos claros em vez de "sem SubID gratuito":** quando uma página da loja não oferece nada para adicionar, a lista agora diz porquê: *custa dinheiro (17,49€, -75%)* para jogos só em promoção ou em fim de semana grátis, *Acesso Antecipado sem opção de compra – já não é vendido a novos jogadores*, *retirado da venda*, *ainda não lançado (em breve)*, *grátis para jogar só pelo cliente Steam* ou *sem opção de compra na página – removido ou não vendido na sua região*. Títulos pagos vão para o grupo *custa dinheiro* e são verificados de novo após uma semana.
- Entradas saltadas antes mantêm o texto antigo até usar *Tentar saltados de novo*.

**Acesso Antecipado, playtests fechados, o Steam decide o limite (1.0.0):**

- **Acesso Antecipado agora é reconhecido:** a 0.9.8 ainda escrevia "sem SubID gratuito" para Idle Medieval Tavern. O motivo: cada página da loja Steam tem uma regra de estilo que cita a caixa de compra, mesmo quando a página não tem nenhuma, e a verificação achava que era uma. Agora só conta uma caixa de compra de verdade, por isso a lista diz *Acesso Antecipado sem opção de compra – já não é vendido a novos jogadores*. Quando `/api/appdetails` não sabe nada de uma app (jogos retirados), a própria página da loja também é lida em vez de "sem página da loja para a sua conta".
- **Playtests fechados:** Gridiron, NightSpawn e páginas parecidas só oferecem *Solicitar acesso* – a lista agora diz *playtest fechado – só por "Solicitar acesso" na página da loja*.
- **O Steam decide o limite, não o nosso contador:** o contador próprio (cerca de 30 a cada 90 minutos) só estima o limite do Steam; adições manuais e a outra app podem adiantá-lo (mostrava 32/30 enquanto adicionar à mão ainda funcionava). Quando ele diz "cheio", o próximo pacote é tentado mesmo assim: se o Steam aceitar, o Steam decide a partir daí até ele próprio indicar o limite – só então começa o cooldown.

**Ordem de resgate = ordem da lista (1.0.3):**

- **O topo visível vem primeiro:** com *pesquisa na loja: mais recentes* e a lista ordenada por proezas, a app obtinha os títulos mais novos (muitas vezes sem número de proezas conhecido, ou seja, bem abaixo na lista) enquanto o topo não se mexia. Agora ela obtém os pacotes exatamente na ordem da lista: o primeiro título é verificado, adicionado e sai de *Abertos*, e o próximo sobe.

**Página de início de sessão mesmo com sessão iniciada = limite de ativações (1.0.5):**

- **Basta de falso “sessão expirada”:** depois de uns 30 pacotes em poucos minutos, o Steam passava a mandar os seguintes para a página de início de sessão, embora o início de sessão estivesse certo (a verificação dizia *com sessão iniciada* todas as vezes). A app achava que a sessão tinha expirado, renovava de novo e de novo e no fim pedia cookies novos. Agora ela verifica o início de sessão: com sessão iniciada, mas mandado para a página de início de sessão = limite de ativações do Steam, por isso começa a espera normal e a sessão fica como está.

## O limite do Steam

O Steam permite cerca de **30 ativações a cada 90 minutos** (janela móvel). O programa conta sozinho (`free_window_limit` / `free_window_minutes`, ajustáveis) e espera durante a pausa (91 minutos por predefinição) em vez de bombardear o Steam.

## Erros explicados

Cada resposta do Steam (os 84 códigos de resultado de compra) aparece em linguagem simples, agrupada (limite, já possui, bloqueio regional, …). **HTTP 403 com início de sessão válido** = pacote bloqueado, é saltado. Se um pacote for recusado, decidem outros ao acaso (`free_random_checks`, 2 por predefinição): se um passar, o pacote recusado é saltado, caso contrário o programa faz uma pausa. Clique direito › *Saltar* / *Tentar de novo* à mão.

**Sem internet (0.8.9):** se o Steam não puder ser alcançada, isso não conta como recusa. O programa mostra *Sem internet*, espera a ligação voltar e tenta o mesmo pacote de novo. Uma queda nunca causa pausa nem salto automático.

## Só adicionar pacotes (desde 1.0.5)

*Iniciar* só adiciona pacotes. Com o loop contínuo (`pipeline_loop`) ligado, os próximos pacotes são obtidos automaticamente depois da espera. Proezas e Tempo de jogo são iniciados separadamente nos próprios separadores; a antiga cadeia automática (recarregar biblioteca → proezas → tempo de jogo) foi removida na 1.0.5.

## Vigia (0.6.9)

Procura a cada N horas novos brindes (`free_watch_hours`, 0 = desligado) e resgata-os (ou só avisa).

## Limpar licenças gratuitas (0.7.0)

Lista as licenças grátis da sua conta com tipo (jogo, demo, DLC, software) e proezas. Remova as que não quiser (ex.: todas as demos). **Jogos com proezas ficam protegidos** por predefinição.

**Porque é que o Free Packages mostrou de repente ~29.000 entradas em vez de ~24.700?** Até à 1.4.4 o catálogo completo do Steam adicionava cerca de 4.600 jogos anunciados mas não lançados (*Em breve*) que o Steam chama de grátis. Não eram demos. Desde a 1.4.5 eles ficam na cache e só aparecem quando lançados.

## Jogos grátis de outras lojas (2.6.4)

Vê o que a Epic, a GOG e o Prime Gaming estão a dar de graça e avisa-o. Não é preciso entrar nessas lojas e nada é resgatado por si: o botão abre a página da loja, o resto é consigo. O Prime exige uma assinatura paga do Amazon Prime, e a Amazon não informa data de término.

- **Uma lista para três lojas:** *Pacotes grátis → Epic, GOG, Prime* mostra o que a Epic, a GOG e o Prime Gaming estão a dar agora, até quando, e o que foi anunciado. Um clique abre a página da loja.
- **Avisa a tempo:** novos jogos grátis são avisados no PC, no telemóvel e, se quiser, no Discord e afins. Em “Avançado” dá para incluir um lembrete antes do fim e os jogos anunciados. O que marcar nunca mais é mencionado.
- **Sem início de sessão, sem resgate:** a app só lê páginas públicas. Obter o jogo é consigo; é o amigo que grita “pizza grátis!”, mas não leva até à sua casa.
- **Honesto com o Prime:** a Amazon só informa o dia de início, nunca o fim, por isso a lista diz “fim não informado”. Jogos do Prime exigem uma assinatura paga do Amazon Prime.
