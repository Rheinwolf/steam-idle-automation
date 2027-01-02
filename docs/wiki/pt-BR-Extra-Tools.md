# Ferramentas extras

Além do idle, o programa traz uma pequena caixa de ferramentas, quase tudo em **⚙ Configurações** ou na aba **🎁 Free Packages**.

## 🃏 Cartas colecionáveis (0.7.1)
Deixa em idle os jogos que ainda dão cartas e confere sua página de insígnias a cada 20 minutos (`cards_check_minutes`). 4 jogos ao mesmo tempo por padrão (`cards_parallel`). Precisa do login de Free Packages.

1.6.1: **Obtenha cartas na sua ordem:** sete ordens (menos cartas restantes, menos jogado, aleatório …) e um aquecimento opcional que primeiro roda muitos jogos lado a lado até que as cartas possam cair.

### Todas as cartas restantes de uma vez, com uma mensagem quando uma chega (3.0.4)

- **Um depois do outro:** o botão “Cartas colecionáveis” ao lado da lista de tempo de jogo passa por todos os jogos que ainda têm cartas. Jogos com menos de 3 horas aquecem primeiro juntos, depois cada um roda sozinho até a última carta, é fechado, e o próximo começa. Com vários jogos ao mesmo tempo, o Steam quase não dá cartas.
- **Você vê quando uma carta chega:** cada jogo mostra quantas cartas faltam e mais ou menos quando vem a próxima. Uma lista guarda o que chegou, com nome e hora, e seu celular recebe uma mensagem: a cada carta, a cada jogo concluído, só no fim ou nunca. O app do celular tem uma página para isso, que também inicia e para.
- **Tempo de jogo e conquistas esperam enquanto isso** e depois continuam sozinhos, então não somam horas nesse tempo. Se você não quer isso, desligue “Pausar Tempo de jogo e Conquistas enquanto isso”; as cartas então chegam mais devagar.
- **Seus próprios números ficam:** se você já tinha mudado o número de jogos ou o aquecimento, “Meus próprios valores” está escolhido. Todos os outros recebem “De uma vez só (recomendado)” em vez de quatro jogos ao mesmo tempo.

### Vigia de cartas (3.3.1)

- Um jogo novo costuma trazer cartas, e ninguém as coleta até alguém apertar iniciar. O vigia lê sua página de insígnias a cada poucas horas e começa a coleta sozinho. Precisa do login web (sessionid e steamLoginSecure). Se você parar manualmente, esses jogos ficam em paz até surgirem mais cartas.
- **Desligado até você querer:** escolha de quanto em quanto tempo ele olha, se coleta ou só avisa, se contam todas as cartas ou só as novas, quantas precisa haver e se o tempo de jogo em andamento vem primeiro.
- As cartas costumam exigir mais de duas horas de jogo, e com isso o reembolso se perde. Com a proteção de reembolso ligada, o vigia espera; ao iniciar manualmente entram sempre todos os jogos.
- **Também no Android e no iPhone:** a página das cartas mostra quando o PC olhou, quando vai olhar de novo e o que está esperando. Todas as configurações também estão lá.

## 🛒 Inventário e mercado (1.6.1)
- **Inventário e mercado** (ao lado das cartas colecionáveis): todos os seus itens do Steam com a oferta mais barata, o que você recebe depois das taxas do Steam, o valor em gemas e se vender ou virar gemas rende mais. As insígnias mostram quais cartas faltam e quanto custam. Suas próprias ofertas são comparadas com a mais barata.
- **Cartas que faltam no bot de trocas:** a lista de insígnias mostra quais cartas que faltam o bot do SteamCardExchange tem em estoque. Ao abrir um conjunto, cada carta que falta mostra o estoque e o preço em créditos. Isso só é mostrado e vinculado, o programa nunca envia uma proposta de troca. uma única consulta serve para todos os jogos e vale por 6 horas. Ela só é feita quando você pede, sem login e sem dados da conta. Filtro, limites e consulta automática são ajustáveis (`market_trade_*`). (1.9.1)
- **Só vende depois do seu sim:** fica desligado até você permitir. Depois você vê a lista exata com os preços e confirma, e o Steam pergunta mais uma vez no próprio app do celular. Uma cópia de cada item e todas as cartas brilhantes ficam, itens caros só são oferecidos um por vez, há um limite diário, e uma venda cuja resposta se perdeu nunca é repetida.
- **Ajustável:** regra de preço, preço mínimo, pausas, limites e mais (`market_*`, `cards_order`, `cards_warmup_*` em `config.json`). Testado com dados de exemplo, ainda não com uma venda real no Steam.

### Mais para cartas e mercado (1.8.9)
- **Maior ordem de compra:** o inventário mostra quanto alguém pagaria agora por um item. *Vender para ordens de compra* vende na hora por esse preço, mas só a partir de uma parte da oferta mais barata que você define (padrão 70 %).
- **Preços novos para suas ofertas:** o programa calcula preços novos pela sua regra e mostra o antigo e o novo lado a lado. Só muda o que você confirma. Você define quanto um preço pode cair e a partir de que idade e de que diferença ele é alterado.
- **Pacotes de cartas:** uma nova aba mostra para quais jogos você pode criar pacotes, quantas gemas custam e se vale a pena. Você cria e abre ali mesmo, depois de uma prévia e do seu sim. Como nada disso pode ser desfeito, fica desligado até você permitir.
- **Testado só com dados de exemplo:** nada disso foi experimentado ainda em uma conta Steam real. Comece com um item barato.
- **“Não conectado” mesmo estando:** o Steam emite um login próprio para as páginas da comunidade. Agora o programa busca esse login sozinho pela janela de login; antes ele enviava o da loja, que o Steam recusa ali. A coleta de cartas e a contagem dos itens de promoção no ajudante de eventos tinham a mesma causa. Se o programa ainda não tem uma janela de login salva, entre mais uma vez.

### O inventário ganhou uma página própria (1.9.3)
- **Tudo em uma lista:** a nova página *Inventário* da janela principal reúne todos os seus inventários do Steam: cartas, fundos, emoticons, pacotes de cartas e os itens dos seus jogos. Com o valor após as taxas do Steam, em lista ou somado por jogo, e com filtros por jogo, tipo, estado e preço.
- **Esvaziar tudo:** *Vender tudo o que é mostrado* oferece o que o seu filtro deixar. Antes você vê cada item, a quantidade e quanto recebe após as taxas; sem o seu sim nada é vendido. Dependendo da conta, o Steam pede depois que cada oferta seja confirmada no aplicativo de celular. O programa avisa, mas não pode fazer isso por você.
- **Os favoritos ficam:** *Proteger / desproteger* impede que um item seja vendido, transformado em gemas ou aberto. *Nunca vender itens deste jogo* deixa um jogo inteiro de fora. O que passar de um preço definido por você (padrão 2) só é oferecido um por vez.
- **Regras próprias:** preço mínimo, cópias que ficam, tipos, limites diários, pausas, colunas e clique duplo são ajustados na própria página. A janela do mercado mantém as regras dela, mais cautelosas. A lista pode ser salva como arquivo CSV.
- **Testado só com dados de exemplo:** nada disso foi experimentado ainda em uma conta Steam real. Comece com um item barato.

### O histórico de preços de todo o mercado (2.4.4)
- **“Histórico de preços de todo o mercado” (desligado por padrão):** carrega quanto cada um dos cerca de 460.000 itens custou desde que existe: primeiro os seus, devagar e sem o seu login. Leva de seis a sete semanas de execução e cerca de meio gigabyte; o programa calcula os dois antes de começar. Continua depois de cada reinício, pode ser pausado e espera enquanto o seu inventário ou a lista do mercado carrega. Alcance, ordem, período, ritmo e tamanho são ajustáveis.
- **“Com que frequência atualizar”:** os seus itens (todos os dias) e todo o mercado (a cada 7 dias, antes 30) agora têm um intervalo cada, de diário a anual ou só manualmente. Antes de carregar todo o mercado todos os dias, o programa avisa com números: cerca de 14 GB de download por mês.
- **Carregado uma vez, continuado de graça:** depois disso, cada atualização da lista do mercado acrescenta o novo preço. A visão do mercado tem uma coluna de 30 dias, e um gráfico abre sem perguntar de novo à Steam.

### Trocar cartas repetidas com amigos (2.6.5)
- **“Troca de cartas” no inventário:** o programa compara suas cartas repetidas com os inventários públicos dos seus amigos e lista trocas uma por uma, sempre do mesmo jogo e tipo. Você pode adicionar outras pessoas com o link de troca delas.
- **Ele só olha:** o programa nunca envia, aceita ou confirma uma oferta. Ele mostra a lista exata e abre a página de troca da Steam no navegador; você monta a oferta, envia e confirma. Uma mensagem para o chat fica pronta para copiar.
- **“Trocar cartas” nas configurações:** o que cada um pode receber, quantas cópias ficam, cartas brilhantes, insígnias prontas, limite de preço, jogos pulados e a pausa entre dois inventários. Em uma janela estreita o inventário agora mostra uma lista em vez de abas cortadas.

### Uma lista de observação com alarme de preço para o mercado da Steam (2.6.1)
- **“Lista de observação” no inventário:** coloque itens com o botão direito, do seu inventário ou de todo o mercado, ou pelo link de uma página do mercado. Para cada um você escolhe um preço desejado mínimo e máximo, uma mudança em porcentagem, o período e um intervalo próprio.
- **Ele só avisa:** o alarme nunca compra nem vende nada e consulta a Steam sem o seu login. Avisa uma vez, fica pronto de novo quando o preço volta e chega ao PC e ao celular. Nas horas de silêncio, espera até elas acabarem.
- **“Alarme de preço” nas configurações:** com que frequência verifica, qual preço conta, quantas verificações seguidas são necessárias, lembretes, horas de silêncio e a pausa entre duas perguntas. Se for demais para a Steam, ele fica mais lento sozinho.

### O inventário lembra de tudo (2.3.8)
- **Conteúdo e preços ficam:** a página Inventário abre na hora com o último estado conhecido, mesmo sem internet ou sem login. Preços antigos ficam cinza em vez de sumir. Nada é vendido com base em um preço antigo; antes a Steam é consultada de novo.
- **“Histórico de preços”:** o clique direito em um item mostra o gráfico com as unidades vendidas; há também uma coluna com a tendência de 30 dias e a exportação em CSV. “Valor ao longo do tempo” mostra quanto seu inventário valia dia após dia.
- **“Mercado inteiro” (desligado por padrão):** coloca cerca de 460.000 itens com preço e ofertas no cache e permite pesquisar neles. Pergunta devagar e sem o seu login, lembra onde parou e pode ser pausado. Todos os limites são ajustáveis.

### Um diário de bordo para o inventário (2.4.0)
- **Cada item tem um histórico (desligado por padrão):** depois de ligado, cada leitura do inventário anota com data e hora o que é novo, sumiu, aumentou, diminuiu, ficou mais caro ou mais barato. Se a Steam não entrega o inventário de um jogo, ele não conta como sumido. O período anterior não pode ser recuperado.
- **“Histórico”:** uma nova visão lista todas as mudanças; “O que havia em um dia” mostra o que você tinha em qualquer dia e quanto valia na época. Clique com o botão direito em um item e “Quantidade e preço ao longo do tempo” mostra o gráfico, a lista e a exportação em CSV.
- **Você escolhe por quanto tempo:** 3, 7, 14 ou 30 dias, 3 ou 6 meses, 1 ano, tudo ou um número próprio de dias; para todos os itens ou para um só. Um tempo menor pergunta antes de apagar entradas antigas. O inventário pode ser lido sozinho a cada 24 horas, para não faltar nenhum dia.
- **Os gráficos** de preços e valor agora também oferecem 3, 7 e 14 dias e 6 meses.

### Vender o inventário inteiro no seu ritmo (3.2.5)

- **Você define o ritmo:** antes de uma venda, a prévia pergunta de quanto em quanto tempo um item é anunciado: a cada 5, 10, 15, 30 ou 60 segundos, ou qualquer número de 2 segundos a 1 hora (padrão 10). Você vê na hora quanto tudo demora e quando termina.
- **Para o Steam Guard acompanhar:** se quiser, uma pausa maior após certo número de itens, uma espera enquanto houver ofertas demais sem confirmação e a ordem à sua escolha (como na lista, mais caros ou mais baratos primeiro, jogo por jogo). Quem confirma continua sendo você, no aplicativo Steam.
- **Pausar a qualquer momento:** uma barra mostra o que foi anunciado, quando vem o próximo item e quanto falta. Você pode pausar, continuar, parar ou mudar o ritmo no meio. O que já foi anunciado continua anunciado.
- **Android e iPhone:** enquanto o PC vende, a página inicial mostra o mesmo com pausa, parar e ritmo. O celular nunca inicia uma venda nem confirma nenhuma.

## 🧩 Comprar cartas que faltam (3.2.7)
Calcula quantas de cada carta ainda faltam até o nível de insígnia escolhido e abre a página do Steam com as quantidades certas. Quem aperta o botão lá é você; o programa nunca compra nada.

- **A quantidade certa de cada carta:** uma insígnia de nível 5 pede cinco de cada. Com 5 de 10 cartas, são cinco de cada uma que falta e quatro de cada uma que você já tem. As repetidas e os níveis que sua insígnia já tem são descontados.
- **Um set ou vários de uma vez:** escolha os sets à mão ou aceite a sugestão, por exemplo só sets começados, só jogos com certo número de horas, só alguns sets ou só até um orçamento. Sets com uma carta muito cara podem ficar de fora.
- No Steam, confira os preços e aperte o botão lá. O Steam cria ordens de compra e precisa de saldo suficiente na sua Carteira Steam. As cartas compradas não podem ser vendidas nem trocadas por uma semana. Ordens de compra ainda abertas não são contadas aqui.
- **Onde fica:** o botão “Comprar cartas que faltam” no inventário, entre as ferramentas gratuitas e na janela *Inventário, insígnias e mercado*. “Para o carrinho no Steam” abre a página do Steam já preenchida; se não couber tudo em uma página, elas vêm uma após a outra.
- **Também no Android e no iPhone:** “Comprar cartas que faltam” nas estatísticas e na página das cartas. O PC faz as contas, o celular abre a página do Steam no navegador, onde você precisa estar conectado.
- **Todos, não só os dez primeiros:** o PC agora lê aos poucos os preços de todos os conjuntos que servem, com o celular aberto ou não. Ele pergunta devagar o bastante para a Steam, então uma lista longa leva algumas horas. Depois de reiniciar, continua de onde parou. (3.9.8)
- **Um preço antigo continua visível, com a data:** antes ele sumia depois de seis horas e voltava a ser “preço desconhecido”. O carrinho continua nunca sendo preenchido com preços antigos: antes disso o PC pergunta de novo à Steam. (3.9.8)
- **Você vê até onde chegou:** PC e celular mostram, por exemplo, “120 de 507” e dizem por que um preço ainda falta. (3.9.8)
- **Primeiro, terminar o que foi começado:** a lista agora mostra só o que falta para a próxima insígnia de cada conjunto, então 22 cartas por conjunto viram um punhado. A conta até o nível de insígnia escolhido fica a um toque. (4.0.1)
- **Ordene do seu jeito:** menos cartas faltando, mais baratos, mais jogados ou por nome, agora também no celular. (4.0.1)
- **O que isso rende:** a página diz quantas insígnias, e mais ou menos quanto dinheiro, o próximo nível do Steam exige, e quantos XP todos os conjuntos abertos dão juntos. Conjuntos completos e cartas que ainda caem de graça são contados à parte. (4.0.1)

## 🏅 Seu nível Steam e o caminho mais barato para subir (3.3.5)

- **Onde você está:** a janela “Nível Steam” na aba Free Packages mostra seu nível, seus XP e quantos faltam. Também diz de onde vêm seus XP e o que um nível mais alto traz: mais espaço na lista de amigos, uma nova vitrine a cada dez níveis e pacotes de cartas com mais frequência.
- **O caminho mais barato:** escolha o próximo nível, a próxima dezena ou um nível seu. O programa escolhe as insígnias cujas cartas que faltam custam menos, começa pelas que você pode criar de graça com as cartas que já tem e soma o preço.
- **Suas regras:** um limite de preço por nível de insígnia e outro para tudo junto, até onde uma insígnia pode ir, com ou sem cartas brilhantes. Jogos que ainda dão cartas para você ficam de fora, a não ser que você queira incluí-los.
- **Nada é comprado sozinho:** a página do Steam abre com as cartas que faltam, e é você quem aperta o botão. Antes da próxima compra esse conjunto é lido de novo, para nada ser comprado duas vezes.
- **Também no Android e no iPhone:** a página “Nível Steam” na biblioteca mostra nível, meta e lista. Celulares que podem controlar o PC podem fazer com que ele pergunte de novo ao Steam e procure conjuntos mais baratos. No PC você escolhe quais celulares veem a página.
- É preciso ter sua chave da Steam Web API e um perfil público, e para o caminho com cartas seu login no site do Steam. Se quiser, o programa verifica regularmente e avisa a cada novo nível; vem desligado.
- **Chega de lista vazia sem uma palavra (3.7.5):** se o caminho até o próximo nível não oferece nada, o aplicativo para computador e o aplicativo para celular agora dizem por quê e o que ajuda, por exemplo porque suas insígnias estão completas ou porque há jogos que ainda soltam cartas grátis. Se a Steam refizer a página de novo, eles também avisam.

## 🩺 A verificação do Steam percebe quando o Steam muda algo (3.3.7)

- **O que ela faz:** às vezes o Steam refaz suas páginas sem avisar, e então uma lista deste programa fica vazia. A janela “Verificação do Steam” na aba Free Packages faz ao Steam as 26 perguntas que o programa também costuma fazer e mostra em cada uma se a resposta é a esperada e o que depende dela.
- **Ela diz o que está errado de verdade:** o Steam mudou algo, seu login expirou, sua chave Web API não é aceita, seu perfil está privado ou o Steam está fora do ar por um momento? Cada linha tem uma explicação simples e o que você pode fazer.
- **Um relatório para copiar:** um botão copia o resultado como texto, para que um conserto comece no lugar certo. Ele não contém chave, nome de conta nem nada das suas respostas.
- **Sozinha, se você quiser:** o programa verifica regularmente e avisa quando o Steam responde diferente, e de novo quando volta a funcionar. Ele só avisa se uma segunda verificação achar a mesma coisa; um soluço rápido fica em silêncio. Vem desligado.
- **Também no Android e no iPhone:** a página “Verificação do Steam” na biblioteca mostra cada linha, com o que precisa de atenção primeiro. Celulares que podem controlar o PC podem iniciar uma verificação. No PC você escolhe quais celulares veem a página.
- Ela só lê: nada é comprado, vendido ou alterado. Perguntas que precisam da sua chave ou do seu login ficam de fora quando eles faltam, e você pode desmarcar cada uma.

## 💖 Lista de desejos e alarme de ofertas (0.7.5)
*Lista de desejos …* na aba Free Packages: sua lista com preços de hoje, descontos e fim da promoção. O **alarme de ofertas** verifica a cada N horas (`wishlist_check_hours`) e escreve uma linha no log quando um jogo chega ao seu desconto mínimo (`wishlist_min_discount`, padrão 50 %) ou preço máximo (`wishlist_max_price`). Cada preço é avisado uma vez.

### Preços desejados para sua lista de desejos (3.3.3)

- **Diga quanto pode custar:** cada jogo da sua lista de desejos pode ter um preço próprio, um desconto mínimo ou “só no menor preço”. Quando isso acontece, você fica sabendo. Os outros jogos seguem suas regras gerais, e dá para silenciar jogos específicos.
- **Está barato mesmo?** A lista mostra o menor preço ao lado do preço de hoje. Com sua própria chave gratuita do IsThereAnyDeal, é o menor preço que o Steam já teve; sem ela, o programa usa os preços que ele mesmo viu.
- **Avisado uma vez, e a tempo:** uma mensagem no PC, no celular e, se quiser, no Discord e afins, uma única vez por oferta. Se quiser, também vem um lembrete algumas horas antes do fim. Até agora havia só uma linha no registro. O programa nunca compra nada.
- **Também no Android e no iPhone:** a página “Lista de desejos e alerta de ofertas” na biblioteca mostra preços, menores preços e o fim das ofertas, com busca e filtros. Celulares que podem controlar o PC podem definir preços desejados ali. No PC você escolhe quais celulares veem a lista, e o celular não guarda nada.

## 📅 Calendário de lançamentos (2.8.1)
Mostra quando saem os jogos da sua lista de desejos do Steam e avisa antes. De alguns jogos o Steam informa o dia exato, de outros só o mês, o trimestre ou o ano; esses ficam abaixo do mês, porque o calendário nunca inventa um dia. Não é preciso fazer login, mas a lista deve ser pública ou deve haver uma chave Web API.

- **Sua lista de desejos como calendário:** *Pacotes grátis → Calendário de lançamentos* mostra cada jogo com a imagem no dia em que ele sai, mês a mês ou como lista com contagem regressiva. Um clique abre a página da loja.
- **Avisa a tempo:** você recebe uma mensagem na véspera, quando um jogo saiu, quando uma data é anunciada e quando ela muda. No PC, no celular e, se quiser, no Discord e afins. Jogos específicos podem ser silenciados.
- **Nunca inventa um dia:** se o Steam só informa mês, trimestre ou ano, o jogo fica abaixo do mês e não em uma data inventada.
- **Para levar:** todos os dias exatos podem ser salvos como arquivo de calendário para Google Agenda, Outlook ou celular. Não é preciso entrar na conta, mas a lista precisa ser pública ou ter uma chave Web API informada.

## 📰 Novidades dos seus jogos (3.2.4)
Notas de atualização e novidades dos criadores dos seus jogos, como o Steam as publica. Não é preciso login nem chave. O Steam é consultado jogo por jogo: muitas vezes sobre o que você joga, raramente sobre o resto.

- **Uma lista para todos os seus jogos:** o botão “Novidades dos seus jogos” na página *Estatísticas* mostra as notas de atualização e os anúncios dos jogos que você tem, os mais novos primeiro. Só notas de atualização, só não lidos, só jogos com estrela ou com busca. O texto é lido direto no app, no seu idioma quando os criadores o traduziram. Um clique direito em um jogo em andamento abre as novidades dele.
- **Avisa se você quiser:** dê uma estrela aos seus jogos favoritos e receba uma mensagem quando surgir algo novo, no PC, no celular e, se quiser, no Discord e similares. Várias publicações são reunidas em uma só mensagem.
- **Leve para o Steam:** sem login e sem chave. O app pergunta jogo por jogo, no máximo 240 vezes por hora: com frequência para o que você joga, raramente para o resto. Com uma biblioteca grande, leva um ou dois dias até cada jogo ser consultado uma vez. Dá para ajustar a frequência e os jogos.
- **Android e iPhone:** a mesma lista abre na página *Biblioteca* do app, e cada página de jogo leva às novidades dele. O que você lê em um aparelho fica lido em todos.

## 🔑 Ativar chaves (0.7.4)
Cole várias chaves Steam de uma vez; o programa ativa uma por uma respeitando o limite da Steam. A lista de resultados (`keys_redeemed.json`) guarda as chaves só **mascaradas**.

## 💾 Saves (0.7.8)
Lista cada jogo com saves na Steam Cloud neste PC. Faça backup de jogos escolhidos ou de todos em ZIP, mantenha os N mais recentes por jogo (`savegame_keep`) e restaure qualquer backup. Antes de cada restauração os arquivos atuais são salvos primeiro. Para levar a outro PC: copie a pasta de backups, escolha-a lá e restaure.

**Saves fora do Steam Cloud (1.3.9):** com o banco Ludusavi (manifesto aberto, baixado sob demanda, em cache, atualizado semanalmente por ETag) a janela também encontra saves em AppData, Documentos, pasta do jogo e registro. Cada local é salvo de forma portátil (`<winAppData>/…`). Opções: jogos, locais, outros sistemas, Proton, registro, freios de segurança – visão básica mais "Avançado". Licença: Ludusavi Manifest MIT, dados PCGamingWiki CC BY-NC-SA 3.0.

**Editor de saves (1.4.1):** *✏ Editar save…* abre os arquivos de save do jogo escolhido e altera valores isolados: JSON, INI/CFG, XML, plist, SQLite, PlayerPrefs do Unity no registro e saves gzip/zlib no próprio formato, o resto em hexadecimal (busca de números e texto, alterar bytes). Só os valores alterados são gravados, o resto fica byte a byte. Antes de cada gravação o arquivo é copiado para `savegames/editor/<AppID>/` (*Desfazer* o traz de volta); se o jogo mudou o arquivo nesse meio-tempo, nada é gravado. Feche o jogo antes. 22 opções (`save_editor_*`).

**Nova aba principal *💾 Saves* (1.4.7):** cada jogo da biblioteca em uma lista, ao lado dos saves encontrados neste PC (pastas do Steam Cloud e locais do Ludusavi): origem, arquivos, tamanho, última alteração e backups já feitos. Busque por nome ou AppID, mostre todos os jogos, só os com save ou só os sem, e ordene por nome, última alteração, tamanho ou AppID – independente do que estiver em idle. *✏ Editar save…*, *💾 Fazer backup agora*, *📂 Abrir pasta* e *Mostrar locais* valem para o jogo escolhido; *📄 Abrir qualquer arquivo…* abre um save que a busca não encontrou. Antes o editor ficava a quatro cliques em *Configurações → Extras → Saves*. *✏ Editar save…* abre o editor desse jogo na hora, *🗂 Saves …* abre a janela de backup com o jogo já selecionado. procurar automaticamente ao abrir a aba, listar também saves de jogos fora da biblioteca, mostrar backups e o que o clique duplo faz (editar, locais, pasta, backup). Salvas em `config.json` (`savetab_*`).

**Jogos salvos em texto claro, menu de trapaças e mods (1.5.7):**
- **Dinheiro em vez de códigos estranhos:** dinheiro, experiência, cookies ou orbes aparecem como valores simples, com botões rápidos (+1.000.000, ×10, Máx.) e trapaças prontas como “consertar tudo” ou “todas as habilidades”. Primeiros jogos: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Trapaças e texto claro:** este novo botão na aba de jogos salvos também mostra os códigos, comandos de console e opções de inicialização dos próprios jogos (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, 20 jogos ao todo) e coloca um jogo salvo concluído no lugar (Tomb Raider 2013, Just Cause 2).
- **Mods do próprio repositório no GitHub:** instalados, atualizados e removidos com um clique, primeiro o Buckshot Mod Menu. Um instalador só é iniciado se a soma de verificação for igual à do GitHub.
- **Somente offline:** jogos online ou com anti-cheat continuam bloqueados. Cada jogo salvo é copiado antes de uma mudança e lido de novo depois. Os valores dos caminhões foram conferidos com jogos salvos reais, mas ainda não com o jogo em execução. Opções: `cheats_*` em `config.json`, inclusive descrições de jogos próprias.

**Saves de jogos que não são da Steam, registro mais seguro (2.5.5):**
- **Jogos que não são da Steam:** A aba de saves agora também encontra os de jogos que você mesmo adicionou à Steam e os de jogos nas pastas que você indicar. Ela os procura no banco de dados Ludusavi (cerca de 2.700 jogos que não estão na Steam, além dos que também existem em outros lugares).
- **Jogos próprios:** Para tudo que nenhuma lista conhece, digite um nome e escolha as pastas ou arquivos. Backup e restauração funcionam como em qualquer outro jogo. Unidades inteiras e pastas como Documentos são recusadas.
- **Registro restaurado com segurança:** Antes de restaurar, as chaves atuais do registro agora também são salvas, e a pergunta mostra as chaves. Só são gravadas as chaves que o banco de dados atribui a este jogo; todo o resto de um backup fica de fora. Se uma parte do backup estiver danificada, nada é alterado.
- **Sem valores pela metade:** Jogos em Unity guardam alguns números em um formato incomum que os backups cortavam ao meio. Agora eles são mantidos byte a byte. Novas opções: chaves de todos os usuários, manter valores mais novos ou restaurar exatamente, limite de tamanho. Os saves no registro de jogos executados pelo Proton no Linux ainda não estão incluídos.

### Os jogos salvos fazem backup sozinhos (3.3.4)

- **Jogou, parou, está salvo:** quando você para de jogar, o programa copia os jogos salvos. Antes ele compara com o último backup, para não copiar nada duas vezes se nada mudou.
- **Ele mesmo arruma:** ficam cinco backups automáticos por jogo, ou quantos você quiser. Também dá para definir uma idade máxima e um limite de espaço. O mais recente sempre fica, e os backups feitos à mão nunca são apagados por isso.
- **Suas regras:** todos os jogos, só alguns ou todos menos alguns. Se quiser, ele também faz backup ao iniciar um jogo ou a cada poucos minutos enquanto você joga. O botão “Fazer backup do que mudou” faz isso na hora para todos os jogos. O aviso vem só quando algo dá errado, depois de cada backup ou nunca.
- **Também no Android e no iPhone:** a página “Saves” na biblioteca mostra quais jogos têm backups, de quando são e o tamanho. Celulares que podem controlar o PC podem iniciar um backup ali. Nenhum arquivo vai para o celular, e a restauração é feita só no PC.
- Funciona enquanto o programa está aberto, com jogos iniciados pelo Steam. No Mac, o Steam não informa qual jogo está aberto, por isso lá só o botão funciona. Vem desligado; você liga nas configurações.

## 💽 Espaço em disco e instalações (0.7.6)
Cada pasta de biblioteca Steam com espaço livre, cada jogo instalado por tamanho e última vez jogado, *Abrir pasta*, *Desinstalar na Steam*. **Sobras** (cache de shaders, arquivos do workshop, downloads abandonados de jogos que não existem mais) vão só para a **lixeira** – nunca apagadas de vez, nunca uma pasta de jogo.

### Quais jogos podem sair quando um disco está cheio (3.4.0)

- **Deixar rodando não é jogar:** o Steam escreve “jogado pela última vez: hoje” em todo jogo que ficou rodando. O programa desconta antes o próprio tempo, e você vê o que realmente não toca há anos.
- **Só o necessário:** você diz quantos GB devem ficar livres. O programa marca apenas os jogos que bastam, primeiro os grandes que você não joga há muito tempo, e antes conta o que o Steam esqueceu de apagar.
- **Quem desinstala é o Steam:** você escolhe, o Steam pergunta de novo a cada jogo. A lista mostra quais jogos têm backup dos saves, e um botão cria antes os que faltam. Um jogo não precisa estar instalado para ficar rodando.
- **Suas regras:** avisar abaixo de um número de GB ou de uma parte do disco; primeiro os maiores, os mais esquecidos ou os menos jogados; os recentes, novos ou muito jogados ficam; jogos e discos podem ser excluídos de vez.
- **Também no Android e no iPhone:** a página “Liberar espaço” na biblioteca mostra cada disco e a mesma lista. Celulares que podem controlar o PC podem proteger um jogo. Nada pode ser desinstalado pelo celular.
- A lista fica na janela “Instalação e espaço em disco”, aba “Liberar espaço”. O aviso de disco quase cheio fica desligado até você ligar em “Liberar espaço em discos cheios” nas configurações. Só dá para descontar o tempo que este programa anotou.

## 🗂 Organizar coleções (0.8.0, opcional)
Cria coleções extras na Steam por regras que você marca: gênero, faixas de tempo de jogo, instalados, licenças grátis, conquistas 100 %. **Por padrão nada acontece.** Suas coleções nunca são tocadas – o programa só grava coleções com o próprio prefixo (`SIA · `). A Steam precisa estar fechada; antes é feito um backup, *Restaurar backup* desfaz.

### Coleções que se enchem sozinhas por regras (1.5.3)
- **“Todas as demos”, “todos com 100 % das conquistas”, “tudo com 90 % ou mais de aprovação”:** em *🏷 Organizar coleções*, cada regra mantém uma coleção da Steam cheia – ou uma por gênero, tag principal, avaliação, tipo, ano de lançamento ou desenvolvedora.
- **Modelos e editor de regras:** 16 regras prontas em *De um modelo* ou as suas próprias com 28 condições (tipo, gênero, tags, avaliação, conquistas, tempo de jogo, preço, Steam Deck, coleções próprias …), ligadas por “todas” ou “pelo menos uma”. Tamanho mínimo, “só os 20 melhores” e exceções ficam em *Avançado*; o número de jogos que combinam aparece ao vivo.
- **Nada sem prévia e backup:** a prévia mostra cada jogo que entra (＋) ou sai (−), só as coleções alteradas são gravadas e o backup é comparado antes com o original. Enquanto faltarem dados da loja, a gravação fica bloqueada. Suas próprias coleções nunca são tocadas.
- **Nas regras de coleções (1.9.0):** o tempo para zerar, a parte já jogada, os dias desde a última partida e ProtonDB são novas condições, então “verificado no Steam Deck e menos de 10 horas” é uma única regra. Entre os novos modelos estão *Dominados* (100 % das conquistas e mais tempo jogado do que leva para zerar) e *Abandonados* (começado, não terminado e parado há meses). o ProtonDB é consultado um jogo por vez e só para jogos que cumprem todas as outras condições. As respostas ficam salvas. Enquanto faltar uma nota, a gravação das coleções fica bloqueada, para que nenhum jogo saia por engano. Os tempos vêm do IGDB com a sua própria chave gratuita ou dos tempos que você digitou.

## 🧹 Sobras da Steam
Remove pastas `shadercache` vazias e chaves de registro órfãs de jogos desinstalados (ligado por padrão, `cleanup_steam_leftovers`). Botões *Limpar sobras da Steam* e *Reiniciar Steam*.

## 👥 Contas Steam (1.5.9)
- **Um clique em vez de entrar de novo:** *Configurações → Contas Steam* mostra as contas que a Steam já lembra neste PC. O programa para o que está rodando, fecha a Steam, define a outra conta e abre a Steam de novo. Senhas nunca são lidas, pedidas nem salvas.
- **Cada conta guarda o que é dela:** jogos concluídos, histórico dos Free Packages, configurações de tempo de jogo e conquistas, exclusões, chave Web API e login da loja pertencem a uma conta e voltam com ela. Você escolhe o que fica separado. Se um programa troca de conta, o outro acompanha.
- **Nada se perde:** as duas configurações da Steam são salvas antes de cada troca e restauradas se algo falhar, uma troca interrompida por uma falha é concluída no próximo início, e depois o programa verifica quem realmente entrou.
- **Depois da troca**, nada começa por padrão; se quiser, o que rodava antes ou o que rodou por último nessa conta. Em *Avançado*: tempos de espera, número de backups, modo offline, abrir a Steam minimizada, mostrar nomes de login (`account_*` no `config.json`).
- Adicionar uma conta: no Steam, escolha “Trocar de conta” (não “Sair”), entre uma vez e marque “Lembrar de mim”.

## 🎪 Eventos da Steam (1.6.2)
- **O que está rolando e o que falta:** *Configurações → Eventos da Steam* mostra a promoção atual do Steam, quantos dos itens grátis você já tem, o que foi feito hoje e as datas das próximas promoções, festivais e do Next Fest.
- **Primeiro, só um lembrete:** por padrão o programa apenas avisa, neste PC e no celular, e cada mensagem chega uma vez. Se você permitir, ele percorre todo dia a sua lista de descoberta, mas só enquanto a promoção der algo por isso e com uma pausa depois de cada jogo. Ele também pega o adesivo grátis do dia, se houver.
- **Nunca dinheiro, pontos ou votos:** nada é comprado, nenhum ponto é gasto e o seu voto no Steam Awards continua sendo seu. Os jogos da lista passam a contar como vistos. Se o Steam mudar algo, o programa avisa e para, em vez de adivinhar.
- **Muitas opções** em *Avançado*: qual lista, quantas por dia, pausa, horário, quais mensagens, quantos dias antes (`event_*` no `config.json`). Os dois programas dividem o progresso, nada é feito duas vezes. Testado com um Steam simulado; os passos com login ainda não rodaram em uma conta real.
- O celular precisa do app 1.6.2 e mostra a mensagem no idioma do programa do PC. O ajudante funciona nas janelas dos dois programas, não no modo servidor.

## 📸 Capturas de tela e arquivos da Oficina em uma só janela (1.6.3)
- **Todas as capturas deste PC:** organizadas por jogo, com prévia, busca, filtros e tamanho. Os nomes dos jogos vêm do seu PC, então também funciona offline.
- **Excluir com rede de segurança:** a Steam precisa estar fechada, o programa pergunta antes e cada imagem vai para um backup ZIP. Um clique traz tudo de volta, inclusive o registro na lista da Steam.
- **Exportar e adicionar:** salve imagens como ZIP ou pasta com nomes legíveis, ou coloque suas próprias imagens PNG e JPG na lista de capturas da Steam. O programa não envia nem publica nada, isso você faz na Steam.
- **Oficina:** cada item baixado com nome, tamanho e estado: atualizado, versão mais nova pendente, ausente, removido da Oficina. Restos de jogos que não estão mais instalados vão para a lixeira depois de uma pergunta.
- **Opções:** `shots_*` e `workshop_*` em `config.json`. Por enquanto testado só com pastas da Steam inventadas, não com uma real.

### As capturas de tela vão sozinhas para a sua própria pasta (3.3.8)

- **Aperte F12, continue jogando, encontre depois:** o Steam esconde as capturas em pastas que só têm números como nome. Quando você para de jogar, o programa põe uma cópia de cada nova captura na sua pasta, com um nome legível como “Half-Life 2 2026-12-28 21-04-10.jpg” e uma pasta por jogo.
- **De quebra, um backup na sua nuvem:** escolha uma pasta sincronizada pelo Proton Drive, OneDrive ou outro serviço, e as imagens chegam lá também. O programa em si não envia nada.
- **Seus originais ficam como estão:** a pasta do Steam é apenas lida, e na sua pasta nada é apagado ou substituído. Uma imagem que já está lá não é copiada duas vezes, e uma cópia que você joga fora não volta.
- **Suas regras:** todos os jogos, só alguns ou todos menos alguns; organizadas por jogo, ano ou mês; também as imagens que você já tem ou só as novas. O programa deixa espaço livre na unidade, 1000 MB se você não escolher outro valor, e só avisa quando algo dá errado.
- **Também no Android e no iPhone:** a página “Capturas de tela” na biblioteca mostra quantas imagens cada jogo tem e quantas estão copiadas. Celulares que podem controlar o PC podem mandar copiar as novas. As miniaturas no celular ficam desligadas até você permitir no PC, porque capturas podem mostrar conversas ou nomes.
- Funciona enquanto o programa está aberto e fica desligado até você ligar, em “Copiar capturas automaticamente” nas configurações ou na janela “Capturas e Oficina”. Imagens de jogos ocultos ficam de fora, a não ser que você queira.

## 🖼️ Imagens de toda a loja Steam com antecedência (1.7.4)
- **A loja inteira no seu disco:** uma opção nas configurações carrega as imagens de todas as páginas da loja Steam em um único arquivo. A busca da loja e os Free Packages mostram então as imagens na hora, mesmo sem internet. Desligado de fábrica.
- **Você sabe o tamanho antes de começar:** o programa carrega algumas imagens reais e diz quanto espaço e tempo o resto precisa. Medido em dezembro de 2026 para a loja inteira: cerca de 12 GB em tamanho normal, 3 GB pequeno, 25 GB grande, várias horas em segundo plano.
- **Você escolhe:** a loja inteira, só a sua biblioteca ou só a sua lista de desejos; jogos, DLCs, demos e mais; tamanho da imagem, pasta, limite em GB, velocidade e horário (`spic_*`). Faz uma pausa enquanto você joga.
- **Parar e continuar:** pause quando quiser, depois de reiniciar continua de onde parou. Os dois programas compartilham o arquivo e nunca carregam a mesma imagem duas vezes. Antes de apagar, sempre pergunta.
- **Mais memória para imagens:** 256 MB em vez de 64, até 8 GB (`qt_pic_memory_mb`).

## 🗃️ Retrospectiva do ano (1.9.8)
- **A ficha funcional do seu PC:** o botão *Retrospectiva do ano* na página de estatísticas abre uma pasta com cinco páginas: Ponto, Turnos, Tarefas, Méritos, Referência. Cada página pode ser salva como imagem.
- **Só o que está comprovado:** ela conta as sessões registradas e os horários de desbloqueio do Steam, não estima nada e diz a partir de que dia há dados. No primeiro início, lê sessões mais antigas do próprio registro do programa. Com várias contas Steam, ela pula isso, porque o registro não diz de quem era a sessão.
- **Os dois programas anotam:** qual jogo rodou e quando, e quando um pacote gratuito foi resgatado, agora fica guardado para sempre em um pequeno arquivo por ano na pasta de dados (`play_history_2026.json`). Ele permanece no seu computador.
- **Seis opções:** por exemplo, o número de jogos na lista, ocultar os nomes dos jogos ou frases sóbrias em vez da piscadela.

**Steam Replay (2.6.8)**

- **Uma sexta página, “Steam Replay”:** a retrospectiva do ano mostra também o que a própria Steam contou: horas, jogos, conquistas, dias seguidos, horas por mês e os jogos mais jogados, ao lado do que o app registrou.
- **Nada estimado:** a Steam conta de 1º de janeiro a 14 de dezembro em todos os seus dispositivos, o app só o que ele iniciou neste PC. A página diz isso. Se a Steam não der números, ela explica por quê, e um botão abre o Replay na página da Steam.
- **Nota sincera:** a leitura foi testada com Replays públicos reais. Um Replay privado precisa do seu login na Steam ou da sua chave Web API; isso só foi testado com uma Steam simulada até agora.

## 🏆 Uma estante com as suas conquistas mais raras (3.4.3)

- **As mais raras primeiro:** a Steam só mostra jogo por jogo o quanto uma conquista é rara. “Estante de troféus” reúne as conquistas desbloqueadas de toda a sua biblioteca em uma lista, com a parcela de jogadores que tem cada uma.
- **Pontos:** quanto mais rara, mais: 1 ponto pelo que todos têm, 100 pontos com 1 %, 1000 pontos com 0,1 % ou menos. Você também vê quantas tem até 1 %, 5 %, 10 %, 25 % e 100 %.
- **Três listas:** as conquistas, os jogos com seus pontos e sua conquista mais rara, e o que chegou por último. Você pode pesquisar nelas e salvá-las como tabela CSV.
- **Sem a ajuda deste programa, se quiser:** a opção “Só jogos sem ajuda deste programa” deixa de fora cada jogo em que o modo de conquistas rodou. O que sobra você conquistou de verdade.
- **Um aviso para uma conquista rara, se quiser:** você escolhe a partir de qual porcentagem, e se para todos os jogos ou só para os sem ajuda. Fica desligado até você ligar.
- **Também no Android e no iPhone:** a página “Estante de troféus” na biblioteca mostra as mesmas listas e a opção. O celular não guarda nada disso.
- Ela abre com o botão “Estante de troféus” na página “Estatísticas”. Precisa da sua chave Web API, e os “detalhes dos jogos” devem estar públicos na Steam. Uma biblioteca grande é consultada aos poucos, com pausas; depois só os jogos com conquistas novas. Dá para deixar de fora jogos avulsos e os que têm milhares de conquistas.

## 📚 Dar conta da pilha da vergonha (3.4.4)

- **O que ainda espera:** “Pilha da vergonha” separa toda a sua biblioteca nestes grupos: Nunca tocado, Jogando, Largado, Terminado, Dominado, Abandonado, Sem fim.
- **Só conta o que você jogou de verdade:** o idling é descontado, e conquistas desbloqueadas por este programa não contam. Um jogo com 100 % que ninguém nunca jogou continua na pilha.
- **O que terminar em seguida:** os jogos na ordem que você escolher, cada um com o tempo que falta. Você também vê quantas horas a pilha inteira pede e quando ela some no seu ritmo.
- **A sua palavra vale:** você pode definir à mão o estado e a duração de um jogo, deixar jogos de fora e salvar as listas como tabela CSV.
- **Mensagens só se você quiser:** quando terminar um jogo, e uma vez por semana ou mês como vai a pilha. As duas ficam desligadas até você ligar.
- **Também no Android e no iPhone:** a página “Pilha da vergonha” na biblioteca mostra as mesmas listas. Um celular que pode controlar também pode definir o estado de um jogo. O celular não guarda nada disso.
- Você abre com o botão “Pilha da vergonha” na página “Estatísticas”. Nada é perguntado ao Steam. As durações vêm do IGDB com a sua própria chave gratuita, ou de você; sem elas você ainda vê o que nunca tocou.

## 📥 Os downloads do Steam num relance (3.4.6)

- **O que está baixando, o que espera e por quê:** “Downloads do Steam” mostra cada jogo que não está em dia com o andamento, a velocidade e o tempo que falta, e mantém uma lista do que terminou.
- **O idle não trava mais suas atualizações:** se você não permitir no Steam, ele não baixa enquanto um jogo está rodando, e para o Steam um jogo em idle está rodando. Com “O idle dá lugar aos downloads”, tempo de jogo, conquistas e cartas pausam até tudo estar baixado e depois continuam sozinhos. Fica desligado até você ligar; o botão “Dar lugar agora” faz isso uma vez.
- **O PC fica acordado para isso:** ele não dorme antes de o Steam terminar. O que acontece depois você decide em “Suspensão do PC”; se quiser, só os downloads também podem desligá-lo.
- **Mensagens só se você quiser:** para cada jogo terminado ou uma vez quando tudo estiver lá, e quando o Steam segura um download.
- **No Android e no iPhone também:** a página “Downloads do Steam” na biblioteca mostra o mesmo. Um celular que pode controlar pode fazer o idle dar lugar ou continuar. O celular não guarda nada disso.
- Você abre com o botão “Downloads do Steam” na página “Estatísticas”. Os arquivos do Steam são só lidos, as configurações dele nunca são alteradas, e nada é perguntado ao Steam pela internet. O quão de perto ele acompanha depende de quantas vezes o Steam grava esses arquivos.

## 🪦 Ver quais dos seus jogos não dá mais para comprar (3.4.7)

- **O que sumiu da loja:** “Fora de venda” lista os jogos da sua biblioteca que o Steam não vende mais, em três grupos: Não é mais vendido, Página sumiu, Não no seu país. Eles continuam seus e você pode seguir jogando.
- **Desde quando:** o Steam não diz quando um jogo sumiu. Por isso o programa olha sozinho uma vez por dia e anota o dia. Para o que já tinha sumido antes da primeira consulta, a lista diz “antes” desse dia.
- **Sem alarme falso:** um jogo só conta se ainda faltar em uma segunda consulta 12 horas depois. Se a loja afirmar que a maioria dos seus jogos sumiu de uma vez, nada é anotado.
- **Mensagens só se você quiser:** quando um jogo some, ou também quando um volta. A sua lista de desejos também pode ser observada, porque o que some de lá não pode mais ser comprado no Steam. As duas coisas ficam desligadas até você ligar.
- **Também no Android e no iPhone:** a página “Fora de venda” na biblioteca mostra a mesma lista. O celular não guarda nada disso.
- Você abre com o botão “Fora de venda” na página “Estatísticas”. Custa uma pergunta ao Steam a cada 200 jogos, sem chave e sem login. Demos, versões de teste e ferramentas ficam de fora, a menos que você queira vê-las. A lista pode ser salva como tabela CSV.

## 🧩 Ver quais DLCs faltam nos seus jogos e quanto custam (3.4.9)

- **O que falta:** “DLCs dos seus jogos” lista os DLCs dos seus jogos que não estão na sua conta, com o preço de hoje, o desconto e o dia em que a promoção acaba. Você pode alternar entre: Todos os que faltam, Em promoção, Grátis, Novos, Jogos.
- **Quão completo está cada jogo:** nos jogos você vê quantos DLCs já tem e quanto custam juntos os que faltam, hoje e sem descontos.
- **Nada de adivinhar:** o que é seu está na lista de licenças da Steam neste PC. Se ela faltar, a página avisa em vez de marcar tudo como faltando.
- **Avisos só se você quiser:** quando sai um DLC novo para um dos seus jogos ou quando um entra em promoção, a partir de um desconto e até um preço que você escolhe. Cada oferta é avisada uma vez. Desligado até você ligar.
- **Também no Android e no iPhone:** a página “DLCs dos seus jogos” na biblioteca mostra as mesmas listas. O celular não guarda nada disso.
- Você abre com o botão “DLCs dos seus jogos” na página “Estatísticas”. É uma consulta à Steam a cada 200 jogos e a cada 200 DLCs, sem chave e sem login. O programa nunca compra nada: um clique duplo só abre a página da loja. As listas podem ser salvas como tabela CSV.

## 🚀 Ver, mudar e recuperar as opções de inicialização de todos os seus jogos (3.5.0)

- **Tudo em uma lista:** a Steam esconde opções de inicialização como `-novid` nas propriedades de cada jogo. “Opções de inicialização” mostra as da sua biblioteca inteira, com busca e como tabela CSV.
- **Só muda com a Steam fechada:** a Steam grava o próprio arquivo ao fechar e desfaria qualquer mudança. Por isso uma mudança espera e é gravada assim que a Steam é fechada. O programa nunca fecha a Steam para isso e antes faz uma cópia do arquivo.
- **Nada mais se perde:** as opções de inicialização não ficam na Steam Cloud. Se sumirem deste PC, por exemplo depois de reinstalar a Steam, “Recuperar o que se perdeu” as coloca de volta. O programa anota cada mudança com o dia.
- **Muitos jogos de uma vez:** escolha vários jogos para acrescentar algo, tirar algo ou usar um modelo seu. O que parece um deslize é marcado: aspas abertas, uma palavra repetida, um `%command%` que falta.
- **No Android e no iPhone, só para ler:** uma opção de inicialização pode abrir qualquer programa, então nenhum celular pode mudá-la. O PC oculta senhas e chaves antes de enviar.
- Você abre com o botão “Opções de inicialização” na página “Estatísticas”. Nada é perguntado à Steam, tudo acontece em um arquivo deste PC.

## 👥 Quantas pessoas estão jogando os seus jogos agora (3.5.2)

- **Uma olhada em cada sala:** “Número de jogadores” mostra para toda a sua biblioteca quantas pessoas estão com cada jogo aberto neste momento, com busca, filtro e como tabela CSV.
- **De lotado a deserto:** cada jogo diz o quanto está vivo. Jogos sem uma única alma ficam marcados, e também aqueles em que o seu PC é a comunidade inteira. Se a Steam não conta um jogo, isso aparece escrito no lugar de um zero.
- **O que é habitual:** a Steam só informa o número atual. Por isso o programa anota o melhor número de cada dia e, depois de três dias, mostra se há mais ou menos gente jogando que o normal, além do máximo que ele já viu.
- **Quando um jogo desperta ou adormece:** se quiser, você recebe um aviso no PC, no celular ou no Discord. Ele só conta quando uma segunda consulta horas depois diz o mesmo, porque às quatro da manhã todo jogo está quieto. Vem desligado.
- **No Android e no iPhone:** a mesma lista com busca e filtro, também na demonstração. Jogos ocultos ficam de fora.
- Você abre com o botão “Número de jogadores” na página “Estatísticas”. Não precisa de chave nem de login. A Steam responde sobre um jogo por pergunta, então uma biblioteca grande é consultada em pequenas porções ao longo do dia; a frequência e a velocidade são você quem decide.

## ☁️ Ver os jogos salvos na sua Nuvem Steam e copiá-los para o PC (3.5.3)

- **Uma olhada na nuvem:** “Jogos salvos na Nuvem Steam” mostra de quais jogos a Steam guarda arquivos seus, quantos e de que tamanho, também de jogos não instalados. Com busca, filtro e como tabela CSV, e para cada jogo a lista dos seus arquivos.
- **Cópias em casa:** um botão coloca cópias em uma pasta do seu PC, cada jogo na sua. Depois disso só são buscados os arquivos novos ou alterados. Se quiser, o programa faz isso sozinho; vem desligado.
- **As versões antigas ficam:** quando um jogo salvo muda, as suas cópias anteriores são guardadas, por padrão três por arquivo. O que some da nuvem continua no seu PC.
- **Só leitura:** nada na nuvem é alterado, apagado ou enviado. Se a unidade ficar cheia demais, a cópia para a tempo e avisa você.
- **No Android e no iPhone:** a mesma lista com busca e filtro, também na demonstração, e um botão para o PC copiar um jogo ou todos. As cópias sempre ficam no PC, e o celular não vê nomes de arquivos.
- Você abre com o botão “Jogos salvos na Nuvem Steam” na página “Estatísticas”. Ele usa o login web que você já configurou para os pacotes gratuitos. Olhar custa uma consulta à Steam; copiar custa mais uma para cada jogo com novidade.

## 📌 Suas próprias notas, avaliações e estados para cada jogo (3.5.5)

- **Onde foi que eu parei?** “Notas dos jogos” guarda uma nota para cada jogo: onde você parou, o que vem depois e qual porta nunca mais abrir. Com busca em nomes e textos, filtros, jogos fixados no topo e como tabela CSV.
- **Sua avaliação, seu veredito:** cinco estrelas com meias, de 1 a 10 ou de 1 a 100; dá para trocar a escala a qualquer momento sem perder nada. No mesmo lugar você diz se um jogo está terminado, em pausa ou abandonado, e “Pilha da vergonha” já sabe. Uma lista mostra o que você terminou mas nunca avaliou.
- **Um lembrete na hora certa:** se quiser, a nota aparece quando você inicia um jogo e, no fim, você é perguntado onde parou. Jogos em idle não contam. Desligado de fábrica.
- **Privado:** as notas ficam na pasta do programa. A Steam nunca as vê, elas não aparecem no registro, e os avisos no celular só dizem que há uma nota, não o que está nela.
- **No Android e no iPhone:** ler, escrever, avaliar e fixar do sofá, também na demonstração. Se a nota foi alterada no PC nesse meio-tempo, nada é sobrescrito e você é avisado. O celular não guarda cópia, e você decide quais celulares veem as notas.
- Você abre com o botão “Notas dos jogos” na página “Estatísticas” ou com “Nota e avaliação” no menu de um jogo. Para os lembretes é preciso saber qual jogo está rodando; onde a Steam não informa, as notas funcionam do mesmo jeito.

## 🛍️ Seus jogos de outras lojas, comparados com a Steam (3.5.6)

- **O que eu tenho, e onde?** “Jogos de outras lojas” lista o que você tem na Epic, na GOG e na Amazon, lido do Epic Games Launcher, GOG Galaxy, Heroic e Amazon Games. Se você vinculou Xbox, Ubisoft ou outras contas no GOG Galaxy, os jogos delas também aparecem. Com busca, filtros, suas horas e como tabela CSV.
- **Não comprar duas vezes:** a lista marca o que você também tem na Steam e o que está na sua lista de desejos da Steam embora já seja seu em outra loja.
- **Honesto com os nomes:** a comparação é pelo nome. Se só a edição muda, como “Ultimate Edition”, aparece “provavelmente”, e remasters continuam sendo jogos próprios. Se dois jogos só têm o mesmo nome por acaso, um clique direito encerra a comparação.
- **Um aviso, se quiser:** quando você tem um jogo repetido ou quando já tem um desejado em outra loja. Desligado de fábrica.
- **No Android e no iPhone:** a mesma lista com busca e filtros, também na demonstração. Pastas nunca são enviadas, jogos ocultos ficam de fora e você decide quais celulares podem ver.
- Você abre com o botão “Jogos de outras lojas” na página “Estatísticas”. Só são lidos arquivos que os launchers guardam neste PC: sem login, sem internet, e nada é alterado lá. Um launcher que não está instalado é simplesmente ignorado.

## 🤝 Programas que começam e terminam com seus jogos (3.5.8)

- **Seus ajudantes vão junto:** OBS, Discord, um gerenciador de mods ou seu próprio script abrem sozinhos quando você começa a jogar e fecham quando você termina. Depois do jogo há uma breve espera, para que um travamento não feche tudo.
- **Um plano para cada programa:** para todos os jogos, todos menos alguns ou só certos; junto com o jogo ou depois dele (bom para um backup); com atraso, opções de inicialização, pasta própria e minimizado (Windows).
- **Fecha com educação:** deixar aberto, pedir para fechar ou forçar se for preciso. Um programa que já estava aberto antes nunca é fechado.
- **Só conta jogar de verdade:** jogos que estão apenas em idle não iniciam nada.
- **No Android e no iPhone:** você vê quais programas estão abertos e o que aconteceu por último, também na demo, e pode ligar ou desligar cada um. Um celular não pode adicionar nem iniciar programas e nunca vê arquivos ou pastas.
- Abre com o botão “Programas para seus jogos” na página “Estatísticas”; “Iniciar com este jogo” no menu de um jogo atribui um rapidamente. Um programa que pede direitos de administrador não é iniciado; o histórico informa isso.

## 🧩 Acompanhar e guardar seus mods da Oficina (3.5.9)

- **Veja o que acontece com seus mods:** “Mods da Oficina” lista cada mod da Oficina Steam neste PC: qual tem atualização, qual mudou desde a última vez que você jogou e qual sumiu da Oficina. Com busca, filtros, tamanho e como tabela CSV.
- **Guarde o que se perderia:** quando um autor apaga um mod, mais cedo ou mais tarde a Steam também o remove do seu PC. Se quiser, o programa copia antes seus mods para uma pasta à sua escolha: todos, só os de certos jogos ou só os que acabaram de sumir.
- **O caminho de volta após uma atualização ruim:** guarde até 20 versões antigas de cada mod, para o dia em que uma atualização estragar seu jogo salvo.
- **Sem alarme falso:** um mod que sumiu só é avisado depois de uma segunda verificação, e se a Steam disser que vários mods, ou seja, todos os que você tem, sumiram de uma vez, o programa não acredita. As mensagens sobre mods que sumiram ou atualizações ficam desligadas até você ligá-las.
- **No Android e no iPhone:** a mesma lista com busca e filtros, também na demo. Dali você pode iniciar uma nova verificação ou uma cópia; os arquivos ficam sempre no PC e pastas nunca são enviadas.
- Abre com o botão “Mods da Oficina” na página “Estatísticas”. Não precisa de chave nem de login. O programa só copia o que a Steam já baixou e não muda nada nas pastas da Steam.

## 📔 Um diário do que você jogou de verdade (3.4.1)

- **Sem o idle:** o Steam soma jogo e idle, então as horas dele dizem pouco aqui. O diário anota cada jogo que está rodando sem ter sido iniciado por este programa, com começo e fim.
- **Suas horas reais, desde o primeiro dia:** a lista “Horas reais da biblioteca” desconta das horas do Steam o idle que este programa conhece, em cada jogo e na biblioteca inteira.
- **Quatro listas e um gráfico:** jogos, dias, sessões e horas reais, de hoje, 7 dias, 30 dias, um ano ou tudo, ao lado do mesmo período anterior. Dá para pesquisar nelas e salvar como tabela CSV.
- **Suas regras:** sessões curtas demais não contam, nem as tão longas que você deve ter esquecido o jogo aberto; pausas curtas fazem parte da sessão; uma madrugada de jogo pode pertencer à noite anterior; alguns jogos ficam de fora. Você pode excluir sessões ou deixar que as antigas sejam esquecidas.
- **Avisos, se você quiser:** um lembrete de pausa, um aviso quando seu limite do dia for atingido e um resumo toda semana ou todo mês. Ficam desligados até você ligar.
- **Também no Android e no iPhone:** a página “Diário de jogo” na biblioteca mostra as mesmas listas. O celular não guarda nada disso e não pode excluir nada.
- Abra pelo botão “Diário de jogo” na página “Estatísticas”; as opções ficam em “Diário de jogo” nas configurações. As sessões são anotadas no Windows e no Linux enquanto o programa está aberto. No Mac, o Steam não diz qual jogo está rodando, então lá só funcionam as horas reais. O idle de antes das anotações do programa não é conhecido e conta como jogado.

## 👥 Comparar com amigos (3.1.2)
Seu tempo de jogo ao lado do tempo dos seus amigos do Steam: todas as horas, as últimas duas semanas e cada jogo em comum. O app só vê o que o Steam mostra a todos; perfis fechados aparecem como privados. O que ele lê fica neste PC.

- **Três visões:** “Amigos” ordena todos por horas, com sua posição e quem está logo à frente e atrás de você. “Um amigo” coloca você ao lado de uma pessoa, jogo a jogo. “Jogo a jogo” mostra sua posição entre todos os amigos que têm o mesmo jogo.
- **A mesma regra para todos:** suas próprias horas são consultadas do mesmo jeito que as dos seus amigos, então ninguém sai na frente. Enquanto jogos estão rodando, suas horas continuam crescendo na lista.
- **Onde fica:** o botão “Comparar com amigos” na página *Estatísticas*. O app consulta um amigo após o outro, no máximo uma vez por dia, a não ser que você queira antes. Dá para deixar de fora pessoas e jogos específicos.

## 🏅 Comparar conquistas (3.2.6)
Suas conquistas ao lado das dos seus amigos do Steam: todas juntas, amigo por amigo e jogo por jogo, até cada conquista. O app só vê o que o Steam mostra a todos. O que ele lê fica neste PC; além dele, só os seus celulares pareados podem mostrar.

- **Três visões:** “Amigos” ordena todos por conquistas desbloqueadas, por jogos com 100 % ou por progresso médio. “Um amigo” coloca você ao lado de uma pessoa, jogo por jogo, e pode mostrar só os jogos em que um de vocês tem mais. “Jogo a jogo” mostra sua posição em cada jogo e quem tem mais.
- **Até cada conquista:** um clique duplo em um jogo mostra cada conquista, o que fazer, o quanto ela é rara no mundo e desde quando cada um a tem. O que só seu amigo tem vem primeiro. O texto das conquistas ocultas continua oculto até você querer ver.
- **Leve para o Steam:** uma consulta cobre até 100 jogos, e depois só se pergunta de novo por jogos com novo tempo de jogo, no máximo a cada três dias, a não ser que você queira antes. Pausa, número de amigos e idade dos dados são ajustáveis.
- **Onde fica:** o botão “Comparar conquistas” na página *Estatísticas*. Amigos e jogos que você deixou de fora da comparação de horas também ficam de fora aqui.
- **Também no Android e no iPhone:** “Comparar conquistas” na página de estatísticas do aplicativo e na página de cada jogo: o ranking, um amigo e cada conquista de um jogo com a data. No PC você decide quais celulares podem ver (`remote_friend_achievements`): como nas horas, todos, os com “Controle”, só os de administrador ou nenhum. No caminho tudo é criptografado, e o celular não guarda nada.

## 🎲 Uma noite de jogos com seus amigos da Steam (3.6.7)

- **O que todos nós podemos jogar hoje à noite?** Marque quem participa, e “Noite de jogos” mostra os jogos multijogador do grupo inteiro: quem tem, quantas horas vocês somam, as análises e o preço. Salve o grupo, e da próxima vez basta um clique.
- **Não só o que todos têm:** com o Remote Play Together, uma cópia basta para todos. Jogos gratuitos e os que faltam só para um de vocês também estão na lista, com o nome e o preço. O programa nunca compra nada.
- **Do jeito da sua noite:** on-line, cooperativo, uns contra os outros, em um sofá ou na rede local; novo para todos ou conhecido por todos; por horas, análises, nome ou preço. Se ainda assim ninguém concordar, o sorteio decide, e a lista vai como texto para o chat de vocês.
- **Nada de adivinhação:** quem esconde os jogos na Steam é citado, mas não contado. A loja é consultada sobre jogos, nunca sobre pessoas. A Steam não diz quantas pessoas cabem em um jogo, então veja a página da loja antes de todos instalarem.
- **No Android e no iPhone:** os mesmos grupos, filtros e sorteio, também na demonstração. No PC você decide quais celulares podem ver (`remote_night`): como nas horas, todos, os com “Controle”, só os de administrador ou nenhum. Os nomes viajam criptografados, e o celular não guarda nada disso.
- Você abre com o botão “Noite de jogos” na página “Estatísticas”. Ele usa sua chave gratuita da Steam Web API. As pessoas e os jogos que você deixou fora da comparação com amigos também ficam fora aqui.

## 🔎 Busca na loja (1.4.9)
Aba principal depois de **📊 Estatísticas**: pesquisa offline em todo o catálogo Steam em cache (~200.000 apps). Filtros por tipo, preço, desconto, conquistas, análises, data de lançamento, plataformas, Steam Deck, tags, categorias, desenvolvedora e publicadora, ou uma linha de busca como `troféus>=5000 preço<=2`. **Ocultar jogos da biblioteca** vem ligado. Predefinições: *5000+ conquistas*, *jogos mais baratos para a contagem de jogos* (jogos pagos de verdade, sem free-to-play, ordenados por preço), *bem avaliados e baratos* e outras; salve as suas. Colunas, ordenação e limite em *Opções de exibição*; exportação CSV. Na primeira vez o catálogo busca os campos extras uma única vez (cerca de 25 minutos em segundo plano).

**Na busca da loja (1.9.0):** duas novas colunas, o tempo para zerar um jogo e *ProtonDB* (quão bem um jogo roda no Linux e no Steam Deck). Ambas podem ser ordenadas, filtradas no formulário e digitadas na linha de busca, por exemplo `deck:verified beat<=10` ou `proton:gold`. O botão *Carregar tempos e ProtonDB* consulta os jogos da busca atual.

- **Pacotes ao lado de Jogos na busca da loja:** todos os bundles e pacotes da Steam (cerca de 49.500) com o número de jogos, quantos são novos para você e o preço por jogo novo. Com buscas prontas como *Mais baratos por jogo* ou *Tudo até 1 €*, filtros e ordenação. O primeiro carregamento leva cerca de dez minutos; depois a lista aparece na hora. (2.1.1)
- **Marcar e juntar:** marque jogos e pacotes nas duas listas, por exemplo todos os de 49 centavos, e *Pôr no carrinho* coloca tudo junto no seu carrinho da Steam. Antes você vê a lista com os preços de hoje. O que você já tem, o que já está no carrinho ou em um pacote marcado fica de fora.
- **O programa nunca paga:** ele só enche o carrinho. A compra é você quem conclui na página da Steam.
- **Nota honesta:** o carregamento de pacotes e preços foi testado com a Steam real. Encher o carrinho de uma conta conectada só foi testado até agora com uma Steam simulada.

- **Catálogo de pacotes:** as opções de cache têm um novo bloco abaixo do catálogo da Steam. *Guardar o catálogo inteiro de pacotes no cache* pergunta à Steam por cada número de pacote que existe e guarda as respostas em `steam_cache.db`: nome, preço, conteúdo e desconto de tudo o que está na loja, além do que a Steam revela sobre pacotes fora da loja. De muitos deles a Steam só diz que existem. (2.1.9)
- **No seu ritmo:** você inicia, pausa e atualiza separadamente de todo o resto. A primeira passagem leva cerca de cinco a seis horas; depois de uma pausa ou de reiniciar, ela continua do mesmo ponto. Fica desligado até você ligar, e você escolhe quanto é carregado.
- **Continua em dia sozinho:** os pacotes citados na lista de mudanças da Steam são consultados de novo em poucos minutos. Além disso, há passagens curtas conforme a regra da tabela de caches e uma completa a cada 30 dias. Atualizar nunca apaga nada.
- **Busca de pacotes incluída:** enquanto o catálogo está ligado, a busca de pacotes usa a lista dele e não carrega mais uma própria.

## 🔎 Busca em cada coluna (0.5.9)
Toda tabela tem uma busca por coluna: texto, `!palavra` (sem), `>20`, `<5`, `5..10`, `a | b` (ou).

## Avisos no Discord, Telegram e mais (2.6.0)

Tudo fica desligado até você ligar, e você usa seus próprios acessos; não há nenhum serviço comum no meio. O Discord e o Telegram podem ler o que é enviado para lá. Endereços e tokens são guardados criptografados e nunca aparecem no registro.

- **Quatro novos lugares para os avisos:** Discord, Telegram, Home Assistant e qualquer webhook seu (n8n, Node-RED, Slack …). Jogos concluídos, paradas, pacotes grátis, eventos da Steam, quedas da internet e o relatório da manhã chegam lá, mesmo sem celular.
- **Cada um usa seus próprios acessos:** não há nenhum serviço comum no meio, e tudo fica desligado até você ligar. Endereços e tokens são guardados criptografados e ocultados no registro.
- **Cada lugar tem suas regras:** quais mensagens, com ou sem nomes de jogos, em silêncio ou não. Horário de silêncio, agrupamento e limite diário valem para todos. O Home Assistant e o seu endereço também podem receber um sinal de vida regular.
- **Teste antes de confiar:** cada lugar tem um botão de teste e diz com clareza o que está errado. O chat do Telegram é encontrado com um clique. Se um serviço travar, os outros e os jogos continuam.

### Discord

1. No Discord: clique com o botão direito no seu canal → Editar canal → Integrações → Webhooks → Novo webhook.
2. Copie a URL do webhook e cole acima.
3. Envie um teste e depois ligue.

### Telegram

1. No Telegram, escreva /newbot para @BotFather, escolha um nome e cole o token acima.
2. Abra seu novo bot, toque em Iniciar e escreva qualquer coisa.
3. Aperte “Encontrar meu chat”, envie um teste e depois ligue.

### Home Assistant

1. No Home Assistant, abra seu perfil → Segurança → crie um token de acesso de longa duração e cole acima. O caminho “webhook” não precisa de token, só do ID do gatilho webhook.
2. Envie um teste e depois ligue.
Como evento (steam_idle_message) ou webhook, suas automações podem reagir a kind, title e text.

### Seu próprio endereço (webhook)

Para tudo o mais que aceite um webhook, como n8n, Node-RED, Slack, Mattermost ou um script seu. Fora da sua rede doméstica, o endereço precisa começar com https.

## 🌐 Uma extensão do navegador mostra nas páginas da Steam como está um jogo aqui (2.7.8)

- **Uma caixa na página do jogo:** na loja, na comunidade e nas cartas você vê horas, meta, conquistas e se o jogo está em execução. Um clique inicia ou para. Se ele está na sua lista grátis, a caixa também diz.
- **Pequenas marcas nas imagens:** na busca, nas listas e na página inicial, cada jogo da sua biblioteca traz suas horas. ▶ = em execução, ✓ = meta alcançada.
- **Preço e menor preço (3.2.3):** na página da loja de um jogo que você ainda não tem, a caixa mostra o preço de hoje, o menor de todos os tempos com a data e a diferença. No menor preço ela fica verde. Para isso é preciso a sua própria chave gratuita do IsThereAnyDeal nas configurações de preços do programa.
- **Sem chave:** a caixa mostra o menor preço que o próprio programa já viu e desde quando ele observa. Ela não afirma que é o menor de todos os tempos.
- **Ajustável:** desligue no programa ou na extensão, mostre também nos seus jogos e escolha a que distância do menor preço a caixa fica verde.
- **Quanto valem as coisas (3.6.4):** na busca do mercado e no seu inventário, uma pequena etiqueta em cada item mostra quanto você receberia depois das taxas e quantos você tem. Os valores vêm do que o programa já sabe, então uma página cheia não custa nenhuma consulta à Steam. “≈” indica um valor aproximado da lista de todo o mercado.
- **O item cuja página está aberta:** preço, quanto você recebe depois das taxas, quantos você tem, a variação em 30 dias e em um ano, a faixa do último ano e as vendas das últimas 24 horas.
- **Seu inventário:** a página do inventário mostra quantos itens você tem e quanto eles rendem depois das taxas.
- **Insígnias:** na página de uma insígnia, um clique busca quanto custam as cartas que faltam para o próximo nível e para o nível máximo. O botão seguinte abre a página de compra da própria Steam com essas cartas.
- **Só olhar:** a extensão nunca compra, vende ou confirma nada; isso você faz na Steam. Cada parte pode ser desligada, e você escolhe qual valor as etiquetas mostram e a partir de qual valor elas aparecem.
- **O ícone no navegador:** mostra quantos jogos estão em execução. Um clique mostra quais são, para um só e inicia ou para o tempo de jogo.
- **Como conseguir:** Configurações → Extensão do navegador → “Configurar a extensão” mostra os três passos. Funciona no Chrome, Edge, Brave, Opera, Vivaldi e Firefox. Ela ainda não está nas lojas dos navegadores, então você a carrega de uma pasta; depois de uma atualização do programa ela se renova sozinha. O Firefox a esquece ao fechar.
- **Privada:** só fala com o programa no mesmo PC, com chave própria. Não vê senhas nem seu login da Steam e não pode desbloquear conquistas. Se quiser, ela só olha.

## 🔤 A fonte que você quiser: 60 incluídas e mais de 1.800 com um clique (3.6.1)

- **Cada parte com sua fonte:** em “Aparência” → “Fontes” você escolhe com que se escrevem o texto, os títulos, as listas e o código. A janela muda na hora, e um clique traz de volta a fonte de sempre.
- **Uma lista que aguenta milhares:** cada nome aparece na própria fonte, mesmo antes de carregar. Busque, filtre por tipo, origem e escrita, e teste sua própria frase em qualquer tamanho.
- **Carregue só o que agradar:** 60 famílias já vêm junto. Mais de 1.800 livres do Google Fonts podem ser carregadas uma a uma com “Carregar”, sempre conferidas e com a licença.
- **Sua própria coleção:** com “Pastas próprias” você mostra ao programa suas pastas de fontes. Elas só são lidas, nada nelas é alterado nem copiado.
- **Sem quadradinhos vazios:** o que uma fonte não sabe escrever, como árabe, hindi ou japonês, outra adequada escreve. Para 19 escritas vêm pequenas fontes Noto, caso o seu sistema não tenha nenhuma.

## 🎲 O dado de fontes: outra fonte a cada poucos minutos, horas, dias, semanas ou meses (3.6.6)

- **Surpresa com hora marcada:** com “Trocar a fonte ao acaso” em “Fontes”, a janela sorteia uma fonte nova a cada 20 minutos, a cada 3 dias ou uma vez por mês, como você quiser. Vem desligado.
- **Suas regras:** você escolhe quais fontes participam (incluídas, favoritas, as deste PC ou todas), quais tipos, e se muda tudo, só os títulos ou cada parte por si. Nenhuma se repete antes de todas terem a vez.
- **Sempre há volta:** “Trazer minha fonte de volta” no aviso, no menu da bandeja ou Ctrl+Shift+F traz sua fonte de volta na hora. Esses botões são sempre escritos na fonte de costume, mesmo que o dado tire hieróglifos.
- **Não atrapalha:** só participam fontes que conseguem escrever o seu idioma, nada é baixado da internet, e uma troca espera enquanto você digita, rola a tela ou responde a uma pergunta. O idling nem percebe.
- **Teste fontes com o seu texto:** em “Fontes”, seu texto de teste pode aparecer em cada linha da lista (“Também na lista”), com amostras prontas para letras e sósias como 0 e O. As melhores ganham uma estrela.
- **Páginas próprias:** as configurações agora terminam com “Fontes” e, abaixo, “Idiomas”. Ali mesmo você baixa e remove idiomas, sem outra janela, e os dialetos terão uma lista própria.
