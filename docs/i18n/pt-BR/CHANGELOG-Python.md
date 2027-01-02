# Registro de alterações – Steam Idle Automation (App para computador)

> 🌍 [English](../../CHANGELOG-Python.md) · Português (BR)

Uma versão que não aparece aqui não traz mudanças para este programa.

## [4.1.4] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Novo – As demos ficam de fora e têm sua própria caixa
- **Apps, ferramentas e demos separados:** agora cada um tem sua própria caixa onde antes eram escolhidos juntos. As demos vêm desligadas, e um pequeno aviso aparece quando algo as liga.
- **Uma verificação de verdade:** são os dados do Steam que dizem o que é uma demo, não o nome. Enquanto as demos estiverem desligadas, nenhuma recebe tempo de jogo, seja como for iniciada. Os títulos que o Steam não classifica também esperam, e você vê quantos são.
- **Pacotes grátis:** antes de ser adicionado, cada pacote é verificado para saber se é uma demo.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Corrigido – O programa não trava mais
- **Fim do travamento:** desde a v4.0.0, o nó vivo e o carregamento das imagens dos jogos podiam esperar um pelo outro para sempre. A janela travava, o processador ficava perto de 100 % e o aplicativo de celular achava que o PC estava offline. Agora nenhum espera pelo outro.
- **Desativou o nó por causa disso?** Pode ativá-lo de novo.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Novo – Comprar cartas que faltam: termine os conjuntos começados e veja o que isso rende para o nível do Steam
- **Primeiro, terminar o que foi começado:** a lista agora mostra só o que falta para a próxima insígnia de cada conjunto, então 22 cartas por conjunto viram um punhado. A conta até o nível de insígnia escolhido fica a um toque.
- **Ordene do seu jeito:** menos cartas faltando, mais baratos, mais jogados ou por nome, agora também no celular.
- **O que isso rende:** a página diz quantas insígnias, e mais ou menos quanto dinheiro, o próximo nível do Steam exige, e quantos XP todos os conjuntos abertos dão juntos. Conjuntos completos e cartas que ainda caem de graça são contados à parte.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Novo – Nó vivo na visão geral
- **Um olhar mostra o que está rodando:** cada jogo ativo é um ponto de luz que percorre os fios de aço, laranja para horas e azul para conquistas. Um ponto verde está a caminho enquanto pacotes grátis são adicionados. Enquanto algo roda, o próprio nó balança no espaço; sem nada rodando, ele fica parado como aço frio e não gasta processamento.
- **Novidades em forma de luz:** cada nova conquista manda um anel de luz azul por todo o nó, cada novo pacote grátis um verde.
- **Você escolhe:** nas configurações, em “Design”, o nó pode se mover, ficar parado ou ser desligado. Em uma janela pequena ele vai para o quadro “Rodando agora”, e a lista não perde nenhuma linha.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Corrigido – Comprar cartas que faltam: o PC lê os preços de todos os conjuntos
- **Todos, não só os dez primeiros:** o PC agora lê aos poucos os preços de todos os conjuntos que servem, com o celular aberto ou não. Ele pergunta devagar o bastante para a Steam, então uma lista longa leva algumas horas. Depois de reiniciar, continua de onde parou.
- **Um preço antigo continua visível, com a data:** antes ele sumia depois de seis horas e voltava a ser “preço desconhecido”. O carrinho continua nunca sendo preenchido com preços antigos: antes disso o PC pergunta de novo à Steam.
- **Você vê até onde chegou:** PC e celular mostram, por exemplo, “120 de 507” e dizem por que um preço ainda falta.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Corrigido – A janela continua ao alcance quando os monitores são desligados e ligados
- **De volta ao lugar:** quando monitores são desligados ou ligados, o Windows joga a janela de um lado para o outro. Cerca de três segundos depois que tudo se acalma, o programa a coloca de volta onde estava, no mesmo monitor.
- **A barra de título fica na tela:** algumas páginas deixavam a janela mais alta que o monitor, e ela crescia para cima até ninguém mais alcançar a barra de título. Agora nenhuma página consegue fazer isso.
- **F11 segurada conta uma vez:** antes ela alternava até 31 vezes por segundo entre tela cheia e janela, e a barra de tarefas piscava junto.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Novo – Doze coisinhas da janela antiga estão de volta
- **Pergunta antes de apagar:** “Apagar perfil de login” agora pergunta primeiro. E se você apagar o catálogo da Steam, a pergunta avisa que carregar tudo de novo leva cerca de meia hora.
- **Não fica mais calado:** se as configurações não puderem ser salvas, um aviso fica na tela até dar certo, e o programa tenta de novo a cada minuto. O log agora diz quando uma execução entra em espera e por que um início ainda aguarda preços ou tempos para zerar.
- **Pacotes grátis:** desligue “Usar a busca da loja Steam” em “Tipos” e só a sua lista colada do SteamDB será processada. Abaixo da lista você vê quais linhas estão na tela.
- **Explicações e uma tecla:** as dicas voltaram aos botões de início, aos backups, à busca da loja e acima do ícone da bandeja. A tecla Delete tira um jogo de uma lista, e o log volta a anotar mais mudanças.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Novo – Você escolhe quantos pacotes aleatórios são testados após uma recusa
- **Pacotes aleatórios a testar após uma recusa:** depois de uma recusa decidem 1, 2, 3, 5 ou 10 pacotes aleatórios, ou quantos forem precisos até um funcionar. O padrão é 2. Fica nas configurações dos pacotes grátis.
- **Uma opção em vez de três:** “Até um funcionar” também continua tentando durante a pausa, com intervalos cada vez maiores, de 1 a 10 minutos, e sempre com outro pacote. Ela substitui o antigo teste durante a espera, o intervalo dele e o pulo automático após falhas.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Corrigido – Um pacote recusado não segura mais todos os outros pacotes grátis
- **A fila anda de novo:** quando a Steam recusava um pacote, o programa perguntava o motivo uma segunda vez, caía em uma página de login e achava que era o limite de ativações da Steam. Agora vale a primeira resposta da Steam. Depois de uma recusa, dois pacotes aleatórios decidem: se um passar, só o recusado é descartado; se não, o programa faz uma pausa. Cada verificação sorteia outros.
- **As palavras da Steam estão de volta:** o pacote mostra o que a Steam realmente disse. Se faltar o produto base, o pacote vai na hora para os pulados, sem pausa.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Corrigido – A tela cheia tem uma saída visível, e um segundo início não abre um segundo programa
- **Uma porta com maçaneta:** depois de F11, o botão de maximizar só alternava entre tela cheia e maximizada. Agora a barra de título mostra “Sair da tela cheia”. Esc, um clique duplo, o botão de maximizar e arrastar a barra de título também levam para fora, ao tamanho de antes.
- **Um é o bastante:** se o programa já está aberto, outro início traz a janela dele para a frente, em vez de abrir um segundo programa que inicia os mesmos jogos outra vez. Se ele está fechando, o novo espera. O log agora diz quem o iniciou e como a janela muda.
- **Sem encolher:** uma janela fechada maximizada perdia cerca de 16 pixels a cada início. Agora ela mantém o tamanho.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Alterado – Cada lista preenche a janela, seja qual for o tamanho
- **Chega de espaço morto:** cada lista grande agora vai até a borda inferior, em Tempo de jogo, Conquistas, Free Packages e em todas as outras páginas, em qualquer tamanho de janela. Até agora a página mais cheia ditava a altura das outras, e embaixo sobrava um terreno baldio.
- **O zoom fica do lado de dentro:** maior ou menor muda só linhas, texto e imagens. A moldura da lista não se mexe. As linhas continuam nunca sendo cortadas.
- **Três opções a menos:** mesma altura, quais listas a dividem e o número fixo de linhas saíram. Valores antigos nas suas configurações não fazem mais nada.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Corrigido – Atualizações silenciosas mantêm o atalho da área de trabalho, e um Setup que falha avisa
- **Sua área de trabalho fica como está:** quando o Setup do Windows roda sem janela, por exemplo a partir de um script ou gerenciador de pacotes, uma atualização não apaga mais o atalho da área de trabalho. Um atalho que você mesmo apagou também não volta. As atualizações feitas pelo próprio programa nunca tiveram esse erro.
- **Falha é chamada de falha:** se a instalação não der certo, o Setup do Windows sem janela agora termina com um código de erro em vez de informar sucesso. A janela do Setup no Linux faz o mesmo.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Novo – O dado de fontes: outra fonte a cada poucos minutos, horas, dias, semanas ou meses
- **Surpresa com hora marcada:** com “Trocar a fonte ao acaso” em “Fontes”, a janela sorteia uma fonte nova a cada 20 minutos, a cada 3 dias ou uma vez por mês, como você quiser. Vem desligado.
- **Suas regras:** você escolhe quais fontes participam (incluídas, favoritas, as deste PC ou todas), quais tipos, e se muda tudo, só os títulos ou cada parte por si. Nenhuma se repete antes de todas terem a vez.
- **Sempre há volta:** “Trazer minha fonte de volta” no aviso, no menu da bandeja ou Ctrl+Shift+F traz sua fonte de volta na hora. Esses botões são sempre escritos na fonte de costume, mesmo que o dado tire hieróglifos.
- **Não atrapalha:** só participam fontes que conseguem escrever o seu idioma, nada é baixado da internet, e uma troca espera enquanto você digita, rola a tela ou responde a uma pergunta. O idling nem percebe.
- **Teste fontes com o seu texto:** em “Fontes”, seu texto de teste pode aparecer em cada linha da lista (“Também na lista”), com amostras prontas para letras e sósias como 0 e O. As melhores ganham uma estrela.
- **Páginas próprias:** as configurações agora terminam com “Fontes” e, abaixo, “Idiomas”. Ali mesmo você baixa e remove idiomas, sem outra janela, e os dialetos terão uma lista própria.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Novo – Idiomas e fontes dependem só das suas pastas
- **Colocou, está lá:** ponha um arquivo de idioma em `languages` ou uma fonte em `fonts` e você poderá escolhê-los na próxima inicialização. Apague e eles somem. Nada mais precisa ser mudado.
- **Faltar algo não é um drama:** o que está danificado ou ausente é ignorado sem uma palavra, só o registro anota. Se falta o idioma escolhido, o programa fala inglês ou, se não houver, qualquer um que encontrar; se falta a fonte, usa a padrão. Ele abre até com as duas pastas vazias.
- **Cada arquivo fala por si:** um arquivo de idioma diz seu nome, sua direção de escrita e seu formato de números. A lista central acabou, então um arquivo não derruba mais os outros.
- **Seus arquivos ficam:** o Setup, as atualizações e os downloads não mexem neles. Se você alterou um arquivo de idioma do programa, a sua versão é guardada na pasta de dados antes que uma atualização a substitua.
- **Direto para a pasta:** “Gerenciar idiomas” tem o novo botão “Abrir pasta”. Os idiomas agora estão em ordem alfabética, com o inglês primeiro.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Adicionado – Extensão do navegador: valores do mercado nas páginas da Steam
- **Quanto valem as coisas:** na busca do mercado e no seu inventário, uma pequena etiqueta em cada item mostra quanto você receberia depois das taxas e quantos você tem. Os valores vêm do que o programa já sabe, então uma página cheia não custa nenhuma consulta à Steam. “≈” indica um valor aproximado da lista de todo o mercado.
- **O item cuja página está aberta:** preço, quanto você recebe depois das taxas, quantos você tem, a variação em 30 dias e em um ano, a faixa do último ano e as vendas das últimas 24 horas.
- **Seu inventário:** a página do inventário mostra quantos itens você tem e quanto eles rendem depois das taxas.
- **Insígnias:** na página de uma insígnia, um clique busca quanto custam as cartas que faltam para o próximo nível e para o nível máximo. O botão seguinte abre a página de compra da própria Steam com essas cartas.
- **Só olhar:** a extensão nunca compra, vende ou confirma nada; isso você faz na Steam. Cada parte pode ser desligada, e você escolhe qual valor as etiquetas mostram e a partir de qual valor elas aparecem.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Corrigido – Os idiomas ficam, mods desconectados não se perdem e os programas abrem sempre
- **Um arquivo de idioma danificado dá lugar a outro:** o programa usa o próximo que estiver bom em vez de mostrar lacunas. Um download que falha não atrasa mais os outros, um erro é avisado uma vez e não sem parar, e remover o idioma que está na tela não derruba mais a janela.
- **“Programas para seus jogos” não trava:** um programa que não quer abrir não impede mais os outros, e um que está fechando abre de novo para o próximo jogo. Um histórico limpo continua limpo. No Linux, atalhos e scripts simples também abrem.
- **Desconectado não é sumido:** “Mods da Oficina” não avisa mais que seus mods sumiram só porque falta uma unidade. Um mod que não cabe ou não pode ser lido não interrompe mais a cópia dos outros.
- **“Fontes” não esquece nada:** fontes com apóstrofo no nome funcionam, uma fonte em uma unidade desconectada continua escolhida, e um disco cheio não custa mais a lista das fontes carregadas.
- **Ocupado é só ocupado:** se “Pilha da vergonha”, “Diário de jogo”, “Downloads do Steam” ou o histórico de jogo não conseguem ler o arquivo por um instante, não colocam mais uma cópia antiga no lugar dele. No Windows, a janela espera menos vezes enquanto algo é salvo.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Novo – A fonte que você quiser: 60 incluídas e mais de 1.800 com um clique
- **Cada parte com sua fonte:** em “Aparência” → “Fontes” você escolhe com que se escrevem o texto, os títulos, as listas e o código. A janela muda na hora, e um clique traz de volta a fonte de sempre.
- **Uma lista que aguenta milhares:** cada nome aparece na própria fonte, mesmo antes de carregar. Busque, filtre por tipo, origem e escrita, e teste sua própria frase em qualquer tamanho.
- **Carregue só o que agradar:** 60 famílias já vêm junto. Mais de 1.800 livres do Google Fonts podem ser carregadas uma a uma com “Carregar”, sempre conferidas e com a licença.
- **Sua própria coleção:** com “Pastas próprias” você mostra ao programa suas pastas de fontes. Elas só são lidas, nada nelas é alterado nem copiado.
- **Sem quadradinhos vazios:** o que uma fonte não sabe escrever, como árabe, hindi ou japonês, outra adequada escreve. Para 19 escritas vêm pequenas fontes Noto, caso o seu sistema não tenha nenhuma.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Corrigido – As notas nunca são sobrescritas, e nenhum launcher perde seus jogos
- **Ninguém sobrescreve sua nota:** antes de salvar, “Notas dos jogos” olha o que está no arquivo naquele momento. Se outro PC ou o seu celular mudou a nota nesse meio-tempo, o programa avisa e o seu texto continua na janela.
- **Fechado quer dizer salvo:** a janela de uma nota só fecha quando a nota está mesmo guardada. Um arquivo ocupado por um instante ou outra conta Steam não custam mais o seu texto, e ele nunca vai parar na conta errada.
- **Os lembretes contam certo:** a suspensão e um relógio alterado não estragam mais o tempo de jogo, e uma nota reescrita é mostrada de novo.
- **Um arquivo quebrado não para ninguém:** se um arquivo de um launcher não puder ser lido, “Jogos de outras lojas” mostra mesmo assim tudo dos outros e mantém o resto da última vez. Até agora podiam faltar todos os jogos desse launcher.
- **Só o que é novo é novidade:** um launcher lido pela primeira vez, outro jeito de comparar ou um segundo PC com a mesma pasta não trazem mais mensagens sobre jogos que você tem há anos.
- **Oculto continua oculto:** um jogo oculto não aparece mais em “Jogos de outras lojas” quando vem só da biblioteca da família ou quando a sua biblioteca ainda está carregando. As horas têm uma casa decimal, então meia hora não é mais “0 h”.

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Corrigido – A Nuvem Steam é copiada de verdade, e o número de jogadores sabe o que é comum
- **As cópias chegam mesmo sozinhas:** quem abria “Jogos salvos na Nuvem Steam” a cada poucos dias adiava sempre a cópia automática. E depois de um erro, uma parada ou o fim do programa, ela continua após algumas horas ou no próximo início, não dias depois.
- **Uma página quebrada não para ninguém:** se a Steam não consegue mostrar os arquivos de um jogo, todos os outros são copiados mesmo assim. E se a Steam refizer a página, o programa não afirma mais que a cópia está completa.
- **Duas contas, duas pastas:** se duas contas em um PC têm o mesmo jogo, cada uma recebe a própria pasta. Até agora uma podia empurrar os saves da outra para fora das versões antigas.
- **Nomes estranhos, pastas profundas:** arquivos com acentos ou espaços no endereço chegam, e caminhos muito longos no Windows também.
- **Sem espera infinita:** uma unidade de rede que nunca responde não mantém mais o PC ligado. E um jogo aberto enquanto a Steam ainda é consultada agora mostra seus arquivos em vez de uma lista vazia.
- **“Número de jogadores” aprende mesmo olhando raramente:** com uma consulta a cada cinco dias ou menos, o valor comum nunca era conhecido. Jogos sem resposta não seguram mais os outros, e um jogo que acorda do zero fica no topo.
- **Desligado é desligado:** se você desativa “Número de jogadores” durante uma consulta, ela termina na hora. Bibliotecas grandes não travam mais a janela ao salvar, e nada se perde ao sair.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Corrigido – As opções de inicialização ficam inteiras, as senhas escondidas e nenhum DLC falta
- **As senhas ficam no PC:** “Opções de inicialização” agora também as esconde do celular quando estão entre aspas simples, depois de um ponto e vírgula ou dentro de um endereço da web.
- **Só entra o que falta:** um modelo com `-novid -nojoy` não escreve mais `-novid` duas vezes. Variáveis como `PROTON_LOG=1` ficam bem na frente, senão o jogo não teria iniciado.
- **Nada é apagado sem querer:** se você editar vários jogos com opções diferentes e apertar OK na linha vazia, tudo fica como está. Tirar algo não mexe mais em jogos que nunca o tiveram.
- **Pronto na hora:** as opções de inicialização abrem também antes de a biblioteca carregar. O que você muda no próprio Steam é notado mesmo com outra mudança ainda esperando.
- **“DLCs dos seus jogos” em um servidor:** sem janela, a página sempre dizia que não havia conexão com o Steam. Agora seus DLCs aparecem lá também.
- **Cada DLC conta:** jogos com mais de 500 DLCs eram cortados, o Train Simulator tem quase 900. E com milhares de promoções a janela não fica mais parada por segundos.
- **Sem alarme falso:** se você trocar o país da loja, nem todo DLC é mais avisado como promoção nova. Uma opção mudada durante uma consulta não é mais esquecida.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Corrigido – O idle sempre volta depois de um download, e “Parar tudo” alcança cada pergunta ao Steam
- **Dar lugar sempre termina:** se uma pasta do Steam parasse de responder, como uma unidade de rede desligada, o idle podia ficar pausado para sempre. Agora a duração máxima definida vale em todos os casos.
- **“Downloads do Steam” deixa passar menos:** uma atualização pequena que começou e terminou entre duas consultas agora aparece na lista. Jogos ignorados contam mesmo assim para saber se o Steam está ocupado, e um relógio atrasado não confunde mais a velocidade.
- **As opções valem na hora:** desligar o acompanhamento também encerra a pausa do idle e não mantém mais o PC acordado. O tempo de guarda da lista vale imediatamente, e uma consulta manual mostra o resultado mesmo com o acompanhamento desligado.
- **“Parar tudo” alcança tudo:** as perguntas de “Fora de venda” também param. Mudar outra opção não reinicia mais as do seu nível Steam. Enquanto você troca de conta ou está offline, a loja fica em paz.
- **“Fora de venda” pergunta menos:** se a loja omitir um jogo na resposta, a nova pergunta vem no mínimo uma hora depois, não a cada 30 segundos. Uma loja que conhece poucos dos seus jogos não é mais tomada por uma loja alterada.
- **As notas ficam:** se um jogo faltar por pouco tempo na sua biblioteca, o dia em que sumiu da loja é guardado por 90 dias.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Corrigido – “Estante de troféus” se preenche sem o modo de conquistas, e “Pilha da vergonha” conhece seu ritmo real
- **“Estante de troféus” não fica mais vazia:** ela só conhecia jogos cujas conquistas o modo de conquistas já tinha contado. Agora ela pergunta sobre todos os jogos, e a cada consulta pergunta de novo sobre os jogados recentemente.
- **A primeira também conta:** a primeira conquista de um jogo, e tudo de um jogo que você acabou de começar, agora aparece entre as últimas e nos avisos. Antes, só em jogos que já tinham uma.
- **Menos alarmes falsos:** um único jogo sobre o qual o Steam não diz nada não faz mais seu perfil parecer privado. Uma biblioteca vazia não esvazia mais a estante, e um jogo com cinquenta conquistas em 0,0 % não esconde mais as outras.
- **“Parar tudo” vale:** mudar uma opção não reinicia mais as perguntas ao Steam. O que foi lido antes da parada é avisado mesmo assim.
- **“Pilha da vergonha” separa as contas:** se você trocar o SteamID durante a leitura da lista, as horas de uma conta não vão mais parar nas notas da outra.
- **Um ritmo mais fiel:** o que você jogou no Steam Deck ou em outro PC agora conta para “Pilha da vergonha”. Jogos recém-incluídos recebem a duração na hora, e uma duração digitada durante a leitura não se perde mais.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Corrigido – “Liberar espaço” e “Diário de jogo” dizem o mesmo, e nada sai sem perguntar
- **As mesmas horas reais em todo lugar:** “Liberar espaço”, “Diário de jogo” e “O que eu jogo hoje?” agora descontam o idling do mesmo jeito. Um jogo com idling desde que a biblioteca foi carregada tinha horas reais de menos, ou parecia ter sido jogado agora.
- **Primeiro jogado, depois idling:** o Steam só guarda a última data. “Liberar espaço” agora pergunta ao diário quando você jogou de verdade, e um jogo assim não é mais sugerido como esquecido.
- **Sempre uma pergunta antes:** as duas listas de jogos instalados perguntam antes de passar qualquer coisa ao Steam, mesmo com backup. Um backup incompleto dos saves não conta mais. O Steam continua perguntando depois.
- **“Parar tudo” vale:** uma página aberta no celular não reinicia mais a leitura na hora. Uma lista com mais de dez minutos é lida de novo quando você olha, e uma biblioteca que o Steam conhece por dois nomes conta uma vez.
- **O diário** encontra sua conta mesmo que ela só seja conhecida depois, tira na hora as sessões antigas demais e se preenche assim que a biblioteca é carregada.
- **Celulares:** um celular que não pode ver uma página também não pode mais apertar os botões dela. Vale para “Liberar espaço”, “Diário de jogo”, saves, capturas, nível Steam, verificação do Steam, preços e lista de desejos.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Corrigido – Cópias de capturas mais seguras e uma verificação do Steam mais discreta
- **Nada é substituído, nunca:** a cópia é escrita ao lado do lugar dela, comparada com o original e só então recebe o nome. Se outro programa colocar ali, no mesmo instante, um arquivo com esse nome, os dois ficam.
- **Uma imagem ruim não para nada:** uma captura que não pode ser lida, ou um jogo cuja pasta recusa arquivos, não segura mais as imagens dos outros jogos. Um disco cheio agora é citado como motivo.
- **A pasta:** “Copiar de novo o que falta” primeiro confirma que a pasta está acessível antes de esquecer qualquer coisa. Uma pasta dentro da pasta do Steam também é reconhecida com outro nome, por exemplo por um link.
- **A verificação do Steam pergunta com calma:** há sempre uma pausa entre dois pedidos. Se o Steam disser que é demais, esse endereço fica em paz por 15 minutos, mesmo que você inicie a verificação à mão.
- **A segunda olhada** só pergunta o que estava em dúvida, não tudo de novo. Uma pergunta interrompida no meio não conta mais como “o Steam mudou alguma coisa”.
- **“Parar tudo”** mantém a verificação do Steam parada mesmo que você mude uma das opções dela logo depois.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Corrigido – Jogos salvos que continuam seguros
- **Conferido antes de contar:** cada backup pronto é lido de novo antes de ser guardado. Um vazio ou danificado não passa mais por backup, e os arquivos que não puderam ser lidos são citados.
- **Restaurar tudo ou nada:** o backup é conferido primeiro, e seus jogos salvos só são substituídos quando todos os arquivos estão prontos. Um disco cheio não deixa mais meio jogo salvo.
- **Limpeza:** o backup recém-feito sempre fica, os incompletos não expulsam mais os completos, e duas contas Steam no mesmo PC não expulsam mais os backups uma da outra.
- **Desligar e mover:** o PC só suspende ou desliga quando o jogo que você acabou de jogar está guardado. Enquanto a pasta dos backups muda de lugar, os novos esperam.
- **“Parar tudo”** agora também encerra um backup iniciado à mão, depois do jogo em que está. Uma consulta parada do seu nível Steam não recomeça mais meio minuto depois.
- **Preços desejados:** jogos dados de graça são avisados, um desejo definido antes do primeiro preço conhecido mantém o valor e, após mudar de país, você volta a saber das ofertas. Listas longas recebem o menor preço de cada jogo.
- **Nível Steam:** se outra conta estiver conectada no site do Steam, as cartas dela não se misturam mais com o seu nível.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Corrigido – O que parou continua parado
- **Vigia de cartas:** jogos que você parou à mão ou com “Parar tudo” agora descansam de verdade até chegarem mais cartas. Antes, ele podia iniciá-los de novo na hora.
- **“Parar tudo” e sair** agora também encerram a verificação de 100 % perdidos e a leitura dos preços pagos. Uma passada interrompida é refeita mais tarde em vez de contar como concluída, e o aviso sobre um prazo de reembolso não se perde mais.
- **Troca de conta Steam:** preços pagos e cartas de uma conta não aparecem mais na outra, e seu status para os amigos é restaurado antes de o Steam fechar.
- **Proteção do reembolso:** se o vigia continuar depois de uma troca de conta, ele ainda deixa em paz os jogos que você pode devolver.
- **Uma mensagem honesta:** se o vigia deixou jogos de fora, ele não diz mais que todas as cartas foram coletadas.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Corrigido – Uma venda não é mais interrompida
- **Vender o inventário:** enquanto seus itens são colocados à venda, o PC fica ligado, as atualizações esperam e há uma pergunta antes de sair. Antes de trocar de conta Steam, a venda é encerrada corretamente.
- **Tempo restante de uma venda:** ele para enquanto você pausa a venda ou precisa confirmar anúncios primeiro. Antes, continuava diminuindo.
- **Jogos ocultos ficam fora dos avisos:** notícias e 100 % perdidos não os citam mais, e os números nos botões batem com as listas.
- **Conquistas de amigos:** amigos que escondem as horas são lidos por completo de novo, então as novas conquistas aparecem. Uma resposta vazia do Steam não conta mais como “sem conquistas”.
- **Notícias:** uma publicação antiga pode voltar a não lida, mesmo com milhares de publicações.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Corrigido – O registro de alterações mostra de novo os textos certos
- **Depois de vir de uma 5.x antiga:** a janela mostrava os textos de versões anteriores que antes tinham o mesmo número. Agora o programa reconhece esses restos sozinho e carrega os textos certos. As atualizações automáticas também não ficam mais desligadas por causa de uma nota antiga.
- **O aviso “aparece em inglês”** só surge nas versões em que algo está mesmo em inglês.
- **Novo botão “Apagar e refazer”** abaixo da lista de versões: ele apaga só os textos salvos do registro e os carrega de novo. Configurações e tempos de jogo não são tocados, e sem internet os textos antigos permanecem.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Adicionado – Extensão do navegador: preço e menor preço na loja
- **Preço e menor preço:** na página da loja de um jogo que você ainda não tem, a caixa mostra o preço de hoje, o menor de todos os tempos com a data e a diferença. No menor preço ela fica verde. Para isso é preciso a sua própria chave gratuita do IsThereAnyDeal nas configurações de preços do programa.
- **Sem chave:** a caixa mostra o menor preço que o próprio programa já viu e desde quando ele observa. Ela não afirma que é o menor de todos os tempos.
- **Ajustável:** desligue no programa ou na extensão, mostre também nos seus jogos e escolha a que distância do menor preço a caixa fica verde.
- **Moedas:** preços em zloty, franco, dólar canadense e muitas outras agora são reconhecidos, em vez de serem tomados por euro ou dólar americano.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Corrigido – Os planos de tempo de jogo não travam mais
- **Blocos com “Como diz a playlist”:** se a playlist tinha como meta um preço por hora ou zerar o jogo, o bloco esperava para sempre e nada começava. Agora ele roda, e as configurações mostram as opções certas.
- **Uma nova meta vale para cada jogo:** depois de aumentar as horas, trocar de plano ou rolar os dados de novo, os jogos que já tinham passado continuavam “concluídos”. Agora eles seguem até a nova meta.
- **Apps de celular antigos e linha de comando:** mudar as horas muda só as horas. Antes, o bloco podia virar de outro tipo.
- **Sem janela (servidor):** um plano enviado pelo celular com um preço como meta agora carrega os preços na hora.
- **Calculadora para alcançar outros:** links da Steam com “=” são aceitos.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Segurança – Alertas de segurança verificados e falhas corrigidas
- **Pastas (Linux):** um caminho relativo em `XDG_CONFIG_HOME` ou `XDG_DATA_HOME` agora é ignorado, como manda o padrão. Antes, as configurações e a chave podiam parar na pasta de onde o programa foi iniciado.
- **Caminhos externos:** as pastas das variáveis do sistema, a pasta do Steam e a biblioteca do Steam agora passam por uma verificação comum que só aceita caminhos completos. Seus dados ficam onde estão.
- **Navegador de login (Linux, macOS):** antes do login, só é fechado um navegador de login que este programa deixou aberto. Antes, outro programa com um caminho parecido no comando também podia ser atingido.
- **AppImage:** a linha de comando só se reinicia a partir de um arquivo `.AppImage` de verdade.
- **Plugin do Steam Deck:** duas falhas relatadas em uma ferramenta de build foram corrigidas. O plugin em si não mudou.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Novo – Listas do mesmo tamanho em todos os modos, e só linhas inteiras
- **Um só tamanho:** as listas de tempo de jogo, conquistas e pacotes grátis agora têm exatamente a mesma altura, e nada pula ao trocar de modo. Se quiser, isso vale para todas as páginas com uma lista grande.
- **Zoom que encaixa:** cada passo mostra exatamente uma linha a mais ou a menos, e as linhas preenchem a lista. Nenhuma linha fica mais cortada embaixo, qualquer que seja o tamanho da janela.
- **Linha a linha:** a rolagem sempre para em uma linha inteira, agora também depois de arrastar a barra. O fim da lista também é uma linha inteira.
- **Em um só lugar:** *Configurações → Aparência → Tamanho das listas e linhas inteiras*. Lá você também escolhe um número fixo de linhas para todos os modos, as linhas por passo de zoom e as linhas por passo da roda.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Alterado – Caçador de ranking: posições e horas em uma só lista, cartões de números no topo
- **Uma lista em vez de duas:** as próximas posições e as metas em horas ficam em uma lista ordenada por horas. Cada linha mostra a posição e as horas lado a lado. Em uma meta como 20.000 h você também vê a que posição ela leva (≈ = estimado).
- **Mais fácil de ler até o fim:** uma linha sim, outra não é sombreada, e a linha sob o mouse se destaca. *Configurações → Caçador de ranking → Sombrear alternadamente a lista de posições e metas* oferece linhas, colunas, ambas ou nada.
- **Primeiro o resumo:** os cartões com títulos, tempo total, valor da conta e conquistas agora ficam acima do caçador de ranking. Isso pode ser desligado (*Mostrar os cartões de números acima do caçador de ranking*).
- **Estimativa melhor:** uma subida rápida ou lenta não distorce mais as posições perto do top 100, e cada linha usa o ritmo mostrado acima da lista.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Adicionado – Assistente de configuração: as configurações mais importantes, passo a passo
- **Na primeira vez** ele faz uma pergunta por vez, em nove passos curtos: idioma, conta Steam, tempo de jogo, aparência, celular, IA, imagens e o que acontece ao fechar a janela. Boas sugestões já vêm escolhidas ou marcadas como “recomendado”.
- **Nada é obrigatório:** “Pular” o fecha a qualquer momento, e tudo pode ser mudado depois nas configurações. Quem já usa o programa não é incomodado. Você o encontra de novo quando quiser nas configurações, em “Geral”.
- **Árabe:** os círculos das opções agora ficam à direita e o texto não é mais cortado.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Alterado – Controle pelo celular: tudo em uma página clara, com um só QR code
- **Três passos de cima para baixo:** ligar, escolher onde você quer usar o celular e pareá-lo. Logo abaixo ficam os celulares pareados. Tudo o que é raro está organizado em “Avançado”.
- **“Só em casa” ou “Em casa e fora”:** a Cloudflare não é mais um segundo mundo ao lado do seu Wi-Fi, ela entra por cima. Em casa tudo continua pelo Wi-Fi.
- **Um QR code em vez de dois:** a página sempre mostra o que combina com a sua escolha. Com “Em casa e fora” você o escaneia uma vez e depois o celular alterna sozinho entre Wi-Fi e caixa postal.

## [2.8.8] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Alterado – Caçador de ranking: contagens simples, uma segunda meta e o total em dias
- **Contagem sem blocos:** o tempo até a próxima etapa agora aparece como o tempo de jogo total, em uma linha simples: 3 dias · 21 h · 47 min · 49 s. Toda a área ficou mais compacta.
- **Duas metas ao mesmo tempo:** ao lado da próxima etapa, uma segunda contagem corre até uma meta distante, 100.000 horas se você não mudar (*Configurações → Caçador de ranking → Segunda meta ao lado, em horas*, 0 = desligado). Em uma janela estreita, uma fica abaixo da outra.
- **O total em dias:** abaixo do tempo de jogo total aparece “= 730,4 dias no total”. É o mesmo tempo convertido, nada a somar. Se quiser, ele é dividido em dias, horas, minutos e segundos, ou desligado (*Converter abaixo o tempo de jogo total em dias*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Adicionado – Uma extensão do navegador mostra nas páginas da Steam como está um jogo aqui
- **Uma caixa na página do jogo:** na loja, na comunidade e nas cartas você vê horas, meta, conquistas e se o jogo está em execução. Um clique inicia ou para. Se ele está na sua lista grátis, a caixa também diz.
- **Pequenas marcas nas imagens:** na busca, nas listas e na página inicial, cada jogo da sua biblioteca traz suas horas. ▶ = em execução, ✓ = meta alcançada.
- **O ícone no navegador:** mostra quantos jogos estão em execução. Um clique mostra quais são, para um só e inicia ou para o tempo de jogo.
- **Como conseguir:** Configurações → Extensão do navegador → “Configurar a extensão” mostra os três passos. Funciona no Chrome, Edge, Brave, Opera, Vivaldi e Firefox. Ela ainda não está nas lojas dos navegadores, então você a carrega de uma pasta; depois de uma atualização do programa ela se renova sozinha. O Firefox a esquece ao fechar.
- **Privada:** só fala com o programa no mesmo PC, com chave própria. Não vê senhas nem seu login da Steam e não pode desbloquear conquistas. Se quiser, ela só olha.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Corrigido – O Setup não desiste mais por causa de um programa que já terminou
- **Restos não param mais o Setup:** às vezes o Windows mantém um programa encerrado na lista até a próxima reinicialização. O Setup tentava fechá-lo, não conseguia e parava sem mudar nada. Agora ele percebe que o programa terminou e continua.
- **Uma falha parece uma falha:** a última página mostra um X, diz “Falhou” em vez de “Concluído” e informa o motivo e o que fazer.
- **Nomes de arquivo mais curtos:** os downloads não têm mais “Python-Tkinter” no nome. Só os dois arquivos de atualização o mantêm, porque versões antigas procuram por ele. A página da versão os mostra sem isso.
- **Novas instalações** vão para a pasta “Steam Idle Automation”. As existentes ficam onde estão.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Corrigido – Uma só entrada na barra de tarefas e no menu Iniciar do Windows
- **Sem restos nas configurações da barra de tarefas:** entradas como “SteamIdleAutomation.exe.sia-old7” são removidas. Elas vinham das atualizações da janela antiga. Entradas de outros programas não são tocadas.
- **O ícone continua ativado:** se você o ativou nas configurações da barra de tarefas e o Windows esquecer, o programa o ativa de novo. Se você o desativar, ele fica desativado. Nova opção: “Manter o ícone ativado nas configurações da barra de tarefas”.
- **Um só atalho, chamado “Steam Idle Automation”:** sem “Python/Tkinter” no menu Iniciar, na área de trabalho e em “Aplicativos instalados”. As cópias instaladas se renomeiam sozinhas. Para desinstalar, use “Aplicativos instalados”.
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Corrigido – Modo autodestruição no Mac
- **A memória do Mac aparece:** o aviso vermelho e o registro agora mostram também no Mac a memória livre e total e a carga do processador. Antes havia só um traço, e o limite “Freio de emergência” nunca funcionava.
- **Depois de uma falha:** o app agora percebe também no Mac se o computador inteiro foi reiniciado ou se só o app travou.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Adicionado – Steam Replay na retrospectiva do ano
- **Uma sexta página, “Steam Replay”:** a retrospectiva do ano mostra também o que a própria Steam contou: horas, jogos, conquistas, dias seguidos, horas por mês e os jogos mais jogados, ao lado do que o app registrou.
- **Nada estimado:** a Steam conta de 1º de janeiro a 14 de dezembro em todos os seus dispositivos, o app só o que ele iniciou neste PC. A página diz isso. Se a Steam não der números, ela explica por quê, e um botão abre o Replay na página da Steam.
- **Nota sincera:** a leitura foi testada com Replays públicos reais. Um Replay privado precisa do seu login na Steam ou da sua chave Web API; isso só foi testado com uma Steam simulada até agora.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Corrigido – Títulos errados nas configurações
- **Os nomes certos voltaram:** “Celulares pareados” se chamava “Histórico de preços” e “Login na Steam pelo celular” se chamava “Playlists”, com a explicação errada. Duas partes do app usavam o mesmo nome interno para textos diferentes.
- **Não acontece de novo:** um novo teste encontra nomes internos usados duas vezes.
- **Modo autodestruição:** ao fechar o aviso vermelho, a chave de início é descartada na hora. Até agora ela valia até a janela desaparecer.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Adicionado – Trocar cartas repetidas com amigos
- **“Troca de cartas” no inventário:** o programa compara suas cartas repetidas com os inventários públicos dos seus amigos e lista trocas uma por uma, sempre do mesmo jogo e tipo. Você pode adicionar outras pessoas com o link de troca delas.
- **Ele só olha:** o programa nunca envia, aceita ou confirma uma oferta. Ele mostra a lista exata e abre a página de troca da Steam no navegador; você monta a oferta, envia e confirma. Uma mensagem para o chat fica pronta para copiar.
- **“Trocar cartas” nas configurações:** o que cada um pode receber, quantas cópias ficam, cartas brilhantes, insígnias prontas, limite de preço, jogos pulados e a pausa entre dois inventários. Em uma janela estreita o inventário agora mostra uma lista em vez de abas cortadas.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Corrigido – Falha rara ao abrir ou fechar a janela
- **A memória é sempre limpa no lugar certo:** Desde a 2.2.8, com a janela aberta, só a thread que a desenha limpa a memória. Ao iniciar e ao fechar, outra thread ainda podia fazer isso e desmontar uma janela que não é dela. Agora a regra vale da primeira janela até o fim.
- **Por que isso importa para as atualizações:** Enquanto a versão antiga fecha, ela passa o trabalho para a nova. Uma falha nesse momento poderia ter impedido essa passagem.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Adicionado – Uma lista de observação com alarme de preço para o mercado da Steam
- **“Lista de observação” no inventário:** coloque itens com o botão direito, do seu inventário ou de todo o mercado, ou pelo link de uma página do mercado. Para cada um você escolhe um preço desejado mínimo e máximo, uma mudança em porcentagem, o período e um intervalo próprio.
- **Ele só avisa:** o alarme nunca compra nem vende nada e consulta a Steam sem o seu login. Avisa uma vez, fica pronto de novo quando o preço volta e chega ao PC e ao celular. Nas horas de silêncio, espera até elas acabarem.
- **“Alarme de preço” nas configurações:** com que frequência verifica, qual preço conta, quantas verificações seguidas são necessárias, lembretes, horas de silêncio e a pausa entre duas perguntas. Se for demais para a Steam, ele fica mais lento sozinho.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Conjuntos de conquistas com metas
- **Aba “Conjuntos”:** Clique direito em um jogo → conquistas → “Conjuntos”. Cada atualização, DLC ou classe que a Steam lista como conjunto ganha uma linha com barra, o que falta e o que está fora de alcance.
- **Uma meta por conjunto:** 50%, um número ou 0 para não mexer. “Desbloquear até a meta” desbloqueia exatamente isso, por padrão as mais comuns primeiro.
- **O modo automático respeita:** Quando todos os conjuntos atingem a meta, o jogo é marcado e a vaga passa ao próximo. Uma meta nova o reabre.
- **À mão também:** Conquistas de uma DLC em falta e as arquivadas recebem 🧩 e são ignoradas no desbloqueio manual, como o modo automático já fazia.
- **Um resultado honesto:** Depois de salvar, o programa confere de novo e diz quantas a Steam ignorou, recusou ou desfez.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Adicionado – Saves de jogos que não são da Steam, registro mais seguro
- **Jogos que não são da Steam:** A aba de saves agora também encontra os de jogos que você mesmo adicionou à Steam e os de jogos nas pastas que você indicar. Ela os procura no banco de dados Ludusavi (cerca de 2.700 jogos que não estão na Steam, além dos que também existem em outros lugares).
- **Jogos próprios:** Para tudo que nenhuma lista conhece, digite um nome e escolha as pastas ou arquivos. Backup e restauração funcionam como em qualquer outro jogo. Unidades inteiras e pastas como Documentos são recusadas.
- **Registro restaurado com segurança:** Antes de restaurar, as chaves atuais do registro agora também são salvas, e a pergunta mostra as chaves. Só são gravadas as chaves que o banco de dados atribui a este jogo; todo o resto de um backup fica de fora. Se uma parte do backup estiver danificada, nada é alterado.
- **Sem valores pela metade:** Jogos em Unity guardam alguns números em um formato incomum que os backups cortavam ao meio. Agora eles são mantidos byte a byte. Novas opções: chaves de todos os usuários, manter valores mais novos ou restaurar exatamente, limite de tamanho. Os saves no registro de jogos executados pelo Proton no Linux ainda não estão incluídos.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Corrigido – A janela ficava parada embora só o segundo plano estivesse trabalhando
- **Free Packages:** A página relia sem parar a longa lista de pacotes da Steam na própria janela. Agora isso acontece em segundo plano e só quando a Steam alterou a lista.
- **Inventário e estatísticas:** Os preços após as taxas são calculados uma vez por preço em vez de uma vez por linha. As estatísticas são contadas ao lado da janela.
- **Nenhum jogo perdido na atualização:** Se o Windows ou um programa de limpeza tivesse esvaziado a pasta temporária, alguns jogos não podiam ser passados para a nova versão. Agora a pasta é simplesmente criada de novo.
- **O registro aponta o culpado:** Se a janela não responder por mais de 1,5 segundo, o registro também anota qual outra parte do programa estava ocupada.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Corrigido – “19 ainda não carregados”, embora tudo estivesse lá
- **Contagem certa:** Os pacotes do fluxo ao vivo e as DLCs gratuitas estavam na lista, mas não no número de *carregados*. A página pedia pacotes que nenhum clique conseguia carregar. Agora conta tudo o que está na lista, e só falta algo enquanto a busca realmente não terminou.
- ***Carregar TUDO* responde:** Enquanto pacotes eram adicionados ou o programa esperava pela Steam, um clique não mostrava nada. Agora uma mensagem curta informa o resultado.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Novo – Cada jogo traz suas DLCs grátis
- **Primeiro o jogo, logo atrás as DLCs:** sempre que um jogo é adicionado, o programa pergunta à Steam quais das suas DLCs são grátis e as coloca em seguida. O jogo base já está lá, e “precisa do jogo base” não acontece mais com elas.
- **Jogos que você já tem:** são verificados em segundo plano, e de novo após 14 dias. O que for encontrado fica na lista com o número de conquistas. O que custa dinheiro é descartado.
- **Grátis, mas só pela Steam:** algumas DLCs grátis não têm pacote na web, então só a própria Steam pode adicioná-las. Elas ficam entre as ignoradas, um clique direito as abre na Steam e, se você quiser, o programa faz isso sozinho.
- **Você decide:** nove opções no novo quadro *DLCs grátis dos seus jogos*: quais jogos, o que vai para a frente, o que é adicionado sem iniciar, avisos e de quanto em quanto tempo verificar de novo.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Corrigido – Parado em 244 de 1001: o resto pertence a uma DLC
- **A sessão continua:** a Steam não desbloqueia conquistas de uma DLC que não está na sua conta, e mesmo assim o programa batia em cada porta. Agora ele pergunta antes à Steam, pula essas conquistas, marca o jogo assim que o resto está pronto e passa a vaga ao próximo. Conquistas arquivadas pelo desenvolvedor também são puladas.
- **“DLCs em falta”:** um botão acima da lista de conquistas mostra cada DLC com o jogo, o número de conquistas e o preço. Uma grátis abre na Steam com um clique; o programa nunca compra nem adiciona nada sozinho.
- **Volta sozinho:** assim que a DLC está na conta, 10 minutos depois de abri-la na Steam ou após 7 dias, o jogo fica aberto de novo. Tudo pode ser ajustado ou desligado.
- **Sem pausa após uma recusa:** se a Steam recusa uma conquista, o programa não espera mais antes da próxima.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Adicionado – O histórico de preços de todo o mercado
- **“Histórico de preços de todo o mercado” (desligado por padrão):** carrega quanto cada um dos cerca de 460.000 itens custou desde que existe: primeiro os seus, devagar e sem o seu login. Leva de seis a sete semanas de execução e cerca de meio gigabyte; o programa calcula os dois antes de começar. Continua depois de cada reinício, pode ser pausado e espera enquanto o seu inventário ou a lista do mercado carrega. Alcance, ordem, período, ritmo e tamanho são ajustáveis.
- **“Com que frequência atualizar”:** os seus itens (todos os dias) e todo o mercado (a cada 7 dias, antes 30) agora têm um intervalo cada, de diário a anual ou só manualmente. Antes de carregar todo o mercado todos os dias, o programa avisa com números: cerca de 14 GB de download por mês.
- **Carregado uma vez, continuado de graça:** depois disso, cada atualização da lista do mercado acrescenta o novo preço. A visão do mercado tem uma coluna de 30 dias, e um gráfico abre sem perguntar de novo à Steam.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Alterado – Todas as configurações de cache em um só lugar
- **Tudo em Configurações → “Cache e catálogo da Steam”:** as opções de inventário, histórico, preços do mercado, pacotes de jogos, ProtonDB, tempo para zerar, taxas de conquistas, família, rankings, pings e imagens estavam espalhadas por outras páginas e janelas. Agora estão aqui, organizadas por tema; todos os seus valores continuam iguais.
- **Rápido de achar:** botões no topo levam a cada tema. A busca também encontra o histórico dos seus itens, e um resultado leva direto ao lugar certo.
- **O histórico é mais fácil de carregar:** ao lado das opções há botões para vê-lo, ler o inventário agora e carregar o histórico de preços. Nos lugares antigos fica um botão que leva às configurações de cache.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Corrigido – Travamentos ao carregar o inventário
- **Sem mais paradas:** com um inventário grande, a janela podia parar por segundos, várias vezes, enquanto preços ou históricos eram carregados. Na nossa medição com 1.137 linhas, a lista agora é preenchida cerca de 14 vezes mais rápido, e nada é calculado enquanto outra página está aberta.
- **O mercado Steam diz por que espera:** ele faz uma pausa enquanto seu inventário consulta a Steam, mas só mostrava que perguntava quais jogos têm mercado. Agora diz que está esperando e que nada se perde.
- **Continua logo após reiniciar:** ele segue na hora do ponto salvo, sem pedir a lista de jogos de novo.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Configurações mais claras:** “Carregar tudo de novo sozinho” agora se chama “Atualizar automaticamente”, no mercado da Steam e nos pacotes. No mercado da Steam nada é apagado. O cartão do mercado também diz qual jogo está lendo: começa pela própria Steam.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Adicionado – Um diário de bordo para o inventário
- **Cada item tem um histórico (desligado por padrão):** depois de ligado, cada leitura do inventário anota com data e hora o que é novo, sumiu, aumentou, diminuiu, ficou mais caro ou mais barato. Se a Steam não entrega o inventário de um jogo, ele não conta como sumido. O período anterior não pode ser recuperado.
- **“Histórico”:** uma nova visão lista todas as mudanças; “O que havia em um dia” mostra o que você tinha em qualquer dia e quanto valia na época. Clique com o botão direito em um item e “Quantidade e preço ao longo do tempo” mostra o gráfico, a lista e a exportação em CSV.
- **Você escolhe por quanto tempo:** 3, 7, 14 ou 30 dias, 3 ou 6 meses, 1 ano, tudo ou um número próprio de dias; para todos os itens ou para um só. Um tempo menor pergunta antes de apagar entradas antigas. O inventário pode ser lido sozinho a cada 24 horas, para não faltar nenhum dia.
- **Os gráficos** de preços e valor agora também oferecem 3, 7 e 14 dias e 6 meses.

### Corrigido – Uma falha rara
- **Procurar um travamento podia causar uma falha:** Desde a v2.3.9, o registro anota onde a janela travou. Essa verificação podia manter viva por tempo demais uma parte da janela desenhada pela metade, e o programa podia fechar. Agora ela apenas lê.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Corrigido – A janela esperava pelo cache
- **Registro de alterações sem pausa:** ele já estava no cache, mas ao abri-lo era preciso esperar outra parte do programa terminar de salvar uma lista grande, o que podia levar segundos logo após o início. Agora ele é lido à parte da janela.
- **Ler não espera mais por salvar:** isso vale para todas as listas do cache, como preços, pacotes e biblioteca.
- **O log diz onde travou:** se a janela não responder por mais de 1,5 segundo, o log anota o que ela estava fazendo.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Adicionado – O inventário lembra de tudo
- **Conteúdo e preços ficam:** a página Inventário abre na hora com o último estado conhecido, mesmo sem internet ou sem login. Preços antigos ficam cinza em vez de sumir. Nada é vendido com base em um preço antigo; antes a Steam é consultada de novo.
- **“Histórico de preços”:** o clique direito em um item mostra o gráfico com as unidades vendidas; há também uma coluna com a tendência de 30 dias e a exportação em CSV. “Valor ao longo do tempo” mostra quanto seu inventário valia dia após dia.
- **“Mercado inteiro” (desligado por padrão):** coloca cerca de 460.000 itens com preço e ofertas no cache e permite pesquisar neles. Pergunta devagar e sem o seu login, lembra onde parou e pode ser pausado. Todos os limites são ajustáveis.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Corrigido – Encontrado no registro do dia a dia
- **Um arquivo em uso não conta mais como danificado:** quando um antivírus ou programa de sincronização segurava por um instante um arquivo de configurações, o programa usava a cópia de segurança mais antiga. Agora ele espera um pouco e lê o arquivo de novo.
- **Jogos que a Steam recusa:** sem licença na sua conta, eles falhavam com erro em toda execução. Se a Steam recusar um jogo duas vezes mesmo estando online, ele agora fica de fora por um tempo e é consultado de novo mais tarde.
- **Inventário e mercado:** se a Comunidade Steam não reconhecer seu login, a página do inventário agora mostra o botão que leva até ele. O programa também não espera mais até 20 segundos repetidas vezes.
- **Ajudante de eventos:** depois do último jogo da lista, ele dá à Steam um momento para creditar o item da promoção antes de parar por aquele dia.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Alterado – Uma só janela
- **A janela clássica saiu:** ela era desenhada com Tkinter e engasgava. Quem a usava recebe a nova janela (Qt) após a atualização sem fazer nada; configurações e jogos em execução continuam. Dá para voltar com as versões anteriores na janela de atualização ou com a versão de despedida.
- **Agora também na janela nova:** um botão para a chave gratuita do IsThereAnyDeal, “32/32 cheio” no topo, um aviso quando uma chave de API tem o tamanho errado, uma mensagem quando salvar falha e mais linhas no log.
- **Falha rara logo após iniciar:** a memória agora só é limpa na thread que desenha a janela, nunca no meio do desenho. Essa era a causa mais provável.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Corrigido – Busca de pacotes
- **Pacotes antigos somem:** Quando o catálogo de pacotes ficava completo pela primeira vez, a busca podia continuar mostrando pacotes desatualizados. Agora eles somem na hora.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Corrigido
- **Configurações na nova janela:** opções abaixo de um bloco *Avançado* recolhido sumiam com ele, por exemplo a tabela de caches. Elas estão visíveis de novo.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Novo – Filtrar a lista de tempo de jogo
- **Abas acima da lista de tempo de jogo:** *Todos*, *Abertos*, *Concluídos* e *Pulados*, cada uma com o número de jogos, como em Conquistas e Free Packages. Na janela clássica e na nova.
- **Sempre ao vivo:** um jogo que atinge a meta passa sozinho de *Abertos* para *Concluídos*. A ordem escolhida permanece, e tempo de jogo e conquistas lembram cada um a sua própria aba.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Novo – A iluminação do PC nas cores da janela
- **Teclado, mouse, ventoinhas e memória participam:** mostram as mesmas cores em movimento da luz giratória da janela, no mesmo ritmo. Um cometa lento desliza de lâmpada em lâmpada em vez de pular.
- **Dois caminhos, nada para instalar:** pelo OpenRGB, se você já o usa (ligue nele o “SDK Server”), senão pela iluminação dinâmica do Windows, que só funciona enquanto a janela está na frente.
- **A iluminação antiga volta:** ao desligar a opção, ao fechar o programa e, após uma falha, na próxima inicialização. As cores nunca são gravadas na memória dos dispositivos.
- **Desligado de fábrica, com muitas opções:** efeito, cores, direção, velocidade, brilho, uma luz por todos os dispositivos ou uma volta completa em cada um, só enquanto há jogos rodando e uma caixa para cada dispositivo. Nas duas janelas.
- Experimental: ainda não testado com dispositivos RGB reais. Funcionando ou não, conte para nós em uma issue no GitHub.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Melhorado – A nova janela está fluida
- **Temas e páginas:** um novo tema não congela mais a janela. O que você vê muda na hora, o resto vem em seguida. Páginas e menus abrem sem animação lenta, e grupos grandes de configurações se montam aos poucos.
- **Luz giratória:** um cometa lento agora desliza de modo uniforme em vez de andar aos trancos.
- **Listas:** todos os jogos em execução ficam verdes. Um clique no espaço vazio remove a seleção, e ela permanece no seu jogo quando a lista encurta ou cresce. Enter abre o jogo selecionado, o menu do jogo avisa quando falta uma licença, e a cópia de um AppID é confirmada.
- **Testes:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Melhorado – Primeiro a janela, depois o resto
- **A janela não trava mais depois do início:** a página de configurações, invisível, era montada a cada início e bloqueava a janela enquanto a biblioteca era lida. Agora isso acontece quando você abre a página. Em um teste com uma biblioteca de 8 segundos, a maior travada caiu de 8 segundos para meio segundo (Linux).
- **Um após o outro:** primeiro vêm os jogos em execução e a visão geral. O login da Steam, o catálogo da Steam e a verificação do perfil seguem um a um. A biblioteca também não espera mais até 20 segundos pelo navegador invisível que renova o login. Nas configurações gerais você pode escolher *Tudo de uma vez* e ajustar as pausas.
- **Corrigido – um início logo antes de uma atualização se perdia:** se você clicava em Iniciar e o programa reiniciava para atualizar enquanto ainda lia a biblioteca, a nova versão não sabia disso. Agora ela inicia os jogos. Depois de uma atualização, a biblioteca é lida uma vez em vez de duas.
- **Corrigido – a janela fechada agora termina de verdade:** em um PC, o programa da janela clássica continuava invisível depois de fechado e mantinha 2 GB reservados por horas. Agora ele termina logo depois de salvar, como a janela nova.
- **Testes:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Melhorado – Um quarto da memória
- **Muito menos RAM:** com todo o catálogo da Steam (317.000 apps) a janela usava 1.393 MB, agora 331 MB (medido no Linux).
- **Você escolhe:** em “Cache e catálogo da Steam” há *Automático*, *Tudo na RAM* e *Só a parte ativa* (210 MB no mesmo teste). *Automático* guarda tudo a partir de 24 GB de RAM instalada; o limite e o número de apps que ficam podem ser ajustados. Com *Só a parte ativa*, uma busca com filtros na loja leva alguns segundos.
- **Processos de jogo mais leves:** o pequeno processo de cada jogo não carrega mais as configurações. Com 32 jogos ao mesmo tempo isso soma.
- **Testes:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Corrigido
- **Janela nova e modo servidor:** responder “Sim” para encerrar um modo servidor em execução só exibia que ele tinha terminado. Agora ele termina de verdade.

## [2.0.1] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Corrigido – Qt
- **A nova janela (Qt) trava com muito menos frequência:** o trabalho em segundo plano dá passagem enquanto a janela é desenhada.
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Novo – Retrospectiva do ano
- **A ficha funcional do seu PC:** o botão *Retrospectiva do ano* na página de estatísticas abre uma pasta com cinco páginas: Ponto, Turnos, Tarefas, Méritos, Referência. Cada página pode ser salva como imagem.
- **Só o que está comprovado:** ela conta as sessões registradas e os horários de desbloqueio do Steam, não estima nada e diz a partir de que dia há dados. No primeiro início, lê sessões mais antigas do próprio registro do programa. Com várias contas Steam, ela pula isso, porque o registro não diz de quem era a sessão.
- **Seis opções:** por exemplo, o número de jogos na lista, ocultar os nomes dos jogos ou frases sóbrias em vez da piscadela.
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Corrigido – Lista de caches
- Um clique nos nomes de tags ou da Oficina na lista de caches volta a mostrar para que serve o cache, em vez de nada.
- **Testes:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Corrigido – A janela fica no seu monitor
- **Após uma atualização com a janela minimizada:** uma janela pequena podia abrir depois no monitor principal. Agora ela é colocada no lugar antes de ser minimizada.
- **Movida ou oculta:** uma janela maximizada movida para outro monitor com Win + Shift + seta abre lá na próxima vez, e uma janela oculta ao lado do relógio mantém seu último lugar.
- **Testes:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Corrigido – O tempo de jogo é contado uma só vez
- **Após parar ou pausar:** uma sessão não é mais somada a horas que a Steam já atualizou. Antes, esses jogos eram dados como concluídos e ficavam de fora no início seguinte, até o programa ser reiniciado.
- **Testes:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Alterado – Uma janela nova organizada e com zoom
- **Cada tarefa tem sua própria entrada no menu:** tempo de jogo, conquistas e *Pacotes grátis* agora ficam lado a lado, organizados em *Idle*, *Jogos* e *Resultados*. O menu mostra os nomes e quantos jogos estão rodando.
- **Trocar de visão troca de verdade:** depois de clicar nas conquistas, a lista antiga do tempo de jogo não fica mais parada enquanto o programa está ocupado. Os campos de busca voltaram a ficar acima das suas colunas.
- **Zoom:** aumente ou diminua as listas com os botões ao lado da busca, Ctrl + roda do mouse ou Ctrl + e Ctrl − (70–250 %). A janela inteira também pode ser ampliada (80–200 %, após reiniciar).
- **Configurações como no Windows:** compactas, no centro e divididas em cinco áreas em vez de esticadas pela tela toda. As atualizações têm sua própria página.
- **Testes:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Novo – Números de linha em todas as listas de jogos
- **Números bem à esquerda:** as listas *Tempo de jogo* e *Conquistas* agora contam suas linhas, como o Free Packages já fazia: números simples que mostram em que ponto da lista você está ao rolar. A contagem recomeça em 1 após cada nova ordem, aba ou busca.
- **Só orientação:** os números não ordenam nada; a ordem continua vindo do menu. Um clique em “#” não muda nada, e o campo de busca inútil acima dele no Free Packages sumiu.
- **Pode ser desligado:** nova opção nas configurações das duas janelas, salva como `row_numbers` no `config.json`.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

- **Testes:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Corrigido – A janela nova é fluida e mostra suas listas
- **Os filtros mostram seus jogos de novo:** *Em aberto*, *Concluídos* e os outros filtros de conquistas ficavam vazios ao clicar. *Free Packages*, o gerenciador de armazenamento e o mercado tinham o mesmo defeito. Uma troca leva agora poucos centésimos de segundo.
- **Rolagem refeita:** um único deslizamento que segue a roda na hora e não demora mais quando o programa está ocupado. Touchpads e rodas livres também deslizam. As linhas são desenhadas uma vez e depois só movidas.
- **As imagens já estão lá:** as imagens salvas de toda a biblioteca vão para a memória após o início. As que faltam são buscadas da Steam em segundo plano.
- **Tempo de jogo e conquistas trocam na hora,** e uma resposta lenta da Steam após um jogo com falha não segura mais a janela.
- **Ajustável:** sensação do deslizamento, linhas desenhadas, leitura antecipada, download antecipado e memória para imagens (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` em `config.json`).
- **Testes:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Corrigido – Janelas pequenas
- **Nova janela:** em uma janela estreita, as fileiras de botões continuam em uma segunda linha, o painel de filtros se recolhe e os nomes dos jogos continuam legíveis em vez de encolher para três letras.
- **Janela clássica:** a linha de status embaixo e os botões da importação do SteamDB ficavam fora da imagem e voltaram a aparecer. As fileiras de botões continuam em uma segunda linha, e os filtros dos *Free Packages* se recolhem em uma linha em uma janela baixa (um clique no título os abre).
- **Linha de comando e servidor:** configurações de família e de meta alteradas também são percebidas enquanto a biblioteca carrega.
- **Testes:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Alterado – Nova janela (Qt)
- **Fluida e moderna:** o programa abre com uma nova janela. As listas rolam suavemente e param em linhas inteiras, e o visual é igual no Windows, macOS e Linux. Todas as páginas e opções foram transferidas.
- **Designs e luz em movimento:** designs prontos ou suas próprias cores, e uma luz colorida que percorre a janela, os cartões ou a tabela. Tudo é ajustável e pode ser desligado.
- **Sem overlay gráfico:** a janela é desenhada sem Direct3D nem OpenGL, então o MSI Afterburner e o RivaTuner ficam de fora.
- **A janela clássica fica por enquanto:** *Janela clássica*, embaixo à esquerda, reinicia o programa com ela; *Nova janela (Qt)* nas configurações dela leva de volta. Os jogos em execução continuam.
- **Bom saber:** o download é maior porque inclui o Qt. Onde a nova janela não consegue abrir (por exemplo, macOS anterior ao 14), a clássica abre sozinha.
- **Corrigido – depois de uma pausa:** quando o programa pausava porque você estava jogando, outro dispositivo estava em uso ou um agendamento pedia, os jogos pausados terminavam logo após reiniciar e saíam da sessão. Agora eles continuam.
- **Testes:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Corrigido – Reinício após uma atualização
- **A janela pode ser usada na hora:** o catálogo da loja e a lista de preços são lidos em segundo plano. Antes, o programa podia mostrar “não está respondendo” por cerca de dez segundos após o início.
- **Jogos em execução não aparecem mais como parados:** até a nova versão assumi-los, o programa avisa isso. *Iniciar* fica bloqueado enquanto isso, para nenhum jogo rodar duas vezes.
- **Monitor certo:** uma janela maximizada abre no monitor em que estava, não no principal.
- **Testes:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Adicionado – Linha de comando e modo servidor
- **Digitar em vez de clicar:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` e outros controlam o programa em execução, com `--json` e códigos de saída para scripts.
- **Modo servidor:** `steam-idle serve` roda sem nenhuma janela, com as mesmas configurações, agendas, pausas, controle pelo celular e acesso de IA. Espera pela Steam, pausa quando ela some e encerra corretamente.
- **Imagem Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` com Steam e uma janela de navegador para o login. O login é você quem faz. Login e acúmulo de tempo no contêiner ainda não foram testados com uma conta real.
- **Ajustável:** novo grupo *Linha de comando e modo servidor* (`cli_*`, `server_*` em `config.json`). Conquistas exigem `--yes` toda vez.
- **Testes:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Corrigido – A roda do mouse rolava duas janelas ao mesmo tempo
- **Só a janela sob o mouse rola:** com a aba *Configurações* aberta, girar a roda numa segunda janela (saves, conquistas, listas, qualquer diálogo) também rolava a página de configurações atrás. A página ouvia cada evento de roda do programa inteiro. Agora ela só rola quando o mouse está sobre ela; uma caixa de texto ou lista da página que ainda pode rolar fica com a roda, e uma lista suspensa ou campo numérico não move mais a página ao mudar de valor.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Corrigido – A janela travava em "Procurar atualização"
- **Sem travamentos:** quando o Windows não deixa o programa gravar na própria pasta (geralmente uma instalação para todos os usuários em Arquivos de Programas), *Procurar atualização* – e a verificação automática a cada 6 horas – travava a janela inteira assim que encontrava uma versão nova. Os jogos continuavam em segundo plano até o programa ser fechado. A causa era o teste de gravação do atualizador embutido: o Windows responde "acesso negado" e a função de arquivos temporários do Python entende isso como "nome já usado" e tenta o próximo nome – até cerca de dois bilhões de vezes. Agora o teste grava um único arquivo de teste e responde na hora.
- **Importante para 1.3.8–1.4.3:** instale a 1.4.4 uma vez com o `…-Windows-Setup.exe` da página de versões; a janela de atualização da versão antiga travaria de novo.
- **Testes:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Adicionado – O programa fala 17 idiomas
- **15 idiomas novos:** francês, espanhol, italiano, português (Brasil), holandês, polonês, russo, ucraniano, turco, japonês, chinês (simplificado), chinês (tradicional), coreano, árabe e hindi se juntam ao inglês e ao alemão – todos os cerca de 1.530 textos do programa, com os mesmos marcadores (um teste confere cada um).
- **Segue o idioma do sistema:** *Configurações → Idioma* começa em *Auto / System* (recomendado). O programa usa então o idioma de exibição do Windows (no macOS/Linux a localidade do sistema) e volta ao inglês se esse idioma não estiver entre os 17. Qualquer idioma também pode ser escolhido à mão; o `config.json` guarda como `language` (vazio = automático). Uma troca vale depois de reiniciar, e o programa avisa.
- **Números e textos da Steam combinando:** idiomas que escrevem 1,5 usam vírgula decimal, e páginas da Steam e nomes de conquistas são pedidos no idioma escolhido (hindi usa inglês, porque a Steam não tem hindi).
- O árabe aparece da esquerda para a direita, porque o Tkinter não tem layout da direita para a esquerda. O programa Flutter continua falando inglês e alemão.
- **Testes:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Sem mudanças próprias – veja o [registro comum](CHANGELOG.md).
- **Testes:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Adicionado – Cache de todo o catálogo da Steam, caches em pasta própria
- **Catálogo completo da Steam (opcional, desligado por padrão):** *Configurações → Fazer cache de todo o catálogo da Steam* carrega a lista de apps e a contagem de conquistas de **todos os apps da Steam** (chave Web API + SteamID64) e faz a verificação do perfil Steam ("Steam is learning about this game") para cada jogo com conquistas – seus jogos primeiro. Um jogo novo já é conhecido quando chega. Salvo, ordenado de 0 a ∞, em `steam_catalog.json`.
- **Atualizar ou recriar:** *Atualizar catálogo* pergunta só por apps novos ou alterados (também automaticamente uma vez por dia); *Recriar catálogo …* apaga, após confirmação, `steam_catalog.json` e `profile_features_cache.json` e começa do zero. A primeira verificação completa do perfil leva cerca de dois dias em segundo plano (uma página da loja a cada 2,5 segundos); depois só jogos novos são adicionados.
- **Free Packages** reaproveita a contagem de conquistas do catálogo e não pergunta mais à Steam.
- **Pasta de cache:** todos os caches agora ficam em uma pasta própria, separados das configurações e do progresso – padrão `<pasta de dados>\cache`, qualquer outra pasta pode ser escolhida nas configurações. Caches existentes são movidos para lá uma vez, nada é sobrescrito nem baixado de novo; atualizações nunca mexem neles. Os dois programas usam a mesma pasta (chave `cache_dir` do `config.json`).
- **Testes:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Adicionado – Downloads nativos para Windows ARM64
- **Windows ARM64:** novos downloads para notebooks ARM (ex.: Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. A janela roda como código ARM64 nativo em vez da emulação x64 do Windows.
- **A parte do Steam continua x64:** a Valve só fornece a biblioteca do Steam (`steam_api64.dll`) para x64, e um programa ARM64 não consegue carregá-la. Por isso o pequeno worker por jogo continua x64 e roda na emulação do Windows, assim como o próprio Steam em notebooks ARM. Ele vem dentro do download ARM64 como `steam_worker_x64.exe`.
- **Atualizações continuam ARM64:** a versão ARM64 só se atualiza com arquivos ARM64; a versão x64 nunca os escolhe.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### Alterado – Todo arquivo JSON é legível e ordenado
- **Ordenado de A a Z e de 0 ao infinito:** todo arquivo de dados que o programa grava (configurações, listas de jogos concluídos, verificação do perfil Steam, caches da loja, preços …) agora lista as entradas em ordem de leitura: nomes em ordem alfabética, AppIDs pelo valor (9 antes de 10 antes de 100). Um jogo recém-verificado é colocado no seu lugar em vez de ir para o final.
- **Legível em todo lugar:** todos os arquivos JSON agora usam o formato legível com uma entrada por linha; nenhum é mais uma linha sem fim. O arquivo de log continua como está.
- **Ordem com significado permanece:** listas cuja ordem importa (regras de coleções, ordem de busca, históricos) a mantêm. Listas de AppIDs (lista de exclusão, AppIDs extras, exceções de pausa) são salvas ordenadas.
- **Igual nos dois apps:** Python e Flutter gravam exatamente o mesmo arquivo. Arquivos existentes são ordenados na próxima vez que forem salvos.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### Adicionado – Cada versão tem um pacote
- **Pacotes para cada versão:** o workflow *Record a deployment* agora também verifica se a versão tem seu pacote no ghcr.io. Se faltar, ele o constrói uma vez a partir da tag dessa versão e o publica. Só faltava o da 0.0.3; todas as outras versões já tinham um.
- **Deployments para cada versão:** todas as 111 versões, de 0.0.3 a 1.1.4, agora estão registradas como deployments no GitHub com link para a página da versão.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Alterado – Os .exe do Windows não parecem mais malware para o Microsoft Defender
- **Bootloader próprio:** o aprendizado de máquina do Microsoft Defender tomou o Portable da v1.1.4 por um "cavalo de Troia" – um alarme falso. A causa é o bootloader pronto do PyInstaller (o pequeno descompactador no início do .exe), idêntico byte a byte em milhares de malwares. Cada release agora compila o próprio bootloader a partir do código-fonte, e uma verificação interrompe o release se o original voltar.
- **Detalhes do arquivo:** cada .exe do Windows agora mostra editor (Rheinwolf), produto, versão e copyright (clique direito → *Propriedades* → *Detalhes*).
- **FAQ:** o que fazer quando o Defender ou outro antivírus acusa o programa.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Adicionado – Roadmap completo, cada versão vira um deployment
- **Roadmap completo de novo:** o roadmap no README (inglês e as 16 traduções) volta a listar cada versão publicada, de 0.0.2 a 1.1.4. Um novo teste garante que nenhuma versão saia sem a sua linha.
- **Deployments:** cada versão concluída agora é registrada como deployment do GitHub (ambiente *release*) com link para a página da versão, só depois que todos os arquivos foram enviados. Versões antigas podem ser registradas com o novo workflow *Record a deployment*.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Adicionado – Verificação do perfil Steam: explicada nas configurações + recomeçar
- **As configurações mostram a verificação:** abaixo de *Como o perfil Steam*, uma linha ao vivo diz o andamento (ex.: *1.514 de 2.600 jogos verificados – em andamento, no máximo cerca de 45 min*; ao terminar: quantos contam, quantos a Steam deixa de fora, quantos não têm página na loja), com uma explicação simples de por que o número começa como estimativa e fica exato jogo a jogo.
- **Recomeçar verificação …** (pergunta antes) apaga totalmente `profile_features_cache.json`, inclusive o backup, e verifica todos os jogos de novo – para quando o número parecer errado ou a verificação tiver parado com erros. Uma verificação ainda em andamento para e não pode gravar o arquivo antigo de volta.
- **Corrigido – número do perfil Steam alto demais:** os atalhos "mais de 100 conquistas" e "cartas colecionáveis Steam" valiam como "conta para o perfil" – errado em jogos antigos ("18+": 5.000 conquistas, "Deuterium Wars": cartas, ambos excluídos pela Steam). Agora a página da loja de cada jogo é lida; caches antigos esquecem uma vez as respostas "conta" e verificam de novo.
- **Testes:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Adicionado – Continuar ao lado do relógio + memória da janela
- **O que o X faz:** *Configurações → Extras → Botão X da janela*: perguntar sempre, continuar ao lado do relógio ou sair. A pergunta tem *Lembrar minha escolha*.
- **Ícone ao lado do relógio (área de notificação):** clique esquerdo = pequeno resumo nas cores do app (Tempo de jogo, Conquistas, Free Packages com estado, barra de progresso, números e tempo restante), clique duplo = abrir janela, clique direito = menu com o estado, *Abrir janela*, iniciar/parar Tempo de jogo e Conquistas, *Sair*. A dica mostra um resumo. Opcional: o botão Minimizar também esconde ali. Fala direto com o Windows, sem pacotes extras.
- **Memória da janela:** monitor, posição, tamanho e maximizada/tela cheia (**F11**) voltam no próximo início. Se aquele monitor sumiu, a janela abre no monitor principal em vez de fora da tela.
- **Início automático *minimizado*** vai para o lado do relógio quando o ícone está em uso.
- **Testes:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Corrigido – *Conectar Claude Desktop* com versões novas do Claude Desktop
- **Arquivo certo de novo:** versões novas do Claude Desktop moveram seus dados para `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. O botão ainda escrevia na pasta antiga, onde só resta um aviso de «mudança», então o Claude nunca via o programa. Agora ele encontra a pasta nova (diretamente ou pelo aviso) e escreve lá; depois da mudança, as pastas antigas não são tocadas.
- **«Conectado» diz a verdade:** uma entrada antiga numa pasta que o Claude não lê mais não conta mais como conectada.
- 🔒 Continua apenas com arquivos chamados `claude_desktop_config.json`, numa pasta `Claude` ou numa pasta `claude_<id>` diretamente dentro de `Claude-Data`. Do aviso só se usa o nome da pasta, nunca um caminho.
- **Testes:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Adicionado – Assistentes de IA (MCP)
- **Assistentes de IA (MCP):** O programa fala **MCP** (Model Context Protocol), o padrão aberto que Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio e muitos outros entendem. Uma interface para todas as IAs – nenhuma precisa da sua própria.
- *Configurações → Assistentes de IA (MCP) → Permitir assistentes de IA.* Clique em **Conectar Claude Desktop** – ou **Outros apps de IA…**, escolha seu app e copie o texto exibido.
- **Sempre (somente leitura):** estado dos três modos com tempo restante · buscar nas listas grandes (milhares de jogos) por nome, estado, progresso, horas ou conquistas abertas · estatísticas de uma lista · achar um jogo em todo lugar · o log (segredos filtrados) · eventos (ciclo terminado, meta atingida, pacotes adicionados) · este manual em 17 idiomas.
- **Só com *Permitir controle*:** iniciar/parar Tempo de jogo, Conquistas e Free Packages · recarregar a biblioteca · jogos ao mesmo tempo · iniciar/parar um jogo. Conquistas precisam ainda do seu *sim* no chat: a IA tem de perguntar antes.
- 🔒 Escuta **apenas em 127.0.0.1** – nada na sua rede ou na internet consegue alcançá-lo. Exige uma **chave própria** (não o código do celular). 10 chaves erradas bloqueiam por um minuto. *Nova chave* desconecta apps que usam a URL; os conectados via `--mcp` leem a chave sozinhos. Nunca entrega a chave da Steam Web API, cookies de login, o código do celular nem seu segredo. Linhas do log são filtradas.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Adicionado – Contagem de conquistas como o perfil Steam
- **Duas contagens, cada uma pode ser ligada ou desligada:** *Biblioteca inteira* soma cada conquista de cada jogo que você possui (como antes). *Como o perfil Steam* deixa de fora os jogos cuja página na loja diz "Steam is learning about this game" – a Steam não os conta nos números de conquistas e jogos concluídos do perfil, por isso o perfil mostrava menos. Os dois interruptores ficam nas Configurações ao lado de *Desbloqueio natural*; *Por que dois números?* explica em detalhes.
- **Como o app descobre:** mais de 100 conquistas ou cartas colecionáveis Steam sempre contam; caso contrário, a página da loja é lida uma vez (uma página a cada 2 segundos, para a Steam nunca bloquear) e guardada em `profile_features_cache.json` (compartilhado pelos dois programas).
- **Testes:** 9 testes novos (`test_profile_features.py`), 579 no total.

## [1.0.8] – 2026-12-20

### Adicionado – Alvo combinado: jogos pagos pelo preço, o resto pelo tempo de jogo
- **Novo modo de alvo *Combinado*:** jogos com preço rodam até a meta de preço por hora (por exemplo 0,00 €/h); jogos gratuitos, licenças gratuitas, apps, ferramentas e jogos sem preço, até o tempo de jogo alvo fixo – os dois na mesma execução.
- **Início seguro:** enquanto os preços carregam, nada começa; com tempo alvo 0, só rodam os jogos com preço.
- **Mudar o alvo durante a execução:** trocar entre tempo fixo, infinito, preço por hora e combinado (ou mudar as horas ou a meta €/h) com o Playtime rodando agora pede confirmação. Depois de um sim, a fila é refeita e os jogos em execução cujo tempo restante muda reiniciam na hora com o novo tempo restante – o tempo já rodado conta.
- **Testes:** 6 testes novos (`test_price_target.py`, `test_live_retarget.py`), 570 no total.

## [1.0.7] – 2026-12-20

### Adicionado – Tempo restante total para os três modos
- **Um só horário de término para tudo:** Uma nova faixa *Tempo restante total (todos os modos)* no topo da visão geral diz quanto tempo falta até o Free Packages resgatar tudo, todas as conquistas serem desbloqueadas e cada jogo atingir suas horas-alvo. Os modos rodam lado a lado, então não é a soma dos três ETAs, e sim o momento em que o modo mais lento termina – o *gargalo*, mostrado ao lado da data.
- **Calculado em paralelo:** os jogos resgatados chegam na velocidade medida do Free Packages, um jogo com conquistas é desbloqueado primeiro e depois idlado, Conquistas e Tempo de jogo mantêm seus próprios limites e dividem as 32 vagas da Steam. Seu ritmo diário transforma o tempo de execução numa data real. Sem nada rodando, mostra uma prévia das etapas do Free Packages marcadas. Passe o mouse por cima para ver o cálculo passo a passo.
- **Testes:** 13 testes novos (`test_total_eta.py`, casos compartilhados com o programa Flutter), 564 no total.

## [1.0.6] – 2026-12-20

### Alterado – a página de Configurações aproveita a largura de telas grandes
- **Até três colunas:** em uma janela larga (a partir de cerca de 2100 px, por ex. um monitor de 32" em tela cheia) a aba Configurações mostra seus grupos em três colunas, a partir de cerca de 1300 px em duas e abaixo disso em uma, como antes. A coluna de cada grupo é fixa, então nada pula de lugar.
- **Linhas quebram em vez de serem cortadas:** fileiras de botões e campos que não cabem mais em uma coluna mais estreita continuam na linha seguinte, e textos de ajuda longos se ajustam à largura da coluna.
- **Testes:** 3 testes novos (`test_settings_layout.py`), 551 no total.

## [1.0.5] – 2026-12-19

### Corrigido – “sessão expirada” mesmo com você logado
- **Chega de falso “sessão expirada”:** depois de uns 30 pacotes em poucos minutos, a Steam passava a mandar os seguintes para a página de login, embora o login estivesse certo (a verificação dizia *logado* toda vez). O app achava que a sessão tinha expirado, renovava de novo e de novo e no fim pedia cookies novos. Agora ele confere o login: logado, mas mandado para a página de login = limite de ativações da Steam, então começa a espera normal e a sessão fica como está.

### Alterado – Free Packages só adiciona pacotes
- **Chega de pipeline automática:** *Iniciar* em Free Packages agora só adiciona pacotes – com a espera (cooldown) e, se ligado, o loop contínuo que busca os próximos pacotes depois da espera. Os botões *Recarregar biblioteca*, *Desbloquear conquistas* e *Acumular tempo de jogo* saíram: Conquistas e Tempo de jogo são iniciados nas próprias abas, e Free Packages não assume mais esse trabalho. Configurações antigas são desligadas automaticamente.
- **Testes:** 7 testes novos (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 no total.

## [1.0.4] – 2026-12-19

### Corrigido – Cada release contém exatamente a sua própria versão
- **A release compila o commit certo:** cada etapa de build de uma release agora pega exatamente o commit que a iniciou. Antes ela pegava o que `main` apontava no início, então um pull request mesclado durante o build podia sair com o número de versão anterior, ou uma versão era pulada (a v1.0.0 ficou assim sem downloads).
- **Testes:** 3 testes novos (`test_release_workflow.py`), 541 no total.

## [1.0.3] – 2026-12-19

### Corrigido – os pacotes são adicionados na ordem que a lista mostra
- **O topo visível vem primeiro:** com *busca na loja: mais recentes* e a lista ordenada por conquistas, o app pegava os títulos mais novos (muitas vezes sem número de conquistas conhecido, ou seja, bem abaixo na lista) enquanto o topo não se mexia. Agora ele pega os pacotes exatamente na ordem da lista: o primeiro título é verificado, adicionado e sai de *Abertos*, e o próximo sobe.
- **Testes:** 3 testes novos (`test_claim_follows_view.py`), 538 no total.

## [1.0.2] – 2026-12-19

### Corrigido – Salvamento à prova de falhas, os dois programas ao mesmo tempo
- **Chega de arquivos perdidos ou gravados pela metade:** cada arquivo de dados (configurações, jogos concluídos, histórico de pacotes grátis, caches, certificado do controle remoto …) é gravado num arquivo temporário com nome único, verificado e só então substituído. Uma falha, queda de energia ou disco cheio mantêm a versão anterior.
- **Reparo automático:** a última versão boa fica como `<arquivo>.bak`. Um arquivo danificado é restaurado ao iniciar, o danificado fica como `<arquivo>.corrupt` e o programa avisa você.
- **Python e Flutter ao mesmo tempo:** o salvamento grava só as configurações alteradas e mantém o que o outro programa mudou nesse meio-tempo (mesma configuração: vale o salvamento mais recente); as listas de jogos concluídos são mescladas.
- **Falhas ao salvar são mostradas:** disco cheio ou falta de permissão de gravação agora geram uma mensagem clara em vez de falhar em silêncio.
- **Mais segredos ocultos no log:** o token e o código de pareamento do controle remoto e a chave do IsThereAnyDeal também são mascarados.
- **Release só com testes verdes:** uma release só é gerada depois que todos os testes Python e Flutter passaram.
- **Documentação:** introdução, banner e títulos do README corrigidos nos 17 idiomas; a página wiki *Dados e privacidade* explica o salvamento seguro.
- **Testes:** 35 testes novos (salvamento seguro, compatibilidade das configurações com o programa Flutter por dados de teste comuns, textos da interface, AppIds dos Setups), 535 no total.

## [1.0.1] – 2026-12-19

### Alterado – Design Alpha: lista de arquivos copiados no lugar da animação
- **Setup Design Alpha – lista de arquivos ao vivo:** na página de instalação, o Setup Design Alpha agora mostra cada arquivo que acabou de copiar, em uma lista que rola sozinha, com um contador (*123 arquivos copiados*). O cometa girando saiu. O Setup normal não muda.
- **Testes:** testes do Setup atualizados, 500 no total.

## [1.0.0] – 2026-12-19

### Corrigido – Acesso Antecipado não era reconhecido, um cooldown errado
- **Acesso Antecipado agora é reconhecido:** a 0.9.8 ainda escrevia "sem SubID gratuito" para Idle Medieval Tavern. O motivo: toda página da loja Steam tem uma regra de estilo que cita a caixa de compra, mesmo quando a página não tem nenhuma, e a verificação achava que era uma. Agora só conta uma caixa de compra de verdade, então a lista diz *Acesso Antecipado sem opção de compra – não é mais vendido a novos jogadores*. Quando `/api/appdetails` não sabe nada de um app (jogos retirados), a própria página da loja também é lida em vez de "sem página da loja para sua conta".
- **Playtests fechados:** Gridiron, NightSpawn e páginas parecidas só oferecem *Solicitar acesso* – a lista agora diz *playtest fechado – só por "Solicitar acesso" na página da loja*.
- **A Steam decide o limite, não nosso contador:** o contador próprio (cerca de 30 a cada 90 minutos) só estima o limite da Steam; adições manuais e o outro app podem adiantá-lo (mostrava 32/30 enquanto adicionar à mão ainda funcionava). Quando ele diz "cheio", o próximo pacote é tentado mesmo assim: se a Steam aceitar, a Steam decide a partir daí até ela mesma informar o limite – só então começa o cooldown.
- **Testes:** 8 testes novos (`test_store_page_reason_real.py`), 500 no total.

## [0.9.9] – 2026-12-19

### Alterado – Setup mais esperto, visual novo opcional
- **O programa em execução é fechado primeiro:** antes de instalar, o Setup do Windows verifica se o programa está rodando a partir da pasta de instalação e pergunta se deve fechá-lo. Primeiro ele fecha com suavidade (como clicar no X, para o idle parar de forma limpa) e à força se ainda estiver aberto após 6 segundos. Cópias Portable em outros lugares continuam rodando.
- **Atalho da área de trabalho na atualização:** uma atualização agora mostra a caixa *Manter o atalho da área de trabalho*, marcada quando o atalho está na sua área de trabalho. Desmarque e o atalho é removido. O Setup combo faz o mesmo para os dois programas.
- **Design Alpha:** um Setup extra `…-Setup-Design-Alpha.exe` com um novo visual escuro (imagem de fundo, página de boas-vindas, fade-in, animação durante a instalação). Ele instala exatamente o mesmo programa.
- **Testes:** 5 novos testes do Setup (`test_combo_installer.py`), 492 no total; o teste a seco no Windows agora também verifica o fechamento e o atalho.

## [0.9.8] – 2026-12-19

### Alterado – Um motivo claro para cada título sem licença gratuita
- **Motivos claros em vez de "sem SubID gratuito":** quando uma página da loja não oferece nada para adicionar, a lista agora diz por quê: *custa dinheiro (17,49€, -75%)* para jogos só em promoção ou em fim de semana grátis, *Acesso Antecipado sem opção de compra – não é mais vendido a novos jogadores*, *retirado da venda*, *ainda não lançado (em breve)*, *free-to-play só pelo cliente Steam* ou *sem opção de compra na página – removido ou não vendido na sua região*. Títulos pagos vão para o grupo *custa dinheiro* e são verificados de novo após uma semana. Entradas puladas antes mantêm o texto antigo até você usar *Tentar pulados de novo*.
- **Testes:** 10 testes novos (`test_no_free_sub_reason.py`), 487 no total.

## [0.9.7] – 2026-12-19

### Corrigido – Contadores durante a busca, janelas no monitor certo
- **Contadores durante a busca:** *Carregados / Total* mostra o total da Steam com um *~* até todas as páginas serem carregadas (a Steam só estima esse número), e *abertos* conta só títulos já carregados – o mesmo número da aba *Abertos*, por ex. *10.530 abertos · ~13.104 ainda não carregados*. Antes, títulos ainda não carregados contavam como abertos (23.634 em vez de 10.530). A linha de progresso diz *Carregados: 11.600 / ~24.704*.
- **Janelas abrem no monitor certo:** janelas extras (janela Recarregar, histórico, limpeza de licenças …) e mensagens abrem centralizadas sobre a janela do programa, no mesmo monitor. Antes, o Windows as colocava no canto superior esquerdo do monitor principal – com o programa em tela cheia num segundo monitor, parecia que tinha travado.
- **Testes:** 8 testes novos (`test_dialog_place_and_counts.py`), 477 no total.

## [0.9.6] – 2026-12-19

### Alterado – Tentar de novo conquistas protegidas
- **Botão mudou de lugar:** *Tentar protegidas de novo* não fica mais entre as abas de Conquistas como se fosse outra aba. Ele só aparece na aba *Verificado – protegido*, afastado e sem número: *🔁 Tentar de novo ▾* abre um menu com *Todos os títulos protegidos (n)*. Um único título volta para *Abertos* com clique direito › *🔁 Tentar de novo este título protegido*.
- **Testes:** 4 testes novos (`test_retry_protected_menu.py`), 469 no total.

## [0.9.5] – 2026-12-19

### Alterado – O cache dos Free Packages é legível
- **Arquivos de cache legíveis:** `free_cache.json` (busca de Free Packages) e `appdetails_cache.json` (preços, jogos base) agora são salvos como uma lista organizada: recuada, um item por linha, em vez de uma linha sem fim. Você pode abri-los em qualquer editor de texto e rolar para baixo. Arquivos existentes ficam legíveis na próxima vez que forem salvos (qualquer busca ou *🔄 Recarregar*). O programa lê os dois formatos.
- **Testes:** 3 testes novos (`test_readable_json.py`), 465 no total.

## [0.9.4] – 2026-12-19

### Adicionado – Tentar de novo conquistas protegidas, recarga real dos Free Packages, destaque
- **Tentar protegidas de novo:** as abas de Conquistas têm um botão novo *🔁 Tentar protegidas de novo (n)*, como *Tentar ignorados de novo* em Free Packages. Ele manda cada título de *Verificado – protegido* de volta para *Abertos*, e a próxima rodada de Conquistas o verifica de novo com a lista atual da Steam. Conquistas que a Steam marca como protegidas (só servidor) continuam impossíveis de desbloquear por qualquer ferramenta – tentar de novo ajuda quando um jogo foi atualizado ou algo falhou antes.
- **🔄 Recarregar começa mesmo do zero:** uma pequena janela pergunta o que apagar: cache de busca (lista, total, número de conquistas), cache de detalhes do app (preços, jogos base), ignorados automáticos (custa dinheiro, falta o jogo base, sem pacote grátis …) e, se quiser, seus próprios ignorados. A escolha é lembrada. Títulos já adicionados sempre ficam. Os contadores começam em 0 e crescem de novo enquanto toda a Loja é percorrida. *⚡ Carregar TUDO*, ao contrário, mantém tudo e só continua de onde a última busca parou.
- **O destaque some:** um clique fora de uma lista (acima, num botão, em outra lista) ou numa parte vazia da lista agora remove a linha destacada. Escolher um item do menu do clique direito a mantém.
- **Erros de atualização voltam a aparecer:** se o download de uma atualização falhar, a janela mostra a mensagem de erro em vez de travar em silêncio.
- **Testes:** 12 testes novos (`test_retry_protected_reload.py`), 462 no total.

## [0.9.3] – 2026-12-19

### Corrigido – Free Packages: jogos base gratuitos, jogos pagos, botão Tentar de novo
- **Primeiro o jogo base gratuito:** quando um DLC precisa de um jogo base que é gratuito (free-to-play ou brinde a -100 %), o programa adiciona primeiro o jogo base e depois o DLC, em vez de pular o DLC para sempre. Alguns free-to-play (ex.: *Simutrans*) só podem ser adicionados no cliente Steam – aí o DLC avisa, e clique direito › *Adicionar jogo base no Steam (cliente)* abre a janela de instalação do Steam (feche-a, o jogo fica na biblioteca).
- **Pulados voltam sozinhos:** DLCs que esperam um jogo base voltam para *Abertos* assim que você tiver o jogo base.
- **Jogos pagos não são mais tentados:** a busca "grátis" do Steam também lista jogos em fim de semana grátis ou teste (ex.: *Battlefield 6* por 17,49 €). Agora são pulados como *Custa dinheiro* antes mesmo de procurar uma licença.
- **Botão Tentar de novo consertado:** *Tentar pulados de novo ▾* abre um menu: todos os pacotes pulados (exceto os já seus e os pulados à mão) ou um tipo de motivo, cada um com a contagem. Antes só recuperava os "recusados" e parecia não fazer nada. "Custa dinheiro" é verificado de novo após uma semana.
- **Testes:** 13 testes novos (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Corrigido – DLC e mods sem o jogo base
- **Jogo base detectado corretamente:** mods da comunidade (ex.: *Turok 2: Rok Match*) agora também são verificados – os dados da loja Steam não informam jogo base para eles, então o programa o lê na página da loja. Quando o serviço app-details da Steam está ocupado (cerca de 200 consultas a cada 5 minutos), a página da loja é consultada no lugar: um DLC não escapa mais.
- **Um HTTP 500 vazio não é mais um "possível cooldown":** a Steam recusa um DLC sem jogo base com um HTTP 500 vazio. O programa verifica a loja na hora; se faltar o jogo base, o pacote é pulado de vez (*needs the base game … – Steam refused the claim*) e não conta para a suspeita de cooldown. Se a Steam enviar uma frase própria, ela é mostrada palavra por palavra.
- **Pulado continua pulado:** pacotes salvos como pulados não reaparecem mais no topo da aba *Abertos* com um antigo rótulo *Erro* depois de *Tentar de novo todos os recusados*. Resgatar um único pacote manualmente usa as mesmas verificações.
- **Testes:** 13 testes novos (`test_dlc_base_game.py`), 437 no total.

## [0.9.1] – 2026-12-19

### Adicionado – Iniciar com o PC e continuar após reiniciar
- **Início automático:** *Configurações › Iniciar com o PC* cria uma entrada de login para esta edição (registro do Windows *Run*, pasta autostart do Linux, LaunchAgent do macOS; sem direitos de administrador). Opções: *depois continuar o idle* (ligado) espera o Steam rodar mais uma folga (60 s, ajustável) e reinicia Tempo de jogo e/ou Conquistas se estavam rodando antes do reinício; *minimizado* (ligado). O botão Parar apaga o lembrete (`resume.json`, compartilhado pelas duas edições); fechar a janela não, então uma queda de energia ou um reinício do Windows Update não encerra mais uma sessão longa.
- **Testes:** 13 testes novos (`test_autostart.py`), 424 no total.

## [0.9.0] – 2026-12-19

### Docs – Wiki completa
- **12 páginas de wiki em 17 idiomas:** instalação, primeiros passos, tempo de jogo, conquistas, Free Packages, ferramentas extras, controle pelo celular, referência de configurações (cada configuração com seu padrão), dados e privacidade, perguntas frequentes e solução de problemas, guia do desenvolvedor.
- **Sempre atual:** cada mudança em um recurso ou configuração atualiza a wiki no mesmo pull request; um novo teste (`tests/test_wiki.py`) verifica que cada página existe em todos os idiomas e que os links da wiki funcionam.
- **Nada muda no programa em si.**

## [0.8.9] – 2026-12-19

### Corrigido – Free Packages continua após uma queda de internet
- **Sem erros falsos:** quando a internet cai, os pacotes não são mais marcados como falha ("store page network error"). O programa percebe que a Steam está inacessível, mostra "📡 Sem internet 0:12:34" e espera.
- **Retoma sozinho:** verifica a cada 10–60 segundos e continua com o mesmo pacote assim que a conexão volta; o log informa quando ela caiu e quando voltou. Uma queda não conta mais como recusa da Steam, então não pode simular um cooldown nem pular pacotes bons.
- **Varredura da loja:** uma queda não gasta mais as tentativas da varredura – ela pausa e continua de onde parou.
- **Testes:** 10 testes novos (`test_offline_resume.py`), 406 no total.

## [0.8.8] – 2026-12-19

### Docs – Wiki retirado por enquanto
- **Chegou cedo demais:** o wiki da v0.8.7 saiu por enquanto, para que a v0.8.9 possa vir primeiro. Ele volta completo na v0.9.0.
- **Nada muda no programa em si.**

## [0.8.7] – 2026-12-19

### Docs – Wiki completa
- **12 páginas de wiki em 17 idiomas:** instalação, primeiros passos, tempo de jogo, conquistas, Free Packages, ferramentas extras, controle pelo celular, referência de configurações (cada configuração com seu padrão), dados e privacidade, perguntas frequentes e solução de problemas, guia do desenvolvedor.
- **Sempre atual:** cada mudança em um recurso ou configuração atualiza a wiki no mesmo pull request; um novo teste (`tests/test_wiki.py`) verifica que cada página existe em todos os idiomas e que os links da wiki funcionam.
- **Nada muda no programa em si.**

## [0.8.6] – 2026-12-19

### Documentação – Padrões da comunidade e wiki
- **Arquivos da comunidade:** novo código de conduta, guia de contribuição, política de segurança (como relatar uma vulnerabilidade em particular), declaração de acessibilidade e página de suporte – todos em 17 idiomas.
- **Modelos do GitHub:** formulários para bugs e pedidos de recursos, um link para relatos de segurança privados e uma checklist de pull request.
- **Wiki:** início, instalação e perguntas frequentes em 17 idiomas; as páginas ficam em `docs/wiki/` e são copiadas automaticamente para o wiki do GitHub a cada push.
- **Nada muda no programa em si.**

## [0.8.5] – 2026-12-19

### Adicionado – Painel de estatísticas
- **Nova página Estatísticas:** títulos, jogados vs. nunca iniciados, tempo total, média e mediana por jogo jogado, um gráfico da distribuição do tempo de jogo e seus jogos mais jogados. Conquistas: desbloqueadas do total, jogos perfeitos, jogos iniciados e progresso médio.
- **Valor da conta como no SteamDB:** valor da biblioteca pelo preço normal, preço atual e menor preço de todos os tempos (chave IsThereAnyDeal), valor dos jogos nunca jogados, seu preço por hora geral, quantos jogos já arredondam para 0,00 €/h e duas listas: horas mais caras e jogos quase em 0,00 €/h. *Carregar preços* busca preços da loja sem chave de API; preços próprios sempre vencem.
- **Testes:** 6 testes novos (`test_stats_dashboard.py`), 396 no total.

## [0.8.4] – 2026-12-19

### Segurança – Atualizações e controle pelo celular mais seguros
- **Atualizações verificadas:** o atualizador integrado só baixa do GitHub via HTTPS, confere o checksum SHA-256 que o GitHub publica para cada arquivo e recusa um arquivo que não bate, antes de o Setup iniciar com direitos de administrador. Os downloads vão para uma pasta temporária nova e privada, e um nome de arquivo não consegue mais apontar para fora dela.
- **Controle pelo celular:** respostas de erro não trazem mais o texto interno do erro (podia revelar nomes de pastas do PC), e a lista de tentativas com código errado é limitada para que muitos endereços não encham a memória.
- **Análise de código conferida:** os 118 alertas do code scanning do GitHub (CodeQL) foram revisados. São alarmes falsos: os caminhos "não controlados" vêm das suas próprias configurações, variáveis de ambiente, testes e scripts de build, e os programas sempre são iniciados sem shell. O único ponto que valia reforçar foi corrigido: o local da AppImage no Linux só é aceito se apontar de fato para um arquivo `.AppImage`.
- **Testes:** 6 novos testes para o download de atualizações (checksum errado, servidores estranhos, redirecionamentos, nomes de arquivo inseguros).

## [0.8.3] – 2026-12-19

### Adicionado – Meta de idle "preço por hora"
- **Nova meta por jogo:** em vez de um tempo-alvo fixo, cada jogo pode rodar até seu preço por hora atingir uma meta (Configurações › Meta). Padrão 0,00 €: o jogo roda até preço ÷ horas arredondar para 0,00 € (abaixo de 0,005 €), ex.: 0,49 € → 98 h, 1,79 € → 358 h. Um limite máximo opcional impede que jogos caros precisem de milhares de horas. Jogos grátis e sem preço ficam de fora.
- **Quatro fontes de preço:** preço normal da Steam (padrão), preço atual com promoção, menor preço da Steam de todos os tempos (IsThereAnyDeal, exige sua própria chave grátis; sem ela vale o preço normal) ou só seus preços. Os preços da loja vêm sem chave de API e ficam um dia em cache em `prices_cache.json`.
- **Preços próprios:** clique direito num jogo › *Informar meu preço* ou importar um CSV (`AppID;preço` ou `nome;preço`). Um preço próprio sempre vence e fica em `own_prices.json`, compartilhado pelos dois apps. A visão geral mostra a meta de cada jogo (ex.: 12,3 / 98).
- **Testes:** 8 testes novos (`test_price_target.py`), 384 no total.

## [0.8.2] – 2026-12-19

### Segurança – Certificados de bibliotecas comprovadas
- **Sem criptografia própria:** a chave e o certificado do controle remoto pelo celular agora são criados pelo pacote `cryptography` (OpenSSL) em vez dos nossos próprios cálculos de curva.
- **Nada muda para você:** os mesmos arquivos, celulares pareados continuam funcionando, a impressão digital só muda quando um novo certificado já estava previsto.
- **Executar pelo código-fonte:** `start.bat` / `start.sh` instalam `cryptography` sozinhos se faltar; sem ele, o controle remoto funciona sem criptografia e avisa no log.
- **Testes:** testes de certificado reescritos (verificados com OpenSSL), 376 no total.

## [0.8.1] – 2026-12-19

### Alterado – Estimativa de tempo mais inteligente (ETA)
- **Free Packages em etapas:** a estimativa divide a lista aberta em resgates esperados e pulos rápidos (aprendidos das suas execuções) e começa pelo limite real da Steam de cerca de 30 licenças a cada 90 minutos (≈ 20 por hora) em vez da configuração do contador do app. Depois usa a sua velocidade medida; dias recentes contam mais.
- **Ritmo diário:** o programa aprende em quais horas ele realmente roda. O horário de término agora é uma data real do calendário em vez de "se o PC nunca dormir".
- **Explicado ao passar o mouse:** aponte para um cartão de ETA para ver cada etapa: pacotes abertos, resgates e pulos esperados, velocidade medida, tempo puro, seu ritmo e uma faixa realista.
- **Tempo de jogo e conquistas:** enquanto o Free Packages roda, o cartão também mostra o tempo incluindo os jogos que ainda vão chegar. As conquistas aprendem o tempo de inicialização e os segundos por conquista (um minúsculo modelo linear – um neurônio artificial).
- **Arquivo de aprendizado compartilhado:** os dois programas leem e gravam o mesmo `eta_stats.json` (versão 2) e mantêm os dados um do outro.
- **Testes:** 5 testes novos, 376 no total.

## [0.8.0] – 2026-12-19

### Adicionado – Organização opcional da biblioteca, limpeza de licenças grátis mais esperta
- **Organizar coleções (opcional):** um novo botão nas Configurações cria coleções extras da Steam pelas regras que você marcar: gênero principal da loja, tempo de jogo (nunca / menos de 1 h / 1–10 h / mais de 10 h), instalado neste PC, licenças grátis / apps e 100 % das conquistas. Por padrão nada acontece. Suas próprias coleções e ordenações nunca são tocadas: o app só grava e remove coleções que ele mesmo criou (marcadas por um prefixo). A Steam precisa estar fechada, cada gravação faz um backup antes e *Restaurar backup* o devolve.
- **A limpeza de licenças grátis sabe o que há em um pacote:** novas colunas *Tipo* (jogo, demo, DLC, software, outro) e *Conquistas*, lidas da loja Steam e guardadas por 30 dias, mais um filtro por tipo, ex.: só *Demo*.
- **Jogos com conquistas ficam protegidos:** *Proteger jogos com conquistas* vem ligado. Essas licenças aparecem em cinza, não podem ser marcadas e ficam de fora da remoção: jogos grátis com conquistas ficam, demos podem sair.
- **Testes:** 12 testes novos (`test_collections_tidy.py, test_license_cleanup.py`), 371 no total.

## [0.7.9] – 2026-12-19

### Corrigido – Horas dos jogos em execução exibidas altas demais
- **Horas dos jogos em execução:** enquanto um jogo estava em idle, a visão geral somava todo o tempo de execução ao número da Steam. Mas a biblioteca é recarregada a cada poucos minutos e o número da Steam já contém parte da sessão – ela era contada duas vezes. Um jogo mostrava, por ex., 30,8 / 26 h quando na verdade tinha 25,9 h, e parecia que a parada na meta não funcionava. A parada sempre esteve certa (cada jogo roda só até a meta + 6 min). Agora a lista mostra *horas no início + tempo rodado* (o número da Steam só vence se for maior).
- **Testes:** 3 testes novos (`test_live_hours.py`), 348 no total.

## [0.7.8] – 2026-12-19

### Adicionado – Gerenciador de saves
- **Saves:** um novo botão nas Configurações lista cada jogo com saves do Steam Cloud neste PC (arquivos, tamanho, última alteração). Faça backup dos jogos escolhidos ou de todos como arquivos ZIP numa pasta à sua escolha, mantenha os N mais recentes por jogo e restaure qualquer backup. Para levar a outro PC, copie a pasta, escolha-a lá e restaure. Os dois apps usam o mesmo formato ZIP.
- **Restauração segura:** antes de cada restauração os arquivos atuais são salvos primeiro (essas cópias de segurança nunca são apagadas), arquivos que não estão no backup ficam onde estão, caminhos inseguros num ZIP são recusados e o app avisa se a Steam ainda estiver aberta.
- **Corrigido:** o botão *Abrir* ao lado da pasta de dados mostrava desde a v0.7.6 o texto do botão de espaço em disco.
- **Testes:** 12 testes novos (`test_savegames.py`), 345 no total.

## [0.7.7] – 2026-12-19

### Segurança – Controle remoto pelo celular criptografado
- **HTTPS com certificado próprio do PC:** o controle remoto pelo celular agora é criptografado (TLS). O programa cria o próprio certificado na primeira execução; os dois programas o compartilham (`remote_tls_cert.pem` ao lado de `config.json`).
- **Pinning:** o QR code traz a impressão digital do certificado. O app só aceita esse certificado, então ninguém no mesmo Wi-Fi consegue espionar ou se passar pelo seu PC. *Configurações → Controle remoto pelo celular* mostra a impressão digital.
- **Novo certificado – você escolhe:** *nunca*, *a cada início* (padrão) ou *a cada X dias/semanas*. Celulares pareados adotam o novo sozinhos, protegidos por um segredo do QR – sem novo escaneamento.
- **Navegador:** o controle web avisa uma vez por certificado (autoassinado); é esperado. A criptografia pode ser desligada.
- **Testes:** 11 testes novos, 344 no total.

## [0.7.6] – 2026-12-19

### Adicionado – Espaço em disco e instalações
- **Espaço e instalações:** um novo botão nas Configurações abre uma janela com cada pasta de biblioteca da Steam (espaço livre e barra de ocupação), cada jogo instalado por tamanho com a data da última vez jogado, e os botões *Abrir pasta* e *Desinstalar na Steam* (quem desinstala é a Steam).
- **Restos:** cache de shaders e arquivos do Workshop de jogos que não estão mais instalados, além de downloads abandonados e pastas temporárias, com o tamanho. Os restos marcados vão só para a lixeira (Windows, macOS, Linux) – nunca apagados de vez e nunca uma pasta de jogo.
- **Testes:** 7 testes novos (`test_storage.py`), 333 no total.

## [0.7.5] – 2026-12-19

### Adicionado – Lista de desejos e alarme de ofertas
- **Lista de desejos:** um novo botão *Lista de desejos …* na aba Free Packages mostra sua lista de desejos da Steam com os preços de hoje, os descontos e quando cada oferta termina – maior desconto primeiro. Clique duplo abre a página da loja.
- **Alarme de ofertas:** defina um desconto mínimo (padrão 50 %) e/ou um preço limite e de quanto em quanto tempo verificar (horas, 0 = desligado). Novas ofertas vão para o log uma vez por preço; quando uma oferta acaba o jogo é esquecido, para a próxima ser avisada de novo (`wishlist_alerts.json`). Funciona sem o login do Free Packages – a lista precisa ser pública ou uma chave Web API informada.
- **Testes:** 8 testes novos (`test_wishlist.py`), 326 no total.

## [0.7.4] – 2026-12-19

### Adicionado – Resgatar muitas chaves Steam de uma vez
- **Resgatar chaves:** um novo botão *Resgatar chaves …* na aba Free Packages abre uma janela. Cole qualquer texto (e-mail, página de bundle, lista) – o app encontra cada chave Steam e as resgata uma após a outra na sua conta, com alguns segundos de intervalo, usando o login do Free Packages.
- Cada chave mostra seu resultado (resgatada, já possuída, inválida, já usada, falta o jogo base, bloqueada por região …). Ao atingir o limite por hora da Steam o app para e o resto fica *aguardando*. O histórico `keys_redeemed.json` guarda as chaves só abreviadas (`ABCDE-*****-*****`).
- **Testes:** 8 testes novos (`test_key_redeem.py`), 318 no total.

## [0.7.3] – 2026-12-19

### Adicionado – A steamclient64.dll da própria Steam
- **A biblioteca da própria Steam:** além do `steam_api64.dll` de um jogo, o app agora pode falar com a Steam pelo `steamclient64.dll` do próprio cliente Steam (como o Steam Achievement Manager). Ela sempre combina com a sua versão da Steam e não precisa de nenhum jogo instalado.
- *Automático* (padrão) continua usando o `steam_api64.dll` de um jogo e só muda para a biblioteca da Steam quando não encontra nenhum. *Sempre a da Steam* (Configurações) a usa toda vez.
- **Testes:** 8 testes novos (`test_steamclient.py`), 310 no total.

## [0.7.2] – 2026-12-19

### Adicionado – Pausa quando você mesmo joga
- **Pausa quando você mesmo joga:** a cada 10 segundos o app verifica quais apps da Steam estão rodando (registro do Windows, registry.vdf no Linux). Se roda um jogo que o app não iniciou, Tempo de jogo, Conquistas e o farm de cartas pausam – os jogos param e os interrompidos voltam ao início da fila com o tempo já rodado.
- Cerca de 20 segundos depois de você fechar o jogo, tudo continua sozinho. Ferramentas que sempre rodam (Wallpaper Engine, SteamVR, redistribuíveis, runtimes do Linux) não contam; adicione mais AppIDs em *Não conta como jogar*. Ligado por padrão, pode ser desligado nas configurações.
- **Testes:** 8 testes novos (`test_play_detect.py`), 302 no total.

## [0.7.1] – 2026-12-19

### Adicionado – Farmar cartas colecionáveis
- **Farmar cartas colecionáveis:** um novo botão *Cartas colecionáveis* na visão Tempo de jogo lê sua página de insígnias no steamcommunity.com (com o login da aba Free Packages) e lista cada jogo que ainda tem cartas a receber, primeiro os que têm menos.
- *Iniciar farm* roda até N desses jogos ao mesmo tempo (padrão 4), lê a página de insígnias de novo a cada poucos minutos (padrão 20), para os jogos sem cartas restantes e inicia os próximos até não sobrar nenhuma. Jogos excluídos ficam de fora; o farm divide o limite de 32 jogos do Steam com os outros modos.
- **Testes:** 10 testes novos (`test_card_farming.py`), 294 no total.

## [0.7.0] – 2026-12-19

### Adicionado – Limpar licenças gratuitas
- **Limpar licenças gratuitas:** um novo botão *Limpar licenças gratuitas …* na aba Free Packages lista as licenças gratuitas da sua conta Steam que a Steam deixa remover – a mesma lista de Steam › Conta › Licenças – com busca e o filtro *só as resgatadas por este app*.
- Marque linhas, confirme, e elas são removidas uma a uma com uma pequena pausa. Nada é removido sozinho. Pacotes removidos não são resgatados de novo pelo Free Packages nem pelo vigia; recuperar um só funciona enquanto ele ainda for grátis.
- **Testes:** 6 testes novos (`test_license_cleanup.py`), 289 no total.

## [0.6.9] – 2026-12-19

### Adicionado – Vigia de jogos grátis por tempo limitado
- **Vigia:** uma nova linha na aba Free Packages pergunta à Steam Store a cada poucas horas (você escolhe de quanto em quanto, 0 = desligado) quais jogos pagos estão com 100 % de desconto agora – grátis para sempre – e resgata os novos sozinho enquanto o app está aberto. Jogos free-to-play ficam de fora.
- Ele respeita seu limite de ativações, pula o que você já tem, já resgatou ou pulou, e só informa o que encontrou se o resgate automático estiver desligado ou você não estiver conectado. *Verificar agora* executa na hora; a linha mostra a próxima e a última verificação. Desligado por padrão; os dois apps compartilham o arquivo free_watch.json.
- **Testes:** 7 testes novos (`test_free_watch.py`), 283 no total.

## [0.6.8] – 2026-12-19

### Adicionado – Desbloqueio natural de conquistas
- **Desbloquear naturalmente:** um novo botão nas configurações desbloqueia primeiro as conquistas mais comuns – ordenadas por quantos jogadores no mundo as têm – para que seu perfil se preencha como o de um jogador de verdade, e não na ordem interna do jogo.
- **Pausas aleatórias:** ao lado de *Intervalo* agora há um campo *até*. Se for maior que o intervalo, cada pausa entre duas conquistas tem uma duração aleatória entre os dois (ex.: 5–30 minutos). A prévia e a confirmação mostram isso. Ambos ficam desligados por padrão; o comportamento antigo continua igual.
- **Testes:** 4 testes novos (`test_natural_unlock.py`), 276 no total.

## [0.6.7] – 2026-12-19

### Adicionado – Visão de conquistas por jogo (desbloquear ou bloquear conquistas específicas)
- **Clique direito num jogo → Mostrar conquistas:** uma janela lista todas as conquistas desse jogo com estado, descrição, a data em que você desbloqueou e quantos jogadores no mundo a têm. Com busca e filtro *Todas / Desbloqueadas / Bloqueadas*. Os textos vêm no idioma do seu cliente Steam.
- **Desbloqueie ou bloqueie de novo exatamente o que você selecionar** – com confirmação, salvo na Steam na hora. Bloquear de novo (como o Steam Achievement Manager) também apaga a data de desbloqueio. Conquistas protegidas 🔒 (só o servidor do jogo pode mudá-las) ficam de fora. As execuções automáticas continuam nunca mexendo em conquistas sozinhas.
- **Como funciona:** o worker tem dois modos novos, `--list-achievements` e `--unlock` / `--lock` com nomes de conquistas; a Steam mostra o jogo em execução por alguns segundos enquanto lê ou salva.
- **Testes:** 8 testes novos (`test_achievement_view.py`), 272 no total.

## [0.6.6] – 2026-12-19

### Adicionado – Free Packages: só promoções grátis, demos realmente fora
- **Só promoções grátis (−100 %):** um novo filtro deixa de fora jogos que são sempre gratuitos (free to play) e mantém só as promoções gratuitas por tempo limitado, as que você guarda para sempre depois de ativar. O app consulta a Steam Store logo antes de ativar (respostas guardadas por uma semana em `appdetails_cache.json`).
- **Demos realmente fora:** com *Demos* desligado, demos que escapam da busca do Steam agora são reconhecidas pelos dados da loja e também ficam de fora. Os dois filtros só escondem pacotes e não salvam nada como pulado; desligar traz tudo de volta.
- **Testes:** 5 testes novos (`test_cost_filter.py`), 264 no total.

## [0.6.4] – 2026-12-19

### Segurança – Cookies de login do Steam no Gerenciador de Credenciais do Windows
- **Chega de cookies em texto puro:** no Windows, os dois cookies do Steam para Free Packages (`sessionid`, `steamLoginSecure`) agora ficam no Gerenciador de Credenciais do Windows (*Painel de Controle › Gerenciador de Credenciais › Credenciais do Windows*, entrada `SteamIdleAutomation/FreePackagesCookies`), criptografados com o seu login do Windows. O `config.json` guarda só campos vazios, então uma pasta de dados copiada ou sincronizada não leva mais o seu login do Steam.
- **Movidos automaticamente:** cookies que uma versão antiga deixou no `config.json` são levados para lá no próximo início e apagados do arquivo. Os dois programas compartilham a entrada, basta entrar uma vez. Desligar *Salvar cookies* a apaga. macOS e Linux mantêm o comportamento antigo por enquanto.
- **Testes:** 7 testes novos (`test_credstore.py`), 259 no total.

## [0.6.3] – 2026-12-19

### Adicionado – Conquistas protegidas e proteção de reembolso
- **Conquistas protegidas são puladas:** algumas conquistas só podem ser concedidas pelo servidor do próprio jogo (o Steam Achievement Manager as chama de *protegidas*). O app as lê do cache local do Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), não tenta mais desbloqueá-las e considera um jogo concluído quando só restam protegidas. A lista as mostra como `🔒 n`.
- **Proteção de reembolso:** o Steam reembolsa um jogo em até 14 dias após a compra se ele foi jogado por menos de 2 horas. Jogos que o app vê pela primeira vez agora ficam intocados até passarem 14 dias ou chegarem a 2 horas, então o idle nunca come seu prazo de reembolso. O app lembra quando viu cada jogo pela primeira vez (`first_seen.json`, compartilhado pelos dois programas); no primeiríssimo início todo jogo conta como antigo, então nada é retido. Licenças gratuitas não contam, e iniciar um jogo manualmente continua funcionando. Opção: *Proteção de reembolso* (ligada), dias e horas ajustáveis.
- **Testes:** 8 testes novos (`test_refund_protected.py`), 252 no total.

## [0.6.2] – 2026-12-19

### Adicionado – Free Packages: verificações antes de ativar
- **Jogos possuídos direto da sua conta Steam:** uma única consulta ao Steam (`/dynamicstore/userdata`) lista todos os apps e pacotes que você possui, além da lista de desejos e da lista de ignorados. O que você já tem não é mais tentado. Opção: *Posse pela conta Steam* (ligada).
- **Verificação prévia:** antes de ativar, o app pergunta à Steam Store se o pacote é um DLC ou trilha sonora cujo jogo base você não tem, ou se não há página da loja para sua conta (bloqueio regional, removido). Esses são pulados na hora e salvos com o motivo, então não gastam nenhuma das ~30 ativações a cada 90 minutos. As respostas ficam guardadas por uma semana (`appdetails_cache.json`). Opção: *Verificação prévia* (ligada).
- **Novos filtros:** *Deixar de fora jogos ignorados* (ligado) e *Só lista de desejos* (desligado). Eles só escondem pacotes e não salvam nada como pulado; desligar traz tudo de volta.
- **Testes:** 9 testes novos (`test_store_userdata.py`), 244 no total.

## [0.6.1] – 2026-12-19

### Adicionado – versões portáteis para Linux e macOS
- **AppImage para Linux:** toda versão agora traz `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` e `…-linux-arm64-Portable.AppImage` – um arquivo, `chmod +x`, duplo clique. Nada é instalado; o `.tar.gz` e o `.deb` continuam como antes.
- **ZIP portátil para macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` contém o mesmo `SteamIdleAutomation.app` com assinatura ad hoc do `.dmg`, mais uma nota curta *First Launch*. Descompacte, guarde onde quiser e abra (na primeira vez: clique direito → *Abrir*).
- **Pasta de dados ao lado do AppImage:** um AppImage roda a partir de uma pasta temporária que muda a cada início. O programa agora usa a pasta onde está o arquivo `.AppImage` como pasta própria, então *Pasta de dados → Ao lado do programa* e uma `libsteam_api.so` colocada ao lado funcionam.
- **Verificado em todo pull request:** uma nova verificação compila e testa o AppImage (x86_64 + ARM64) e o ZIP do macOS. 4 testes novos (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Corrigido – Free Packages: o limite real da Steam e mensagens de erro claras
- **Fim do loop de novo login:** um HTTP 403 da Steam agora significa *este pacote está bloqueado para sua conta* (bloqueio regional ou descontinuado), e não *deslogado*. Antes, um único pacote assim (ex.: SubID 105502) fazia o app renovar o login milhares de vezes. Além disso, um freio de emergência para o pipeline após 3 renovações de sessão em 10 minutos.
- **O limite real da Steam:** cerca de 30 licenças gratuitas a cada 90 minutos, não 50 por hora. O app conta as próprias ativações (compartilhadas pelos dois programas) e pausa sozinho antes que a Steam recuse. Configurações: *Limite da Steam: máx. de ativações* e *por (min)*, 0 = desligado, livremente ajustável. Instalações novas começam com 30 / 90; instalações existentes mantêm 50 / 60 até você mudar.
- **Todos os 84 códigos de resultado da Steam:** cada resposta é classificada primeiro pelo número (já possui, limite, falta o jogo base, indisponível, temporário, conta), e a coluna Observação mostra a mensagem da Steam no idioma do app – palavra por palavra quando a Steam envia uma página de erro. Pacotes que exigem um jogo base ou têm bloqueio regional são pulados na hora em vez de serem tentados de novo.
- **Log menor:** acima de 10 MB o arquivo de log é renomeado para `.1` (no máximo 3 arquivos antigos são mantidos).
- **Limites do log à sua escolha (aba Log):** dividir o log em qualquer tamanho ou nunca, manter quantas partes antigas quiser (0 = todas, a mais antiga sai primeiro). Um aviso explica que sem dividir nada é apagado automaticamente e só "Limpar arquivo" libera espaço. "Limpar arquivo" agora também apaga as partes antigas; o nível de log saiu das Configurações para a aba Log.
- **Testes:** 21 testes novos (`test_claim_limits.py`), 231 no total.

## [0.5.9] – 2026-12-18

### Adicionado – uma caixa de busca em cada coluna
- **Busca por coluna:** cada tabela agora tem uma fileira de caixas de busca junto aos cabeçalhos – digite em *Nome*, *AppID*, *Tempo de jogo*, *Status* … e só ficam as linhas que combinam. Várias caixas funcionam juntas.
- **Pequena linguagem de busca:** texto normal (maiúsculas e ordem das palavras tanto faz), `!demo` esconde resultados, `>20`, `<5`, `>=`, `<=`, `=` e `5..10` comparam o primeiro número da célula (horas, %, conquistas), `a | b` encontra qualquer um. *Esc* limpa uma caixa; caixas ativas ficam destacadas.
- **Onde:** a tabela da biblioteca (⏱ Tempo de jogo / 🏆 Conquistas) e a tabela 🎁 Free Packages. Jogos em execução continuam atualizando com um filtro ativo; a coluna *#* mantém a posição na lista completa.
- **Testes:** 10 testes novos (`test_column_filter.py`), 209 no total.

## [0.5.8] – 2026-12-18

### Adicionado – Setup combinado para Windows
- **Um Setup para os dois programas:** o novo `SteamIdleAutomation-v…-Combo-Setup.exe` instala Python/Tkinter e Flutter/Dart de uma vez. Cada programa mantém nome, pasta, entrada no menu Iniciar, desinstalador e verificação de atualizações próprios – o Setup combinado apenas executa os dois Setups normais um após o outro, em silêncio.
- **Também atualizador:** executado de novo, atualiza os programas já instalados na pasta atual e para o(s) mesmo(s) usuário(s). A página *Pronto* mostra o que vai acontecer, p. ex. *atualizar 0.5.7 → 0.5.8* ou *nova instalação*.
- **Escolha:** os dois vêm marcados; desmarque o que não quiser. Ícones na área de trabalho e *Iniciar após instalar* são opcionais.
- **Todo Setup também é o atualizador:** os Setups Python/Tkinter e Flutter/Dart agora reconhecem uma instalação existente e só perguntam o necessário – sem páginas de licença, pasta, menu Iniciar ou tarefas. Mantêm a pasta, os atalhos e o modo de instalação, fecham o programa em execução e mostram *Atualização 0.5.7 → 0.5.8* antes de atualizar no mesmo lugar. Configurações e progresso permanecem.
- **Verificado em todo pull request:** um teste no Windows cria o Setup combinado com Setups substitutos, executa-o duas vezes (instalação, atualização) e confere dois programas separados em duas pastas.

## [0.5.7] – 2026-12-18

### Adicionado – Controle remoto pelo celular
- **Controle pelo celular:** *Configurações → Controle remoto pelo celular*. Ative, escaneie o QR code e o navegador do celular mostra a visão geral: progresso, tempo restante, jogos em execução e iniciar/parar para ⏱ Tempo de jogo, 🏆 Conquistas e 🎁 Free Packages.
- **Como um app na tela de início:** iPhone *Compartilhar → Adicionar à Tela de Início*, Android *Instalar app*. Visual escuro da Steam, inglês e alemão.
- **Listas e jogos avulsos:** Tempo de jogo, Conquistas e Free Packages com busca e filtros; iniciar ou parar um jogo com um toque; mudar o número de jogos em paralelo; ler o log.
- **Avisos:** execução iniciada, concluída ou parada, jogo atingiu a meta, pacotes adicionados.
- **Seguro:** desligado por padrão. Toda requisição exige o código de 8 caracteres; 10 códigos errados bloqueiam o endereço por um minuto; *Novo código* desconecta todos os celulares. As conquistas só começam após confirmação no celular. Fora de casa: Tailscale.
- **Um controle para os dois programas:** Python/Tkinter e Flutter/Dart servem a mesma página e a mesma API.
- **Pronto para um app nativo:** API documentada e versionada (`docs/REMOTE_API.md`) com lista de recursos, feed de eventos para notificações push e um formato de QR que um app pode ler.
- **Testes:** 13 testes novos (`test_remote_server.py`), 191 no total.

## [0.5.6] – 2026-12-18

### Corrigido – Uma lista na ordem de início e abas para conquistas
- **Nenhum jogo escondido no início:** com uma meta de tempo de jogo, só as horas reais da Steam decidem o que está concluído. Jogos em `done.json` de uma execução anterior apareciam abertos, mas eram pulados em silêncio no início (ex.: 30 jogos com 25,x de 26 h).
- **Uma lista, de cima para baixo:** em ⏱ Tempo de jogo, jogos em execução, na fila e abertos dividem uma lista na ordem escolhida. Um jogo em execução não pula mais para um bloco no topo; fica onde suas horas o colocam e sobe ao vivo.
- **Abas de conquistas:** *Todos / Abertos / Concluídos / Verificados – protegidos / Pulados* acima da tabela, como nos Free Packages. Substituem a janela separada *Mostrar lista*.
- **Free Packages:** o link *Pulados* abre a aba *Pulados* em vez de uma janela separada; *Tentar recusados de novo* fica ao lado das abas.
- **Testes:** 178 no total.

## [0.5.5] – 2026-12-18

### Adicionado e corrigido – Ordem do tempo de jogo e parada confiável na meta
- **Ordem para ⏱ Tempo de jogo:** novo campo *Ordem* acima da tabela: *menos tempo restante primeiro* (padrão – os jogos mais perto da meta começam primeiro), *mais tempo restante primeiro*, *nome A → Z / Z → A* e *aleatório* (com *Embaralhar de novo*). Ordena a tabela e a fila de início do mesmo jeito e é salvo como `playtime_order`.
- **Jogos em espera na ordem real de início:** a tabela os listava por nome, então os próximos jogos pareciam aleatórios. Agora o próximo jogo a iniciar fica sempre no topo.
- **Jogos novos mantêm a ordem:** jogos encontrados pela atualização automática entram na ordem escolhida em vez de irem para o fim.
- **Nunca além da meta:** jogos em espera recebem o tempo de jogo atualizado a cada atualização, então um jogo que ganhou tempo em outro lugar não volta a iniciar com o tempo restante antigo e longo demais. Jogos que já atingiram a meta são descartados e nunca iniciados.
- **Testes:** 12 testes novos (`test_playtime_order.py`), 175 no total.

## [0.5.4] – 2026-12-18

### Corrigido – toda a biblioteca volta a ser encontrada (mais de 1.500 títulos em vez de ~600)
- **Novo formato do cache da Steam:** clientes recentes da Steam não guardam mais a lista local de apps em um único arquivo (`appcache/appinfo.vdf`), mas em 256 arquivos pequenos (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). O app não conhecia esse formato, não encontrava títulos locais e mostrava apenas o que a Steam Web API retorna (cerca de 600 jogos comprados e jogados). Licenças gratuitas, free-to-play nunca jogados, ferramentas e softwares do cliente Steam local estão de volta.
- Clientes Steam antigos com o arquivo único continuam funcionando.
- **Testes:** 2 testes novos, 163 no total.

## [0.5.3] – 2026-12-18

### Adicionado – programa próprio com nome, registro e verificação de atualizações
- **Nome claro em todo lugar:** título da janela, *Aplicativos e recursos* do Windows, menu Iniciar e atalho da área de trabalho mostram *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Atalhos antigos "(Python)" são substituídos na atualização.
- **Registro próprio:** este arquivo. O programa Flutter/Dart tem o seu (`CHANGELOG-Flutter.md`).
- **Verificação de atualizações:** ao iniciar, o app procura um release mais novo e mostra só as mudanças deste programa. *Atualizar agora* baixa e inicia o próprio Setup; cópias portáteis abrem a página de download. Configurações: *Procurar nova versão ao iniciar* e *Procurar atualizações agora*.
- **Novos nomes de arquivo:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testes:** 7 testes novos (`test_updater.py`), 161 no total.

## [0.5.2] – 2026-12-16

### Corrigido – pacotes Windows limpos, contagens reais de conquistas e número de versão certo
- **Python e Flutter não se sobrescrevem mais:** os dois instaladores usavam o mesmo AppId, pasta e nome de atalho; instalar um substituía o outro e o atalho podia abrir o app errado. A edição Python agora tem AppId, pasta e atalho próprios *Steam Idle Automation (Python)*; a edição Flutter instala como *Steam Idle Automation (Flutter)* e remove restos do Python da sua pasta.
- **Nomes de arquivo claros:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` e `…-Python-Portable.exe`.
- **Contagens de conquistas carregam para toda a biblioteca:** o app Flutter consultava a Steam jogo por jogo (cerca de 1.800 pedidos de uma vez); a Steam limitava a maioria e esses jogos ficavam *aberto (?)*. Agora pede 100 jogos por pedido como o app Python, repete pedidos limitados com pausa e reconhece jogos sem conquistas (servidores dedicados, ferramentas).
- **Versão certa em todo lugar:** título da janela e barra lateral mostravam *v2.2* / *v2.3* fixos; a versão agora vem de uma única constante.
- **Testes:** 2 novos testes Flutter (`ach_counts_test.dart`), 43 no total.

## [0.5.0] – 2026-12-15

### Adicionado – App Python: ordem da lista, abas de status e blocos clicáveis nos Free Packages
- **Ordem da lista** com as mesmas 8 opções do app Flutter: conquistas (mais/menos primeiro), nome A–Z / Z–A, AppID (mais novo/mais antigo primeiro), status e aleatório. Só reordena o que já foi carregado – sem nova varredura da loja.
- **Abas de status** acima da tabela Free Packages: *Todos*, *Abertos*, *Adicionados* e *Ignorados*, cada uma com sua contagem.
- **Blocos clicáveis:** *Resultados* mostra tudo, *Adicionados* vai para os adicionados, *Tempo restante* para os abertos.
- **Ordem de varredura da loja separada** (relevância, mais novos, melhores avaliações), salva como `free_store_sort_by`. Configurações antigas são migradas automaticamente, então os dois apps entendem `free_sort_by` igual (ordem da lista).
- **Salvar mantém as configurações do outro app:** o app Python não descarta mais chaves que só o app Flutter conhece ao salvar `config.json`.
- **Testes:** 8 testes novos (`test_free_view.py`), 154 testes Python no total.

## [0.4.1] – 2026-12-14

### Corrigido
- **Clique vazando para a janela maximizada atrás ao fechar (X) no Windows 10/11 HiDPI e multimonitor (`src/steam_idle/app.py`):**
  - Ativado o **Per-Monitor V2 DPI Awareness** nativo do Windows antes de `tk.Tk()` com escalonamento de geometria e altura de linhas (`get_ui_scale()`), corrigindo o bug de hit-test no canto superior direito que podia fechar a janela maximizada atrás (ex.: navegador) e deixando a interface nítida em 4K.
  - Adicionada proteção contra reentrada (`_closing`) e `root.destroy()` adiado em 50 ms no `on_close()` para o Windows concluir `WM_NCLBUTTONUP` antes de encerrar a janela.

## [0.4.0] – 2026-12-14

### Adicionado e melhorado
- **Envio em tempo real de Pacotes Grátis para Tempo de jogo e Conquistas (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Cada pacote resgatado com sucesso pela thread **🎁 Free Packages** (pipeline contínuo, sonda antecipada de cooldown ou resgate individual com botão direito) é enviado **imediatamente em tempo real (0 ms)** para as listas, contadores e ETAs de **⏱ Playtime** e **🏆 Achievements**, mesmo em repouso e sem esperar o cache da API Web do Steam.
  - Agendadores ativos inserem o novo jogo direto nas filas ao vivo (respeitando a ordenação ativa de Conquistas), enquanto agendadores em **⏸ Standby** acordam automaticamente após um breve intervalo de 2,5 s para o cliente Steam local registrar a licença.
  - `_merge_live_library()` preserva jogos recém-adicionados mesmo com atraso da API Web do Steam, e importações somente por SubID agendam reconciliação automática em segundo plano.

## [0.3.9] – 2026-12-14

### Adicionado e Melhorado
- **Barra de título escura no Windows 10/11 mesmo sem foco (`src/steam_idle/app.py`):** Atributos DWM nativos (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`) na janela principal e em todos os diálogos.
- **Menus suspensos limpos sem destaque azul preso (`src/steam_idle/app.py`):** Cores de seleção `TCombobox` ajustadas ao tema escuro e limpeza automática da seleção.
- **Iniciar / adicionar item individual com botão direito nos 3 modos (`app.py`, `scheduler.py`):** **⏱ Tempo de jogo**, **🏆 Conquistas** e **🎁 Free Packages** (*Adicionar este pacote agora*).

## [0.3.8] – 2026-12-14

### Adicionado – Primeira versão estável multiplataforma (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 e ARM64)
- **Suporte completo a macOS Apple Silicon (ARM64) e Linux (x86_64 + ARM64):**
  - **Detecção multiplataforma do Steamworks (`steamworks.py`):** encontra e valida automaticamente `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2, inclusive em pacotes `.app`/`.bundle`) e `libsteam_api.so` (Linux ELF64 `x86_64` e `aarch64`).
  - **Pastas do Steam, configurações, limpeza e login (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** detecção automática no macOS (`~/Library/Application Support/Steam`) e Linux (nativo, Flatpak e Snap), reinício do Steam no macOS/Linux e limpeza POSIX do mini-navegador.
  - **Polimento de interface para macOS e Linux (`virtual_table.py`, `app.py`, `start.sh`):** clique direito no macOS (`<Button-2>` / `Ctrl+Clique`), rolagem suave de trackpad e X11, ícone PNG e lançador `start.sh`.
- **Empacotamento multiplataforma e CI em 4 sistemas:** gera `.ico`/`.png`/`.icns` e publica automaticamente **8 artefatos**: Windows (`.exe` portátil e instalador), macOS ARM64 (`.dmg`), Linux x86_64 e ARM64 (`.tar.gz` + `install.sh` e `.deb`), ZIP fonte e pacote GHCR.

## [0.3.7] – 2026-12-14

### Corrigido
- **Tabela de Conquistas e fila de início agora coincidem 1:1 (sem pulos ao iniciar) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Antes, jogos já gravados em `achievements_done.json` mas com conquistas protegidas/DLC apareciam no topo como **`○ aberto`** antes de iniciar e eram pulados ao começar, fazendo a lista mudar abruptamente.
  - Agora esses jogos recebem o status **`✔ verificado (protegido)`** (`ROW_CHECKED`) abaixo dos jogos realmente abertos, mantendo a ordem idêntica ao iniciar e parar.
- **Menu de contexto com botão direito na tabela (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Clicar com o botão direito em um jogo verificado/concluído em **🏆 Conquistas** oferece **↻ Verificar conquistas novamente** (recolocando na fila ao vivo), além de abrir a página Steam e copiar o AppID.

## [0.3.6] – 2026-12-14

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

## [0.3.5] – 2026-12-14

### Corrigido
- **Sondas aleatórias e de cooldown que falham retornam imediatamente à posição original (sem linhas verdes presas) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Antes, as sondas aleatórias em `run_deep_sanity_probe()` definiam `CLAIM_CLAIMING` (fixadas no topo em verde) sem redefinir o estado ao falhar, acumulando linhas presas no topo da lista.
  - Agora, sondas aleatórias que falham (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) e sondas de cooldown em segundo plano emitem `waiting` imediatamente, devolvendo cada pacote à sua posição ordenada original (`○ Aguardando`).
  - Corrigida uma condição de corrida entre worker e UI em `_upsert_free_row(..., update_state=False)`, além de limpar qualquer estado `CLAIM_CHECKING` / `CLAIM_CLAIMING` restante ao reiniciar após o cooldown ou ao parar.
- **Cores de status mais claras na tabela Free Packages (`src/steam_idle/app.py`):**
  - **Âmbar (`#f0b429`)** indica agora requisições em andamento (`⏳ Verificando…` / `▶ Adicionando…`), enquanto o **Verde (`#a4d007`)** fica reservado apenas para pacotes **realmente adicionados** (`✔ Adicionado`).

## [0.3.4] – 2026-12-14

### Melhorado
- **Teste aleatório em todo o catálogo contra blocos de 3+ pacotes bloqueados (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Antes de declarar cooldown após 3 rejeições `HTTP 500` seguidas, testa até **2 novos pacotes aleatórios de toda a lista** (se um funcionar, prova que não há cooldown e avança o pulo automático 3×); as sondas de cooldown também escolhem pacotes aleatórios.

## [0.3.3] – 2026-12-14

### Adicionado
- **Menu de contexto com botão direito para pular pacotes manualmente (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`):**
  - Botão direito em qualquer linha de **🎁 Free Packages** para **⏭ Pular pacote** (ou desfazer), abrir a página Steam ou copiar AppID/SubID; funciona ao vivo mesmo durante um cooldown e aparece em **👤 Pulado manualmente** dentro de **`X pulados ↗`**.

## [0.3.2] – 2026-12-14

### Melhorado
- **Barras de rolagem sempre visíveis, maiores e com alto contraste (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - Altura mínima de 10 % para o controle mesmo com 25.000–100.000+ linhas, largura permanente de ~19 px azul-aço com linhas de pegada, ancoragem prioritária à direita e substituição da barra ocultável na aba **📜 Log**.

## [0.3.1] – 2026-12-14

### Adicionado
- **Pulo automático de pacotes gratuitos bloqueados após 3 rejeições confirmadas (`src/steam_idle/freepackages.py`):**
  - Se um pacote individual falhar 3 vezes fora de um cooldown real (confirmado por outro resgate bem-sucedido, ex. bloqueio regional `HTTP 500`, configurável em **Configurações → Free Packages**), ele é pulado automaticamente e as sondas de cooldown alternam para não travar.
- **Link clicável «X pulados ↗» abaixo de «Adicionados» (`src/steam_idle/app.py`):**
  - Abre a lista completa de pacotes pulados com motivo, categoria, busca, clique duplo para a página Steam e botões **↻ Tentar novamente**.

## [0.3.0] – 2026-12-14

### Adicionado
- **Log de depuração contínuo configurável (`src/steam_idle/debug_log.py`):**
  - **Três níveis de log** configuráveis em **Configurações → Extras** e diretamente na barra da aba **📜 Log** (`off` sem arquivo, `important` padrão para eventos importantes/erros, e `all` com rastreamento completo de todos os subsistemas incluindo `worker --debug`, HTTP, CDP, pool de 32 slots e exceções).
  - **Arquivo único contínuo com linhas em branco a cada reinício:** Tudo é anexado continuamente em `steam_idle.log` (nunca sobrescrito), inserindo **3 linhas em branco** e um cabeçalho de sessão a cada abertura.
  - **Ocultação automática de segredos** (chave API, `sessionid`, `steamLoginSecure`) e nova barra na aba **📜 Log** (abrir arquivo/pasta, mostrar debug na janela, tamanho em tempo real e limpar).

## [0.2.9] – 2026-12-14

### Corrigido
- **Captura de cookies do Mini-Navegador com Microsoft Edge no Windows 11 (`src/steam_idle/steam_login.py`):**
  - Corrige o cancelamento prematuro causado pelo relauncher de compatibilidade do Edge (`--edge-skip-compat-layer-relaunch`), monitora a janela via CDP, encerra com `Browser.close` (zero processos órfãos) e redireciona para a página inicial da Steam em vez de `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Adicionado
- **Mini-Navegador integrado de login Steam e renovação automática de 24 h (`src/steam_idle/steam_login.py`):**
  - **Botão de um clique `🌐 Steam Login`** em **🎁 Free Packages** e **Configurações** – chega de copiar `sessionid` e `steamLoginSecure` manualmente no F12!
  - Abre um mini-navegador limpo (Edge/Chrome/Brave) direto em `store.steampowered.com/login/` com perfil isolado (`steam_login_profile`), captura e valida os dois cookies automaticamente e fecha sozinho.
  - **Renovação automática noturna de 24 h:** Marcando «Lembrar de mim», a pipeline renova silenciosamente cookies expirados em segundo plano (`--headless=new`). Inclui botão para apagar o perfil.

## [0.2.7] – 2026-12-14

### Adicionado
- **Destaque de linha ao clicar e duplo clique para abrir a página da Steam (`VirtualTable`):**
  - Clicar em qualquer linha em **🎁 Free Packages**, **⏱ Tempo de jogo** ou **🏆 Conquistas** destaca a linha inteira (`#2e5c8a`) acompanhando o item ao rolar ou reordenar.
  - Duplo clique (ou `Enter`) abre diretamente a página da Steam Store (`/app/<appid>/` ou `/sub/<subid>/`).

### Corrigido
- **Crash `UnicodeEncodeError: 'charmap'` do worker no `.exe` (`entry.py` e `worker.py`):** Força UTF-8 (`errors="replace"`) em `stdout`/`stderr` para que conquistas com Unicode/emojis nunca mais exibam popup de erro.
- **Cobertura completa de 100 % na varredura Free Packages:** Usa ordenação determinística `Released_DESC` eliminando os 15–35 % de duplicados da ordenação por Relevância e atualiza caches antigos incompletos automaticamente.
- **Aviso não bloqueante de sessão expirada à noite e renovação automática de `sessionid`:** Revalida `verify_session()` antes de parar e exibe aviso inline sem travar a janela.

## [0.2.6] – 2026-12-14

### Corrigido
- **A varredura de Free Packages não para mais após alguns milhares de itens (`src/steam_idle/freepackages.py`):**
  - **Retomada automática após `HTTP 429` com contagem regressiva:** Salva o cache imediatamente, ajusta o ritmo adaptativamente (`0,4 s` base), aguarda o limite do Steam (`15 s → 30 s → 60 s …`) com contagem regressiva ao vivo e continua até 100 %.
  - **Recuperação de `5xx`, `IncompleteRead` e páginas vazias:** Captura `http.client.HTTPException`, repete automaticamente falhas temporárias de rede/JSON e páginas vazias no meio do catálogo sem encerrar a varredura silenciosamente.

## [0.2.5] – 2026-12-14

### Adicionado
- **Atualização automática (ao iniciar e em execução) + Modo Standby / Pausa para novos jogos:**
  - **Biblioteca atualizada ao iniciar:** Clicar em **▶ Iniciar** em **⏱ Tempo de jogo** ou **🏆 Conquistas** sempre recarrega sua biblioteca Steam (incluindo o progresso de conquistas).
  - **Atualização periódica ao vivo (`auto_refresh_minutes`, padrão `3 min`, `0 = desativado`):** Enquanto ativo ou em standby, atualiza a biblioteca em segundo plano e enfileira novos jogos automaticamente.
  - **Despertar imediato pelo Free Packages:** Quando **🎁 Free Packages** adiciona novos jogos, uma atualização automática desperta **🏆 Conquistas** e **⏱ Tempo de jogo** na hora.
  - **Modo Standby / Pausa (`watch_for_new_games`, ativo por padrão):** Ao concluir todos os jogos abertos, permanece em **⏸ Standby** (selo âmbar + contagem regressiva) aguardando novos jogos até clicar em **■ Parar**. **Recarregar** agora também funciona ao vivo.

## [0.2.4] – 2026-12-14

### Adicionado
- **Tabelas virtualizadas completas (`src/steam_idle/virtual_table.py`) – TODOS os pacotes roláveis a 60 FPS:**
  - **🎁 Free Packages:** Removido completamente o antigo limite de 450 linhas exibidas. Todos os pacotes carregados e importados (10.000–66.000+ itens) ficam agora na lista rolável – Ativos → todos Pendentes → todos Adicionados/Pulados → todos Já possuídos – com nova coluna de posição **`#`** e indicador ao vivo do intervalo visível.
  - **⏱ Tempo de jogo e 🏆 Conquistas:** A tabela geral da biblioteca agora também usa `VirtualTable`, mantendo fluidez com mais de 10.000 jogos.
  - **Cache de propriedade local:** Consultas a `packageinfo.vdf` são armazenadas em cache por 30 s para que o streaming em tempo real de mais de 66.000 pacotes nunca trave a interface.

## [0.2.3] – 2026-12-14

### Adicionado
- **ETA adaptativa nos 3 modos (`eta.py` + `eta_stats.json`):**
  - **⏱ Tempo de jogo:** Duração restante e data/hora prevista antes e durante a execução, considerando o pool de 32 slots (ou `∞` no modo infinito).
  - **🏆 Conquistas:** Usa conquistas abertas, atraso configurado e tempo real aprendido por jogo (`aprox.` → `aprendendo` → `precisa`).
  - **🎁 Free Packages:** Cartão **ETA** com estimativa inicial, proteção contra pico nos primeiros 90 s e aprendizado de ritmo ao longo de horas/dias salvo em `eta_stats.json` + ETA de escaneamento ao vivo.

## [0.2.2] – 2026-12-13

### Adicionado
- **Pool compartilhado de 32 slots (`SteamSlotPool`) e iniciar/parar independentes:** **⏱ Tempo de jogo**, **🏆 Conquistas** e **🎁 Free Packages** agora podem ser iniciados e parados separadamente, com aviso ao vivo em `32 / 32` de que jogos reais extras não registrarão tempo.
- **Máx. horas por ciclo `0 = desligado` e modo infinito (`∞`):** Em `0` vale apenas o tempo alvo; com ambos em `0` roda infinitamente até parar (com aviso claro).
- **Stream ao vivo de TODOS os Free Packages + cache em disco (`free_cache.json`):** Sem limite de 250 nem `x/50`: carrega, ordena em tempo real e salva o catálogo em Documentos.

### Alterado
- **Removida a antiga caixa «Desbloquear conquistas» de Configurações → Extras.**

## [0.2.1] – 2026-12-13

### Adicionado
- **Auto-teste de cooldown configurável (`free_cooldown_probe_enabled`, padrão a cada 60 s):**
  - Testa periodicamente o primeiro pacote rejeitado durante o limite móvel de 50/hora do Steam para retomar imediatamente se houver vaga antes dos 61 minutos.
- **Reinício do início sem perdas após o cooldown:** Todos os jogos rejeitados durante o cooldown são preservados e tentados novamente desde o início da lista em ordem decrescente de conquistas.

### Alterado
- **🎁 Free Packages movido para dentro da Visão Geral (`⏱` / `🏆` / `🎁`):** Visão geral e filtros mais compactos; sessão web e configurações da pipeline movidos para **Configurações** (com atalho **⚙ Session & Pipeline**).

## [0.2.0] – 2026-12-13

### Adicionado
- **Visão ao vivo detalhada em 🎁 Free Packages:** tabela colorida de 6 colunas com motivo/detalhe, barra de progresso e banner de cooldown.
- **Ordenação `🏆 Mais conquistas primeiro`:** busca a contagem exata de conquistas e ordena em ordem decrescente.
- **Botão ✔ Testar sessão:** valida `sessionid` e `steamLoginSecure` em `store.steampowered.com/account/licenses/`.

### Corrigido
- **Sessão real com `CookieJar`:** corrige o loop 302 que fazia todas as páginas serem puladas.
- **Detecção confiável do cooldown (50/h):** reconhece HTTP 429, códigos 53/84 e 3 rejeições seguidas sem gravar falhas em `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Adicionado
- **Aba 🎁 Free Packages e Pipeline automática (roda em segundo plano sem pausar como abas do navegador):**
  - Busca detalhada na loja Steam com predefinições (**TODOS**, **Todos sem demos**, **Sem demos + conquistas**, **Jogos + conquistas**), filtros por tipo, palavra-chave e pré-visualização.
  - Importação de listas/scripts do **SteamDB** (`steamdb.info/freepackages/`) pulando pacotes já possuídos via `packageinfo.vdf`.
  - Encadeia **1. Adicionar Free Packages (limite 50/h + cooldown automático) → 2. Recarregar biblioteca → 3. Conquistas → 4. Tempo de jogo** com loop contínuo opcional; cookies ficam apenas na RAM por padrão.

## [0.1.8] – 2026-12-13

### Adicionado
- **Limpeza automática de resíduos do Steam (`cleanup_steam_leftovers`, ativada por padrão):** remove após cada jogo não instalado a pasta vazia `steamapps/shadercache/<appid>` (0 arquivos) e a chave órfã do registro `HKCU\Software\Valve\Steam\Apps\<appid>`, sem tocar em jogos realmente instalados.
- **Botões de manutenção em Configurações:** **🧹 Limpar resíduos do Steam agora** e **🔄 Reiniciar o Steam** (reinício limpo sem desconectar a conta para redefinir imediatamente o status temporário de «instalado»).
- Aviso claro no painel, nas configurações e no log explicando que jogos não instalados ocupam 0 bytes e voltam ao normal ao reiniciar o Steam.

### Alterado
- Os workers não definem mais `SteamOverlayGameId`, evitando o hook desnecessário do Steam Overlay.

## [0.1.7] – 2026-12-13

### Adicionado
- **Chave de API e SteamID64 opcionais (funciona imediatamente sem configuração):**
  - Sem chave da Steam Web API, o app detecta automaticamente a conta ativa em `config/loginusers.vdf` (ou `userdata/`), carrega toda a biblioteca do cliente Steam local e lê conquistas em cache de `appcache/stats/*.bin` em <1 s.
  - Com chave de API preenchida, o **modo híbrido** (Web API + cache local) continua ativo para horas na nuvem em todos os dispositivos e contagem completa de conquistas.
- Indicador de **Modo ativo**, janela **ℹ️ Prós e contras** nas Configurações e tabela comparativa no `README.md`.

### Alterado
- A primeira execução sem chave de API não força mais a aba Configurações – a biblioteca local carrega imediatamente.

## [0.1.6] – 2026-12-13

### Adicionado
- Configuração separada **Jogos ao mesmo tempo (1–32)** para o modo de conquistas (`achievements_max_parallel`, padrão: **1**), totalmente independente do limite de tempo de jogo.
- A prévia ao vivo, a caixa de confirmação e o cartão **Em execução** agora refletem o limite dedicado às conquistas.

## [0.1.5] – 2026-12-13

### Corrigido
- Clicar em **Iniciar (Start)** na visão **🏆 Conquistas** agora inicia diretamente o modo de conquistas (em vez de voltar para tempo de jogo) e o texto do botão se adapta automaticamente.
- Adicionada prévia ao vivo em **Configurações → Ritmo de conquistas** para deixar claro de imediato `Máx. por jogo (0 = todas)` e `Intervalo (seg.)`.
- O modo de tempo de jogo com conquistas ativadas agora pula jogos sem conquistas abertas e conquistas protegidas pelo servidor não impedem mais a conclusão.

## [0.1.4] – 2026-12-13

### Adicionado
- **Visão geral completa de conquistas** ao lado da visão de horas, alternável diretamente (**⏱ Tempo de jogo** | **🏆 Conquistas**):
  - Mostra toda a sua biblioteca (em execução, com conquistas abertas, concluídos 100%, sem conquistas, excluídos e filtrados) com `desbloqueadas / total`, barra de progresso e status.
  - Barra de progresso geral de conquistas carregada em segundo plano pela API em lote do Steam (`GetTopAchievementsForGames`), com atualizações ao vivo a cada desbloqueio.
- **Mostrar lista** agora se adapta ao modo ativo (fila de horas ou jogos com conquistas abertas).

### Alterado
- **🏆 Somente conquistas** pula automaticamente jogos já em 100% (e jogos com 0 conquistas) sem abrir workers desnecessários e alterna para **🏆 Conquistas**.

## [0.1.3] – 2026-12-13

### Adicionado
- Ritmo configurável para conquistas (tanto em **Somente conquistas** quanto ao acumular horas):
  - **Máx. por jogo** (`--achievements-max`, `0 = todas`): limita quantas conquistas são desbloqueadas por jogo por execução; jogos com conquistas restantes não são marcados como concluídos em `achievements_done.json`.
  - **Intervalo (seg.)** (`--achievements-delay`, `0 = imediato`): aguarda os segundos definidos entre cada conquista e chama `StoreStats()` a cada desbloqueio para gerar horários distintos, respondendo imediatamente ao botão Parar.
- **Pasta de dados** compartilhada e selecionável nas Configurações (padrão: `Documents\Steam Idle Automation`, compartilhada entre Instalador, `.exe` portátil e código-fonte), alternável entre **Documentos (compartilhada)**, **Ao lado do programa (portátil)**, **AppData** e **Pasta personalizada…** com botões **Procurar** e **Abrir** e importação automática inicial.

### Alterado
- A aba Configurações agora possui rolagem para manter Salvar e Redefinir sempre acessíveis em telas menores ou com alto DPI.

## [0.1.2] – 2026-12-13

### Corrigido
- As conquistas agora funcionam também com cópias de `steam_api64.dll` do SDK 1.35–1.49 que não exportam `SteamAPI_SteamUserStats_v011` nem `SteamUserStats()`: o wrapper agora obtém `ISteamUserStats` via `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` usando a versão ABI exata detectada nos exports da DLL.
- `load_stats()` agora aguarda o recebimento do estado real de conquistas do usuário no Steam (não apenas a contagem), tenta `StoreStats()` mais uma vez se necessário e ignora DLLs muito antigas sem API plana na busca automática.

## [0.1.1] – 2026-12-13

### Corrigido
- O fluxo de release do Windows agora executa o teste rápido dos executáveis via `python packaging/build.py --smoke-test` (`subprocess.run`) em vez do PowerShell, garantindo o envio confiável do `.exe` portátil e do `Setup.exe` para o GitHub Releases.

## [0.1.0] – 2026-12-13

### Adicionado
- Leitor local do cache do cliente Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` e `userdata/<id>/config/localconfig.vdf`): encontra licenças gratuitas, jogos não jogados ou com poucos minutos e apps/ferramentas que a Steam Web API omite, com tempo de jogo local real e dados de conquistas.
- Executáveis Windows prontos para uso – sem precisar instalar Python:
  - **Portátil (Portable)** (`SteamIdleAutomation-v0.1.0-portable.exe`): um único `.exe` independente que salva configurações, progresso e log na mesma pasta.
  - **Instalador (Installer)** (`SteamIdleAutomation-v0.1.0-setup.exe`): instalador Inno Setup com atalho no Menu Iniciar, atalho opcional na área de trabalho, desinstalador e dados salvos em `%APPDATA%\Steam Idle Automation`.
- Descoberta automática de `steam_api64.dll` nos seus jogos instalados do Steam (preferindo uma DLL moderna de 64 bits com suporte a conquistas; uma DLL copiada manualmente ao lado do programa continua tendo prioridade).
- Ícone do aplicativo (`assets/icon.ico`), script de build local (`packaging/build.py`) e builds automáticos de Windows no GitHub Actions.

### Alterado
- Os executáveis empacotados iniciam os workers em segundo plano com `--worker` em vez de `python -m steam_idle.worker`.
- O resumo da biblioteca no log agora conta todos os apps e ferramentas encontrados localmente, não apenas os instalados.

## [0.0.9] – 2026-12-13

### Adicionado
- Mais fontes: licenças gratuitas (`include_free_sub`), títulos ainda não revisados pela Valve, todos os apps/ferramentas/programas instalados em qualquer pasta de biblioteca da Steam e seus próprios AppIDs.
- Filtros na visão geral: Jogos, Grátis, Apps e ferramentas, AppIDs próprios, além de uma busca por nome. Só rodam os títulos que passam pelos filtros.
- Botão 🔄 Recarregar; a biblioteca carrega automaticamente ao abrir a janela.

### Alterado
- A visão geral sempre mostra a biblioteca inteira: tipo, horas (jogadas / alvo), progresso em porcentagem e status (rodando, aguardando, aberto, concluído, excluído, filtrado) de cada título. Os títulos em execução aparecem primeiro.
- A barra de progresso geral agora abrange a biblioteca inteira (títulos excluídos e filtrados não contam).

### Corrigido
- Uma mensagem de erro ao carregar a biblioteca podia derrubar a janela em vez de ser exibida.

## [0.0.8] – 2026-12-13

### Adicionado
- Botão “🏆 Só conquistas”: desbloqueia todas as conquistas de cada jogo que as tenha, sem acumular tempo de jogo. Cada jogo fica aberto só alguns segundos, até o número definido ao mesmo tempo. A lista de exclusão continua valendo; jogos sem conquistas são pulados.
- Arquivo de progresso próprio `achievements_done.json`; a lista de concluídos mostra as conquistas desbloqueadas por jogo e o registro o total da rodada.
- Opção do worker `--achievements-only`.

## [0.0.7] – 2026-12-13

### Alterado
- “Pular acima de” agora é o **tempo de jogo alvo**: cada jogo roda só até passar um pouco do alvo (+6 minutos de margem), ex.: 12,5 h jogadas e alvo 13 h → roda 0,6 h. “Horas por jogo” agora é o limite de uma rodada.
- A fila começa pelos jogos mais próximos do alvo. A lista mostra quanto tempo cada jogo vai rodar, e a estimativa do tempo restante usa a duração de cada jogo.
- Um jogo interrompido pelo limite não é marcado como concluído e continua na próxima rodada.

## [0.0.6] – 2026-12-13

### Adicionado
- Visão geral ao vivo: tabela dos jogos em execução com status, tempo decorrido, tempo restante e barra de progresso; cartões para em execução, aguardando, concluídos e tempo restante total; barra de progresso geral; listas “A seguir” e “Concluídos nesta rodada”.
- Design escuro moderno com abas (Visão geral, Configurações, Registro).

### Alterado
- As configurações estão agrupadas e explicadas; o campo AppID de teste está claramente marcado como apenas para o botão Teste, e a visão geral explica que Iniciar carrega toda a biblioteca automaticamente.

## [0.0.5] – 2026-12-13

### Adicionado
- Interface gráfica (`start.bat`): campos para chave de API (oculta), SteamID64, horas por jogo, jogos simultâneos, limite de horas, lista de exclusão, conquistas e idioma; botões Testar, Mostrar lista, Iniciar, Parar e Redefinir lista de concluídos; log ao vivo e linha de status.
- Carregamento da biblioteca via `IPlayerService/GetOwnedGames`, incluindo jogos free-to-play jogados, com mensagens claras para chave errada ou perfil privado.
- Fila com até 32 jogos simultâneos, pulando jogos concluídos, excluídos e muito jogados; progresso salvo em `done.json`, configurações em `config.json`.
- Duração total estimada na visualização da lista.
- Encerramento correto de todos os jogos ao parar e ao fechar a janela.
- Arquivos de log `steam_idle.log` (interface) e `test_worker.log` (script de teste).

## [0.0.4] – 2026-12-13

### Adicionado
- Processo em segundo plano `steam_idle.worker`: registra-se no Steam com o AppID de um jogo via `steam_api64.dll` (ctypes), roda por um tempo definido e encerra corretamente.
- Suporte a várias versões do SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 e o acesso antigo; `RequestCurrentStats` opcional).
- Desbloqueio opcional de todas as conquistas (`--achievements`, desativado por padrão).
- Parada por arquivo de parada, monitoramento do processo pai ou Ctrl+C.
- `test_worker.bat`: teste com clique duplo usando o AppID 480 (Spacewar) por 2 minutos.
- Testes automatizados com bibliotecas Steam simuladas e um fluxo de testes.

## [0.0.3] – 2026-12-13

### Corrigido
- O fluxo de lançamento agora baixa o código com git diretamente, porque `actions/checkout` não suporta repositórios SHA-256.

## [0.0.2] – 2026-12-13

### Adicionado
- Estrutura do projeto: README, licença MIT, `.gitignore`, registro de alterações.
- Fluxo automático de lançamento e pacote (GitHub Actions).
- Guia de instalação e roteiro.
- Traduções do README e do registro de alterações para 16 idiomas (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Adicionado
- Primeiro commit: o repositório com o README.
