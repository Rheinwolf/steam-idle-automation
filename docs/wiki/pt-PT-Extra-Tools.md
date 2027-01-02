# Ferramentas extras

Além do idle, o programa traz uma pequena caixa de ferramentas, quase tudo em **⚙ Definições** ou no separador **🎁 Free Packages**.

## 🃏 Cartas colecionáveis (0.7.1)
Deixa em idle os jogos que ainda dão cartas e verifica a sua página de medalhas a cada 20 minutos (`cards_check_minutes`). 4 jogos ao mesmo tempo por predefinição (`cards_parallel`). Precisa do início de sessão de Free Packages.

1.6.1: **Obtenha cartas na sua ordem:** sete ordens (menos cartas restantes, menos jogado, aleatório …) e um aquecimento opcional que primeiro corre muitos jogos lado a lado até que as cartas possam cair.

### Todas as cartas restantes de uma vez, com uma mensagem quando uma chega (3.0.4)

- **Um depois do outro:** o botão “Cartas colecionáveis” ao lado da lista de tempo de jogo passa por todos os jogos que ainda têm cartas. Jogos com menos de 3 horas aquecem primeiro juntos, depois cada um corre sozinho até à última carta, é fechado, e o próximo começa. Com vários jogos ao mesmo tempo, o Steam quase não dá cartas.
- **Vê quando uma carta chega:** cada jogo mostra quantas cartas faltam e mais ou menos quando vem a próxima. Uma lista guarda o que chegou, com nome e hora, e o seu telemóvel recebe uma mensagem: a cada carta, a cada jogo concluído, só no fim ou nunca. A app do telemóvel tem uma página para isso, que também inicia e para.
- **Tempo de jogo e proezas esperam enquanto isso** e depois continuam sozinhos, por isso não somam horas nesse tempo. Se não quer isso, desligue “Pausar Tempo de jogo e Proezas enquanto isso”; as cartas então chegam mais devagar.
- **Os seus próprios números ficam:** se já tinha mudado o número de jogos ou o aquecimento, “Os meus próprios valores” está escolhido. Todos os outros recebem “De uma vez só (recomendado)” em vez de quatro jogos ao mesmo tempo.

### Vigia de cartas (3.3.1)

- Um jogo novo costuma trazer cartas, e ninguém as recolha até alguém premir iniciar. O vigia lê a sua página de medalhas a cada poucas horas e começa a recolha sozinho. Precisa do início de sessão web (sessionid e steamLoginSecure). Se parar manualmente, esses jogos ficam em paz até surgirem mais cartas.
- **Desligado até querer:** escolha de quanto em quanto tempo ele olha, se recolha ou só avisa, contam-se todas as cartas ou só as novas, quantas precisa de haver e se o tempo de jogo em andamento vem primeiro.
- As cartas costumam exigir mais de duas horas de jogo, e com isso o reembolso perde-se. Com a proteção de reembolso ligada, o vigia espera; ao iniciar manualmente entram sempre todos os jogos.
- **Também no Android e no iPhone:** a página das cartas mostra quando o PC olhou, quando vai olhar de novo e o que está a esperar. Todas as definições também estão lá.

## 🛒 Inventário e mercado (1.6.1)
- **Inventário e mercado** (ao lado das cartas colecionáveis): todos os seus itens do Steam com a oferta mais barata, o que recebe depois das taxas do Steam, o valor em gemas e se vender ou transformar em gemas rende mais. As medalhas mostram quais cartas faltam e quanto custam. As suas próprias ofertas são comparadas com a mais barata.
- **Cartas que faltam no bot de trocas:** a lista de medalhas mostra quais cartas que faltam o bot do SteamCardExchange tem em reserva. Ao abrir um conjunto, cada carta que falta mostra o reserva e o preço em créditos. Isso só é mostrado e associado, o programa nunca envia uma proposta de troca. uma única consulta serve para todos os jogos e vale por 6 horas. Só é feita quando pede, sem início de sessão e sem dados da conta. Filtro, limites e consulta automática são ajustáveis (`market_trade_*`). (1.9.1)
- **Só vende depois do seu sim:** fica desligado até permitir. Depois vê a lista exata com os preços e confirma, e o Steam pergunta mais uma vez na própria app do telemóvel. Uma cópia de cada item e todas as cartas brilhantes ficam, itens caros só são oferecidos um de cada vez, há um limite diário, e uma venda cuja resposta se perdeu nunca é repetida.
- **Ajustável:** regra de preço, preço mínimo, pausas, limites e mais (`market_*`, `cards_order`, `cards_warmup_*` em `config.json`). Testado com dados de exemplo, ainda não com uma venda real no Steam.

### Mais para cartas e mercado (1.8.9)
- **Maior ordem de compra:** o inventário mostra quanto alguém pagaria agora por um item. *Vender para ordens de compra* vende de imediato por esse preço, mas só a partir de uma parte da oferta mais barata que define (predefinição 70 %).
- **Preços novos para as suas ofertas:** o programa calcula preços novos pela sua regra e mostra o antigo e o novo lado a lado. Só muda o que confirma. Define quanto um preço pode cair e a partir de que idade e de que diferença ele é alterado.
- **Pacotes de cartas:** um novo separador mostra para quais jogos pode criar pacotes, quantas gemas custam e se vale a pena. Cria e abre ali mesmo, depois de uma pré-visualização e do seu sim. Como nada disso pode ser desfeito, fica desligado até permitir.
- **Testado só com dados de exemplo:** nada disso foi experimentado ainda numa conta Steam real. Comece com um item barato.
- **“Não ligado” mesmo estando:** o Steam emite um início de sessão próprio para as páginas da comunidade. Agora o programa pesquisa esse início de sessão sozinho pela janela de início de sessão; antes ele enviava o da loja, que o Steam recusa ali. A recolha de cartas e a contagem dos itens de promoção no ajudante de eventos tinham a mesma causa. Se o programa ainda não tem uma janela de início de sessão guardada, entre mais uma vez.

### O inventário ganhou uma página própria (1.9.3)
- **Tudo numa lista:** a nova página *Inventário* da janela principal reúne todos os seus inventários do Steam: cartas, fundos, emoticons, pacotes de cartas e os itens dos seus jogos. Com o valor após as taxas do Steam, em lista ou somado por jogo, e com filtros por jogo, tipo, estado e preço.
- **Esvaziar tudo:** *Vender tudo o que é mostrado* oferece o que o seu filtro deixar. Antes vê cada item, a quantidade e quanto recebe após as taxas; sem o seu sim nada é vendido. Dependendo da conta, o Steam pede depois que cada oferta seja confirmada na aplicação de telemóvel. O programa avisa, mas não pode fazer isso por si.
- **Os favoritos ficam:** *Proteger / desproteger* impede que um item seja vendido, transformado em gemas ou aberto. *Nunca vender itens deste jogo* deixa um jogo inteiro de fora. O que passar de um preço definido por si (predefinição 2) só é oferecido um de cada vez.
- **Regras próprias:** preço mínimo, cópias que ficam, tipos, limites diários, pausas, colunas e clique duplo são ajustados na própria página. A janela do mercado mantém as regras dela, mais cautelosas. A lista pode ser guardada como ficheiro CSV.
- **Testado só com dados de exemplo:** nada disso foi experimentado ainda numa conta Steam real. Comece com um item barato.

### O histórico de preços de todo o mercado (2.4.4)
- **“Histórico de preços de todo o mercado” (desligado por predefinição):** carrega quanto cada um dos cerca de 460.000 itens custou desde que existe: primeiro os seus, devagar e sem o seu início de sessão. Leva de seis a sete semanas de execução e cerca de meio gigabyte; o programa calcula os dois antes de começar. Continua depois de cada reinício, pode ser pausado e espera enquanto o seu inventário ou a lista do mercado carrega. Alcance, ordem, período, ritmo e tamanho são ajustáveis.
- **“Com que frequência atualizar”:** os seus itens (todos os dias) e todo o mercado (a cada 7 dias, antes 30) agora têm um intervalo cada, de diário a anual ou só manualmente. Antes de carregar todo o mercado todos os dias, o programa avisa com números: cerca de 14 GB de download por mês.
- **Carregado uma vez, continuado de graça:** depois disso, cada atualização da lista do mercado acrescenta o novo preço. A visão do mercado tem uma coluna de 30 dias, e um gráfico abre sem perguntar de novo ao Steam.

### Trocar cartas repetidas com amigos (2.6.5)
- **“Troca de cartas” no inventário:** o programa compara as suas cartas repetidas com os inventários públicos dos seus amigos e lista trocas uma por uma, sempre do mesmo jogo e tipo. Pode adicionar outras pessoas com o link de troca delas.
- **Ele só olha:** o programa nunca envia, aceita ou confirma uma oferta. Mostra a lista exata e abre a página de troca do Steam no navegador; monta a oferta, envia e confirma. Uma mensagem para o chat fica pronta para copiar.
- **“Trocar cartas” nas definições:** o que cada um pode receber, quantas cópias ficam, cartas brilhantes, medalhas prontas, limite de preço, jogos saltados e a pausa entre dois inventários. Numa janela estreita o inventário agora mostra uma lista em vez de separadores cortados.

### Uma lista de observação com alarme de preço para o mercado do Steam (2.6.1)
- **“Lista de observação” no inventário:** coloque itens com o botão direito, do seu inventário ou de todo o mercado, ou pelo link de uma página do mercado. Para cada um pode escolher um preço desejado mínimo e máximo, uma mudança em percentagem, o período e um intervalo próprio.
- **Ele só avisa:** o alarme nunca compra nem vende nada e consulta o Steam sem o seu início de sessão. Avisa uma vez, fica pronto de novo quando o preço volta e chega ao PC e ao telemóvel. Nas horas de silêncio, espera até elas acabarem.
- **“Alarme de preço” nas definições:** com que frequência verifica, qual preço conta, quantas verificações seguidas são necessárias, lembretes, horas de silêncio e a pausa entre duas perguntas. Se for demasiado para o Steam, ele fica mais lento sozinho.

### O inventário lembra de tudo (2.3.8)
- **Conteúdo e preços ficam:** a página Inventário abre de imediato com o último estado conhecido, mesmo sem internet ou sem início de sessão. Preços antigos ficam cinza em vez de desaparecer. Nada é vendido com base num preço antigo; antes o Steam é consultado de novo.
- **“Histórico de preços”:** o clique direito num item mostra o gráfico com as unidades vendidas; há também uma coluna com a tendência de 30 dias e a exportação em CSV. “Valor ao longo do tempo” mostra quanto o seu inventário valia dia após dia.
- **“Mercado inteiro” (desligado por predefinição):** coloca cerca de 460.000 itens com preço e ofertas na cache e permite pesquisar neles. Pergunta devagar e sem o seu início de sessão, lembra onde parou e pode ser pausado. Todos os limites são ajustáveis.

### Um diário de bordo para o inventário (2.4.0)
- **Cada item tem um histórico (desligado por predefinição):** depois de ligado, cada leitura do inventário anota com data e hora o que é novo, desapareceu, aumentou, diminuiu, ficou mais caro ou mais barato. Se o Steam não entrega o inventário de um jogo, ele não conta como desaparecido. O período anterior não pode ser recuperado.
- **“Histórico”:** uma nova visão lista todas as mudanças; “O que havia num dia” mostra o que tinha em qualquer dia e quanto valia na época. Clique com o botão direito num item e “Quantidade e preço ao longo do tempo” mostra o gráfico, a lista e a exportação em CSV.
- **Pode escolher por quanto tempo:** 3, 7, 14 ou 30 dias, 3 ou 6 meses, 1 ano, tudo ou um número próprio de dias; para todos os itens ou para um só. Um tempo menor pergunta antes de apagar entradas antigas. O inventário pode ser lido sozinho a cada 24 horas, para não faltar nenhum dia.
- **Os gráficos** de preços e valor agora também oferecem 3, 7 e 14 dias e 6 meses.

### Vender o inventário inteiro no seu ritmo (3.2.5)

- **Define o ritmo:** antes de uma venda, a pré-visualização pergunta de quanto em quanto tempo um item é anunciado: a cada 5, 10, 15, 30 ou 60 segundos, ou qualquer número de 2 segundos a 1 hora (predefinição 10). Vê de imediato quanto tudo demora e quando termina.
- **Para o Steam Guard acompanhar:** se quiser, uma pausa maior após certo número de itens, uma espera enquanto houver demasiadas ofertas sem confirmação e a ordem à sua escolha (como na lista, mais caros ou mais baratos primeiro, jogo por jogo). Quem confirma continua a ser o próprio utilizador, na aplicação Steam.
- **Pausar a qualquer momento:** uma barra mostra o que foi anunciado, quando vem o próximo item e quanto falta. Pode pausar, continuar, parar ou mudar o ritmo no meio. O que já foi anunciado continua anunciado.
- **Android e iPhone:** enquanto o PC vende, a página inicial mostra o mesmo com pausa, parar e ritmo. O telemóvel nunca inicia uma venda nem confirma nenhuma.

## 🧩 Comprar cartas que faltam (3.2.7)
Calcula quantas de cada carta ainda faltam até ao nível de medalha escolhido e abre a página do Steam com as quantidades certas. É o utilizador que prime lá o botão; o programa nunca compra nada.

- **A quantidade certa de cada carta:** uma medalha de nível 5 pede cinco de cada. Com 5 de 10 cartas, são cinco de cada uma que falta e quatro de cada uma que já tem. As repetidas e os níveis que a sua medalha já tem são descontados.
- **Um set ou vários de uma vez:** escolha os sets à mão ou aceite a sugestão, por exemplo só sets começados, só jogos com certo número de horas, só alguns sets ou só até um orçamento. Sets com uma carta muito cara podem ficar de fora.
- No Steam, verifique os preços e prima o botão lá. O Steam cria ordens de compra e precisa de saldo suficiente na sua Carteira Steam. As cartas compradas não podem ser vendidas nem trocadas por uma semana. Ordens de compra ainda abertas não são contadas aqui.
- **Onde fica:** o botão “Comprar cartas que faltam” no inventário, entre as ferramentas gratuitas e na janela *Inventário, medalhas e mercado*. “Para o carrinho no Steam” abre a página do Steam já preenchida; se não couber tudo numa página, elas vêm uma após a outra.
- **Também no Android e no iPhone:** “Comprar cartas que faltam” nas estatísticas e na página das cartas. O PC faz as contas, o telemóvel abre a página do Steam no navegador, onde precisa de estar ligado.
- **Todos, não só os dez primeiros:** o PC lê agora pouco a pouco os preços de todos os conjuntos adequados, com o telemóvel aberto ou não. Pergunta devagar o suficiente para a Steam, por isso uma lista longa demora algumas horas. Depois de reiniciar, continua onde parou. (3.9.8)
- **Um preço antigo continua visível, com a data:** antes desaparecia ao fim de seis horas e voltava a ser «preço desconhecido». O carrinho continua a nunca ser preenchido com preços antigos: antes disso, o PC volta a perguntar à Steam. (3.9.8)
- **Vê até onde chegou:** o PC e o telemóvel mostram, por exemplo, «120 de 507» e dizem porque é que ainda falta um preço. (3.9.8)
- **Primeiro, terminar o que foi começado:** a lista mostra agora apenas o que falta à próxima medalha de cada conjunto, por isso 22 cartas por conjunto passam a uma mão-cheia. A conta até ao nível de medalha escolhido fica a um toque. (4.0.1)
- **Ordenar à sua maneira:** menos cartas em falta, mais baratos, mais jogados ou por nome, agora também no telemóvel. (4.0.1)
- **O que isso rende:** a página diz quantas medalhas, e mais ou menos quanto dinheiro, exige o próximo nível do Steam, e quantos XP dão juntos todos os conjuntos abertos. Os conjuntos completos e as cartas que ainda podem cair de graça são contados à parte. (4.0.1)

## 🏅 O seu nível Steam e o caminho mais barato para subir (3.3.5)

- **Onde está:** a janela “Nível Steam” no separador Free Packages mostra o seu nível, os seus XP e quantos faltam. Também diz de onde vêm os seus XP e o que um nível mais alto traz: mais espaço na lista de amigos, uma nova montra a cada dez níveis e pacotes de cartas com mais frequência.
- **O caminho mais barato:** escolha o próximo nível, a próxima dezena ou um nível seu. O programa escolhe as medalhas cujas cartas que faltam custam menos, começa pelas que pode criar de graça com as cartas que já tem e soma o preço.
- **As suas regras:** um limite de preço por nível de medalha e outro para tudo junto, até onde uma medalha pode ir, com ou sem cartas brilhantes. Jogos que ainda dão cartas para si ficam de fora, a não ser que queira incluí-los.
- **Nada é comprado sozinho:** a página do Steam abre com as cartas que faltam, e é quem prime o botão. Antes da próxima compra esse conjunto é lido de novo, para nada ser comprado duas vezes.
- **Também no Android e no iPhone:** a página “Nível Steam” na biblioteca mostra nível, meta e lista. Telemóveis que podem controlar o PC podem fazer com que ele pergunte de novo ao Steam e procure conjuntos mais baratos. No PC pode escolher quais telemóveis veem a página.
- É preciso ter a sua chave da Steam Web API e um perfil público, e para o caminho com cartas o seu início de sessão no site do Steam. Se quiser, o programa verifica regularmente e avisa a cada novo nível; vem desligado.
- **Basta de lista vazia sem uma palavra (3.7.5):** se o caminho até ao próximo nível não oferece nada, a aplicação para computador e a aplicação para telemóvel agora dizem porquê e o que ajuda, por exemplo porque as suas medalhas estão completas ou porque há jogos que ainda soltam cartas grátis. Se o Steam refizer a página de novo, eles também avisam.

## 🩺 A verificação do Steam percebe quando o Steam muda algo (3.3.7)

- **O que ela faz:** às vezes o Steam refaz as suas páginas sem avisar, e então uma lista deste programa fica vazia. A janela “Verificação do Steam” no separador Free Packages faz ao Steam as 26 perguntas que o programa também costuma fazer e mostra em cada uma se a resposta é a esperada e o que depende dela.
- **Ela diz o que está errado de verdade:** o Steam mudou algo, o seu início de sessão expirou, a sua chave Web API não é aceite, o seu perfil está privado ou o Steam está indisponível por um momento? Cada linha tem uma explicação simples e o que pode fazer.
- **Um relatório para copiar:** um botão copia o resultado como texto, para que uma correção comece no lugar certo. Não contém chave, nome de conta nem nada das suas respostas.
- **Sozinha, se quiser:** o programa verifica regularmente e avisa quando o Steam responde diferente, e de novo quando volta a funcionar. Só avisa se uma segunda verificação encontrar a mesma coisa; um soluço rápido fica em silêncio. Vem desligado.
- **Também no Android e no iPhone:** a página “Verificação do Steam” na biblioteca mostra cada linha, com o que precisa de atenção primeiro. Telemóveis que podem controlar o PC podem iniciar uma verificação. No PC pode escolher quais telemóveis veem a página.
- Ela só lê: nada é comprado, vendido ou alterado. Perguntas que precisam da sua chave ou do seu início de sessão ficam de fora quando eles faltam, e pode desmarcar cada uma.

## 💖 Lista de desejos e alarme de ofertas (0.7.5)
*Lista de desejos …* no separador Free Packages: a sua lista com preços de hoje, descontos e fim da promoção. O **alarme de ofertas** verifica a cada N horas (`wishlist_check_hours`) e escreve uma linha no registo quando um jogo chega ao seu desconto mínimo (`wishlist_min_discount`, predefinição 50 %) ou preço máximo (`wishlist_max_price`). Cada preço é avisado uma vez.

### Preços desejados para a sua lista de desejos (3.3.3)

- **Diga quanto pode custar:** cada jogo da sua lista de desejos pode ter um preço próprio, um desconto mínimo ou “só no menor preço”. Quando isso acontece, fica a saber. Os outros jogos continuam as suas regras gerais, e dá para silenciar jogos específicos.
- **Está barato mesmo?** A lista mostra o menor preço ao lado do preço de hoje. Com a sua própria chave gratuita do IsThereAnyDeal, é o menor preço que o Steam já teve; sem ela, o programa usa os preços que ele mesmo viu.
- **Avisado uma vez, e a tempo:** uma mensagem no PC, no telemóvel e, se quiser, no Discord e afins, uma única vez por oferta. Se quiser, também vem um lembrete algumas horas antes do fim. Até agora havia só uma linha no registo. O programa nunca compra nada.
- **Também no Android e no iPhone:** a página “Lista de desejos e alerta de ofertas” na biblioteca mostra preços, menores preços e o fim das ofertas, com pesquisa e filtros. Telemóveis que podem controlar o PC podem definir preços desejados ali. No PC pode escolher quais telemóveis veem a lista, e o telemóvel não guarda nada.

## 📅 Calendário de lançamentos (2.8.1)
Mostra quando saem os jogos da sua lista de desejos do Steam e avisa antes. De alguns jogos o Steam informa o dia exato, de outros só o mês, o trimestre ou o ano; esses ficam abaixo do mês, porque o calendário nunca inventa um dia. Não é preciso iniciar sessão, mas a lista deve ser pública ou deve haver uma chave Web API.

- **A sua lista de desejos como calendário:** *Pacotes grátis → Calendário de lançamentos* mostra cada jogo com a imagem no dia em que ele sai, mês a mês ou como lista com contagem decrescente. Um clique abre a página da loja.
- **Avisa a tempo:** recebe uma mensagem na véspera, quando um jogo saiu, quando uma data é anunciada e quando ela muda. No PC, no telemóvel e, se quiser, no Discord e afins. Jogos específicos podem ser silenciados.
- **Nunca inventa um dia:** se o Steam só informa mês, trimestre ou ano, o jogo fica abaixo do mês e não numa data inventada.
- **Para levar:** todos os dias exatos podem ser guardados como ficheiro de calendário para Google Agenda, Outlook ou telemóvel. Não é preciso entrar na conta, mas a lista precisa de ser pública ou ter uma chave Web API informada.

## 📰 Novidades dos seus jogos (3.2.4)
Notas de atualização e novidades dos criadores dos seus jogos, como o Steam as publica. Não é preciso início de sessão nem chave. O Steam é consultado jogo por jogo: muitas vezes sobre o que joga, raramente sobre o resto.

- **Uma lista para todos os seus jogos:** o botão “Novidades dos seus jogos” na página *Estatísticas* mostra as notas de atualização e os anúncios dos jogos que tem, os mais novos primeiro. Só notas de atualização, só não lidos, só jogos com estrela ou com pesquisa. O texto é lido diretamente na app, no seu idioma quando os criadores o traduziram. Um clique direito num jogo em andamento abre as novidades dele.
- **Avisa se quiser:** dê uma estrela aos seus jogos favoritos e receba uma mensagem quando surgir algo novo, no PC, no telemóvel e, se quiser, no Discord e similares. Várias publicações são reunidas numa só mensagem.
- **Leve para o Steam:** sem início de sessão e sem chave. A app pergunta jogo por jogo, no máximo 240 vezes por hora: com frequência para o que joga, raramente para o resto. Com uma biblioteca grande, leva um ou dois dias até cada jogo ser consultado uma vez. Dá para ajustar a frequência e os jogos.
- **Android e iPhone:** a mesma lista abre na página *Biblioteca* da app, e cada página de jogo leva às novidades dele. O que lê num aparelho fica lido em todos.

## 🔑 Ativar chaves (0.7.4)
Cole várias chaves Steam de uma vez; o programa ativa uma por uma respeitando o limite do Steam. A lista de resultados (`keys_redeemed.json`) guarda as chaves só **mascaradas**.

## 💾 Saves (0.7.8)
Lista cada jogo com saves na Steam Cloud neste PC. Faça backup de jogos escolhidos ou de todos em ZIP, mantenha os N mais recentes por jogo (`savegame_keep`) e restaure qualquer backup. Antes de cada restauração os ficheiros atuais são guardados primeiro. Para levar a outro PC: copie a pasta de backups, escolha-a lá e restaure.

**Saves fora do Steam Cloud (1.3.9):** com o banco Ludusavi (manifesto aberto, transferido a pedido, em cache, atualizado semanalmente por ETag) a janela também encontra saves em AppData, Documentos, pasta do jogo e registo. Cada local é guardado de forma portátil (`<winAppData>/…`). Opções: jogos, locais, outros sistemas, Proton, registo, travões de segurança – visão básica mais "Avançado". Licença: Ludusavi Manifest MIT, dados PCGamingWiki CC BY-NC-SA 3.0.

**Editor de saves (1.4.1):** *✏ Editar save…* abre os ficheiros de save do jogo escolhido e altera valores isolados: JSON, INI/CFG, XML, plist, SQLite, PlayerPrefs do Unity no registo e saves gzip/zlib no próprio formato, o resto em hexadecimal (pesquisa de números e texto, alterar bytes). Só os valores alterados são gravados, o resto fica byte a byte. Antes de cada gravação o ficheiro é copiado para `savegames/editor/<AppID>/` (*Desfazer* trá-lo de volta); se o jogo mudou o ficheiro nesse meio-tempo, nada é gravado. Feche o jogo antes. 22 opções (`save_editor_*`).

**Novo separador principal *💾 Saves* (1.4.7):** cada jogo da biblioteca numa lista, ao lado dos saves encontrados neste PC (pastas do Steam Cloud e locais do Ludusavi): origem, ficheiros, tamanho, última alteração e backups já feitos. Procure por nome ou AppID, mostre todos os jogos, só os com save ou só os sem, e ordene por nome, última alteração, tamanho ou AppID – independente do que estiver em idle. *✏ Editar save…*, *💾 Fazer backup agora*, *📂 Abrir pasta* e *Mostrar locais* valem para o jogo escolhido; *📄 Abrir qualquer ficheiro…* abre um save que a pesquisa não encontrou. Antes o editor ficava a quatro cliques em *Definições → Extras → Saves*. *✏ Editar save…* abre o editor desse jogo de imediato, *🗂 Saves …* abre a janela de backup com o jogo já selecionado. procurar automaticamente ao abrir o separador, listar também saves de jogos fora da biblioteca, mostrar backups e o que o clique duplo faz (editar, locais, pasta, backup). Guardadas em `config.json` (`savetab_*`).

**Jogos guardados em texto claro, menu de batotas e mods (1.5.7):**
- **Dinheiro em vez de códigos estranhos:** dinheiro, experiência, cookies ou orbes aparecem como valores simples, com botões rápidos (+1.000.000, ×10, Máx.) e batotas prontas como “reparar tudo” ou “todas as habilidades”. Primeiros jogos: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Batotas e texto claro:** este novo botão no separador de jogos guardados também mostra os códigos, comandos de consola e opções de arranque dos próprios jogos (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, 20 jogos ao todo) e coloca um jogo guardado concluído no lugar (Tomb Raider 2013, Just Cause 2).
- **Mods do próprio repositório no GitHub:** instalados, atualizados e removidos com um clique, primeiro o Buckshot Mod Menu. Um instalador só é iniciado se a soma de verificação for igual à do GitHub.
- **Só offline:** jogos online ou com anti-cheat continuam bloqueados. Cada jogo guardado é copiado antes de uma mudança e lido de novo depois. Os valores dos camiões foram verificados com jogos guardados reais, mas ainda não com o jogo em execução. Opções: `cheats_*` em `config.json`, incluindo descrições de jogos próprias.

**Saves de jogos que não são do Steam, registo mais seguro (2.5.5):**
- **Jogos que não são do Steam:** O separador de saves agora também encontra os de jogos que o próprio utilizador adicionou ao Steam e os de jogos nas pastas que indicar. Procura-os na base de dados Ludusavi (cerca de 2.700 jogos que não estão no Steam, além dos que também existem noutros lugares).
- **Jogos próprios:** Para tudo que nenhuma lista conhece, escreva um nome e escolha as pastas ou ficheiros. Backup e restauração funcionam como em qualquer outro jogo. Unidades inteiras e pastas como Documentos são recusadas.
- **Registo restaurado em segurança:** Antes de restaurar, as chaves atuais do registo agora também são guardadas, e a pergunta mostra as chaves. Só são gravadas as chaves que a base de dados atribui a este jogo; todo o resto de um backup fica de fora. Se uma parte do backup estiver danificada, nada é alterado.
- **Sem valores pela metade:** Jogos em Unity guardam alguns números num formato incomum que os backups cortavam ao meio. Agora eles são mantidos byte a byte. Novas opções: chaves de todos os utilizadores, manter valores mais novos ou restaurar exatamente, limite de tamanho. Os saves no registo de jogos executados pelo Proton no Linux ainda não estão incluídos.

### Os jogos guardados fazem backup sozinhos (3.3.4)

- **Jogou, parou, está guardado:** quando para de jogar, o programa copia os jogos guardados. Antes ele compara com o último backup, para não copiar nada duas vezes se nada mudou.
- **Ele mesmo arruma:** ficam cinco backups automáticos por jogo, ou quantos quiser. Também dá para definir uma idade máxima e um limite de espaço. O mais recente sempre fica, e os backups feitos à mão nunca são apagados por isso.
- **As suas regras:** todos os jogos, só alguns ou todos menos alguns. Se quiser, ele também faz backup ao iniciar um jogo ou a cada poucos minutos enquanto joga. O botão “Fazer backup do que mudou” faz isso de imediato para todos os jogos. O aviso vem só quando algo corre mal, depois de cada backup ou nunca.
- **Também no Android e no iPhone:** a página “Saves” na biblioteca mostra quais jogos têm backups, de quando são e o tamanho. Telemóveis que podem controlar o PC podem iniciar um backup ali. Nenhum ficheiro vai para o telemóvel, e a restauração é feita só no PC.
- Funciona enquanto o programa está aberto, com jogos iniciados pelo Steam. No Mac, o Steam não informa qual jogo está aberto, por isso lá só o botão funciona. Vem desligado; liga nas definições.

## 💽 Espaço em disco e instalações (0.7.6)
Cada pasta de biblioteca Steam com espaço livre, cada jogo instalado por tamanho e última vez jogado, *Abrir pasta*, *Desinstalar no Steam*. **Sobras** (cache de shaders, ficheiros do workshop, downloads abandonados de jogos que já não existem) vão só para a **Reciclagem** – nunca apagadas de vez, nunca uma pasta de jogo.

### Quais jogos podem sair quando um disco está cheio (3.4.0)

- **Deixar a correr não é jogar:** o Steam escreve “jogado pela última vez: hoje” em cada jogo que ficou a correr. O programa desconta antes o próprio tempo, e vê o que realmente não toca há anos.
- **Só o necessário:** diz quantos GB devem ficar livres. O programa marca apenas os jogos que bastam, primeiro os grandes que não joga há muito tempo, e antes conta o que o Steam esqueceu de apagar.
- **Quem desinstala é o Steam:** pode escolher, o Steam pergunta de novo a cada jogo. A lista mostra quais jogos têm backup dos saves, e um botão cria antes os que faltam. Um jogo não precisa de estar instalado para ficar a correr.
- **As suas regras:** avisar abaixo de um número de GB ou de uma parte do disco; primeiro os maiores, os mais esquecidos ou os menos jogados; os recentes, novos ou muito jogados ficam; jogos e discos podem ser excluídos de vez.
- **Também no Android e no iPhone:** a página “Libertar espaço” na biblioteca mostra cada disco e a mesma lista. Telemóveis que podem controlar o PC podem proteger um jogo. Nada pode ser desinstalado pelo telemóvel.
- A lista fica na janela “Instalação e espaço em disco”, separador “Libertar espaço”. O aviso de disco quase cheio fica desligado até ligar em “Libertar espaço em discos cheios” nas definições. Só dá para descontar o tempo que este programa anotou.

## 🗂 Organizar coleções (0.8.0, opcional)
Cria coleções extras no Steam por regras que marca: género, faixas de tempo de jogo, instalados, licenças grátis, proezas 100 %. **Por predefinição nada acontece.** As suas coleções nunca são tocadas – o programa só grava coleções com o próprio prefixo (`SIA · `). O Steam precisa de estar fechado; antes é feito um backup, *Restaurar backup* desfaz.

### Coleções que se enchem sozinhas por regras (1.5.3)
- **“Todas as demos”, “todos com 100 % das proezas”, “tudo com 90 % ou mais de aprovação”:** em *🏷 Organizar coleções*, cada regra mantém uma coleção do Steam cheia – ou uma por género, tag principal, avaliação, tipo, ano de lançamento ou produtora.
- **Modelos e editor de regras:** 16 regras prontas em *De um modelo* ou as suas próprias com 28 condições (tipo, género, tags, avaliação, proezas, tempo de jogo, preço, Steam Deck, coleções próprias …), ligadas por “todas” ou “pelo menos uma”. Tamanho mínimo, “só os 20 melhores” e exceções ficam em *Avançado*; o número de jogos que combinam aparece em direto.
- **Nada sem pré-visualização e backup:** a pré-visualização mostra cada jogo que entra (＋) ou sai (−), só as coleções alteradas são gravadas e o backup é comparado antes com o original. Enquanto faltarem dados da loja, a gravação fica bloqueada. As suas próprias coleções nunca são tocadas.
- **Nas regras de coleções (1.9.0):** o tempo para terminar, a parte já jogada, os dias desde a última partida e ProtonDB são novas condições, então “verificado na Steam Deck e menos de 10 horas” é uma única regra. Entre os novos modelos estão *Dominados* (100 % das proezas e mais tempo jogado do que leva a terminar) e *Abandonados* (começado, não terminado e parado há meses). o ProtonDB é consultado um jogo de cada vez e só para jogos que cumprem todas as outras condições. As respostas ficam guardadas. Enquanto faltar uma nota, a gravação das coleções fica bloqueada, para que nenhum jogo saia por engano. Os tempos vêm do IGDB com a sua própria chave gratuita ou dos tempos que escreveu.

## 🧹 Sobras do Steam
Remove pastas `shadercache` vazias e chaves de registo órfãs de jogos desinstalados (ligado por predefinição, `cleanup_steam_leftovers`). Botões *Limpar sobras do Steam* e *Reiniciar Steam*.

## 👥 Contas Steam (1.5.9)
- **Um clique em vez de entrar de novo:** *Definições → Contas Steam* mostra as contas que o Steam já lembra neste PC. O programa para o que está a correr, fecha o Steam, define a outra conta e abre o Steam de novo. Palavras-passe nunca são lidas, pedidas nem guardadas.
- **Cada conta guarda o que é dela:** jogos concluídos, histórico dos Free Packages, definições de tempo de jogo e proezas, exclusões, chave Web API e início de sessão da loja pertencem a uma conta e voltam com ela. Pode escolher o que fica separado. Se um programa troca de conta, o outro acompanha.
- **Nada se perde:** as duas definições do Steam são guardadas antes de cada troca e restauradas se algo falhar, uma troca interrompida por uma falha é concluída no próximo início, e depois o programa verifica quem realmente entrou.
- **Depois da troca**, nada começa por predefinição; se quiser, o que corria antes ou o que correu por último nessa conta. Em *Avançado*: tempos de espera, número de backups, modo offline, abrir o Steam minimizado, mostrar nomes de início de sessão (`account_*` no `config.json`).
- Adicionar uma conta: no Steam, escolha “Trocar de conta” (não “Sair”), entre uma vez e marque “Lembrar de mim”.

## 🎪 Eventos do Steam (1.6.2)
- **O que está a deslizar e o que falta:** *Definições → Eventos do Steam* mostra a promoção atual do Steam, quantos dos itens grátis já tem, o que foi feito hoje e as datas das próximas promoções, festivais e do Next Fest.
- **Primeiro, só um lembrete:** por predefinição o programa apenas avisa, neste PC e no telemóvel, e cada mensagem chega uma vez. Se permitir, ele percorre todos os dias a sua lista de descoberta, mas só enquanto a promoção der algo por isso e com uma pausa depois de cada jogo. Também obtém o autocolante grátis do dia, se houver.
- **Nunca dinheiro, pontos ou votos:** nada é comprado, nenhum ponto é gasto e o seu voto no Steam Awards continua a ser seu. Os jogos da lista passam a contar como vistos. Se o Steam mudar algo, o programa avisa e para, em vez de adivinhar.
- **Muitas opções** em *Avançado*: qual lista, quantas por dia, pausa, horário, quais mensagens, quantos dias antes (`event_*` no `config.json`). Os dois programas dividem o progresso, nada é feito duas vezes. Testado com um Steam simulado; os passos com início de sessão ainda não correram numa conta real.
- O telemóvel precisa da app 1.6.2 e mostra a mensagem no idioma do programa do PC. O ajudante funciona nas janelas dos dois programas, não no modo servidor.

## 📸 Capturas de ecrã e ficheiros da Workshop numa só janela (1.6.3)
- **Todas as capturas deste PC:** organizadas por jogo, com pré-visualização, pesquisa, filtros e tamanho. Os nomes dos jogos vêm do seu PC, por isso também funciona offline.
- **Eliminar com rede de segurança:** o Steam precisa de estar fechado, o programa pergunta antes e cada imagem vai para um backup ZIP. Um clique traz tudo de volta, incluindo o registo na lista do Steam.
- **Exportar e adicionar:** guarde imagens como ZIP ou pasta com nomes legíveis, ou coloque as suas próprias imagens PNG e JPG na lista de capturas do Steam. O programa não envia nem publica nada, isso faz no Steam.
- **Workshop:** cada item transferido com nome, tamanho e estado: atualizado, versão mais recente pendente, ausente, removido da Workshop. Restos de jogos que já não estão instalados vão para a Reciclagem depois de uma pergunta.
- **Opções:** `shots_*` e `workshop_*` em `config.json`. Por enquanto testado só com pastas do Steam inventadas, não com uma real.

### As capturas de ecrã vão sozinhas para a sua própria pasta (3.3.8)

- **Prima F12, continue a jogar, encontre depois:** o Steam esconde as capturas em pastas que só têm números como nome. Quando para de jogar, o programa põe uma cópia de cada nova captura na sua pasta, com um nome legível como “Half-Life 2 2026-12-28 21-04-10.jpg” e uma pasta por jogo.
- **De brinde, um backup na sua nuvem:** escolha uma pasta sincronizada pelo Proton Drive, OneDrive ou outro serviço, e as imagens chegam lá também. O programa em si não envia nada.
- **Os seus originais ficam como estão:** a pasta do Steam é apenas lida, e na sua pasta nada é apagado ou substituído. Uma imagem que já está lá não é copiada duas vezes, e uma cópia que deita fora não volta.
- **As suas regras:** todos os jogos, só alguns ou todos menos alguns; organizadas por jogo, ano ou mês; também as imagens que já tem ou só as novas. O programa deixa espaço livre na unidade, 1000 MB se não escolher outro valor, e só avisa quando algo corre mal.
- **Também no Android e no iPhone:** a página “Capturas de ecrã” na biblioteca mostra quantas imagens cada jogo tem e quantas estão copiadas. Telemóveis que podem controlar o PC podem mandar copiar as novas. As miniaturas no telemóvel ficam desligadas até permitir no PC, porque capturas podem mostrar conversas ou nomes.
- Funciona enquanto o programa está aberto e fica desligado até ligar, em “Copiar capturas automaticamente” nas definições ou na janela “Capturas e Workshop”. Imagens de jogos ocultos ficam de fora, a não ser que queira.

## 🖼️ Imagens de toda a loja Steam com antecedência (1.7.4)
- **A loja inteira no seu disco:** uma opção nas definições carrega as imagens de todas as páginas da loja Steam num único ficheiro. A pesquisa da loja e os Free Packages mostram então as imagens de imediato, mesmo sem internet. Desligado de fábrica.
- **Sabe o tamanho antes de começar:** o programa carrega algumas imagens reais e diz quanto espaço e tempo o resto precisa. Medido em dezembro de 2026 para a loja inteira: cerca de 12 GB em tamanho normal, 3 GB pequeno, 25 GB grande, várias horas em segundo plano.
- **Pode escolher:** a loja inteira, só a sua biblioteca ou só a sua lista de desejos; jogos, DLCs, demos e mais; tamanho da imagem, pasta, limite em GB, velocidade e horário (`spic_*`). Faz uma pausa enquanto joga.
- **Parar e continuar:** pause quando quiser, depois de reiniciar continua de onde parou. Os dois programas partilham o ficheiro e nunca carregam a mesma imagem duas vezes. Antes de apagar, sempre pergunta.
- **Mais memória para imagens:** 256 MB em vez de 64, até 8 GB (`qt_pic_memory_mb`).

## 🗃️ Retrospetiva do ano (1.9.8)
- **A ficha de funcionário do seu PC:** o botão *Retrospetiva do ano* na página de estatísticas abre uma pasta com cinco páginas: Ponto, Turnos, Tarefas, Méritos, Referência. Cada página pode ser guardada como imagem.
- **Só o que está comprovado:** ela conta as sessões registadas e os horários de desbloqueio do Steam, não estima nada e diz a partir de que dia há dados. No primeiro início, lê sessões mais antigas do próprio registo do programa. Com várias contas Steam, ela salta isso, porque o registo não diz de quem era a sessão.
- **Os dois programas anotam:** qual jogo correu e quando, e quando um pacote gratuito foi resgatado, agora fica guardado para sempre num pequeno ficheiro por ano na pasta de dados (`play_history_2026.json`). Permanece no seu computador.
- **Seis opções:** por exemplo, o número de jogos na lista, ocultar os nomes dos jogos ou frases sóbrias em vez da piscadela.

**Steam Replay (2.6.8)**

- **Uma sexta página, “Steam Replay”:** a retrospetiva do ano mostra também o que o próprio Steam contou: horas, jogos, proezas, dias seguidos, horas por mês e os jogos mais jogados, ao lado do que a app registou.
- **Nada estimado:** o Steam conta de 1º de janeiro a 14 de dezembro em todos os seus dispositivos, a app só o que ela iniciou neste PC. A página diz isso. Se o Steam não der números, ela explica porquê, e um botão abre o Replay na página do Steam.
- **Nota sincera:** a leitura foi testada com Replays públicos reais. Um Replay privado precisa do seu início de sessão no Steam ou da sua chave Web API; isso só foi testado com um Steam simulado até agora.

## 🏆 Uma estante com as suas proezas mais raras (3.4.3)

- **As mais raras primeiro:** o Steam só mostra jogo por jogo o quanto uma proeza é rara. “Estante de troféus” reúne as proezas desbloqueadas de toda a sua biblioteca numa lista, com a parte de jogadores que tem cada uma.
- **Pontos:** quanto mais rara, mais: 1 ponto pelo que todos têm, 100 pontos com 1 %, 1000 pontos com 0,1 % ou menos. Também vê quantas tem até 1 %, 5 %, 10 %, 25 % e 100 %.
- **Três listas:** as proezas, os jogos com os seus pontos e a sua proeza mais rara, e o que chegou por último. Pode pesquisar nelas e guardá-las como tabela CSV.
- **Sem a ajuda deste programa, se quiser:** a opção “Só jogos sem ajuda deste programa” deixa de fora cada jogo em que o modo de proezas correu. O que sobra conquistou de verdade.
- **Um aviso para uma proeza rara, se quiser:** pode escolher a partir de qual percentagem, e se para todos os jogos ou só para os sem ajuda. Fica desligado até ligar.
- **Também no Android e no iPhone:** a página “Estante de troféus” na biblioteca mostra as mesmas listas e a opção. O telemóvel não guarda nada disso.
- Ela abre com o botão “Estante de troféus” na página “Estatísticas”. Precisa da sua chave Web API, e os “detalhes dos jogos” devem estar públicos no Steam. Uma biblioteca grande é consultada aos poucos, com pausas; depois só os jogos com proezas novas. Dá para deixar de fora jogos individuais e os que têm milhares de proezas.

## 📚 Dar conta da pilha da vergonha (3.4.4)

- **O que ainda espera:** “Pilha da vergonha” separa toda a sua biblioteca nestes grupos: Nunca tocado, Jogando, Largado, Terminado, Dominado, Abandonado, Sem fim.
- **Só conta o que jogou de verdade:** o idling é descontado, e proezas desbloqueadas por este programa não contam. Um jogo com 100 % que ninguém nunca jogou continua na pilha.
- **O que terminar em seguida:** os jogos na ordem que escolher, cada um com o tempo que falta. Também vê quantas horas a pilha inteira pede e quando ela desaparece no seu ritmo.
- **A sua palavra vale:** pode definir à mão o estado e a duração de um jogo, deixar jogos de fora e guardar as listas como tabela CSV.
- **Mensagens só se quiser:** quando terminar um jogo, e uma vez por semana ou mês como vai a pilha. As duas ficam desligadas até ligar.
- **Também no Android e no iPhone:** a página “Pilha da vergonha” na biblioteca mostra as mesmas listas. Um telemóvel que pode controlar também pode definir o estado de um jogo. O telemóvel não guarda nada disso.
- Abre com o botão “Pilha da vergonha” na página “Estatísticas”. Nada é perguntado ao Steam. As durações vêm do IGDB com a sua própria chave gratuita, ou de si; sem elas ainda vê o que nunca tocou.

## 📥 Os downloads do Steam num relance (3.4.6)

- **O que está a transferir, o que espera e porquê:** “Downloads do Steam” mostra cada jogo que não está em dia com o andamento, a velocidade e o tempo que falta, e mantém uma lista do que terminou.
- **O idle já não bloqueia as suas atualizações:** se não permitir no Steam, ele não transfere enquanto um jogo está a correr, e para o Steam um jogo em idle está a correr. Com “O idle dá lugar aos downloads”, tempo de jogo, proezas e cartas pausam até tudo estar transferido e depois continuam sozinhos. Fica desligado até ligar; o botão “Dar lugar agora” faz isso uma vez.
- **O PC fica acordado para isso:** ele não dorme antes de o Steam terminar. O que acontece depois pode decidir em “Suspensão do PC”; se quiser, só os downloads também podem desligá-lo.
- **Mensagens só se quiser:** para cada jogo terminado ou uma vez quando tudo estiver lá, e quando o Steam retém um download.
- **No Android e no iPhone também:** a página “Downloads do Steam” na biblioteca mostra o mesmo. Um telemóvel que pode controlar pode fazer o idle dar lugar ou continuar. O telemóvel não guarda nada disso.
- Abre com o botão “Downloads do Steam” na página “Estatísticas”. Os ficheiros do Steam são só lidos, as definições dele nunca são alteradas, e nada é perguntado ao Steam pela internet. O quão de perto ele acompanha depende de quantas vezes o Steam grava esses ficheiros.

## 🪦 Ver quais dos seus jogos já não dá para comprar (3.4.7)

- **O que desapareceu da loja:** “Fora de venda” lista os jogos da sua biblioteca que o Steam já não vende, em três grupos: Já não é vendido, Página desapareceu, Não no seu país. Continuam os seus e pode seguir a jogar.
- **Desde quando:** o Steam não diz quando um jogo desapareceu. Por isso o programa olha sozinho uma vez por dia e anota o dia. Para o que já tinha desaparecido antes da primeira consulta, a lista diz “antes” desse dia.
- **Sem alarme falso:** um jogo só conta se ainda faltar numa segunda consulta 12 horas depois. Se a loja afirmar que a maioria dos seus jogos desapareceu de uma vez, nada é anotado.
- **Mensagens só se quiser:** quando um jogo desaparece, ou também quando um volta. A sua lista de desejos também pode ser observada, porque o que desaparece de lá já não pode ser comprado no Steam. As duas coisas ficam desligadas até ligar.
- **Também no Android e no iPhone:** a página “Fora de venda” na biblioteca mostra a mesma lista. O telemóvel não guarda nada disso.
- Abre com o botão “Fora de venda” na página “Estatísticas”. Custa uma pergunta ao Steam a cada 200 jogos, sem chave e sem início de sessão. Demos, versões de teste e ferramentas ficam de fora, a menos que queira vê-las. A lista pode ser guardada como tabela CSV.

## 🧩 Ver quais DLCs faltam nos seus jogos e quanto custam (3.4.9)

- **O que falta:** “DLCs dos seus jogos” lista os DLCs dos seus jogos que não estão na sua conta, com o preço de hoje, o desconto e o dia em que a promoção acaba. Pode alternar entre: Todos os que faltam, Em promoção, Grátis, Novos, Jogos.
- **Quão completo está cada jogo:** nos jogos vê quantos DLCs já tem e quanto custam juntos os que faltam, hoje e sem descontos.
- **Nada de adivinhar:** o que é seu está na lista de licenças do Steam neste PC. Se ela faltar, a página avisa em vez de marcar tudo como em falta.
- **Avisos só se quiser:** quando sai um DLC novo para um dos seus jogos ou quando um entra em promoção, a partir de um desconto e até um preço que pode escolher. Cada oferta é avisada uma vez. Desligado até ligar.
- **Também no Android e no iPhone:** a página “DLCs dos seus jogos” na biblioteca mostra as mesmas listas. O telemóvel não guarda nada disso.
- Abre com o botão “DLCs dos seus jogos” na página “Estatísticas”. É uma consulta ao Steam a cada 200 jogos e a cada 200 DLCs, sem chave e sem início de sessão. O programa nunca compra nada: um clique duplo só abre a página da loja. As listas podem ser guardadas como tabela CSV.

## 🚀 Ver, mudar e recuperar as opções de arranque de todos os seus jogos (3.5.0)

- **Tudo numa lista:** o Steam esconde opções de arranque como `-novid` nas propriedades de cada jogo. “Opções de arranque” mostra as da sua biblioteca inteira, com pesquisa e como tabela CSV.
- **Só muda com o Steam fechado:** o Steam grava o próprio ficheiro ao fechar e desfaria qualquer mudança. Por isso uma mudança espera e é gravada assim que o Steam é fechado. O programa nunca fecha o Steam para isso e antes faz uma cópia do ficheiro.
- **Nada mais se perde:** as opções de arranque não ficam na Steam Cloud. Se desaparecerem deste PC, por exemplo depois de reinstalar o Steam, “Recuperar o que se perdeu” as coloca de volta. O programa anota cada mudança com o dia.
- **Muitos jogos de uma vez:** escolha vários jogos para acrescentar algo, tirar algo ou usar um modelo seu. O que parece um deslize é marcado: aspas abertas, uma palavra repetida, um `%command%` que falta.
- **No Android e no iPhone, só para ler:** uma opção de inicialização pode abrir qualquer programa, por isso nenhum telemóvel pode mudá-la. O PC oculta palavras-passe e chaves antes de enviar.
- Abre com o botão “Opções de arranque” na página “Estatísticas”. Nada é perguntado ao Steam, tudo acontece num ficheiro deste PC.

## 👥 Quantas pessoas estão a jogar os seus jogos agora (3.5.2)

- **Uma olhadela em cada sala:** “Número de jogadores” mostra para toda a sua biblioteca quantas pessoas estão com cada jogo aberto neste momento, com pesquisa, filtro e como tabela CSV.
- **De cheio a deserto:** cada jogo diz o quanto está vivo. Jogos sem uma única alma ficam marcados, e também aqueles em que o seu PC é a comunidade inteira. Se o Steam não conta um jogo, isso aparece escrito no lugar de um zero.
- **O que é habitual:** o Steam só informa o número atual. Por isso o programa anota o melhor número de cada dia e, depois de três dias, mostra se há mais ou menos gente a jogar que o normal, além do máximo que ele já viu.
- **Quando um jogo desperta ou adormece:** se quiser, recebe um aviso no PC, no telemóvel ou no Discord. Só conta quando uma segunda consulta horas depois diz o mesmo, porque às quatro da manhã cada jogo está quieto. Vem desligado.
- **No Android e no iPhone:** a mesma lista com pesquisa e filtro, também na demonstração. Jogos ocultos ficam de fora.
- Abre com o botão “Número de jogadores” na página “Estatísticas”. Não precisa de chave nem de início de sessão. O Steam responde sobre um jogo por pergunta, por isso uma biblioteca grande é consultada em pequenas porções ao longo do dia; a frequência e a velocidade são quem decide.

## ☁️ Ver os jogos guardados na sua Nuvem Steam e copiá-los para o PC (3.5.3)

- **Uma olhadela na nuvem:** “Jogos guardados na nuvem Steam” mostra de quais jogos o Steam guarda ficheiros seus, quantos e de que tamanho, também de jogos não instalados. Com pesquisa, filtro e como tabela CSV, e para cada jogo a lista dos seus ficheiros.
- **Cópias em casa:** um botão coloca cópias numa pasta do seu PC, cada jogo na sua. Depois disso só são obtidos os ficheiros novos ou alterados. Se quiser, o programa faz isso sozinho; vem desligado.
- **As versões antigas ficam:** quando um jogo guardado muda, as suas cópias anteriores são guardadas, por predefinição três por ficheiro. O que desaparece da nuvem continua no seu PC.
- **Só de leitura:** nada na nuvem é alterado, apagado ou enviado. Se a unidade ficar demasiado cheia, a cópia para a tempo e avisa-o.
- **No Android e no iPhone:** a mesma lista com pesquisa e filtro, também na demonstração, e um botão para o PC copiar um jogo ou todos. As cópias sempre ficam no PC, e o telemóvel não vê nomes de ficheiros.
- Abre com o botão “Jogos guardados na nuvem Steam” na página “Estatísticas”. Usa o início de sessão web que já configurou para os pacotes gratuitos. Olhar custa uma consulta ao Steam; copiar custa mais uma para cada jogo com novidade.

## 📌 As suas próprias notas, avaliações e estados para cada jogo (3.5.5)

- **Onde foi que eu parei?** “Notas dos jogos” guarda uma nota para cada jogo: onde parou, o que vem depois e qual porta nunca mais abrir. Com pesquisa em nomes e textos, filtros, jogos fixados no topo e como tabela CSV.
- **A sua avaliação, o seu veredito:** cinco estrelas com meias, de 1 a 10 ou de 1 a 100; dá para trocar a escala a qualquer momento sem perder nada. No mesmo lugar diz se um jogo está terminado, em pausa ou abandonado, e “Pilha da vergonha” já sabe. Uma lista mostra o que terminou mas nunca avaliou.
- **Um lembrete na hora certa:** se quiser, a nota aparece quando inicia um jogo e, no fim, é perguntado onde parou. Jogos em idle não contam. Desligado de fábrica.
- **Privado:** as notas ficam na pasta do programa. O Steam nunca as vê, elas não aparecem no registo, e os avisos no telemóvel só dizem que há uma nota, não o que está nela.
- **No Android e no iPhone:** ler, escrever, avaliar e fixar do sofá, também na demonstração. Se a nota foi alterada no PC nesse meio-tempo, nada é substituído e é avisado. O telemóvel não guarda cópia, e pode decidir quais telemóveis veem as notas.
- Abre com o botão “Notas dos jogos” na página “Estatísticas” ou com “Nota e avaliação” no menu de um jogo. Para os lembretes é preciso saber qual jogo está a correr; onde o Steam não informa, as notas funcionam da mesma forma.

## 🛍️ Os seus jogos de outras lojas, comparados com o Steam (3.5.6)

- **O que eu tenho, e onde?** “Jogos de outras lojas” lista o que tem na Epic, na GOG e na Amazon, lido do Epic Games Launcher, GOG Galaxy, Heroic e Amazon Games. Se associou Xbox, Ubisoft ou outras contas no GOG Galaxy, os jogos delas também aparecem. Com pesquisa, filtros, as suas horas e como tabela CSV.
- **Não comprar duas vezes:** a lista marca o que também tem no Steam e o que está na sua lista de desejos do Steam embora já seja seu noutra loja.
- **Honesto com os nomes:** a comparação é pelo nome. Se só a edição muda, como “Ultimate Edition”, aparece “provavelmente”, e remasters continuam a ser jogos próprios. Se dois jogos só têm o mesmo nome por acaso, um clique direito encerra a comparação.
- **Um aviso, se quiser:** quando tem um jogo repetido ou quando já tem um desejado noutra loja. Desligado de fábrica.
- **No Android e no iPhone:** a mesma lista com pesquisa e filtros, também na demonstração. Pastas nunca são enviadas, jogos ocultos ficam de fora e pode decidir quais telemóveis podem ver.
- Abre com o botão “Jogos de outras lojas” na página “Estatísticas”. Só são lidos ficheiros que os launchers guardam neste PC: sem início de sessão, sem internet, e nada é alterado lá. Um launcher que não está instalado é simplesmente ignorado.

## 🤝 Programas que começam e terminam com os seus jogos (3.5.8)

- **Os seus ajudantes vão junto:** OBS, Discord, um gestor de mods ou o seu próprio script abrem sozinhos quando começa a jogar e fecham quando termina. Depois do jogo há uma breve espera, para que um bloqueio não feche tudo.
- **Um plano para cada programa:** para todos os jogos, todos menos alguns ou só certos; junto com o jogo ou depois dele (bom para um backup); com atraso, opções de arranque, pasta própria e minimizado (Windows).
- **Fecha com educação:** deixar aberto, pedir para fechar ou forçar se for preciso. Um programa que já estava aberto antes nunca é fechado.
- **Só conta jogar de verdade:** jogos que estão apenas em idle não iniciam nada.
- **No Android e no iPhone:** vê quais programas estão abertos e o que aconteceu por último, também na demo, e pode ligar ou desligar cada um. Um telemóvel não pode adicionar nem iniciar programas e nunca vê ficheiros ou pastas.
- Abre com o botão “Programas para os seus jogos” na página “Estatísticas”; “Iniciar com este jogo” no menu de um jogo atribui um rapidamente. Um programa que pede direitos de administrador não é iniciado; o histórico informa isso.

## 🧩 Acompanhar e guardar os seus mods da Workshop (3.5.9)

- **Veja o que acontece com os seus mods:** “Mods da Workshop” lista cada mod da Workshop Steam neste PC: qual tem atualização, qual mudou desde a última vez que jogou e qual desapareceu da Workshop. Com pesquisa, filtros, tamanho e como tabela CSV.
- **Guarde o que se perderia:** quando um autor apaga um mod, mais cedo ou mais tarde o Steam também o remove do seu PC. Se quiser, o programa copia antes os seus mods para uma pasta à sua escolha: todos, só os de certos jogos ou só os que acabaram de desaparecer.
- **O caminho de volta após uma atualização má:** guarde até 20 versões antigas de cada mod, para o dia em que uma atualização estragar o seu jogo guardado.
- **Sem alarme falso:** um mod que desapareceu só é avisado depois de uma segunda verificação, e se o Steam disser que vários mods, ou seja, todos os que tem, desapareceram de uma vez, o programa não acredita. As mensagens sobre mods que desapareceram ou atualizações ficam desligadas até ligá-las.
- **No Android e no iPhone:** a mesma lista com pesquisa e filtros, também na demo. Dali pode iniciar uma nova verificação ou uma cópia; os ficheiros ficam sempre no PC e pastas nunca são enviadas.
- Abre com o botão “Mods da Workshop” na página “Estatísticas”. Não precisa de chave nem de início de sessão. O programa só copia o que o Steam já transferiu e não muda nada nas pastas do Steam.

## 📔 Um diário do que jogou de verdade (3.4.1)

- **Sem o idle:** o Steam soma jogo e idle, por isso as horas dele dizem pouco aqui. O diário anota cada jogo que está a correr sem ter sido iniciado por este programa, com começo e fim.
- **As suas horas reais, desde o primeiro dia:** a lista “Horas reais da biblioteca” desconta das horas do Steam o idle que este programa conhece, em cada jogo e na biblioteca inteira.
- **Quatro listas e um gráfico:** jogos, dias, sessões e horas reais, de hoje, 7 dias, 30 dias, um ano ou tudo, ao lado do mesmo período anterior. Dá para pesquisar nelas e guardar como tabela CSV.
- **As suas regras:** sessões demasiado curtas não contam, nem as tão longas que deve ter esquecido o jogo aberto; pausas curtas fazem parte da sessão; uma madrugada de jogo pode pertencer à noite anterior; alguns jogos ficam de fora. Pode eliminar sessões ou deixar que as antigas sejam esquecidas.
- **Avisos, se quiser:** um lembrete de pausa, um aviso quando o seu limite do dia for atingido e um resumo todas as semanas ou todos os meses. Ficam desligados até ligar.
- **Também no Android e no iPhone:** a página “Diário de jogo” na biblioteca mostra as mesmas listas. O telemóvel não guarda nada disso e não pode eliminar nada.
- Abra pelo botão “Diário de jogo” na página “Estatísticas”; as opções ficam em “Diário de jogo” nas definições. As sessões são anotadas no Windows e no Linux enquanto o programa está aberto. No Mac, o Steam não diz qual jogo está a correr, por isso lá só funcionam as horas reais. O idle de antes das anotações do programa não é conhecido e conta como jogado.

## 👥 Comparar com amigos (3.1.2)
O seu tempo de jogo ao lado do tempo dos seus amigos do Steam: todas as horas, as últimas duas semanas e cada jogo em comum. A app só vê o que o Steam mostra a todos; perfis fechados aparecem como privados. O que ela lê fica neste PC.

- **Três visões:** “Amigos” ordena todos por horas, com a sua posição e quem está logo à frente e atrás de si. “Um amigo” coloca ao lado de uma pessoa, jogo a jogo. “Jogo a jogo” mostra a sua posição entre todos os amigos que têm o mesmo jogo.
- **A mesma regra para todos:** as suas próprias horas são consultadas da mesma forma que as dos seus amigos, por isso ninguém sai à frente. Enquanto jogos estão a correr, as suas horas continuam a crescer na lista.
- **Onde fica:** o botão “Comparar com amigos” na página *Estatísticas*. A app consulta um amigo após o outro, no máximo uma vez por dia, a não ser que queira antes. Dá para deixar de fora pessoas e jogos específicos.

## 🏅 Comparar proezas (3.2.6)
As suas proezas ao lado das dos seus amigos do Steam: todas juntas, amigo por amigo e jogo por jogo, até cada proeza. A app só vê o que o Steam mostra a todos. O que ela lê fica neste PC; além dele, só os seus telemóveis emparelhados podem mostrar.

- **Três visões:** “Amigos” ordena todos por proezas desbloqueadas, por jogos com 100 % ou por progresso médio. “Um amigo” coloca ao lado de uma pessoa, jogo por jogo, e pode mostrar só os jogos em que um dos dois tem mais. “Jogo a jogo” mostra a sua posição em cada jogo e quem tem mais.
- **Até cada proeza:** um clique duplo num jogo mostra cada proeza, o que fazer, o quanto ela é rara no mundo e desde quando cada um a tem. O que só o seu amigo tem vem primeiro. O texto das proezas ocultas continua oculto até querer ver.
- **Leve para o Steam:** uma consulta cobre até 100 jogos, e depois só se pergunta de novo por jogos com novo tempo de jogo, no máximo a cada três dias, a não ser que queira antes. Pausa, número de amigos e idade dos dados são ajustáveis.
- **Onde fica:** o botão “Comparar proezas” na página *Estatísticas*. Amigos e jogos que deixou de fora da comparação de horas também ficam de fora aqui.
- **Também no Android e no iPhone:** “Comparar proezas” na página de estatísticas da aplicação e na página de cada jogo: o ranking, um amigo e cada proeza de um jogo com a data. No PC pode decidir quais telemóveis podem ver (`remote_friend_achievements`): como nas horas, todos, os com “Controlo”, só os de administrador ou nenhum. No caminho tudo é encriptado, e o telemóvel não guarda nada.

## 🎲 Uma noite de jogos com os seus amigos do Steam (3.6.7)

- **O que todos nós podemos jogar hoje à noite?** Marque quem participa, e “Noite de jogos” mostra os jogos multijogador do grupo inteiro: quem tem, quantas horas somam juntos, as análises e o preço. Guarde o grupo, e da próxima vez basta um clique.
- **Não só o que todos têm:** com o Remote Play Together, uma cópia basta para todos. Jogos gratuitos e os que faltam só a um do grupo também estão na lista, com o nome e o preço. O programa nunca compra nada.
- **À medida da sua noite:** online, cooperativo, uns contra os outros, num sofá ou na rede local; novo para todos ou conhecido por todos; por horas, análises, nome ou preço. Se ainda assim ninguém concordar, o sorteio decide, e a lista vai como texto para o vosso chat.
- **Nada de adivinhação:** quem esconde os jogos no Steam é citado, mas não contado. A loja é consultada sobre jogos, nunca sobre pessoas. O Steam não diz quantas pessoas cabem num jogo, por isso veja a página da loja antes de todos instalarem.
- **No Android e no iPhone:** os mesmos grupos, filtros e sorteio, também na demonstração. No PC pode decidir quais telemóveis podem ver (`remote_night`): como nas horas, todos, os com “Controlo”, só os de administrador ou nenhum. Os nomes viajam encriptados, e o telemóvel não guarda nada disso.
- Abre com o botão “Noite de jogos” na página “Estatísticas”. Usa a sua chave gratuita da Steam Web API. As pessoas e os jogos que deixou fora da comparação com amigos também ficam fora aqui.

## 🔎 Pesquisa na loja (1.4.9)
Separador principal depois de **📊 Estatísticas**: pesquisa offline em todo o catálogo Steam em cache (~200.000 apps). Filtros por tipo, preço, desconto, proezas, análises, data de lançamento, plataformas, Steam Deck, tags, categorias, produtora e distribuidora, ou uma linha de pesquisa como `troféus>=5000 preço<=2`. **Ocultar jogos da biblioteca** vem ligado. Predefinições: *5000+ proezas*, *jogos mais baratos para a contagem de jogos* (jogos pagos de verdade, sem grátis para jogar, ordenados por preço), *bem avaliados e baratos* e outras; guarde as suas. Colunas, ordenação e limite em *Opções de apresentação*; exportação CSV. Na primeira vez o catálogo pesquisa os campos extras uma única vez (cerca de 25 minutos em segundo plano).

**Na pesquisa da loja (1.9.0):** duas novas colunas, o tempo para terminar um jogo e *ProtonDB* (quão bem um jogo corre no Linux e na Steam Deck). Ambas podem ser ordenadas, filtradas no formulário e escritas na linha de pesquisa, por exemplo `deck:verified beat<=10` ou `proton:gold`. O botão *Carregar tempos e ProtonDB* consulta os jogos da pesquisa atual.

- **Pacotes ao lado de Jogos na pesquisa da loja:** todos os bundles e pacotes do Steam (cerca de 49.500) com o número de jogos, quantos são novos para si e o preço por jogo novo. Com pesquisas prontas como *Mais baratos por jogo* ou *Tudo até 1 €*, filtros e ordenação. O primeiro carregamento leva cerca de dez minutos; depois a lista aparece de imediato. (2.1.1)
- **Marcar e juntar:** marque jogos e pacotes nas duas listas, por exemplo todos os de 49 centavos, e *Pôr no carrinho* coloca tudo junto no seu carrinho do Steam. Antes vê a lista com os preços de hoje. O que já tem, o que já está no carrinho ou num pacote marcado fica de fora.
- **O programa nunca paga:** ele só enche o carrinho. A compra é quem conclui na página do Steam.
- **Nota honesta:** o carregamento de pacotes e preços foi testado com o Steam real. Encher o carrinho de uma conta ligada só foi testado até agora com um Steam simulado.

- **Catálogo de pacotes:** as opções de cache têm um novo bloco abaixo do catálogo do Steam. *Guardar o catálogo inteiro de pacotes na cache* pergunta ao Steam por cada número de pacote que existe e guarda as respostas em `steam_cache.db`: nome, preço, conteúdo e desconto de tudo o que está na loja, além do que o Steam revela sobre pacotes fora da loja. De muitos deles o Steam só diz que existem. (2.1.9)
- **No seu ritmo:** inicia, pausa e atualiza separadamente de todo o resto. A primeira passagem leva cerca de cinco a seis horas; depois de uma pausa ou de reiniciar, ela continua do mesmo ponto. Fica desligado até ligar, e pode escolher quanto é carregado.
- **Continua em dia sozinho:** os pacotes citados na lista de mudanças do Steam são consultados de novo em poucos minutos. Além disso, há passagens curtas conforme a regra da tabela de caches e uma completa a cada 30 dias. Atualizar nunca apaga nada.
- **Pesquisa de pacotes incluída:** enquanto o catálogo está ligado, a pesquisa de pacotes usa a lista dele e não carrega mais uma própria.

## 🔎 Pesquisa em cada coluna (0.5.9)
Cada tabela tem uma pesquisa por coluna: texto, `!palavra` (sem), `>20`, `<5`, `5..10`, `a | b` (ou).

## Avisos no Discord, Telegram e mais (2.6.0)

Tudo fica desligado até ligar, e usa os seus próprios acessos; não há nenhum serviço comum no meio. O Discord e o Telegram podem ler o que é enviado para lá. Endereços e tokens são guardados encriptados e nunca aparecem no registo.

- **Quatro novos lugares para os avisos:** Discord, Telegram, Home Assistant e qualquer webhook seu (n8n, Node-RED, Slack …). Jogos concluídos, paradas, pacotes grátis, eventos do Steam, quedas da internet e o relatório da manhã chegam lá, mesmo sem telemóvel.
- **Cada um usa os seus próprios acessos:** não há nenhum serviço comum no meio, e tudo fica desligado até ligar. Endereços e tokens são guardados encriptados e ocultados no registo.
- **Cada lugar tem as suas regras:** quais mensagens, com ou sem nomes de jogos, em silêncio ou não. Horário de silêncio, agrupamento e limite diário valem para todos. O Home Assistant e o seu endereço também podem receber um sinal de vida regular.
- **Teste antes de confiar:** cada lugar tem um botão de teste e diz com clareza o que está errado. O chat do Telegram é encontrado com um clique. Se um serviço bloquear, os outros e os jogos continuam.

### Discord

1. No Discord: clique com o botão direito no seu canal → Editar canal → Integrações → Webhooks → Novo webhook.
2. Copie a URL do webhook e cole acima.
3. Envie um teste e depois ligue.

### Telegram

1. No Telegram, escreva /newbot para @BotFather, escolha um nome e cole o token acima.
2. Abra o seu novo bot, toque em Iniciar e escreva qualquer coisa.
3. Prima “Encontrar o meu chat”, envie um teste e depois ligue.

### Home Assistant

1. No Home Assistant, abra o seu perfil → Segurança → crie um token de acesso de longa duração e cole acima. O caminho “webhook” não precisa de token, só do ID do gatilho webhook.
2. Envie um teste e depois ligue.
Como evento (steam_idle_message) ou webhook, as suas automações podem reagir a kind, title e text.

### O seu próprio endereço (webhook)

Para tudo o mais que aceite um webhook, como n8n, Node-RED, Slack, Mattermost ou um script seu. Fora da sua rede doméstica, o endereço precisa de começar com https.

## 🌐 Uma extensão do navegador mostra nas páginas do Steam como está um jogo aqui (2.7.8)

- **Uma caixa na página do jogo:** na loja, na comunidade e nas cartas vê horas, meta, proezas e se o jogo está em execução. Um clique inicia ou para. Se ele está na sua lista grátis, a caixa também diz.
- **Pequenas marcas nas imagens:** na pesquisa, nas listas e na página inicial, cada jogo da sua biblioteca traz as suas horas. ▶ = em execução, ✓ = meta alcançada.
- **Preço e menor preço (3.2.3):** na página da loja de um jogo que ainda não tem, a caixa mostra o preço de hoje, o menor de todos os tempos com a data e a diferença. No menor preço ela fica verde. Para isso é preciso a sua própria chave gratuita do IsThereAnyDeal nas definições de preços do programa.
- **Sem chave:** a caixa mostra o menor preço que o próprio programa já viu e desde quando ele observa. Não afirma que é o menor de todos os tempos.
- **Ajustável:** desligue no programa ou na extensão, mostre também nos seus jogos e escolha a que distância do menor preço a caixa fica verde.
- **Quanto valem as coisas (3.6.4):** na pesquisa do mercado e no seu inventário, uma pequena etiqueta em cada item mostra quanto receberia depois das taxas e quantos tem. Os valores vêm do que o programa já sabe, por isso uma página cheia não custa nenhuma consulta ao Steam. “≈” indica um valor aproximado da lista de todo o mercado.
- **O item cuja página está aberta:** preço, quanto recebe depois das taxas, quantos tem, a variação em 30 dias e num ano, a faixa do último ano e as vendas das últimas 24 horas.
- **O seu inventário:** a página do inventário mostra quantos itens tem e quanto eles rendem depois das taxas.
- **Medalhas:** na página de uma medalha, um clique pesquisa quanto custam as cartas que faltam para o próximo nível e para o nível máximo. O botão seguinte abre a página de compra do próprio Steam com essas cartas.
- **Só olhar:** a extensão nunca compra, vende ou confirma nada; isso faz no Steam. Cada parte pode ser desligada, e pode escolher qual valor as etiquetas mostram e a partir de qual valor elas aparecem.
- **O ícone no navegador:** mostra quantos jogos estão em execução. Um clique mostra quais são, para um só e inicia ou para o tempo de jogo.
- **Como conseguir:** Definições → Extensão do navegador → “Configurar a extensão” mostra os três passos. Funciona no Chrome, Edge, Brave, Opera, Vivaldi e Firefox. Ainda não está nas lojas dos navegadores, por isso carrega-a de uma pasta; depois de uma atualização do programa ela renova-se sozinha. O Firefox esquece-a ao fechar.
- **Privada:** só fala com o programa no mesmo PC, com chave própria. Não vê palavras-passe nem o seu início de sessão do Steam e não pode desbloquear proezas. Se quiser, ela só olha.

## 🔤 A fonte que quiser: 60 incluídas e mais de 1.800 com um clique (3.6.1)

- **Cada parte com a sua fonte:** em “Aparência” → “Fontes” pode escolher com que se escrevem o texto, os títulos, as listas e o código. A janela muda de imediato, e um clique traz de volta a fonte de sempre.
- **Uma lista que aguenta milhares:** cada nome aparece na própria fonte, mesmo antes de carregar. Procure, filtre por tipo, origem e escrita, e teste a sua própria frase em qualquer tamanho.
- **Carregue só o que agradar:** 60 famílias já vêm junto. Mais de 1.800 livres do Google Fonts podem ser carregadas uma a uma com “Carregar”, sempre verificadas e com a licença.
- **A sua própria coleção:** com “Pastas próprias” mostra ao programa as suas pastas de fontes. Só são lidas, nada nelas é alterado nem copiado.
- **Sem quadradinhos vazios:** o que uma fonte não sabe escrever, como árabe, hindi ou japonês, outra adequada escreve. Para 19 escritas vêm pequenas fontes Noto, caso o seu sistema não tenha nenhuma.

## 🎲 O dado de fontes: outra fonte a cada poucos minutos, horas, dias, semanas ou meses (3.6.6)

- **Surpresa com hora marcada:** com “Trocar a fonte ao acaso” em “Fontes”, a janela sorteia uma fonte nova a cada 20 minutos, a cada 3 dias ou uma vez por mês, como quiser. Vem desligado.
- **As suas regras:** pode escolher quais fontes participam (incluídas, favoritas, as deste PC ou todas), quais tipos, e se muda tudo, só os títulos ou cada parte por si. Nenhuma se repete antes de todas terem a vez.
- **Sempre há volta:** “Trazer a minha fonte de volta” no aviso, no menu da área de notificação ou Ctrl+Shift+F traz a sua fonte de volta de imediato. Esses botões são sempre escritos na fonte de costume, mesmo que o dado tire hieróglifos.
- **Não atrapalha:** só participam fontes que conseguem escrever o seu idioma, nada é transferido da internet, e uma troca espera enquanto escreve, desliza o ecrã ou responde a uma pergunta. O idling nem percebe.
- **Teste fontes com o seu texto:** em “Fontes”, o seu texto de teste pode aparecer em cada linha da lista (“Também na lista”), com amostras prontas para letras e sósias como 0 e O. As melhores ganham uma estrela.
- **Páginas próprias:** as definições agora terminam com “Fontes” e, abaixo, “Idiomas”. Ali mesmo transfere e remove idiomas, sem outra janela, e os dialetos terão uma lista própria.
