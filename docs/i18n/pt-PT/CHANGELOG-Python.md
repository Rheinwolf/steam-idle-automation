# Registo de alterações – Steam Idle Automation (App para computador)

> 🌍 [English](../../CHANGELOG-Python.md) · Português (Portugal)

Uma versão que não aparece aqui não traz mudanças para este programa.

## [4.1.4] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Novo – As demos ficam de fora e têm a sua própria caixa
- **Apps, ferramentas e demos em separado:** agora cada um tem a sua própria caixa onde antes eram escolhidos em conjunto. As demos vêm desligadas, e aparece um pequeno aviso quando algo as liga.
- **Uma verificação a sério:** são os dados do Steam que dizem o que é uma demo, não o nome. Enquanto as demos estiverem desligadas, nenhuma recebe tempo de jogo, seja como for iniciada. Os títulos que o Steam não classifica também esperam, e vês quantos são.
- **Pacotes grátis:** antes de ser adicionado, cada pacote é verificado para saber se é uma demo.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Corrigido – O programa já não bloqueia
- **Acabou o bloqueio:** desde a v4.0.0, o nó vivo e o carregamento das imagens dos jogos podiam esperar um pelo outro para sempre. A janela bloqueava, o processador trabalhava perto dos 100 % e a aplicação para telemóvel julgava o PC offline. Agora nenhum espera pelo outro.
- **Desativou o nó por causa disto?** Pode voltar a ativá-lo.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Adicionado – Comprar cartas que faltam: terminar os conjuntos começados e ver o que isso rende para o nível do Steam
- **Primeiro, terminar o que foi começado:** a lista mostra agora apenas o que falta à próxima medalha de cada conjunto, por isso 22 cartas por conjunto passam a uma mão-cheia. A conta até ao nível de medalha escolhido fica a um toque.
- **Ordenar à sua maneira:** menos cartas em falta, mais baratos, mais jogados ou por nome, agora também no telemóvel.
- **O que isso rende:** a página diz quantas medalhas, e mais ou menos quanto dinheiro, exige o próximo nível do Steam, e quantos XP dão juntos todos os conjuntos abertos. Os conjuntos completos e as cartas que ainda podem cair de graça são contados à parte.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Adicionado – Nó vivo na vista geral
- **Um olhar mostra o que está a correr:** cada jogo ativo é um ponto de luz que percorre os fios de aço, laranja para horas e azul para proezas. Um ponto verde está a caminho enquanto são adicionados pacotes grátis. Enquanto algo corre, o próprio nó balança no espaço; sem nada a correr, fica parado como aço frio e não gasta processamento.
- **Novidades em forma de luz:** cada nova proeza envia um anel de luz azul por todo o nó, cada novo pacote grátis um verde.
- **A escolha é tua:** nas definições, em “Design”, o nó pode mover-se, ficar parado ou ser desligado. Numa janela pequena passa para o mosaico “A correr agora”, e a lista não perde nenhuma linha.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Corrigido – Comprar cartas que faltam: o PC lê os preços de todos os conjuntos
- **Todos, não só os dez primeiros:** o PC lê agora pouco a pouco os preços de todos os conjuntos adequados, com o telemóvel aberto ou não. Pergunta devagar o suficiente para a Steam, por isso uma lista longa demora algumas horas. Depois de reiniciar, continua onde parou.
- **Um preço antigo continua visível, com a data:** antes desaparecia ao fim de seis horas e voltava a ser «preço desconhecido». O carrinho continua a nunca ser preenchido com preços antigos: antes disso, o PC volta a perguntar à Steam.
- **Vê até onde chegou:** o PC e o telemóvel mostram, por exemplo, «120 de 507» e dizem porque é que ainda falta um preço.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Corrigido – A janela continua ao alcance quando os monitores são desligados e ligados
- **De volta ao lugar:** quando se desligam ou ligam monitores, o Windows atira a janela de um lado para o outro. Cerca de três segundos depois de tudo acalmar, o programa volta a colocá-la onde estava, no mesmo monitor.
- **A barra de título fica no ecrã:** algumas páginas tornavam a janela mais alta do que o monitor, e ela crescia para cima até ninguém conseguir chegar à barra de título. Agora nenhuma página o consegue fazer.
- **F11 premida conta uma vez:** antes alternava até 31 vezes por segundo entre ecrã inteiro e janela, e a barra de tarefas piscava ao mesmo tempo.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Adicionado – Doze pequenas coisas da janela antiga estão de volta
- **Pergunta antes que doa:** “Apagar perfil de início de sessão” agora pergunta primeiro. E se apagar o catálogo do Steam, a pergunta avisa antes que carregá-lo de novo demora cerca de meia hora.
- **Fala quando é preciso:** se não for possível guardar as definições, fica uma mensagem até funcionar, e o programa volta a tentar a cada minuto. O registo diz agora quando uma execução entra em espera e por que motivo um início ainda aguarda preços ou tempos para terminar.
- **Pacotes grátis:** desligue “Usar a pesquisa da loja Steam” em “Tipos” e só é processada a lista do SteamDB que colou. Por baixo da lista vê que linhas estão no ecrã.
- **Explicações e uma tecla:** as dicas voltaram aos botões de início, aos backups, à pesquisa na loja e ao ícone da área de notificação. A tecla Delete tira um jogo de uma playlist, e o registo volta a anotar mais alterações.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Adicionado – Define quantos pacotes aleatórios são testados após uma recusa
- **Pacotes aleatórios a testar após uma recusa:** após uma recusa decidem 1, 2, 3, 5 ou 10 pacotes aleatórios, ou tantos quantos forem precisos até um funcionar. Começa em 2. Encontra a opção em Definições › Pacotes grátis.
- **Um interruptor em vez de três:** “Até um funcionar” continua a tentar também durante a pausa, com intervalos cada vez maiores, de 1 a 10 minutos, e sempre com outro pacote. Substitui o antigo teste durante a espera, o seu intervalo e o salto automático após falhas.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Corrigido – Um pacote recusado já não atrasa todos os outros pacotes grátis
- **A fila volta a andar:** se o Steam recusava um pacote, o programa perguntava uma segunda vez pelo motivo, ia parar a uma página de início de sessão e tomava isso pelo limite de ativações do Steam. Agora conta a primeira resposta do Steam. Após uma recusa decidem dois pacotes aleatórios: se um passar, só o pacote recusado é posto de lado; se não, o programa faz uma pausa. Cada teste sorteia outros.
- **As palavras do próprio Steam estão de volta:** o pacote mostra o que o Steam realmente disse. Se faltar o produto base, o pacote passa logo para “Saltados”, sem pausa.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Corrigido – O ecrã inteiro tem uma saída visível, e um segundo início não abre um segundo programa
- **Uma porta com maçaneta:** depois de F11, o botão de maximizar só alternava entre ecrã inteiro e maximizada. Agora a barra de título mostra “Sair do ecrã inteiro”. Esc, um clique duplo, o botão de maximizar e arrastar a barra de título também levam para fora, ao tamanho de antes.
- **Um é o bastante:** se o programa já está aberto, outro início traz a janela dele para a frente, em vez de abrir um segundo programa que inicia os mesmos jogos outra vez. Se ele está a fechar, o novo espera. O registo agora diz quem o iniciou e como a janela muda.
- **Sem encolher:** uma janela fechada maximizada perdia cerca de 16 píxeis a cada início. Agora ela mantém o tamanho.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Alterado – Cada lista preenche a janela, seja qual for o tamanho
- **Basta de espaço morto:** cada lista grande agora vai até à borda inferior, em Tempo de jogo, Proezas, Free Packages e em todas as outras páginas, em qualquer tamanho de janela. Até agora a página mais cheia ditava a altura das outras, e em baixo sobrava um terreno baldio.
- **O zoom fica do lado de dentro:** maior ou menor muda só linhas, texto e imagens. A moldura da lista não se mexe. As linhas continuam nunca a ser cortadas.
- **Três opções a menos:** mesma altura, quais listas a dividem e o número fixo de linhas saíram. Valores antigos nas suas definições não fazem mais nada.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Corrigido – Atualizações silenciosas mantêm o atalho da área de trabalho, e um Setup que falha avisa
- **A sua área de trabalho fica como está:** quando o Setup do Windows corre sem janela, por exemplo a partir de um script ou gestor de pacotes, uma atualização já não apaga o atalho da área de trabalho. Um atalho que o próprio utilizador apagou também não volta. As atualizações feitas pelo próprio programa nunca tiveram esse erro.
- **Falha é chamada de falha:** se a instalação não der certo, o Setup do Windows sem janela agora termina com um código de erro em vez de indicar sucesso. A janela do Setup no Linux faz o mesmo.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Novo – O dado de fontes: outra fonte a cada poucos minutos, horas, dias, semanas ou meses
- **Surpresa com hora marcada:** com “Trocar a fonte ao acaso” em “Fontes”, a janela sorteia uma fonte nova a cada 20 minutos, a cada 3 dias ou uma vez por mês, como quiser. Vem desligado.
- **As suas regras:** pode escolher quais fontes participam (incluídas, favoritas, as deste PC ou todas), quais tipos, e se muda tudo, só os títulos ou cada parte por si. Nenhuma se repete antes de todas terem a vez.
- **Sempre há volta:** “Trazer a minha fonte de volta” no aviso, no menu da área de notificação ou Ctrl+Shift+F traz a sua fonte de volta de imediato. Esses botões são sempre escritos na fonte de costume, mesmo que o dado tire hieróglifos.
- **Não atrapalha:** só participam fontes que conseguem escrever o seu idioma, nada é transferido da internet, e uma troca espera enquanto escreve, desliza o ecrã ou responde a uma pergunta. O idling nem percebe.
- **Teste fontes com o seu texto:** em “Fontes”, o seu texto de teste pode aparecer em cada linha da lista (“Também na lista”), com amostras prontas para letras e sósias como 0 e O. As melhores ganham uma estrela.
- **Páginas próprias:** as definições agora terminam com “Fontes” e, abaixo, “Idiomas”. Ali mesmo transfere e remove idiomas, sem outra janela, e os dialetos terão uma lista própria.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Novo – Idiomas e fontes dependem só das suas pastas
- **Colocou, está lá:** ponha um ficheiro de idioma em `languages` ou uma fonte em `fonts` e poderá escolhê-los no próximo arranque. Apague e eles desaparecem. Nada mais precisa de ser mudado.
- **Faltar algo não é um drama:** o que está danificado ou ausente é ignorado sem uma palavra, só o registo anota. Se falta o idioma escolhido, o programa fala inglês ou, se não houver, qualquer um que encontrar; se falta a fonte, usa a predefinida. Abre até com as duas pastas vazias.
- **Cada ficheiro fala por si:** um ficheiro de idioma diz o seu nome, a sua direção de escrita e o seu formato de números. A lista central acabou, por isso um ficheiro já não derruba os outros.
- **Os seus ficheiros ficam:** o Setup, as atualizações e os downloads não mexem neles. Se alterou um ficheiro de idioma do programa, a sua versão é guardada na pasta de dados antes que uma atualização a substitua.
- **Direto para a pasta:** “Gerir idiomas” tem o novo botão “Abrir pasta”. Os idiomas agora estão em ordem alfabética, com o inglês primeiro.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Adicionado – Extensão do navegador: valores do mercado nas páginas do Steam
- **Quanto valem as coisas:** na pesquisa do mercado e no seu inventário, uma pequena etiqueta em cada item mostra quanto receberia depois das taxas e quantos tem. Os valores vêm do que o programa já sabe, por isso uma página cheia não custa nenhuma consulta ao Steam. “≈” indica um valor aproximado da lista de todo o mercado.
- **O item cuja página está aberta:** preço, quanto recebe depois das taxas, quantos tem, a variação em 30 dias e num ano, a faixa do último ano e as vendas das últimas 24 horas.
- **O seu inventário:** a página do inventário mostra quantos itens tem e quanto eles rendem depois das taxas.
- **Medalhas:** na página de uma medalha, um clique pesquisa quanto custam as cartas que faltam para o próximo nível e para o nível máximo. O botão seguinte abre a página de compra do próprio Steam com essas cartas.
- **Só olhar:** a extensão nunca compra, vende ou confirma nada; isso faz no Steam. Cada parte pode ser desligada, e pode escolher qual valor as etiquetas mostram e a partir de qual valor elas aparecem.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Corrigido – Os idiomas ficam, mods desligados não se perdem e os programas abrem sempre
- **Um ficheiro de idioma danificado dá lugar a outro:** o programa usa o próximo que estiver bom em vez de mostrar lacunas. Um download que falha já não atrasa os outros, um erro é avisado uma vez e não sem parar, e remover o idioma que está no ecrã já não derruba a janela.
- **“Programas para os seus jogos” não bloqueia:** um programa que não quer abrir já não impede os outros, e um que está a fechar abre de novo para o próximo jogo. Um histórico limpo continua limpo. No Linux, atalhos e scripts simples também abrem.
- **Desligado não é desaparecido:** “Mods da Workshop” não avisa mais que os seus mods desapareceram só porque falta uma unidade. Um mod que não cabe ou não pode ser lido já não interrompe a cópia dos outros.
- **“Fontes” não esquece nada:** fontes com apóstrofo no nome funcionam, uma fonte numa unidade desligada continua escolhida, e um disco cheio já não custa a lista das fontes carregadas.
- **Ocupado é só ocupado:** se “Pilha da vergonha”, “Diário de jogo”, “Downloads do Steam” ou o histórico de jogo não conseguem ler o ficheiro por um instante, não colocam mais uma cópia antiga no lugar dele. No Windows, a janela espera menos vezes enquanto algo é guardado.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Novo – A fonte que quiser: 60 incluídas e mais de 1.800 com um clique
- **Cada parte com a sua fonte:** em “Aparência” → “Fontes” pode escolher com que se escrevem o texto, os títulos, as listas e o código. A janela muda de imediato, e um clique traz de volta a fonte de sempre.
- **Uma lista que aguenta milhares:** cada nome aparece na própria fonte, mesmo antes de carregar. Procure, filtre por tipo, origem e escrita, e teste a sua própria frase em qualquer tamanho.
- **Carregue só o que agradar:** 60 famílias já vêm junto. Mais de 1.800 livres do Google Fonts podem ser carregadas uma a uma com “Carregar”, sempre verificadas e com a licença.
- **A sua própria coleção:** com “Pastas próprias” mostra ao programa as suas pastas de fontes. Só são lidas, nada nelas é alterado nem copiado.
- **Sem quadradinhos vazios:** o que uma fonte não sabe escrever, como árabe, hindi ou japonês, outra adequada escreve. Para 19 escritas vêm pequenas fontes Noto, caso o seu sistema não tenha nenhuma.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Corrigido – As notas nunca são sobrescritas, e nenhum launcher perde os seus jogos
- **Ninguém substitui a sua nota:** antes de guardar, “Notas dos jogos” olha o que está no ficheiro naquele momento. Se outro PC ou o seu telemóvel mudou a nota nesse meio-tempo, o programa avisa e o seu texto continua na janela.
- **Fechado quer dizer guardado:** a janela de uma nota só fecha quando a nota está mesmo guardada. Um ficheiro ocupado por um instante ou outra conta Steam já não custam o seu texto, e ele nunca vai parar na conta errada.
- **Os lembretes contam certo:** a suspensão e um relógio alterado já não estragam o tempo de jogo, e uma nota reescrita é mostrada de novo.
- **Um ficheiro danificado não para ninguém:** se um ficheiro de um launcher não puder ser lido, “Jogos de outras lojas” mostra mesmo assim tudo dos outros e mantém o resto da última vez. Até agora podiam faltar todos os jogos desse launcher.
- **Só o que é novo é novidade:** um launcher lido pela primeira vez, outra forma de comparar ou um segundo PC com a mesma pasta já não trazem mensagens sobre jogos que tem há anos.
- **Oculto continua oculto:** um jogo oculto já não aparece em “Jogos de outras lojas” quando vem só da biblioteca da família ou quando a sua biblioteca ainda está a carregar. As horas têm uma casa decimal, por isso meia hora já não é “0 h”.

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Corrigido – A Nuvem Steam é copiada de verdade, e o número de jogadores sabe o que é comum
- **As cópias chegam mesmo sozinhas:** quem abria “Jogos guardados na nuvem Steam” a cada poucos dias adiava sempre a cópia automática. E depois de um erro, uma paragem ou o fim do programa, ela continua após algumas horas ou no próximo início, não dias depois.
- **Uma página danificada não para ninguém:** se o Steam não consegue mostrar os ficheiros de um jogo, todos os outros são copiados mesmo assim. E se o Steam refizer a página, o programa não afirma mais que a cópia está completa.
- **Duas contas, duas pastas:** se duas contas num PC têm o mesmo jogo, cada uma recebe a própria pasta. Até agora uma podia empurrar os saves da outra para fora das versões antigas.
- **Nomes estranhos, pastas profundas:** ficheiros com acentos ou espaços no endereço chegam, e caminhos muito longos no Windows também.
- **Sem espera infinita:** uma unidade de rede que nunca responde já não mantém o PC ligado. E um jogo aberto enquanto o Steam ainda é consultada agora mostra os seus ficheiros em vez de uma lista vazia.
- **“Número de jogadores” aprende mesmo a olhar raramente:** com uma consulta a cada cinco dias ou menos, o valor comum nunca era conhecido. Jogos sem resposta já não seguram os outros, e um jogo que acorda do zero fica no topo.
- **Desligado é desligado:** desativa-se “Número de jogadores” durante uma consulta, ela termina de imediato. Bibliotecas grandes já não bloqueiam a janela ao guardar, e nada se perde ao sair.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Corrigido – As opções de arranque ficam inteiras, as palavras-passe escondidas e nenhum DLC falta
- **As palavras-passe ficam no PC:** “Opções de arranque” agora também as esconde do telemóvel quando estão entre aspas simples, depois de um ponto e vírgula ou dentro de um endereço da web.
- **Só entra o que falta:** um modelo com `-novid -nojoy` já não escreve `-novid` duas vezes. Variáveis como `PROTON_LOG=1` ficam bem à frente, senão o jogo não teria iniciado.
- **Nada é apagado sem querer:** se editar vários jogos com opções diferentes e premir OK na linha vazia, tudo fica como está. Tirar algo já não mexe em jogos que nunca o tiveram.
- **Pronto de imediato:** as opções de arranque abrem também antes de a biblioteca carregar. O que muda no próprio Steam é notado mesmo com outra mudança ainda a esperar.
- **“DLCs dos seus jogos” num servidor:** sem janela, a página sempre dizia que não havia ligação com o Steam. Agora os seus DLCs aparecem lá também.
- **Cada DLC conta:** jogos com mais de 500 DLCs eram cortados, o Train Simulator tem quase 900. E com milhares de promoções a janela já não fica parada por segundos.
- **Sem alarme falso:** se trocar o país da loja, nem cada DLC é mais avisado como promoção nova. Uma opção mudada durante uma consulta já não é esquecida.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Corrigido – O idle sempre volta depois de um download, e “Parar tudo” alcança cada pergunta ao Steam
- **Dar lugar sempre termina:** se uma pasta do Steam parasse de responder, como uma unidade de rede desligada, o idle podia ficar pausado para sempre. Agora a duração máxima definida vale em todos os casos.
- **“Downloads do Steam” deixa passar menos:** uma atualização pequena que começou e terminou entre duas consultas agora aparece na lista. Jogos ignorados contam mesmo assim para saber se o Steam está ocupado, e um relógio atrasado já não confunde a velocidade.
- **As opções valem de imediato:** desligar o acompanhamento também encerra a pausa do idle e já não mantém o PC acordado. O tempo de guarda da lista vale imediatamente, e uma consulta manual mostra o resultado mesmo com o acompanhamento desligado.
- **“Parar tudo” alcança tudo:** as perguntas de “Fora de venda” também param. Mudar outra opção já não reinicia as do seu nível Steam. Enquanto troca de conta ou está offline, a loja fica em paz.
- **“Fora de venda” pergunta menos:** se a loja omitir um jogo na resposta, a nova pergunta vem no mínimo uma hora depois, não a cada 30 segundos. Uma loja que conhece poucos dos seus jogos já não é tomada por uma loja alterada.
- **As notas ficam:** se um jogo faltar por pouco tempo na sua biblioteca, o dia em que desapareceu da loja é guardado por 90 dias.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Corrigido – “Estante de troféus” preenche-se sem o modo de proezas, e “Pilha da vergonha” conhece o seu ritmo real
- **“Estante de troféus” já não fica vazia:** ela só conhecia jogos cujas proezas o modo de proezas já tinha contado. Agora ela pergunta sobre todos os jogos, e a cada consulta pergunta de novo sobre os jogados recentemente.
- **A primeira também conta:** a primeira proeza de um jogo, e tudo de um jogo que acabou de começar, agora aparece entre as últimas e nos avisos. Antes, só em jogos que já tinham uma.
- **Menos alarmes falsos:** um único jogo sobre o qual o Steam não diz nada já não faz o seu perfil parecer privado. Uma biblioteca vazia já não esvazia a estante, e um jogo com cinquenta proezas em 0,0 % já não esconde as outras.
- **“Parar tudo” vale:** mudar uma opção já não reinicia as perguntas ao Steam. O que foi lido antes da paragem é avisado mesmo assim.
- **“Pilha da vergonha” separa as contas:** se trocar o SteamID durante a leitura da lista, as horas de uma conta já não vão parar nas notas da outra.
- **Um ritmo mais fiel:** o que jogou na Steam Deck ou noutro PC agora conta para “Pilha da vergonha”. Jogos recém-incluídos recebem a duração de imediato, e uma duração escrita durante a leitura já não se perde.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Corrigido – “Libertar espaço” e “Diário de jogo” dizem o mesmo, e nada sai sem perguntar
- **As mesmas horas reais em todo o lado:** “Libertar espaço”, “Diário de jogo” e “O que eu jogo hoje?” agora descontam o idling da mesma forma. Um jogo com idling desde que a biblioteca foi carregada tinha horas reais de menos, ou parecia ter sido jogado agora.
- **Primeiro jogado, depois idling:** o Steam só guarda a última data. “Libertar espaço” agora pergunta ao diário quando jogou de verdade, e um jogo assim já não é sugerido como esquecido.
- **Sempre uma pergunta antes:** as duas listas de jogos instalados perguntam antes de passar qualquer coisa ao Steam, mesmo com backup. Um backup incompleto dos saves já não conta. O Steam continua a perguntar depois.
- **“Parar tudo” vale:** uma página aberta no telemóvel já não reinicia a leitura de imediato. Uma lista com mais de dez minutos é lida de novo quando olha, e uma biblioteca que o Steam conhece por dois nomes conta uma vez.
- **O diário** encontra a sua conta mesmo que ela só seja conhecida depois, tira de imediato as sessões demasiado antigas e preenche-se assim que a biblioteca é carregada.
- **Telemóveis:** um telemóvel que não pode ver uma página também já não pode premir os botões dela. Vale para “Libertar espaço”, “Diário de jogo”, saves, capturas, nível Steam, verificação do Steam, preços e lista de desejos.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Corrigido – Cópias de capturas mais seguras e uma verificação do Steam mais discreta
- **Nada é substituído, nunca:** a cópia é escrita ao lado do lugar dela, comparada com o original e só então recebe o nome. Se outro programa colocar ali, no mesmo instante, um ficheiro com esse nome, os dois ficam.
- **Uma imagem má não para nada:** uma captura que não pode ser lida, ou um jogo cuja pasta recusa ficheiros, já não segura as imagens dos outros jogos. Um disco cheio agora é citado como motivo.
- **A pasta:** “Copiar de novo o que falta” primeiro confirma que a pasta está acessível antes de esquecer qualquer coisa. Uma pasta dentro da pasta do Steam também é reconhecida com outro nome, por exemplo por um link.
- **A verificação do Steam pergunta com calma:** há sempre uma pausa entre dois pedidos. Se o Steam disser que é demasiado, esse endereço fica em paz por 15 minutos, mesmo que inicie a verificação à mão.
- **A segunda olhadela** só pergunta o que estava em dúvida, não tudo de novo. Uma pergunta interrompida no meio já não conta como “o Steam mudou alguma coisa”.
- **“Parar tudo”** mantém a verificação do Steam parado mesmo que mude uma das opções dela logo depois.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Corrigido – Jogos guardados que continuam seguros
- **Verificado antes de contar:** cada backup pronto é lido de novo antes de ser guardado. Um vazio ou danificado já não passa por backup, e os ficheiros que não puderam ser lidos são citados.
- **Restaurar tudo ou nada:** o backup é verificado primeiro, e os seus jogos guardados só são substituídos quando todos os ficheiros estão prontos. Um disco cheio já não deixa meio jogo guardado.
- **Limpeza:** o backup recém-feito sempre fica, os incompletos já não expulsam os completos, e duas contas Steam no mesmo PC já não expulsam os backups uma da outra.
- **Desligar e mover:** o PC só suspende ou desliga quando o jogo que acabou de jogar está guardado. Enquanto a pasta dos backups muda de lugar, os novos esperam.
- **“Parar tudo”** agora também encerra um backup iniciado à mão, depois do jogo em que está. Uma consulta parada do seu nível Steam já não recomeça meio minuto depois.
- **Preços desejados:** jogos dados de graça são avisados, um desejo definido antes do primeiro preço conhecido mantém o valor e, após mudar de país, volta a saber das ofertas. Listas longas recebem o menor preço de cada jogo.
- **Nível Steam:** se outra conta estiver ligada no site do Steam, as cartas dela já não se misturam com o seu nível.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Corrigido – O que parou continua parado
- **Vigia de cartas:** jogos que parou à mão ou com “Parar tudo” agora descansam de verdade até chegarem mais cartas. Antes, ele podia iniciá-los de novo de imediato.
- **“Parar tudo” e sair** agora também encerram a verificação de 100 % perdidos e a leitura dos preços pagos. Uma passada interrompida é refeita mais tarde em vez de contar como concluída, e o aviso sobre um prazo de reembolso já não se perde.
- **Troca de conta Steam:** preços pagos e cartas de uma conta já não aparecem na outra, e o seu estado para os amigos é restaurado antes de o Steam fechar.
- **Proteção do reembolso:** se o vigia continuar depois de uma troca de conta, ele ainda deixa em paz os jogos que pode devolver.
- **Uma mensagem honesta:** se o vigia deixou jogos de fora, ele não diz mais que todas as cartas foram recolhidas.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Corrigido – Uma venda já não é interrompida
- **Vender o inventário:** enquanto os seus itens são colocados à venda, o PC fica ligado, as atualizações esperam e há uma pergunta antes de sair. Antes de trocar de conta Steam, a venda é encerrada corretamente.
- **Tempo restante de uma venda:** ele para enquanto pausa a venda ou precisa de confirmar anúncios primeiro. Antes, continuava a diminuir.
- **Jogos ocultos ficam fora dos avisos:** notícias e 100 % perdidos já não os citam, e os números nos botões batem com as listas.
- **Proezas de amigos:** amigos que escondem as horas são lidos por completo de novo, por isso as novas proezas aparecem. Uma resposta vazia do Steam já não conta como “sem proezas”.
- **Notícias:** uma publicação antiga pode voltar a não lida, mesmo com milhares de publicações.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Corrigido – O registo de alterações mostra de novo os textos certos
- **Depois de vir de uma 5.x antiga:** a janela mostrava os textos de versões anteriores que antes tinham o mesmo número. Agora o programa reconhece esses restos sozinho e carrega os textos certos. As atualizações automáticas também já não ficam desligadas por causa de uma nota antiga.
- **O aviso “aparece em inglês”** só surge nas versões em que algo está mesmo em inglês.
- **Novo botão “Apagar e refazer”** abaixo da lista de versões: ele apaga só os textos guardados do registo e carrega-os de novo. Definições e tempos de jogo não são tocados, e sem internet os textos antigos permanecem.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Adicionado – Extensão do navegador: preço e menor preço na loja
- **Preço e menor preço:** na página da loja de um jogo que ainda não tem, a caixa mostra o preço de hoje, o menor de todos os tempos com a data e a diferença. No menor preço ela fica verde. Para isso é preciso a sua própria chave gratuita do IsThereAnyDeal nas definições de preços do programa.
- **Sem chave:** a caixa mostra o menor preço que o próprio programa já viu e desde quando ele observa. Não afirma que é o menor de todos os tempos.
- **Ajustável:** desligue no programa ou na extensão, mostre também nos seus jogos e escolha a que distância do menor preço a caixa fica verde.
- **Moedas:** preços em zloty, franco, dólar canadiano e muitas outras agora são reconhecidos, em vez de serem tomados por euro ou dólar americano.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Corrigido – Os planos de tempo de jogo já não bloqueiam
- **Blocos com “Como diz a playlist”:** se a playlist tinha como meta um preço por hora ou acabar o jogo, o bloco esperava para sempre e nada começava. Agora ele corre, e as definições mostram as opções certas.
- **Uma nova meta vale para cada jogo:** depois de aumentar as horas, trocar de plano ou deslizar os dados de novo, os jogos que já tinham passado continuavam “concluídos”. Agora eles continuam até à nova meta.
- **Apps de telemóvel antigos e linha de comando:** mudar as horas muda só as horas. Antes, o bloco podia passar a ser de outro tipo.
- **Sem janela (servidor):** um plano enviado pelo telemóvel com um preço como meta agora carrega os preços de imediato.
- **Calculadora para alcançar outros:** links do Steam com “=” são aceites.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Segurança – Alertas de segurança verificados e falhas corrigidas
- **Pastas (Linux):** um caminho relativo em `XDG_CONFIG_HOME` ou `XDG_DATA_HOME` agora é ignorado, como manda a norma. Antes, as definições e a chave podiam parar na pasta de onde o programa foi iniciado.
- **Caminhos externos:** as pastas das variáveis do sistema, a pasta do Steam e a biblioteca do Steam agora passam por uma verificação comum que só aceita caminhos completos. Os seus dados ficam onde estão.
- **Navegador de início de sessão (Linux, macOS):** antes do início de sessão, só é fechado um navegador de início de sessão que este programa deixou aberto. Antes, outro programa com um caminho parecido no comando também podia ser atingido.
- **AppImage:** a linha de comando só se reinicia a partir de um ficheiro `.AppImage` de verdade.
- **Plugin da Steam Deck:** duas falhas relatadas numa ferramenta de build foram corrigidas. O plugin em si não mudou.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Novo – Listas do mesmo tamanho em todos os modos, e só linhas inteiras
- **Um só tamanho:** as listas de tempo de jogo, proezas e pacotes grátis agora têm exatamente a mesma altura, e nada salta ao trocar de modo. Se quiser, isso vale para todas as páginas com uma lista grande.
- **Zoom que encaixa:** cada passo mostra exatamente uma linha a mais ou a menos, e as linhas preenchem a lista. Nenhuma linha fica mais cortada em baixo, qualquer que seja o tamanho da janela.
- **Linha a linha:** o deslocamento sempre para numa linha inteira, agora também depois de arrastar a barra. O fim da lista também é uma linha inteira.
- **Num só lugar:** *Definições → Aparência → Tamanho das listas e linhas inteiras*. Lá também escolhe um número fixo de linhas para todos os modos, as linhas por passo de zoom e as linhas por passo da roda.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Alterado – Caçador de ranking: posições e horas numa só lista, cartões de números no topo
- **Uma lista em vez de duas:** as próximas posições e as metas em horas ficam numa lista ordenada por horas. Cada linha mostra a posição e as horas lado a lado. Numa meta como 20.000 h também vê a que posição ela leva (≈ = estimado).
- **Mais fácil de ler até ao fim:** uma linha sim, outra não é sombreada, e a linha sob o rato destaca-se. *Definições → Caçador de ranking → Sombrear alternadamente a lista de posições e metas* oferece linhas, colunas, ambas ou nada.
- **Primeiro o resumo:** os cartões com títulos, tempo total, valor da conta e proezas agora ficam acima do caçador de ranking. Isso pode ser desligado (*Mostrar os cartões de números acima do caçador de ranking*).
- **Estimativa melhor:** uma subida rápida ou lenta já não distorce as posições perto do top 100, e cada linha usa o ritmo mostrado acima da lista.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Adicionado – Assistente de configuração: as definições mais importantes, passo a passo
- **Na primeira vez** ele faz uma pergunta de cada vez, em nove passos curtos: idioma, conta Steam, tempo de jogo, aparência, telemóvel, IA, imagens e o que acontece ao fechar a janela. Boas sugestões já vêm escolhidas ou marcadas como “recomendado”.
- **Nada é obrigatório:** “Saltar” fecha-o a qualquer momento, e tudo pode ser mudado depois nas definições. Quem já usa o programa não é incomodado. Encontra-o de novo quando quiser nas definições, em “Geral”.
- **Árabe:** os círculos das opções agora ficam à direita e o texto já não é cortado.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Alterado – Controlo pelo telemóvel: tudo numa página clara, com um só Código QR
- **Três passos de cima para baixo:** ligar, escolher onde quer usar o telemóvel e emparelhá-lo. Logo abaixo ficam os telemóveis emparelhados. Tudo o que é raro está organizado em “Avançado”.
- **“Só em casa” ou “Em casa e fora”:** a Cloudflare não é mais um segundo mundo ao lado do seu Wi-Fi, ela entra por cima. Em casa tudo continua pelo Wi-Fi.
- **Um Código QR em vez de dois:** a página sempre mostra o que combina com a sua escolha. Com “Em casa e fora” o digitaliza uma vez e depois o telemóvel alterna sozinho entre Wi-Fi e caixa de correio.

## [2.8.8] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Alterado – Caçador de ranking: contagens simples, uma segunda meta e o total em dias
- **Contagem sem blocos:** o tempo até à próxima etapa agora aparece como o tempo de jogo total, numa linha simples: 3 dias · 21 h · 47 min · 49 s. Toda a área ficou mais compacta.
- **Duas metas ao mesmo tempo:** ao lado da próxima etapa, uma segunda contagem corre até uma meta distante, 100.000 horas se não mudar (*Definições → Caçador de ranking → Segunda meta ao lado, em horas*, 0 = desligado). Numa janela estreita, uma fica abaixo da outra.
- **O total em dias:** abaixo do tempo de jogo total aparece “= 730,4 dias no total”. É o mesmo tempo convertido, nada a somar. Se quiser, ele é dividido em dias, horas, minutos e segundos, ou desligado (*Converter abaixo o tempo de jogo total em dias*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Adicionado – Uma extensão do navegador mostra nas páginas do Steam como está um jogo aqui
- **Uma caixa na página do jogo:** na loja, na comunidade e nas cartas vê horas, meta, proezas e se o jogo está em execução. Um clique inicia ou para. Se ele está na sua lista grátis, a caixa também diz.
- **Pequenas marcas nas imagens:** na pesquisa, nas listas e na página inicial, cada jogo da sua biblioteca traz as suas horas. ▶ = em execução, ✓ = meta alcançada.
- **O ícone no navegador:** mostra quantos jogos estão em execução. Um clique mostra quais são, para um só e inicia ou para o tempo de jogo.
- **Como conseguir:** Definições → Extensão do navegador → “Configurar a extensão” mostra os três passos. Funciona no Chrome, Edge, Brave, Opera, Vivaldi e Firefox. Ainda não está nas lojas dos navegadores, por isso carrega-a de uma pasta; depois de uma atualização do programa ela renova-se sozinha. O Firefox esquece-a ao fechar.
- **Privada:** só fala com o programa no mesmo PC, com chave própria. Não vê palavras-passe nem o seu início de sessão do Steam e não pode desbloquear proezas. Se quiser, ela só olha.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Corrigido – O Setup já não desiste por causa de um programa que já terminou
- **Restos já não param o Setup:** às vezes o Windows mantém um programa encerrado na lista até à próxima reinicialização. O Setup tentava fechá-lo, não conseguia e parava sem mudar nada. Agora ele percebe que o programa terminou e continua.
- **Uma falha parece uma falha:** a última página mostra um X, diz “Falhou” em vez de “Concluído” e informa o motivo e o que fazer.
- **Nomes de ficheiro mais curtos:** os downloads já não têm “Python-Tkinter” no nome. Só os dois ficheiros de atualização mantêm-no, porque versões antigas procuram por ele. A página da versão mostra-os sem isso.
- **Novas instalações** vão para a pasta “Steam Idle Automation”. As existentes ficam onde estão.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Corrigido – Uma só entrada na barra de tarefas e no menu Iniciar do Windows
- **Sem restos nas definições da barra de tarefas:** entradas como “SteamIdleAutomation.exe.sia-old7” são removidas. Vinham das atualizações da janela antiga. Entradas de outros programas não são tocadas.
- **O ícone continua ativado:** se o ativou nas definições da barra de tarefas e o Windows esquecer, o programa ativa-o de novo. Se o desativar, ele fica desativado. Nova opção: “Manter o ícone ativado nas definições da barra de tarefas”.
- **Um só atalho, chamado “Steam Idle Automation”:** sem “Python/Tkinter” no menu Iniciar, na área de trabalho e em “Aplicações instaladas”. As cópias instaladas renomeiam-se sozinhas. Para desinstalar, use “Aplicações instaladas”.
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Corrigido – Modo autodestruição no Mac
- **A memória do Mac aparece:** o aviso vermelho e o registo agora mostram também no Mac a memória livre e total e a carga do processador. Antes havia só um traço, e o limite “Travão de emergência” nunca funcionava.
- **Depois de uma falha:** a app agora percebe também no Mac se o computador inteiro foi reiniciado ou se só a app bloqueou.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Adicionado – Steam Replay na retrospetiva do ano
- **Uma sexta página, “Steam Replay”:** a retrospetiva do ano mostra também o que o próprio Steam contou: horas, jogos, proezas, dias seguidos, horas por mês e os jogos mais jogados, ao lado do que a app registou.
- **Nada estimado:** o Steam conta de 1º de janeiro a 14 de dezembro em todos os seus dispositivos, a app só o que ela iniciou neste PC. A página diz isso. Se o Steam não der números, ela explica porquê, e um botão abre o Replay na página do Steam.
- **Nota sincera:** a leitura foi testada com Replays públicos reais. Um Replay privado precisa do seu início de sessão no Steam ou da sua chave Web API; isso só foi testado com um Steam simulado até agora.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Corrigido – Títulos errados nas definições
- **Os nomes certos voltaram:** “Telemóveis emparelhados” chamava-se “Histórico de preços” e “Início de sessão no Steam pelo telemóvel” chamava-se “Playlists”, com a explicação errada. Duas partes da app usavam o mesmo nome interno para textos diferentes.
- **Não acontece de novo:** um novo teste encontra nomes internos usados duas vezes.
- **Modo autodestruição:** ao fechar o aviso vermelho, a chave de início é descartada de imediato. Até agora ela valia até a janela desaparecer.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Adicionado – Trocar cartas repetidas com amigos
- **“Troca de cartas” no inventário:** o programa compara as suas cartas repetidas com os inventários públicos dos seus amigos e lista trocas uma por uma, sempre do mesmo jogo e tipo. Pode adicionar outras pessoas com o link de troca delas.
- **Ele só olha:** o programa nunca envia, aceita ou confirma uma oferta. Mostra a lista exata e abre a página de troca do Steam no navegador; monta a oferta, envia e confirma. Uma mensagem para o chat fica pronta para copiar.
- **“Trocar cartas” nas definições:** o que cada um pode receber, quantas cópias ficam, cartas brilhantes, medalhas prontas, limite de preço, jogos saltados e a pausa entre dois inventários. Numa janela estreita o inventário agora mostra uma lista em vez de separadores cortados.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Corrigido – Falha rara ao abrir ou fechar a janela
- **A memória é sempre limpa no lugar certo:** Desde a 2.2.8, com a janela aberta, só a thread que a desenha limpa a memória. Ao iniciar e ao fechar, outra thread ainda podia fazer isso e desmontar uma janela que não é dela. Agora a regra vale da primeira janela até ao fim.
- **Porque é que isso importa para as atualizações:** Enquanto a versão antiga fecha, ela passa o trabalho para a nova. Uma falha nesse momento poderia ter impedido essa passagem.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Adicionado – Uma lista de observação com alarme de preço para o mercado do Steam
- **“Lista de observação” no inventário:** coloque itens com o botão direito, do seu inventário ou de todo o mercado, ou pelo link de uma página do mercado. Para cada um pode escolher um preço desejado mínimo e máximo, uma mudança em percentagem, o período e um intervalo próprio.
- **Ele só avisa:** o alarme nunca compra nem vende nada e consulta o Steam sem o seu início de sessão. Avisa uma vez, fica pronto de novo quando o preço volta e chega ao PC e ao telemóvel. Nas horas de silêncio, espera até elas acabarem.
- **“Alarme de preço” nas definições:** com que frequência verifica, qual preço conta, quantas verificações seguidas são necessárias, lembretes, horas de silêncio e a pausa entre duas perguntas. Se for demasiado para o Steam, ele fica mais lento sozinho.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Conjuntos de proezas com metas
- **Separador “Conjuntos”:** Clique direito num jogo → proezas → “Conjuntos”. Cada atualização, DLC ou classe que o Steam lista como conjunto ganha uma linha com barra, o que falta e o que está fora de alcance.
- **Uma meta por conjunto:** 50%, um número ou 0 para não mexer. “Desbloquear até à meta” desbloqueia exatamente isso, por predefinição as mais comuns primeiro.
- **O modo automático respeita:** Quando todos os conjuntos atingem a meta, o jogo é marcado e a vaga passa ao próximo. Uma meta nova o reabre.
- **À mão também:** Proezas de um DLC em falta e as arquivadas recebem 🧩 e são ignoradas no desbloqueio manual, como o modo automático já fazia.
- **Um resultado honesto:** Depois de guardar, o programa verifica de novo e diz quantos o Steam ignorou, recusou ou desfez.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Adicionado – Saves de jogos que não são do Steam, registo mais seguro
- **Jogos que não são do Steam:** O separador de saves agora também encontra os de jogos que o próprio utilizador adicionou ao Steam e os de jogos nas pastas que indicar. Procura-os na base de dados Ludusavi (cerca de 2.700 jogos que não estão no Steam, além dos que também existem noutros lugares).
- **Jogos próprios:** Para tudo que nenhuma lista conhece, escreva um nome e escolha as pastas ou ficheiros. Backup e restauração funcionam como em qualquer outro jogo. Unidades inteiras e pastas como Documentos são recusadas.
- **Registo restaurado em segurança:** Antes de restaurar, as chaves atuais do registo agora também são guardadas, e a pergunta mostra as chaves. Só são gravadas as chaves que a base de dados atribui a este jogo; todo o resto de um backup fica de fora. Se uma parte do backup estiver danificada, nada é alterado.
- **Sem valores pela metade:** Jogos em Unity guardam alguns números num formato incomum que os backups cortavam ao meio. Agora eles são mantidos byte a byte. Novas opções: chaves de todos os utilizadores, manter valores mais novos ou restaurar exatamente, limite de tamanho. Os saves no registo de jogos executados pelo Proton no Linux ainda não estão incluídos.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Corrigido – A janela ficava parada embora só o segundo plano estivesse a trabalhar
- **Free Packages:** A página relia sem parar a longa lista de pacotes do Steam na própria janela. Agora isso acontece em segundo plano e só quando o Steam alterou a lista.
- **Inventário e estatísticas:** Os preços após as taxas são calculados uma vez por preço em vez de uma vez por linha. As estatísticas são contadas ao lado da janela.
- **Nenhum jogo perdido na atualização:** Se o Windows ou um programa de limpeza tivesse esvaziado a pasta temporária, alguns jogos não podiam ser passados para a nova versão. Agora a pasta é simplesmente criada de novo.
- **O registo aponta o culpado:** Se a janela não responder por mais de 1,5 segundo, o registo também anota qual outra parte do programa estava ocupada.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Corrigido – “19 ainda não carregados”, embora tudo estivesse lá
- **Contagem certa:** Os pacotes do fluxo em direto e os DLCs gratuitos estavam na lista, mas não no número de *carregados*. A página pedia pacotes que nenhum clique conseguia carregar. Agora conta tudo o que está na lista, e só falta algo enquanto a pesquisa realmente não terminou.
- ***Carregar TUDO* responde:** Enquanto pacotes eram adicionados ou o programa esperava pelo Steam, um clique não mostrava nada. Agora uma mensagem curta informa o resultado.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Novo – Cada jogo traz os seus DLCs grátis
- **Primeiro o jogo, logo atrás os DLCs:** sempre que um jogo é adicionado, o programa pergunta ao Steam quais dos seus DLCs são grátis e coloca-as em seguida. O jogo base já está lá, e “precisa do jogo base” já não acontece com elas.
- **Jogos que já tem:** são verificados em segundo plano, e de novo após 14 dias. O que for encontrado fica na lista com o número de proezas. O que custa dinheiro é descartado.
- **Grátis, mas só pelo Steam:** alguns DLCs grátis não têm pacote na web, por isso só o próprio Steam pode adicioná-las. Ficam entre as ignoradas, um clique direito abre-as no Steam e, se quiser, o programa faz isso sozinho.
- **Pode decidir:** nove opções no novo quadro *DLCs grátis dos seus jogos*: quais jogos, o que vai para a frente, o que é adicionado sem iniciar, avisos e de quanto em quanto tempo verificar de novo.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Corrigido – Parado em 244 de 1001: o resto pertence o um DLC
- **A sessão continua:** o Steam não desbloqueia proezas de um DLC que não está na sua conta, e mesmo assim o programa batia em cada porta. Agora ele pergunta antes ao Steam, salta essas proezas, marca o jogo assim que o resto está pronto e passa a vaga ao próximo. Proezas arquivadas pelo programador também são saltadas.
- **“DLCs em falta”:** um botão acima da lista de proezas mostra cada DLC com o jogo, o número de proezas e o preço. Uma grátis abre no Steam com um clique; o programa nunca compra nem adiciona nada sozinho.
- **Volta sozinho:** assim que o DLC está na conta, 10 minutos depois de abri-la no Steam ou após 7 dias, o jogo fica aberto de novo. Tudo pode ser ajustado ou desligado.
- **Sem pausa após uma recusa:** se o Steam recusa uma proeza, o programa já não espera antes da próxima.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Adicionado – O histórico de preços de todo o mercado
- **“Histórico de preços de todo o mercado” (desligado por predefinição):** carrega quanto cada um dos cerca de 460.000 itens custou desde que existe: primeiro os seus, devagar e sem o seu início de sessão. Leva de seis a sete semanas de execução e cerca de meio gigabyte; o programa calcula os dois antes de começar. Continua depois de cada reinício, pode ser pausado e espera enquanto o seu inventário ou a lista do mercado carrega. Alcance, ordem, período, ritmo e tamanho são ajustáveis.
- **“Com que frequência atualizar”:** os seus itens (todos os dias) e todo o mercado (a cada 7 dias, antes 30) agora têm um intervalo cada, de diário a anual ou só manualmente. Antes de carregar todo o mercado todos os dias, o programa avisa com números: cerca de 14 GB de download por mês.
- **Carregado uma vez, continuado de graça:** depois disso, cada atualização da lista do mercado acrescenta o novo preço. A visão do mercado tem uma coluna de 30 dias, e um gráfico abre sem perguntar de novo ao Steam.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Alterado – Todas as definições de cache num só lugar
- **Tudo em Definições → “Cache e catálogo do Steam”:** as opções de inventário, histórico, preços do mercado, pacotes de jogos, ProtonDB, tempo para terminar, taxas de proezas, família, rankings, pings e imagens estavam espalhadas por outras páginas e janelas. Agora estão aqui, organizadas por tema; todos os seus valores continuam iguais.
- **Rápido de encontrar:** botões no topo levam a cada tema. A pesquisa também encontra o histórico dos seus itens, e um resultado leva diretamente ao lugar certo.
- **O histórico é mais fácil de carregar:** ao lado das opções há botões para vê-lo, ler o inventário agora e carregar o histórico de preços. Nos lugares antigos fica um botão que leva às definições de cache.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Corrigido – Bloqueios ao carregar o inventário
- **Sem mais paradas:** com um inventário grande, a janela podia parar por segundos, várias vezes, enquanto preços ou históricos eram carregados. Na nossa medição com 1.137 linhas, a lista agora é preenchida cerca de 14 vezes mais rápido, e nada é calculado enquanto outra página está aberta.
- **O mercado Steam diz por que espera:** ele faz uma pausa enquanto o seu inventário consulta o Steam, mas só mostrava que perguntava quais jogos têm mercado. Agora diz que está a esperar e que nada se perde.
- **Continua logo após reiniciar:** ele segue na hora do ponto guardado, sem pedir a lista de jogos de novo.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Definições mais claras:** “Carregar tudo de novo sozinho” chama-se agora “Atualizar automaticamente”, no mercado do Steam e nos pacotes. No mercado do Steam nada é apagado. O cartão do mercado também diz qual jogo está a ler: começa pelo próprio Steam.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Adicionado – Um diário de bordo para o inventário
- **Cada item tem um histórico (desligado por predefinição):** depois de ligado, cada leitura do inventário anota com data e hora o que é novo, desapareceu, aumentou, diminuiu, ficou mais caro ou mais barato. Se o Steam não entrega o inventário de um jogo, ele não conta como desaparecido. O período anterior não pode ser recuperado.
- **“Histórico”:** uma nova visão lista todas as mudanças; “O que havia num dia” mostra o que tinha em qualquer dia e quanto valia na época. Clique com o botão direito num item e “Quantidade e preço ao longo do tempo” mostra o gráfico, a lista e a exportação em CSV.
- **Pode escolher por quanto tempo:** 3, 7, 14 ou 30 dias, 3 ou 6 meses, 1 ano, tudo ou um número próprio de dias; para todos os itens ou para um só. Um tempo menor pergunta antes de apagar entradas antigas. O inventário pode ser lido sozinho a cada 24 horas, para não faltar nenhum dia.
- **Os gráficos** de preços e valor agora também oferecem 3, 7 e 14 dias e 6 meses.

### Corrigido – Uma falha rara
- **Procurar um bloqueio podia causar uma falha:** Desde a v2.3.9, o registo anota onde a janela bloqueou. Essa verificação podia manter viva durante demasiado tempo uma parte da janela desenhada pela metade, e o programa podia fechar. Agora ela apenas lê.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Corrigido – A janela esperava pela cache
- **Registo de alterações sem pausa:** ele já estava na cache, mas ao abri-lo era preciso esperar outra parte do programa terminar de guardar uma lista grande, o que podia levar segundos logo após o início. Agora ele é lido à parte da janela.
- **Ler já não espera por guardar:** isso vale para todas as listas da cache, como preços, pacotes e biblioteca.
- **O registo diz onde bloqueou:** se a janela não responder por mais de 1,5 segundo, o registo anota o que ela estava a fazer.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Adicionado – O inventário lembra de tudo
- **Conteúdo e preços ficam:** a página Inventário abre de imediato com o último estado conhecido, mesmo sem internet ou sem início de sessão. Preços antigos ficam cinza em vez de desaparecer. Nada é vendido com base num preço antigo; antes o Steam é consultado de novo.
- **“Histórico de preços”:** o clique direito num item mostra o gráfico com as unidades vendidas; há também uma coluna com a tendência de 30 dias e a exportação em CSV. “Valor ao longo do tempo” mostra quanto o seu inventário valia dia após dia.
- **“Mercado inteiro” (desligado por predefinição):** coloca cerca de 460.000 itens com preço e ofertas na cache e permite pesquisar neles. Pergunta devagar e sem o seu início de sessão, lembra onde parou e pode ser pausado. Todos os limites são ajustáveis.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Corrigido – Encontrado no registo do dia a dia
- **Um ficheiro em uso já não conta como danificado:** quando um antivírus ou programa de sincronização segurava por um instante um ficheiro de definições, o programa usava a cópia de segurança mais antiga. Agora ele espera um pouco e lê o ficheiro de novo.
- **Jogos que o Steam recusa:** sem licença na sua conta, eles falhavam com erro em cada execução. Se o Steam recusar um jogo duas vezes mesmo estando online, ele agora fica de fora por um tempo e é consultado de novo mais tarde.
- **Inventário e mercado:** se a Comunidade Steam não reconhecer o seu início de sessão, a página do inventário agora mostra o botão que leva até ele. O programa também já não espera até 20 segundos repetidas vezes.
- **Ajudante de eventos:** depois do último jogo da lista, ele dá ao Steam um momento para creditar o item da promoção antes de parar por aquele dia.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Alterado – Uma só janela
- **A janela clássica saiu:** ela era desenhada com Tkinter e engasgava. Quem a usava recebe a nova janela (Qt) após a atualização sem fazer nada; definições e jogos em execução continuam. Dá para voltar com as versões anteriores na janela de atualização ou com a versão de despedida.
- **Agora também na janela nova:** um botão para a chave gratuita do IsThereAnyDeal, “32/32 cheio” no topo, um aviso quando uma chave de API tem o tamanho errado, uma mensagem quando guardar falha e mais linhas no registo.
- **Falha rara logo após iniciar:** a memória agora só é limpa na thread que desenha a janela, nunca no meio do desenho. Essa era a causa mais provável.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Corrigido – Pesquisa de pacotes
- **Pacotes antigos desaparecem:** Quando o catálogo de pacotes ficava completo pela primeira vez, a pesquisa podia continuar a mostrar pacotes desatualizados. Agora eles desaparecem de imediato.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Corrigido
- **Definições na nova janela:** opções abaixo de um bloco *Avançado* recolhido desapareciam com ele, por exemplo a tabela de caches. Estão visíveis de novo.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Novo – Filtrar a lista de tempo de jogo
- **Separadores acima da lista de tempo de jogo:** *Todos*, *Abertos*, *Concluídos* e *Saltados*, cada uma com o número de jogos, como em Proezas e Free Packages. Na janela clássica e na nova.
- **Sempre em direto:** um jogo que atinge a meta passa sozinho de *Abertos* para *Concluídos*. A ordem escolhida permanece, e tempo de jogo e proezas lembram cada um o seu próprio separador.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Novo – A iluminação do PC nas cores da janela
- **Teclado, rato, ventoinhas e memória participam:** mostram as mesmas cores em movimento da luz giratória da janela, no mesmo ritmo. Um cometa lento desliza de lâmpada em lâmpada em vez de saltar.
- **Dois caminhos, nada para instalar:** pelo OpenRGB, se já o usa (ligue nele o “SDK Server”), senão pela iluminação dinâmica do Windows, que só funciona enquanto a janela está à frente.
- **A iluminação antiga volta:** ao desligar a opção, ao fechar o programa e, após uma falha, no próximo arranque. As cores nunca são gravadas na memória dos dispositivos.
- **Desligado de fábrica, com muitas opções:** efeito, cores, direção, velocidade, brilho, uma luz por todos os dispositivos ou uma volta completa em cada um, só enquanto há jogos a correr e uma caixa para cada dispositivo. Nas duas janelas.
- Experimental: ainda não testado com dispositivos RGB reais. Funcione ou não, conte-nos numa issue no GitHub.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Melhorado – A nova janela está fluida
- **Temas e páginas:** um novo tema já não congela a janela. O que vê muda de imediato, o resto vem em seguida. Páginas e menus abrem sem animação lenta, e grupos grandes de definições montam-se aos poucos.
- **Luz giratória:** um cometa lento agora desliza de modo uniforme em vez de andar aos solavancos.
- **Listas:** todos os jogos em execução ficam verdes. Um clique no espaço vazio remove a seleção, e ela permanece no seu jogo quando a lista encurta ou cresce. Enter abre o jogo selecionado, o menu do jogo avisa quando falta uma licença, e a cópia de um AppID é confirmada.
- **Tests:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Melhorado – Primeiro a janela, depois o resto
- **A janela já não bloqueia depois do início:** a página de definições, invisível, era montada a cada início e bloqueava a janela enquanto a biblioteca era lida. Agora isso acontece quando abre a página. Num teste com uma biblioteca de 8 segundos, a maior encravadela caiu de 8 segundos para meio segundo (Linux).
- **Um após o outro:** primeiro vêm os jogos em execução e a visão geral. O início de sessão do Steam, o catálogo do Steam e a verificação do perfil continuam um a um. A biblioteca também já não espera até 20 segundos pelo navegador invisível que renova o início de sessão. Nas definições gerais pode escolher *Tudo de uma vez* e ajustar as pausas.
- **Corrigido – um início logo antes de uma atualização perdia-se:** se clicava em Iniciar e o programa reiniciava para atualizar enquanto ainda lia a biblioteca, a nova versão não sabia disso. Agora ela inicia os jogos. Depois de uma atualização, a biblioteca é lida uma vez em vez de duas.
- **Corrigido – a janela fechada agora termina de verdade:** num PC, o programa da janela clássica continuava invisível depois de fechado e mantinha 2 GB reservados por horas. Agora ele termina logo depois de guardar, como a janela nova.
- **Tests:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Melhorado – Um quarto da memória
- **Muito menos RAM:** com todo o catálogo do Steam (317.000 apps) a janela usava 1.393 MB, agora 331 MB (medido no Linux).
- **Pode escolher:** em “Cache e catálogo do Steam” há *Automático*, *Tudo na RAM* e *Só a parte ativa* (210 MB no mesmo teste). *Automático* guarda tudo a partir de 24 GB de RAM instalada; o limite e o número de apps que ficam podem ser ajustados. Com *Só a parte ativa*, uma pesquisa com filtros na loja leva alguns segundos.
- **Processos de jogo mais leves:** o pequeno processo de cada jogo já não carrega as definições. Com 32 jogos ao mesmo tempo isso soma.
- **Tests:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Corrigido
- **Janela nova e modo servidor:** responder “Sim” para encerrar um modo servidor em execução só mostrava que ele tinha terminado. Agora ele termina de verdade.

## [2.0.1] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Corrigido – Qt
- **A nova janela (Qt) bloqueia com muito menos frequência:** o trabalho em segundo plano dá passagem enquanto a janela é desenhada.
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Novo – Retrospetiva do ano
- **A ficha de funcionário do seu PC:** o botão *Retrospetiva do ano* na página de estatísticas abre uma pasta com cinco páginas: Ponto, Turnos, Tarefas, Méritos, Referência. Cada página pode ser guardada como imagem.
- **Só o que está comprovado:** ela conta as sessões registadas e os horários de desbloqueio do Steam, não estima nada e diz a partir de que dia há dados. No primeiro início, lê sessões mais antigas do próprio registo do programa. Com várias contas Steam, ela salta isso, porque o registo não diz de quem era a sessão.
- **Seis opções:** por exemplo, o número de jogos na lista, ocultar os nomes dos jogos ou frases sóbrias em vez da piscadela.
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Corrigido – Lista de caches
- Um clique nos nomes de tags ou da Workshop na lista de caches volta a mostrar para que serve a cache, em vez de nada.
- **Tests:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Corrigido – A janela fica no seu monitor
- **Após uma atualização com a janela minimizada:** uma janela pequena podia abrir depois no monitor principal. Agora ela é colocada no lugar antes de ser minimizada.
- **Movida ou oculta:** uma janela maximizada movida para outro monitor com Win + Shift + seta abre lá na próxima vez, e uma janela oculta ao lado do relógio mantém o seu último lugar.
- **Tests:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Corrigido – O tempo de jogo é contado uma só vez
- **Após parar ou pausar:** uma sessão já não é somada a horas que o Steam já atualizou. Antes, esses jogos eram dados como concluídos e ficavam de fora no início seguinte, até o programa ser reiniciado.
- **Tests:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Alterado – Uma janela nova organizada e com zoom
- **Cada tarefa tem a sua própria entrada no menu:** tempo de jogo, proezas e *Pacotes grátis* agora ficam lado a lado, organizados em *Idle*, *Jogos* e *Resultados*. O menu mostra os nomes e quantos jogos estão a correr.
- **Trocar de visão troca de verdade:** depois de clicar nas proezas, a lista antiga do tempo de jogo já não fica parada enquanto o programa está ocupado. Os campos de pesquisa voltaram a ficar acima das suas colunas.
- **Zoom:** aumente ou diminua as listas com os botões ao lado da pesquisa, Ctrl + roda do rato ou Ctrl + e Ctrl − (70–250 %). A janela inteira também pode ser ampliada (80–200 %, após reiniciar).
- **Definições como no Windows:** compactas, no centro e divididas em cinco áreas em vez de esticadas pelo ecrã todo. As atualizações têm a sua própria página.
- **Tests:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Novo – Números de linha em todas as listas de jogos
- **Números bem à esquerda:** as listas *Tempo de jogo* e *Proezas* agora contam as suas linhas, como o Free Packages já fazia: números simples que mostram em que ponto da lista está ao deslizar. A contagem recomeça em 1 após cada nova ordem, separador ou pesquisa.
- **Só orientação:** os números não ordenam nada; a ordem continua a vir do menu. Um clique em “#” não muda nada, e o campo de pesquisa inútil acima dele no Free Packages desapareceu.
- **Pode ser desligado:** nova opção nas definições das duas janelas, guarda como `row_numbers` no `config.json`.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

- **Tests:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Corrigido – A janela nova é fluida e mostra as suas listas
- **Os filtros mostram os seus jogos de novo:** *Em aberto*, *Concluídos* e os outros filtros de proezas ficavam vazios ao clicar. *Free Packages*, o gestor de armazenamento e o mercado tinham o mesmo defeito. Uma troca leva agora poucos centésimos de segundo.
- **Deslocamento refeito:** um único deslizamento que segue a roda de imediato e já não demora quando o programa está ocupado. Touchpads e rodas livres também deslizam. As linhas são desenhadas uma vez e depois só movidas.
- **As imagens já estão lá:** as imagens guardadas de toda a biblioteca vão para a memória após o início. As que faltam são obtidas do Steam em segundo plano.
- **Tempo de jogo e proezas trocam de imediato,** e uma resposta lenta do Steam após um jogo com falha já não segura a janela.
- **Ajustável:** sensação do deslizamento, linhas desenhadas, leitura antecipada, download antecipado e memória para imagens (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` em `config.json`).
- **Tests:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Corrigido – Janelas pequenas
- **Nova janela:** numa janela estreita, as fileiras de botões continuam numa segunda linha, o painel de filtros recolhe-se e os nomes dos jogos continuam legíveis em vez de encolher para três letras.
- **Janela clássica:** a linha de estado em baixo e os botões da importação do SteamDB ficavam fora da imagem e voltaram a aparecer. As fileiras de botões continuam numa segunda linha, e os filtros dos *Free Packages* recolhem-se numa linha numa janela transfere (um clique no título abre-os).
- **Linha de comando e servidor:** definições de família e de meta alteradas também são percebidas enquanto a biblioteca carrega.
- **Tests:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Alterado – Nova janela (Qt)
- **Fluida e moderna:** o programa abre com uma nova janela. As listas deslizam suavemente e param em linhas inteiras, e o visual é igual no Windows, macOS e Linux. Todas as páginas e opções foram transferidas.
- **Designs e luz em movimento:** designs prontos ou as suas próprias cores, e uma luz colorida que percorre a janela, os cartões ou a tabela. Tudo é ajustável e pode ser desligado.
- **Sem overlay gráfico:** a janela é desenhada sem Direct3D nem OpenGL, por isso o MSI Afterburner e o RivaTuner ficam de fora.
- **A janela clássica fica por enquanto:** *Janela clássica*, em baixo à esquerda, reinicia o programa com ela; *Nova janela (Qt)* nas definições dela leva de volta. Os jogos em execução continuam.
- **Bom saber:** o download é maior porque inclui o Qt. Onde a nova janela não consegue abrir (por exemplo, macOS anterior ao 14), a clássica abre sozinha.
- **Corrigido – depois de uma pausa:** quando o programa pausava porque estava a jogar, outro dispositivo estava em uso ou um agendamento pedia, os jogos pausados terminavam logo após reiniciar e saíam da sessão. Agora eles continuam.
- **Tests:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Corrigido – Reinício após uma atualização
- **A janela pode ser usada de imediato:** o catálogo da loja e a lista de preços são lidos em segundo plano. Antes, o programa podia mostrar “não está a responder” por cerca de dez segundos após o início.
- **Jogos em execução já não aparecem como parados:** até à nova versão assumi-los, o programa avisa isso. *Iniciar* fica bloqueado enquanto isso, para nenhum jogo correr duas vezes.
- **Monitor certo:** uma janela maximizada abre no monitor em que estava, não no principal.
- **Tests:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Adicionado – Linha de comando e modo servidor
- **Escrever em vez de clicar:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` e outros controlam o programa em execução, com `--json` e códigos de saída para scripts.
- **Modo servidor:** `steam-idle serve` corre sem nenhuma janela, com as mesmas definições, agendas, pausas, controlo pelo telemóvel e acesso de IA. Espera pelo Steam, pausa quando ela desaparece e encerra corretamente.
- **Imagem Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` com Steam e uma janela de navegador para o início de sessão. O início de sessão é quem faz. Início de sessão e acumulação de tempo no contentor ainda não foram testados com uma conta real.
- **Ajustável:** novo grupo *Linha de comando e modo servidor* (`cli_*`, `server_*` em `config.json`). Proezas exigem `--yes` todas as vezes.
- **Tests:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Corrigido – A roda do rato deslizava duas janelas ao mesmo tempo
- **Só a janela sob o rato desliza:** com o separador *Definições* aberto, girar a roda numa segunda janela (saves, proezas, listas, qualquer diálogo) também deslizava a página de definições atrás. A página ouvia cada evento de corre do programa inteiro. Agora ela só desliza quando o rato está sobre ela; uma caixa de texto ou lista da página que ainda pode deslizar fica com a roda, e uma lista pendente ou campo numérico já não move a página ao mudar de valor.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Corrigido – A janela bloqueava em "Procurar atualização"
- **Sem bloqueios:** quando o Windows não deixa o programa gravar na própria pasta (geralmente uma instalação para todos os utilizadores em Ficheiros de Programas), *Procurar atualização* – e a verificação automática a cada 6 horas – bloqueava a janela inteira assim que encontrava uma versão nova. Os jogos continuavam em segundo plano até o programa ser fechado. A causa era o teste de gravação do atualizador incorporado: o Windows responde "acesso negado" e a função de ficheiros temporários do Python entende isso como "nome já usado" e tenta o próximo nome – até cerca de dois mil milhões de vezes. Agora o teste grava um único ficheiro de teste e responde de imediato.
- **Importante para 1.3.8–1.4.3:** instale a 1.4.4 uma vez com o `…-Windows-Setup.exe` da página de versões; a janela de atualização da versão antiga bloquearia de novo.
- **Tests:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Adicionado – O programa fala 17 idiomas
- **15 idiomas novos:** francês, espanhol, italiano, português (Brasil), neerlandês, polaco, russo, ucraniano, turco, japonês, chinês (simplificado), chinês (tradicional), coreano, árabe e hindi juntam-se ao inglês e ao alemão – todos os cerca de 1.530 textos do programa, com os mesmos marcadores (um teste verifica cada um).
- **Segue o idioma do sistema:** *Definições → Idioma* começa em *Auto / System* (recomendado). O programa usa então o idioma de apresentação do Windows (no macOS/Linux a localidade do sistema) e volta ao inglês se esse idioma não estiver entre os 17. Qualquer idioma também pode ser escolhido à mão; o `config.json` guarda como `language` (vazio = automático). Uma troca vale depois de reiniciar, e o programa avisa.
- **Números e textos do Steam a condizer:** idiomas que escrevem 1,5 usam vírgula decimal, e páginas do Steam e nomes de proezas são pedidos no idioma escolhido (hindi usa inglês, porque o Steam não tem hindi).
- O árabe aparece da esquerda para a direita, porque o Tkinter não tem layout da direita para a esquerda. O programa Flutter continua a falar inglês e alemão.
- **Tests:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Sem mudanças próprias – veja o [registo comum](CHANGELOG.md).
- **Tests:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Adicionado – Cache de todo o catálogo do Steam, caches em pasta própria
- **Catálogo completo do Steam (opcional, desligado por predefinição):** *Definições → Fazer cache de todo o catálogo do Steam* carrega a lista de apps e a contagem de proezas de **todas as apps do Steam** (chave Web API + SteamID64) e faz a verificação do perfil Steam ("Steam is learning about this game") para cada jogo com proezas – os seus jogos primeiro. Um jogo novo já é conhecido quando chega. Guardado, ordenado de 0 a ∞, em `steam_catalog.json`.
- **Atualizar ou recriar:** *Atualizar catálogo* pergunta só por apps novas ou alterados (também automaticamente uma vez por dia); *Recriar catálogo …* apaga, após confirmação, `steam_catalog.json` e `profile_features_cache.json` e começa do zero. A primeira verificação completa do perfil leva cerca de dois dias em segundo plano (uma página da loja a cada 2,5 segundos); depois só jogos novos são adicionados.
- **Free Packages** reaproveita a contagem de proezas do catálogo e já não pergunta ao Steam.
- **Pasta de cache:** todas as caches ficam agora numa pasta própria, separadas das definições e do progresso – por predefinição `<pasta de dados>\cache`, qualquer outra pasta pode ser escolhida nas definições. Caches existentes são movidas para lá uma vez, nada é substituído nem transferido de novo; atualizações nunca mexem nelas. Os dois programas usam a mesma pasta (chave `cache_dir` do `config.json`).
- **Tests:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Adicionado – Downloads nativos para Windows ARM64
- **Windows ARM64:** novos downloads para portáteis ARM (ex.: Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. A janela corre como código ARM64 nativo em vez da emulação x64 do Windows.
- **A parte do Steam continua x64:** a Valve só fornece a biblioteca do Steam (`steam_api64.dll`) para x64, e um programa ARM64 não consegue carregá-la. Por isso o pequeno worker por jogo continua x64 e corre na emulação do Windows, assim como o próprio Steam em portáteis ARM. Vem dentro do download ARM64 como `steam_worker_x64.exe`.
- **Atualizações continuam ARM64:** a versão ARM64 só se atualiza com ficheiros ARM64; a versão x64 nunca os escolhe.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### Alterado – Cada ficheiro JSON é legível e ordenado
- **Ordenado de A a Z e de 0 ao infinito:** cada ficheiro de dados que o programa grava (definições, listas de jogos concluídos, verificação do perfil Steam, caches da loja, preços …) agora lista as entradas em ordem de leitura: nomes em ordem alfabética, AppIDs pelo valor (9 antes de 10 antes de 100). Um jogo recém-verificado é colocado no seu lugar em vez de ir para o final.
- **Legível em todo o lado:** todos os ficheiros JSON agora usam o formato legível com uma entrada por linha; nenhum é mais uma linha sem fim. O ficheiro de registo continua como está.
- **Ordem com significado permanece:** listas cuja ordem importa (regras de coleções, ordem de pesquisa, históricos) mantêm-na. Listas de AppIDs (lista de exclusão, AppIDs extras, exceções de pausa) são guardadas ordenadas.
- **Igual nas duas apps:** Python e Flutter gravam exatamente o mesmo ficheiro. Ficheiros existentes são ordenados na próxima vez que forem guardados.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### Adicionado – Cada versão tem um pacote
- **Pacotes para cada versão:** o workflow *Record a deployment* agora também verifica se a versão tem o seu pacote no ghcr.io. Se faltar, ele o constrói uma vez a partir da tag dessa versão e publica-o. Só faltava o da 0.0.3; todas as outras versões já tinham um.
- **Deployments para cada versão:** todas as 111 versões, de 0.0.3 a 1.1.4, agora estão registadas como deployments no GitHub com link para a página da versão.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Alterado – Os .exe do Windows já não parecem malware para o Microsoft Defender
- **Bootloader próprio:** o aprendizado de máquina do Microsoft Defender tomou o Portable da v1.1.4 por um "cavalo de Troia" – um alarme falso. A causa é o bootloader pronto do PyInstaller (o pequeno descompressor no início do .exe), idêntico byte a byte em milhares de malwares. Cada release agora compila o próprio bootloader a partir do código-fonte, e uma verificação interrompe o release se o original voltar.
- **Detalhes do ficheiro:** cada .exe do Windows agora mostra editor (Rheinwolf), produto, versão e copyright (clique direito → *Propriedades* → *Detalhes*).
- **FAQ:** o que fazer quando o Defender ou outro antivírus acusa o programa.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Adicionado – Roadmap completo, cada versão passa a ser um deployment
- **Roadmap completo de novo:** o roadmap no README (inglês e as 16 traduções) volta a listar cada versão publicada, de 0.0.2 a 1.1.4. Um novo teste garante que nenhuma versão saia sem a sua linha.
- **Deployments:** cada versão concluída agora é registada como deployment do GitHub (ambiente *release*) com link para a página da versão, só depois que todos os ficheiros foram enviados. Versões antigas podem ser registadas com o novo workflow *Record a deployment*.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Adicionado – Verificação do perfil Steam: explicada nas definições + recomeçar
- **As definições mostram a verificação:** abaixo de *Como o perfil Steam*, uma linha em direto diz o andamento (ex.: *1.514 de 2.600 jogos verificados – em andamento, no máximo cerca de 45 min*; ao terminar: quantos contam, quantos o Steam deixa de fora, quantos não têm página na loja), com uma explicação simples de porque é que o número começa como estimativa e fica exato jogo a jogo.
- **Recomeçar verificação …** (pergunta antes) apaga totalmente `profile_features_cache.json`, incluindo o backup, e verifica todos os jogos de novo – para quando o número parecer errado ou a verificação tiver parado com erros. Uma verificação ainda em andamento para e não pode gravar o ficheiro antigo de volta.
- **Corrigido – número do perfil Steam demasiado alto:** os atalhos "mais de 100 proezas" e "cartas colecionáveis Steam" valiam como "conta para o perfil" – errado em jogos antigos ("18+": 5.000 proezas, "Deuterium Wars": cartas, ambos excluídos pelo Steam). Agora a página da loja de cada jogo é lida; caches antigas esquecem uma vez as respostas "conta" e verificam de novo.
- **Tests:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Adicionado – Continuar ao lado do relógio + memória da janela
- **O que o X faz:** *Definições → Extras → Botão X da janela*: perguntar sempre, continuar ao lado do relógio ou sair. A pergunta tem *Lembrar a minha escolha*.
- **Ícone ao lado do relógio (área de notificação):** clique esquerdo = pequeno resumo nas cores da app (Tempo de jogo, Proezas, Free Packages com estado, barra de progresso, números e tempo restante), clique duplo = abrir janela, clique direito = menu com o estado, *Abrir janela*, iniciar/parar Tempo de jogo e Proezas, *Sair*. A dica mostra um resumo. Opcional: o botão Minimizar também esconde ali. Fala diretamente com o Windows, sem pacotes extras.
- **Memória da janela:** monitor, posição, tamanho e maximizada/ecrã inteiro (**F11**) voltam no próximo início. Se aquele monitor desapareceu, a janela abre no monitor principal em vez de fora do ecrã.
- **Início automático *minimizado*** vai para o lado do relógio quando o ícone está em uso.
- **Tests:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Corrigido – *Ligar Claude Desktop* com versões novas do Claude Desktop
- **Ficheiro certo de novo:** versões novas do Claude Desktop moveram os seus dados para `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. O botão ainda escrevia na pasta antiga, onde só resta um aviso de «mudança», por isso o Claude nunca via o programa. Agora ele encontra a pasta nova (diretamente ou pelo aviso) e escreve lá; depois da mudança, as pastas antigas não são tocadas.
- **«Ligado» diz a verdade:** uma entrada antiga numa pasta que o Claude já não lê deixou de contar como ligada.
- 🔒 Continua apenas com ficheiros chamados `claude_desktop_config.json`, numa pasta `Claude` ou numa pasta `claude_<id>` diretamente dentro de `Claude-Data`. Do aviso só se usa o nome da pasta, nunca um caminho.
- **Tests:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Adicionado – Assistentes de IA (MCP)
- **Assistentes de IA (MCP):** O programa fala **MCP** (Model Context Protocol), a norma aberta que Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio e muitos outros entendem. Uma interface para todas as IAs – nenhuma precisa da sua própria.
- *Definições → Assistentes de IA (MCP) → Permitir assistentes de IA.* Clique em **Ligar Claude Desktop** – ou **Outras apps de IA…**, escolha a sua app e copie o texto mostrado.
- **Sempre (só de leitura):** estado dos três modos com tempo restante · procurar nas listas grandes (milhares de jogos) por nome, estado, progresso, horas ou proezas abertas · estatísticas de uma lista · encontrar um jogo em todo o lado · o registo (segredos filtrados) · eventos (ciclo terminado, meta atingida, pacotes adicionados) · este manual em 17 idiomas.
- **Só com *Permitir controlo*:** iniciar/parar Tempo de jogo, Proezas e Free Packages · recarregar a biblioteca · jogos ao mesmo tempo · iniciar/parar um jogo. Proezas precisam ainda do seu *sim* no chat: a IA tem de perguntar antes.
- 🔒 Escuta **apenas em 127.0.0.1** – nada na sua rede ou na internet consegue alcançá-lo. Exige uma **chave própria** (não o código do telemóvel). 10 chaves erradas bloqueiam por um minuto. *Nova chave* desliga apps que usam a URL; os ligados via `--mcp` leem a chave sozinhos. Nunca entrega a chave da Steam Web API, cookies de início de sessão, o código do telemóvel nem o seu segredo. Linhas do registo são filtradas.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Adicionado – Contagem de proezas como o perfil Steam
- **Duas contagens, cada uma pode ser ligada ou desligada:** *Biblioteca inteira* soma cada proeza de cada jogo que possui (como antes). *Como o perfil Steam* deixa de fora os jogos cuja página na loja diz "Steam is learning about this game" – o Steam não os conta nos números de proezas e jogos concluídos do perfil, por isso o perfil mostrava menos. Os dois interruptores ficam nas Definições ao lado de *Desbloqueio natural*; *Por que dois números?* explica em detalhes.
- **Como a app descobre:** mais de 100 proezas ou cartas colecionáveis Steam sempre contam; caso contrário, a página da loja é lida uma vez (uma página a cada 2 segundos, para o Steam nunca bloquear) e guardada em `profile_features_cache.json` (partilhado pelos dois programas).
- **Tests:** 9 testes novos (`test_profile_features.py`), 579 no total.

## [1.0.8] – 2026-12-20

### Adicionado – Alvo combinado: jogos pagos pelo preço, o resto pelo tempo de jogo
- **Novo modo de alvo *Combinado*:** jogos com preço correm até à meta de preço por hora (por exemplo 0,00 €/h); jogos gratuitos, licenças gratuitas, apps, ferramentas e jogos sem preço, até ao tempo de jogo alvo fixo – os dois na mesma execução.
- **Início seguro:** enquanto os preços carregam, nada começa; com tempo alvo 0, só correm os jogos com preço.
- **Mudar o alvo durante a execução:** trocar entre tempo fixo, infinito, preço por hora e combinado (ou mudar as horas ou a meta €/h) com o Playtime correndo agora pede confirmação. Depois de um sim, a fila é refeita e os jogos em execução cujo tempo restante muda reiniciam de imediato com o novo tempo restante – o tempo já corrido conta.
- **Tests:** 6 testes novos (`test_price_target.py`, `test_live_retarget.py`), 570 no total.

## [1.0.7] – 2026-12-20

### Adicionado – Tempo restante total para os três modos
- **Um só horário de término para tudo:** Uma nova faixa *Tempo restante total (todos os modos)* no topo da visão geral diz quanto tempo falta até o Free Packages resgatar tudo, todas as proezas serem desbloqueadas e cada jogo atingir as suas horas-alvo. Os modos correm lado a lado, por isso não é a soma dos três ETAs, e sim o momento em que o modo mais lento termina – o *estrangulamento*, mostrado ao lado da data.
- **Calculado em paralelo:** os jogos resgatados chegam na velocidade medida do Free Packages, um jogo com proezas é desbloqueado primeiro e depois idlado, Proezas e Tempo de jogo mantêm os seus próprios limites e dividem as 32 vagas do Steam. O seu ritmo diário transforma o tempo de execução numa data real. Sem nada a correr, mostra uma pré-visualização das etapas do Free Packages marcadas. Passe o rato por cima para ver o cálculo passo a passo.
- **Tests:** 13 testes novos (`test_total_eta.py`, casos partilhados com o programa Flutter), 564 no total.

## [1.0.6] – 2026-12-20

### Alterado – a página de Definições aproveita a largura de ecrãs grandes
- **Até três colunas:** numa janela larga (a partir de cerca de 2100 px, por ex. um monitor de 32" em ecrã inteiro) o separador Definições mostra os seus grupos em três colunas, a partir de cerca de 1300 px em duas e abaixo disso numa, como antes. A coluna de cada grupo é fixa, por isso nada salta de lugar.
- **Linhas quebram em vez de serem cortadas:** fileiras de botões e campos que já não cabem numa coluna mais estreita continuam na linha seguinte, e textos de ajuda longos ajustam-se à largura da coluna.
- **Tests:** 3 testes novos (`test_settings_layout.py`), 551 no total.

## [1.0.5] – 2026-12-19

### Corrigido – “sessão expirada” mesmo consigo com sessão iniciada
- **Basta de falso “sessão expirada”:** depois de uns 30 pacotes em poucos minutos, o Steam passava a mandar os seguintes para a página de início de sessão, embora o início de sessão estivesse certo (a verificação dizia *com sessão iniciada* todas as vezes). A app achava que a sessão tinha expirado, renovava de novo e de novo e no fim pedia cookies novos. Agora ela verifica o início de sessão: com sessão iniciada, mas mandado para a página de início de sessão = limite de ativações do Steam, por isso começa a espera normal e a sessão fica como está.

### Alterado – Free Packages só adiciona pacotes
- **Basta de pipeline automática:** *Iniciar* em Free Packages agora só adiciona pacotes – com a espera (cooldown) e, se ligado, o loop contínuo que pesquisa os próximos pacotes depois da espera. Os botões *Recarregar biblioteca*, *Desbloquear proezas* e *Acumular tempo de jogo* saíram: Proezas e Tempo de jogo são iniciados nos próprios separadores, e Free Packages já não assume esse trabalho. Definições antigas são desligadas automaticamente.
- **Tests:** 7 testes novos (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 no total.

## [1.0.4] – 2026-12-19

### Corrigido – Cada release contém exatamente a sua própria versão
- **A release compila o commit certo:** cada etapa de build de uma release agora obtém exatamente o commit que a iniciou. Antes ela obtinha o que `main` apontava no início, por isso um pull request fundido durante o build podia sair com o número de versão anterior, ou uma versão era saltada (a v1.0.0 ficou assim sem downloads).
- **Tests:** 3 testes novos (`test_release_workflow.py`), 541 no total.

## [1.0.3] – 2026-12-19

### Corrigido – os pacotes são adicionados na ordem que a lista mostra
- **O topo visível vem primeiro:** com *pesquisa na loja: mais recentes* e a lista ordenada por proezas, a app obtinha os títulos mais novos (muitas vezes sem número de proezas conhecido, ou seja, bem abaixo na lista) enquanto o topo não se mexia. Agora ela obtém os pacotes exatamente na ordem da lista: o primeiro título é verificado, adicionado e sai de *Abertos*, e o próximo sobe.
- **Tests:** 3 testes novos (`test_claim_follows_view.py`), 538 no total.

## [1.0.2] – 2026-12-19

### Corrigido – Gravação à prova de falhas, os dois programas ao mesmo tempo
- **Basta de ficheiros perdidos ou gravados pela metade:** cada ficheiro de dados (definições, jogos concluídos, histórico de pacotes grátis, caches, certificado do controlo remoto …) é gravado num ficheiro temporário com nome único, verificado e só então substituído. Uma falha, queda de energia ou disco cheio mantêm a versão anterior.
- **Reparação automática:** a última versão boa fica como `<ficheiro>.bak`. Um ficheiro danificado é restaurado ao iniciar, o danificado fica como `<ficheiro>.corrupt` e o programa avisa-o.
- **Python e Flutter ao mesmo tempo:** a gravação grava só as definições alteradas e mantém o que o outro programa mudou nesse meio-tempo (mesma definição: vale a gravação mais recente); as listas de jogos concluídos são fundidas.
- **Falhas ao guardar são mostradas:** disco cheio ou falta de permissão de gravação agora geram uma mensagem clara em vez de falhar em silêncio.
- **Mais segredos ocultos no registo:** o token e o código de emparelhamento do controlo remoto e a chave do IsThereAnyDeal também são mascarados.
- **Release só com testes verdes:** uma release só é gerada depois que todos os testes Python e Flutter passaram.
- **Documentação:** introdução, banner e títulos do README corrigidos nos 17 idiomas; a página wiki *Dados e privacidade* explica a gravação segura.
- **Tests:** 35 testes novos (gravação segura, compatibilidade das definições com o programa Flutter através de dados de teste partilhados, textos da interface, AppIds do Setup), 535 no total.

## [1.0.1] – 2026-12-19

### Alterado – Design Alpha: lista de ficheiros copiados no lugar da animação
- **Setup Design Alpha – lista de ficheiros em direto:** na página de instalação, o Setup Design Alpha agora mostra cada ficheiro que acabou de copiar, numa lista que desliza sozinha, com um contador (*123 ficheiros copiados*). O cometa a girar saiu. O Setup normal não muda.
- **Tests:** testes do Setup atualizados, 500 no total.

## [1.0.0] – 2026-12-19

### Corrigido – Acesso Antecipado não era reconhecido, um cooldown errado
- **Acesso Antecipado agora é reconhecido:** a 0.9.8 ainda escrevia "sem SubID gratuito" para Idle Medieval Tavern. O motivo: cada página da loja Steam tem uma regra de estilo que cita a caixa de compra, mesmo quando a página não tem nenhuma, e a verificação achava que era uma. Agora só conta uma caixa de compra de verdade, por isso a lista diz *Acesso Antecipado sem opção de compra – já não é vendido a novos jogadores*. Quando `/api/appdetails` não sabe nada de uma app (jogos retirados), a própria página da loja também é lida em vez de "sem página da loja para a sua conta".
- **Playtests fechados:** Gridiron, NightSpawn e páginas parecidas só oferecem *Solicitar acesso* – a lista agora diz *playtest fechado – só por "Solicitar acesso" na página da loja*.
- **O Steam decide o limite, não o nosso contador:** o contador próprio (cerca de 30 a cada 90 minutos) só estima o limite do Steam; adições manuais e a outra app podem adiantá-lo (mostrava 32/30 enquanto adicionar à mão ainda funcionava). Quando ele diz "cheio", o próximo pacote é tentado mesmo assim: se o Steam aceitar, o Steam decide a partir daí até ele próprio indicar o limite – só então começa o cooldown.
- **Tests:** 8 testes novos (`test_store_page_reason_real.py`), 500 no total.

## [0.9.9] – 2026-12-19

### Alterado – Setup mais esperto, visual novo opcional
- **O programa em execução é fechado primeiro:** antes de instalar, o Setup do Windows verifica se o programa está a correr a partir da pasta de instalação e pergunta se deve fechá-lo. Primeiro ele fecha com suavidade (como clicar no X, para o idle parar de forma limpa) e à força se ainda estiver aberto após 6 segundos. Cópias Portable noutros lugares continuam a correr.
- **Atalho da área de trabalho na atualização:** uma atualização agora mostra a caixa *Manter o atalho da área de trabalho*, marcada quando o atalho está na sua área de trabalho. Desmarque e o atalho é removido. O Setup combo faz o mesmo para os dois programas.
- **Design Alpha:** um Setup extra `…-Setup-Design-Alpha.exe` com um novo visual escuro (imagem de fundo, página de boas-vindas, fade-in, animação durante a instalação). Instala exatamente o mesmo programa.
- **Tests:** 5 testes novos do Setup (`test_combo_installer.py`), 492 no total; o teste a seco do Windows agora também verifica o fecho e o atalho.

## [0.9.8] – 2026-12-19

### Alterado – Um motivo claro para cada título sem licença gratuita
- **Motivos claros em vez de "sem SubID gratuito":** quando uma página da loja não oferece nada para adicionar, a lista agora diz porquê: *custa dinheiro (17,49€, -75%)* para jogos só em promoção ou em fim de semana grátis, *Acesso Antecipado sem opção de compra – já não é vendido a novos jogadores*, *retirado da venda*, *ainda não lançado (em breve)*, *grátis para jogar só pelo cliente Steam* ou *sem opção de compra na página – removido ou não vendido na sua região*. Títulos pagos vão para o grupo *custa dinheiro* e são verificados de novo após uma semana. Entradas saltadas antes mantêm o texto antigo até usar *Tentar saltados de novo*.
- **Tests:** 10 testes novos (`test_no_free_sub_reason.py`), 487 no total.

## [0.9.7] – 2026-12-19

### Corrigido – Contadores durante a pesquisa, janelas no monitor certo
- **Contadores durante a pesquisa:** *Carregados / Total* mostra o total do Steam com um *~* até todas as páginas serem carregadas (o Steam só estima esse número), e *abertos* conta só títulos já carregados – o mesmo número do separador *Abertos*, por ex. *10.530 abertos · ~13.104 ainda não carregados*. Antes, títulos ainda não carregados contavam como abertos (23.634 em vez de 10.530). A linha de progresso diz *Carregados: 11.600 / ~24.704*.
- **Janelas abrem no monitor certo:** janelas extras (janela Recarregar, histórico, limpeza de licenças …) e mensagens abrem centralizadas sobre a janela do programa, no mesmo monitor. Antes, o Windows colocava-as no canto superior esquerdo do monitor principal – com o programa em ecrã inteiro num segundo monitor, parecia que tinha bloqueado.
- **Tests:** 8 testes novos (`test_dialog_place_and_counts.py`), 477 no total.

## [0.9.6] – 2026-12-19

### Alterado – Tentar de novo proezas protegidas
- **Botão mudou de lugar:** *Tentar protegidas de novo* já não fica entre os separadores de Proezas como se fosse outro separador. Só aparece no separador *Verificado – protegido*, afastado e sem número: *🔁 Tentar de novo ▾* abre um menu com *Todos os títulos protegidos (n)*. Um único título volta para *Abertos* com clique direito › *🔁 Tentar de novo este título protegido*.
- **Tests:** 4 testes novos (`test_retry_protected_menu.py`), 469 no total.

## [0.9.5] – 2026-12-19

### Alterado – A cache dos Free Packages é legível
- **Ficheiros de cache legíveis:** `free_cache.json` (pesquisa de Free Packages) e `appdetails_cache.json` (preços, jogos base) agora são guardados como uma lista organizada: recuada, um item por linha, em vez de uma linha sem fim. Pode abri-los em qualquer editor de texto e deslizar para baixo. Ficheiros existentes ficam legíveis na próxima vez que forem guardados (qualquer pesquisa ou *🔄 Recarregar*). O programa lê os dois formatos.
- **Tests:** 3 testes novos (`test_readable_json.py`), 465 no total.

## [0.9.4] – 2026-12-19

### Adicionado – Tentar de novo proezas protegidas, recarga real dos Free Packages, destaque
- **Tentar protegidas de novo:** os separadores de Proezas têm um botão novo *🔁 Tentar protegidas de novo (n)*, como *Tentar ignorados de novo* em Free Packages. Manda cada título de *Verificado – protegido* de volta para *Abertos*, e a próxima ronda de Proezas verifica-o de novo com a lista atual do Steam. Proezas que o Steam marca como protegidas (só servidor) continuam impossíveis de desbloquear por qualquer ferramenta – tentar de novo ajuda quando um jogo foi atualizado ou algo falhou antes.
- **🔄 Recarregar começa mesmo do zero:** uma pequena janela pergunta o que apagar: cache de pesquisa (lista, total, número de proezas), cache de detalhes da app (preços, jogos base), ignorados automáticos (custa dinheiro, falta o jogo base, sem pacote grátis …) e, se quiser, os seus próprios ignorados. A escolha é lembrada. Títulos já adicionados sempre ficam. Os contadores começam em 0 e crescem de novo enquanto toda a Loja é percorrida. *⚡ Carregar TUDO*, ao contrário, mantém tudo e só continua de onde a última pesquisa parou.
- **O destaque desaparece:** um clique fora de uma lista (acima, num botão, noutra lista) ou numa parte vazia da lista agora remove a linha destacada. Escolher um item do menu do clique direito mantém-na.
- **Erros de atualização voltam a aparecer:** se o download de uma atualização falhar, a janela mostra a mensagem de erro em vez de bloquear em silêncio.
- **Tests:** 12 testes novos (`test_retry_protected_reload.py`), 462 no total.

## [0.9.3] – 2026-12-19

### Corrigido – Free Packages: jogos base gratuitos, jogos pagos, botão Tentar de novo
- **Primeiro o jogo base gratuito:** quando um DLC precisa de um jogo base que é gratuito (grátis para jogar ou brinde a -100 %), o programa adiciona primeiro o jogo base e depois o DLC, em vez de saltar o DLC para sempre. Alguns grátis para jogar (ex.: *Simutrans*) só podem ser adicionados no cliente Steam – aí o DLC avisa, e clique direito › *Adicionar jogo base no Steam (cliente)* abre a janela de instalação do Steam (feche-a, o jogo fica na biblioteca).
- **Saltados voltam sozinhos:** DLCs que esperam um jogo base voltam para *Abertos* assim que tiver o jogo base.
- **Jogos pagos já não são tentados:** a pesquisa "grátis" do Steam também lista jogos em fim de semana grátis ou teste (ex.: *Battlefield 6* por 17,49 €). Agora são saltados como *Custa dinheiro* antes mesmo de procurar uma licença.
- **Botão Tentar de novo corrigido:** *Tentar saltados de novo ▾* abre um menu: todos os pacotes saltados (exceto os já os seus e os saltados à mão) ou um tipo de motivo, cada um com a contagem. Antes só recuperava os "recusados" e parecia não fazer nada. "Custa dinheiro" é verificado de novo após uma semana.
- **Tests:** 13 testes novos (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Corrigido – DLC e mods sem o jogo base
- **Jogo base detetado corretamente:** mods da comunidade (ex.: *Turok 2: Rok Match*) agora também são verificados – os dados da loja Steam não informam jogo base para eles, por isso o programa lê-o na página da loja. Quando o serviço app-details do Steam está ocupado (cerca de 200 consultas a cada 5 minutos), a página da loja é consultada no lugar: um DLC já não escapa.
- **Um HTTP 500 vazio não é mais um "possível cooldown":** o Steam recusa um DLC sem jogo base com um HTTP 500 vazio. O programa verifica a loja de imediato; se faltar o jogo base, o pacote é saltado de vez (*needs the base game … – Steam refused the claim*) e não conta para a suspeita de cooldown. Se o Steam enviar uma frase própria, ela é mostrada palavra por palavra.
- **Saltado continua saltado:** pacotes guardados como saltados já não reaparecem no topo do separador *Abertos* com uma antiga etiqueta *Erro* depois de *Tentar de novo todos os recusados*. Resgatar um único pacote manualmente usa as mesmas verificações.
- **Tests:** 13 testes novos (`test_dlc_base_game.py`), 437 no total.

## [0.9.1] – 2026-12-19

### Adicionado – Iniciar com o PC e continuar após reiniciar
- **Início automático:** *Definições › Iniciar com o PC* cria uma entrada de início de sessão para esta edição (registo do Windows *Run*, pasta autostart do Linux, LaunchAgent do macOS; sem direitos de administrador). Opções: *depois continuar o idle* (ligado) espera o Steam correr mais uma folga (60 s, ajustável) e reinicia Tempo de jogo e/ou Proezas se estavam a correr antes do reinício; *minimizado* (ligado). O botão Parar apaga o lembrete (`resume.json`, partilhado pelas duas edições); fechar a janela não, por isso uma queda de energia ou um reinício do Windows Update não encerra mais uma sessão longa.
- **Tests:** 13 testes novos (`test_autostart.py`), 424 no total.

## [0.9.0] – 2026-12-19

### Docs – Wiki completo
- **12 páginas de wiki em 17 idiomas:** instalação, primeiros passos, tempo de jogo, proezas, Free Packages, ferramentas extras, controlo pelo telemóvel, referência de definições (cada definição com a sua predefinição), dados e privacidade, perguntas frequentes e solução de problemas, guia do programador.
- **Sempre atual:** cada mudança num recurso ou definição atualiza a wiki no mesmo pull request; um novo teste (`tests/test_wiki.py`) verifica que cada página existe em todos os idiomas e que os links da wiki funcionam.
- **Nada muda no programa em si.**

## [0.8.9] – 2026-12-19

### Corrigido – Free Packages continua após uma queda de internet
- **Sem erros falsos:** quando a internet cai, os pacotes já não são marcados como falha ("store page network error"). O programa percebe que o Steam está inacessível, mostra "📡 Sem internet 0:12:34" e espera.
- **Retoma sozinho:** verifica a cada 10–60 segundos e continua com o mesmo pacote assim que a ligação volta; o registo informa quando ela caiu e quando voltou. Uma queda já não conta como recusa do Steam, por isso não pode simular um cooldown nem saltar pacotes bons.
- **Análise da loja:** uma queda já não gasta as tentativas da análise – ela pausa e continua de onde parou.
- **Tests:** 10 testes novos (`test_offline_resume.py`), 406 no total.

## [0.8.8] – 2026-12-19

### Docs – Wiki retirado por enquanto
- **Chegou demasiado cedo:** o wiki da v0.8.7 saiu por enquanto, para que a v0.8.9 possa vir primeiro. Volta completo na v0.9.0.
- **Nada muda no programa em si.**

## [0.8.7] – 2026-12-19

### Docs – Wiki completo
- **12 páginas de wiki em 17 idiomas:** instalação, primeiros passos, tempo de jogo, proezas, Free Packages, ferramentas extras, controlo pelo telemóvel, referência de definições (cada definição com a sua predefinição), dados e privacidade, perguntas frequentes e solução de problemas, guia do programador.
- **Sempre atual:** cada mudança num recurso ou definição atualiza a wiki no mesmo pull request; um novo teste (`tests/test_wiki.py`) verifica que cada página existe em todos os idiomas e que os links da wiki funcionam.
- **Nada muda no programa em si.**

## [0.8.6] – 2026-12-19

### Documentação – Padrões da comunidade e wiki
- **Ficheiros da comunidade:** novo código de conduta, guia de contribuição, política de segurança (como relatar uma vulnerabilidade em particular), declaração de acessibilidade e página de apoio – todos em 17 idiomas.
- **Modelos do GitHub:** formulários para bugs e pedidos de recursos, um link para relatos de segurança privados e uma checklist de pull request.
- **Wiki:** início, instalação e perguntas frequentes em 17 idiomas; as páginas ficam em `docs/wiki/` e são copiadas automaticamente para o wiki do GitHub a cada push.
- **Nada muda no programa em si.**

## [0.8.5] – 2026-12-19

### Adicionado – Painel de estatísticas
- **Nova página Estatísticas:** títulos, jogados vs. nunca iniciados, tempo total, média e mediana por jogo jogado, um gráfico da distribuição do tempo de jogo e os seus jogos mais jogados. Proezas: desbloqueadas do total, jogos perfeitos, jogos iniciados e progresso médio.
- **Valor da conta como no SteamDB:** valor da biblioteca pelo preço normal, preço atual e menor preço de todos os tempos (chave IsThereAnyDeal), valor dos jogos nunca jogados, o seu preço por hora geral, quantos jogos já arredondam para 0,00 €/h e duas listas: horas mais caras e jogos quase em 0,00 €/h. *Carregar preços* pesquisa preços da loja sem chave de API; preços próprios sempre vencem.
- **Tests:** 6 testes novos (`test_stats_dashboard.py`), 396 no total.

## [0.8.4] – 2026-12-19

### Segurança – Atualizações e controlo pelo telemóvel mais seguros
- **Atualizações verificadas:** o atualizador integrado só transfere do GitHub via HTTPS, verifica o checksum SHA-256 que o GitHub publica para cada ficheiro e recusa um ficheiro que não bate, antes de o Setup iniciar com direitos de administrador. Os downloads vão para uma pasta temporária nova e privada, e um nome de ficheiro já não consegue apontar para fora dela.
- **Controlo pelo telemóvel:** respostas de erro já não trazem o texto interno do erro (podia revelar nomes de pastas do PC), e a lista de tentativas com código errado é limitada para que muitos endereços não encham a memória.
- **Análise de código verificada:** os 118 alertas do code scanning do GitHub (CodeQL) foram revistos. São alarmes falsos: os caminhos "não controlados" vêm das suas próprias definições, variáveis de ambiente, testes e scripts de build, e os programas sempre são iniciados sem shell. O único ponto que valia reforçar foi corrigido: o local da AppImage no Linux só é aceite se apontar de facto para um ficheiro `.AppImage`.
- **Tests:** 6 testes novos para a transferência de atualizações (soma de verificação errada, servidores alheios, redirecionamentos, nomes de ficheiro inseguros).

## [0.8.3] – 2026-12-19

### Adicionado – Meta de idle "preço por hora"
- **Nova meta por jogo:** em vez de um tempo-alvo fixo, cada jogo pode correr até o seu preço por hora atingir uma meta (Definições › Meta). Predefinição 0,00 €: o jogo corre até preço ÷ horas arredondar para 0,00 € (abaixo de 0,005 €), ex.: 0,49 € → 98 h, 1,79 € → 358 h. Um limite máximo opcional impede que jogos caros precisem de milhares de horas. Jogos grátis e sem preço ficam de fora.
- **Quatro fontes de preço:** preço normal do Steam (predefinição), preço atual com promoção, menor preço do Steam de todos os tempos (IsThereAnyDeal, exige a sua própria chave grátis; sem ela vale o preço normal) ou só os seus preços. Os preços da loja vêm sem chave de API e ficam um dia em cache em `prices_cache.json`.
- **Preços próprios:** clique direito num jogo › *Indicar o meu preço* ou importar um CSV (`AppID;preço` ou `nome;preço`). Um preço próprio sempre vence e fica em `own_prices.json`, partilhado pelas duas apps. A visão geral mostra a meta de cada jogo (ex.: 12,3 / 98).
- **Tests:** 8 testes novos (`test_price_target.py`), 384 no total.

## [0.8.2] – 2026-12-19

### Segurança – Certificados de bibliotecas comprovadas
- **Sem encriptação própria:** a chave e o certificado do controlo remoto pelo telemóvel agora são criados pelo pacote `cryptography` (OpenSSL) em vez dos nossos próprios cálculos de curva.
- **Nada muda para si:** os mesmos ficheiros, telemóveis emparelhados continuam a funcionar, a impressão digital só muda quando um novo certificado já estava previsto.
- **Executar pelo código-fonte:** `start.bat` / `start.sh` instalam `cryptography` sozinhos se faltar; sem ele, o controlo remoto funciona sem encriptação e avisa no registo.
- **Tests:** testes do certificado reescritos (verificados com o OpenSSL), 376 no total.

## [0.8.1] – 2026-12-19

### Alterado – Estimativa de tempo mais inteligente (ETA)
- **Free Packages em etapas:** a estimativa divide a lista aberta em resgates esperados e saltos rápidos (aprendidos das suas execuções) e começa pelo limite real do Steam de cerca de 30 licenças a cada 90 minutos (≈ 20 por hora) em vez da configuração do contador da app. Depois usa a sua velocidade medida; dias recentes contam mais.
- **Ritmo diário:** o programa aprende em quais horas ele realmente corre. O horário de término agora é uma data real do calendário em vez de "se o PC nunca dormir".
- **Explicado ao passar o rato:** aponte para um cartão de ETA para ver cada etapa: pacotes abertos, resgates e saltos esperados, velocidade medida, tempo puro, o seu ritmo e uma faixa realista.
- **Tempo de jogo e proezas:** enquanto o Free Packages corre, o cartão também mostra o tempo incluindo os jogos que ainda vão chegar. As proezas aprendem o tempo de arranque e os segundos por proeza (um minúsculo modelo linear – um neurónio artificial).
- **Ficheiro de aprendizado partilhado:** os dois programas leem e gravam o mesmo `eta_stats.json` (versão 2) e mantêm os dados um do outro.
- **Tests:** 5 testes novos, 376 no total.

## [0.8.0] – 2026-12-19

### Adicionado – Organização opcional da biblioteca, limpeza de licenças grátis mais esperta
- **Organizar coleções (opcional):** um novo botão nas Definições cria coleções extras do Steam pelas regras que marcar: género principal da loja, tempo de jogo (nunca / menos de 1 h / 1–10 h / mais de 10 h), instalado neste PC, licenças grátis / apps e 100 % das proezas. Por predefinição nada acontece. As suas próprias coleções e ordenações nunca são tocadas: a app só grava e remove coleções que ela própria criou (marcadas por um prefixo). O Steam precisa de estar fechado, cada gravação faz um backup antes e *Restaurar backup* devolve-o.
- **A limpeza de licenças grátis sabe o que há num pacote:** novas colunas *Tipo* (jogo, demo, DLC, software, outro) e *Proezas*, lidas da loja Steam e guardadas por 30 dias, mais um filtro por tipo, ex.: só *Demo*.
- **Jogos com proezas ficam protegidos:** *Proteger jogos com proezas* vem ligado. Essas licenças aparecem em cinza, não podem ser marcadas e ficam de fora da remoção: jogos grátis com proezas ficam, demos podem sair.
- **Tests:** 12 testes novos (`test_collections_tidy.py, test_license_cleanup.py`), 371 no total.

## [0.7.9] – 2026-12-19

### Corrigido – Horas dos jogos em execução mostradas demasiado altas
- **Horas dos jogos em execução:** enquanto um jogo estava em idle, a visão geral somava todo o tempo de execução ao número do Steam. Mas a biblioteca é recarregada a cada poucos minutos e o número do Steam já contém parte da sessão – ela era contada duas vezes. Um jogo mostrava, por ex., 30,8 / 26 h quando na verdade tinha 25,9 h, e parecia que a paragem na meta não funcionava. A paragem sempre esteve certa (cada jogo corre só até à meta + 6 min). Agora a lista mostra *horas no início + tempo corrido* (o número do Steam só vence se for maior).
- **Tests:** 3 testes novos (`test_live_hours.py`), 348 no total.

## [0.7.8] – 2026-12-19

### Adicionado – Gestor de saves
- **Saves:** um novo botão nas Definições lista cada jogo com saves do Steam Cloud neste PC (ficheiros, tamanho, última alteração). Faça backup dos jogos escolhidos ou de todos como ficheiros ZIP numa pasta à sua escolha, mantenha os N mais recentes por jogo e restaure qualquer backup. Para levar a outro PC, copie a pasta, escolha-a lá e restaure. As duas apps usam o mesmo formato ZIP.
- **Restauração segura:** antes de cada restauração os ficheiros atuais são guardados primeiro (essas cópias de segurança nunca são apagadas), ficheiros que não estão no backup ficam onde estão, caminhos inseguros num ZIP são recusados e a app avisa se o Steam ainda estiver aberto.
- **Corrigido:** o botão *Abrir* ao lado da pasta de dados mostrava desde a v0.7.6 o texto do botão de espaço em disco.
- **Tests:** 12 testes novos (`test_savegames.py`), 345 no total.

## [0.7.7] – 2026-12-19

### Segurança – Controlo remoto pelo telemóvel encriptado
- **HTTPS com certificado próprio do PC:** o controlo remoto pelo telemóvel agora é encriptado (TLS). O programa cria o próprio certificado na primeira execução; os dois programas o partilham (`remote_tls_cert.pem` ao lado de `config.json`).
- **Pinning:** o Código QR traz a impressão digital do certificado. A app só aceita esse certificado, por isso ninguém no mesmo Wi-Fi consegue espionar ou se passar pelo seu PC. *Definições → Controlo remoto pelo telemóvel* mostra a impressão digital.
- **Novo certificado – pode escolher:** *nunca*, *a cada início* (predefinição) ou *a cada X dias/semanas*. Telemóveis emparelhados adotam o novo sozinhos, protegidos por um segredo do QR – sem novo digitalização.
- **Navegador:** o controlo web avisa uma vez por certificado (autoassinado); é esperado. A encriptação pode ser desligada.
- **Tests:** 11 testes novos, 344 no total.

## [0.7.6] – 2026-12-19

### Adicionado – Espaço em disco e instalações
- **Espaço e instalações:** um novo botão nas Definições abre uma janela com cada pasta de biblioteca do Steam (espaço livre e barra de ocupação), cada jogo instalado por tamanho com a data da última vez jogado, e os botões *Abrir pasta* e *Desinstalar no Steam* (quem desinstala é o Steam).
- **Restos:** cache de shaders e ficheiros do Workshop de jogos que já não estão instalados, além de downloads abandonados e pastas temporárias, com o tamanho. Os restos marcados vão só para a Reciclagem (Windows, macOS, Linux) – nunca apagados de vez e nunca uma pasta de jogo.
- **Tests:** 7 testes novos (`test_storage.py`), 333 no total.

## [0.7.5] – 2026-12-19

### Adicionado – Lista de desejos e alarme de ofertas
- **Lista de desejos:** um novo botão *Lista de desejos …* no separador Free Packages mostra a sua lista de desejos do Steam com os preços de hoje, os descontos e quando cada oferta termina – maior desconto primeiro. Clique duplo abre a página da loja.
- **Alarme de ofertas:** defina um desconto mínimo (predefinição 50 %) e/ou um preço limite e de quanto em quanto tempo verificar (horas, 0 = desligado). Novas ofertas vão para o registo uma vez por preço; quando uma oferta acaba o jogo é esquecido, para a próxima ser avisada de novo (`wishlist_alerts.json`). Funciona sem o início de sessão do Free Packages – a lista precisa de ser pública ou uma chave Web API informada.
- **Tests:** 8 testes novos (`test_wishlist.py`), 326 no total.

## [0.7.4] – 2026-12-19

### Adicionado – Resgatar muitas chaves Steam de uma vez
- **Resgatar chaves:** um novo botão *Resgatar chaves …* no separador Free Packages abre uma janela. Cole qualquer texto (e-mail, página de bundle, lista) – a app encontra cada chave Steam e as resgata uma após a outra na sua conta, com alguns segundos de intervalo, usando o início de sessão do Free Packages.
- Cada chave mostra o seu resultado (resgatada, já possuída, inválida, já usada, falta o jogo base, bloqueada por região …). Ao atingir o limite por hora do Steam a app para e o resto fica *a aguardar*. O histórico `keys_redeemed.json` guarda as chaves só abreviadas (`ABCDE-*****-*****`).
- **Tests:** 8 testes novos (`test_key_redeem.py`), 318 no total.

## [0.7.3] – 2026-12-19

### Adicionado – A steamclient64.dll do próprio Steam
- **A biblioteca do próprio Steam:** além do `steam_api64.dll` de um jogo, a app agora pode falar com o Steam pelo `steamclient64.dll` do próprio cliente Steam (como o Steam Achievement Manager). Sempre combina com a sua versão do Steam e não precisa de nenhum jogo instalado.
- *Automático* (predefinição) continua a usar o `steam_api64.dll` de um jogo e só muda para a biblioteca do Steam quando não encontra nenhum. *Sempre o do Steam* (Definições) usa-a todas as vezes.
- **Tests:** 8 testes novos (`test_steamclient.py`), 310 no total.

## [0.7.2] – 2026-12-19

### Adicionado – Pausa quando o próprio utilizador joga
- **Pausa quando o próprio utilizador joga:** a cada 10 segundos a app verifica quais apps do Steam estão a correr (registo do Windows, registry.vdf no Linux). Se corre um jogo que a app não iniciou, Tempo de jogo, Proezas e o farm de cartas pausam – os jogos param e os interrompidos voltam ao início da fila com o tempo já corrido.
- Cerca de 20 segundos depois de si fechar o jogo, tudo continua sozinho. Ferramentas que sempre correm (Wallpaper Engine, SteamVR, redistribuíveis, runtimes do Linux) não contam; adicione mais AppIDs em *Não conta como jogar*. Ligado por predefinição, pode ser desligado nas definições.
- **Tests:** 8 testes novos (`test_play_detect.py`), 302 no total.

## [0.7.1] – 2026-12-19

### Adicionado – Farmar cartas colecionáveis
- **Farmar cartas colecionáveis:** um novo botão *Cartas colecionáveis* na visão Tempo de jogo lê a sua página de medalhas no steamcommunity.com (com o início de sessão do separador Free Packages) e lista cada jogo que ainda tem cartas a receber, primeiro os que têm menos.
- *Iniciar farm* corre até N desses jogos ao mesmo tempo (predefinição 4), lê a página de medalhas de novo a cada poucos minutos (predefinição 20), para os jogos sem cartas restantes e inicia os próximos até não sobrar nenhuma. Jogos excluídos ficam de fora; o farm divide o limite de 32 jogos do Steam com os outros modos.
- **Tests:** 10 testes novos (`test_card_farming.py`), 294 no total.

## [0.7.0] – 2026-12-19

### Adicionado – Limpar licenças gratuitas
- **Limpar licenças gratuitas:** um novo botão *Limpar licenças gratuitas …* no separador Free Packages lista as licenças gratuitas da sua conta Steam que o Steam deixa remover – a mesma lista de Steam › Conta › Licenças – com pesquisa e o filtro *só as resgatadas por esta app*.
- Marque linhas, confirme, e elas são removidas uma a uma com uma pequena pausa. Nada é removido sozinho. Pacotes removidos não são resgatados de novo pelo Free Packages nem pelo vigia; recuperar um só funciona enquanto ele ainda for grátis.
- **Tests:** 6 testes novos (`test_license_cleanup.py`), 289 no total.

## [0.6.9] – 2026-12-19

### Adicionado – Vigia de jogos grátis por tempo limitado
- **Vigia:** uma nova linha no separador Free Packages pergunta à Steam Store a cada poucas horas (pode escolher de quanto em quanto, 0 = desligado) quais jogos pagos estão com 100 % de desconto agora – grátis para sempre – e resgata os novos sozinho enquanto a app está aberta. Jogos grátis para jogar ficam de fora.
- Ele respeita o seu limite de ativações, salta o que já tem, já resgatou ou saltou, e só informa o que encontrou se o resgate automático estiver desligado ou não estiver ligado. *Verificar agora* executa de imediato; a linha mostra a próxima e a última verificação. Desligado por predefinição; as duas apps partilham o ficheiro free_watch.json.
- **Tests:** 7 testes novos (`test_free_watch.py`), 283 no total.

## [0.6.8] – 2026-12-19

### Adicionado – Desbloqueio natural de proezas
- **Desbloquear naturalmente:** um novo botão nas definições desbloqueia primeiro as proezas mais comuns – ordenadas por quantos jogadores no mundo as têm – para que o seu perfil se preencha como o de um jogador de verdade, e não na ordem interna do jogo.
- **Pausas aleatórias:** ao lado de *Intervalo* agora há um campo *até*. Se for maior que o intervalo, cada pausa entre duas proezas tem uma duração aleatória entre os dois (ex.: 5–30 minutos). A pré-visualização e a confirmação mostram isso. Ambos ficam desligados por predefinição; o comportamento antigo continua igual.
- **Tests:** 4 testes novos (`test_natural_unlock.py`), 276 no total.

## [0.6.7] – 2026-12-19

### Adicionado – Visão de proezas por jogo (desbloquear ou bloquear proezas específicas)
- **Clique direito num jogo → Mostrar proezas:** uma janela lista todas as proezas desse jogo com estado, descrição, a data em que desbloqueou e quantos jogadores no mundo a têm. Com pesquisa e filtro *Todas / Desbloqueadas / Bloqueadas*. Os textos vêm no idioma do seu cliente Steam.
- **Desbloqueie ou bloqueie de novo exatamente o que selecionar** – com confirmação, guardado no Steam de imediato. Bloquear de novo (como o Steam Achievement Manager) também apaga a data de desbloqueio. Proezas protegidas 🔒 (só o servidor do jogo pode mudá-las) ficam de fora. As execuções automáticas continuam nunca a mexer em proezas sozinhas.
- **Como funciona:** o worker tem dois modos novos, `--list-achievements` e `--unlock` / `--lock` com nomes de proezas; o Steam mostra o jogo em execução por alguns segundos enquanto lê ou guarda.
- **Tests:** 8 testes novos (`test_achievement_view.py`), 272 no total.

## [0.6.6] – 2026-12-19

### Adicionado – Free Packages: só promoções grátis, demos realmente fora
- **Só promoções grátis (−100 %):** um novo filtro deixa de fora jogos que são sempre gratuitos (free to play) e mantém só as promoções gratuitas por tempo limitado, as que guarda para sempre depois de ativar. A app consulta a Steam Store logo antes de ativar (respostas guardadas por uma semana em `appdetails_cache.json`).
- **Demos realmente fora:** com *Demos* desligado, demos que escapam da pesquisa do Steam agora são reconhecidas pelos dados da loja e também ficam de fora. Os dois filtros só escondem pacotes e não guardam nada como saltado; desligar traz tudo de volta.
- **Tests:** 5 testes novos (`test_cost_filter.py`), 264 no total.

## [0.6.4] – 2026-12-19

### Segurança – Cookies de início de sessão do Steam no Gestor de Credenciais do Windows
- **Basta de cookies em texto puro:** no Windows, os dois cookies do Steam para Free Packages (`sessionid`, `steamLoginSecure`) agora ficam no Gestor de Credenciais do Windows (*Painel de Controlo › Gestor de Credenciais › Credenciais do Windows*, entrada `SteamIdleAutomation/FreePackagesCookies`), encriptados com o seu início de sessão do Windows. O `config.json` guarda só campos vazios, por isso uma pasta de dados copiada ou sincronizada já não leva o seu início de sessão do Steam.
- **Movidos automaticamente:** cookies que uma versão antiga deixou no `config.json` são levados para lá no próximo início e apagados do ficheiro. Os dois programas partilham a entrada, basta entrar uma vez. Desligar *Guardar cookies* apaga-a. macOS e Linux mantêm o comportamento antigo por enquanto.
- **Tests:** 7 testes novos (`test_credstore.py`), 259 no total.

## [0.6.3] – 2026-12-19

### Adicionado – Proezas protegidas e proteção de reembolso
- **Proezas protegidas são saltadas:** algumas proezas só podem ser concedidas pelo servidor do próprio jogo (o Steam Achievement Manager chama-as de *protegidas*). A app lê-as da cache local do Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), já não tenta desbloqueá-las e considera um jogo concluído quando só restam protegidas. A lista mostra-as como `🔒 n`.
- **Proteção de reembolso:** o Steam reembolsa um jogo em até 14 dias após a compra se ele foi jogado por menos de 2 horas. Jogos que a app vê pela primeira vez agora ficam intocados até passarem 14 dias ou chegarem a 2 horas, por isso o idle nunca come o seu prazo de reembolso. A app lembra quando viu cada jogo pela primeira vez (`first_seen.json`, partilhado pelos dois programas); no primeiríssimo início cada jogo conta como antigo, por isso nada é retido. Licenças gratuitas não contam, e iniciar um jogo manualmente continua a funcionar. Opção: *Proteção de reembolso* (ligada), dias e horas ajustáveis.
- **Tests:** 8 testes novos (`test_refund_protected.py`), 252 no total.

## [0.6.2] – 2026-12-19

### Adicionado – Free Packages: verificações antes de ativar
- **Jogos possuídos diretamente da sua conta Steam:** uma única consulta ao Steam (`/dynamicstore/userdata`) lista todas as apps e pacotes que possui, além da lista de desejos e da lista de ignorados. O que já tem já não é tentado. Opção: *Posse pela conta Steam* (ligada).
- **Verificação pré-visualização:** antes de ativar, a app pergunta à Steam Store se o pacote é um DLC ou banda sonora cujo jogo base não tem, ou se não há página da loja para a sua conta (bloqueio regional, removido). Esses são saltados de imediato e guardados com o motivo, por isso não gastam nenhuma das ~30 ativações a cada 90 minutos. As respostas ficam guardadas por uma semana (`appdetails_cache.json`). Opção: *Verificação pré-visualização* (ligada).
- **Novos filtros:** *Deixar de fora jogos ignorados* (ligado) e *Só lista de desejos* (desligado). Só escondem pacotes e não guardam nada como saltado; desligar traz tudo de volta.
- **Tests:** 9 testes novos (`test_store_userdata.py`), 244 no total.

## [0.6.1] – 2026-12-19

### Adicionado – versões portáteis para Linux e macOS
- **AppImage para Linux:** cada versão agora traz `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` e `…-linux-arm64-Portable.AppImage` – um ficheiro, `chmod +x`, duplo clique. Nada é instalado; o `.tar.gz` e o `.deb` continuam como antes.
- **ZIP portátil para macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` contém o mesmo `SteamIdleAutomation.app` com assinatura ad hoc do `.dmg`, mais uma nota curta *First Launch*. Descomprima, guarde onde quiser e abra (na primeira vez: clique direito → *Abrir*).
- **Pasta de dados ao lado do AppImage:** um AppImage corre a partir de uma pasta temporária que muda a cada início. O programa agora usa a pasta onde está o ficheiro `.AppImage` como pasta própria, então *Pasta de dados → Ao lado do programa* e uma `libsteam_api.so` colocada ao lado funcionam.
- **Verificado em cada pull request:** uma nova verificação compila e testa o AppImage (x86_64 + ARM64) e o ZIP do macOS. 4 testes novos (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Corrigido – Free Packages: o limite real do Steam e mensagens de erro claras
- **Fim do loop de novo início de sessão:** um HTTP 403 do Steam agora significa *este pacote está bloqueado para a sua conta* (bloqueio regional ou descontinuado), e não *sem sessão iniciada*. Antes, um único pacote assim (ex.: SubID 105502) fazia a app renovar o início de sessão milhares de vezes. Além disso, um travão de emergência para o pipeline após 3 renovações de sessão em 10 minutos.
- **O limite real do Steam:** cerca de 30 licenças gratuitas a cada 90 minutos, não 50 por hora. A app conta as próprias ativações (partilhadas pelos dois programas) e pausa sozinha antes que o Steam recuse. Definições: *Limite do Steam: máx. de ativações* e *por (min)*, 0 = desligado, livremente ajustável. Instalações novas começam com 30 / 90; instalações existentes mantêm 50 / 60 até mudar.
- **Todos os 84 códigos de resultado do Steam:** cada resposta é classificada primeiro pelo número (já possui, limite, falta o jogo base, indisponível, temporário, conta), e a coluna Observação mostra a mensagem do Steam no idioma da app – palavra por palavra quando o Steam envia uma página de erro. Pacotes que exigem um jogo base ou têm bloqueio regional são saltados de imediato em vez de serem tentados de novo.
- **Registo menor:** acima de 10 MB o ficheiro de registo é renomeado para `.1` (no máximo 3 ficheiros antigos são mantidos).
- **Limites do registo à sua escolha (separador Registo):** dividir o registo em qualquer tamanho ou nunca, manter quantas partes antigas quiser (0 = todas, a mais antiga sai primeiro). Um aviso explica que sem dividir nada é apagado automaticamente e só "Limpar ficheiro" liberta espaço. "Limpar ficheiro" agora também apaga as partes antigas; o nível de registo saiu das Definições para o separador Registo.
- **Tests:** 21 testes novos (`test_claim_limits.py`), 231 no total.

## [0.5.9] – 2026-12-18

### Adicionado – uma caixa de pesquisa em cada coluna
- **Pesquisa por coluna:** cada tabela agora tem uma fileira de caixas de pesquisa junto aos cabeçalhos – escreva em *Nome*, *AppID*, *Tempo de jogo*, *Estado* … e só ficam as linhas que combinam. Várias caixas funcionam juntas.
- **Pequena linguagem de pesquisa:** texto normal (maiúsculas e ordem das palavras tanto faz), `!demo` esconde resultados, `>20`, `<5`, `>=`, `<=`, `=` e `5..10` comparam o primeiro número da célula (horas, %, proezas), `a | b` encontra qualquer um. *Esc* limpa uma caixa; caixas ativas ficam destacadas.
- **Onde:** a tabela da biblioteca (⏱ Tempo de jogo / 🏆 Proezas) e a tabela 🎁 Free Packages. Jogos em execução continuam a atualizar com um filtro ativo; a coluna *#* mantém a posição na lista completa.
- **Tests:** 10 testes novos (`test_column_filter.py`), 209 no total.

## [0.5.8] – 2026-12-18

### Adicionado – Setup combinado para Windows
- **Um Setup para os dois programas:** o novo `SteamIdleAutomation-v…-Combo-Setup.exe` instala Python/Tkinter e Flutter/Dart de uma vez. Cada programa mantém nome, pasta, entrada no menu Iniciar, desinstalador e verificação de atualizações próprios – o Setup combinado apenas executa os dois Setups normais um após o outro, em silêncio.
- **Também atualizador:** executado de novo, atualiza os programas já instalados na pasta atual e para o(s) mesmo(s) utilizador(s). A página *Pronto* mostra o que vai acontecer, p. ex. *atualizar 0.5.7 → 0.5.8* ou *nova instalação*.
- **Escolha:** os dois vêm marcados; desmarque o que não quiser. Ícones na área de trabalho e *Iniciar após instalar* são opcionais.
- **Cada Setup também é o atualizador:** os Setups Python/Tkinter e Flutter/Dart agora reconhecem uma instalação existente e só perguntam o necessário – sem páginas de licença, pasta, menu Iniciar ou tarefas. Mantêm a pasta, os atalhos e o modo de instalação, fecham o programa em execução e mostram *Atualização 0.5.7 → 0.5.8* antes de atualizar no mesmo lugar. Definições e progresso permanecem.
- **Verificado em cada pull request:** um teste no Windows cria o Setup combinado com Setups substitutos, executa-o duas vezes (instalação, atualização) e verifica dois programas separados em duas pastas.

## [0.5.7] – 2026-12-18

### Adicionado – Controlo remoto pelo telemóvel
- **Controlo pelo telemóvel:** *Definições → Controlo remoto pelo telemóvel*. Ative, digitalize o Código QR e o navegador do telemóvel mostra a visão geral: progresso, tempo restante, jogos em execução e iniciar/parar para ⏱ Tempo de jogo, 🏆 Proezas e 🎁 Free Packages.
- **Como uma app no ecrã de início:** iPhone *Partilhar → Adicionar ao Ecrã de Início*, Android *Instalar app*. Visual escuro do Steam, inglês e alemão.
- **Listas e jogos individuais:** Tempo de jogo, Proezas e Free Packages com pesquisa e filtros; iniciar ou parar um jogo com um toque; mudar o número de jogos em paralelo; ler o registo.
- **Avisos:** execução iniciada, concluída ou parada, jogo atingiu a meta, pacotes adicionados.
- **Seguro:** desligado por predefinição. Cada pedido exige o código de 8 caracteres; 10 códigos errados bloqueiam o endereço por um minuto; *Novo código* desliga todos os telemóveis. As proezas só começam após confirmação no telemóvel. Fora de casa: Tailscale.
- **Um controlo para os dois programas:** Python/Tkinter e Flutter/Dart servem a mesma página e a mesma API.
- **Pronto para uma app nativa:** API documentada e versionada (`docs/REMOTE_API.md`) com lista de recursos, feed de eventos para notificações push e um formato de QR que uma app pode ler.
- **Tests:** 13 testes novos (`test_remote_server.py`), 191 no total.

## [0.5.6] – 2026-12-18

### Corrigido – Uma lista na ordem de início e separadores para proezas
- **Nenhum jogo escondido no início:** com uma meta de tempo de jogo, só as horas reais do Steam decidem o que está concluído. Jogos em `done.json` de uma execução anterior apareciam abertos, mas eram saltados em silêncio no início (ex.: 30 jogos com 25,x de 26 h).
- **Uma lista, de cima para baixo:** em ⏱ Tempo de jogo, jogos em execução, na fila e abertos dividem uma lista na ordem escolhida. Um jogo em execução já não salta para um bloco no topo; fica onde as suas horas o colocam e sobe em direto.
- **Separadores de proezas:** *Todos / Abertos / Concluídos / Verificados – protegidos / Saltados* acima da tabela, como nos Free Packages. Substituem a janela separada *Mostrar lista*.
- **Free Packages:** o link *Saltados* abre o separador *Saltados* em vez de uma janela separada; *Tentar recusados de novo* fica ao lado dos separadores.
- **Tests:** 178 no total.

## [0.5.5] – 2026-12-18

### Adicionado e corrigido – Ordem do tempo de jogo e paragem fiável na meta
- **Ordem para ⏱ Tempo de jogo:** novo campo *Ordem* acima da tabela: *menos tempo restante primeiro* (predefinição – os jogos mais perto da meta começam primeiro), *mais tempo restante primeiro*, *nome A → Z / Z → A* e *aleatório* (com *Baralhar de novo*). Ordena a tabela e a fila de início da mesma forma e é guardado como `playtime_order`.
- **Jogos em espera na ordem real de início:** a tabela os listava por nome, por isso os próximos jogos pareciam aleatórios. Agora o próximo jogo a iniciar fica sempre no topo.
- **Jogos novos mantêm a ordem:** jogos encontrados pela atualização automática entram na ordem escolhida em vez de irem para o fim.
- **Nunca além da meta:** jogos em espera recebem o tempo de jogo atualizado a cada atualização, por isso um jogo que ganhou tempo noutro lugar não volta a iniciar com o tempo restante antigo e demasiado longo. Jogos que já atingiram a meta são descartados e nunca iniciados.
- **Tests:** 12 testes novos (`test_playtime_order.py`), 175 no total.

## [0.5.4] – 2026-12-18

### Corrigido – toda a biblioteca volta a ser encontrada (mais de 1.500 títulos em vez de ~600)
- **Novo formato da cache do Steam:** clientes recentes do Steam já não guardam a lista local de apps num único ficheiro (`appcache/appinfo.vdf`), mas em 256 ficheiros pequenos (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). A app não conhecia esse formato, não encontrava títulos locais e mostrava apenas o que a Steam Web API retorna (cerca de 600 jogos comprados e jogados). Licenças gratuitas, grátis para jogar nunca jogados, ferramentas e softwares do cliente Steam local estão de volta.
- Clientes Steam antigos com o ficheiro único continuam a funcionar.
- **Tests:** 2 testes novos, 163 no total.

## [0.5.3] – 2026-12-18

### Adicionado – programa próprio com nome, registo e verificação de atualizações
- **Nome claro em todo o lado:** título da janela, *Aplicações e recursos* do Windows, menu Iniciar e atalho da área de trabalho mostram *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Atalhos antigos "(Python)" são substituídos na atualização.
- **Registo próprio:** este ficheiro. O programa Flutter/Dart tem o seu (`CHANGELOG-Flutter.md`).
- **Verificação de atualizações:** ao iniciar, a app procura um release mais novo e mostra só as mudanças deste programa. *Atualizar agora* transfere e inicia o próprio Setup; cópias portáteis abrem a página de download. Definições: *Procurar nova versão ao iniciar* e *Procurar atualizações agora*.
- **Novos nomes de ficheiro:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tests:** 7 testes novos (`test_updater.py`), 161 no total.

## [0.5.2] – 2026-12-16

### Corrigido – pacotes Windows limpos, contagens reais de proezas e número de versão certo
- **Python e Flutter já não se sobrescrevem:** os dois instaladores usavam o mesmo AppId, pasta e nome de atalho; instalar um substituía o outro e o atalho podia abrir a app errada. A edição Python agora tem AppId, pasta e atalho próprios *Steam Idle Automation (Python)*; a edição Flutter instala como *Steam Idle Automation (Flutter)* e remove restos do Python da sua pasta.
- **Nomes de ficheiro claros:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` e `…-Python-Portable.exe`.
- **Contagens de proezas carregam para toda a biblioteca:** a app Flutter consultava o Steam jogo por jogo (cerca de 1.800 pedidos de uma vez); o Steam limitava a maioria e esses jogos ficavam *aberto (?)*. Agora pede 100 jogos por pedido como a app Python, repete pedidos limitados com pausa e reconhece jogos sem proezas (servidores dedicados, ferramentas).
- **Versão certa em todo o lado:** título da janela e barra lateral mostravam *v2.2* / *v2.3* fixos; a versão agora vem de uma única constante.
- **Tests:** 2 testes novos de Flutter (`ach_counts_test.dart`), 43 no total.

## [0.5.0] – 2026-12-15

### Adicionado – App Python: ordem da lista, separadores de estado e blocos clicáveis nos Free Packages
- **Ordem da lista** com as mesmas 8 opções da app Flutter: proezas (mais/menos primeiro), nome A–Z / Z–A, AppID (mais novo/mais antigo primeiro), estado e aleatório. Só reordena o que já foi carregado – sem nova análise da loja.
- **Separadores de estado** acima da tabela Free Packages: *Todos*, *Abertos*, *Adicionados* e *Ignorados*, cada uma com a sua contagem.
- **Blocos clicáveis:** *Resultados* mostra tudo, *Adicionados* vai para os adicionados, *Tempo restante* para os abertos.
- **Ordem de análise da loja separada** (relevância, mais novos, melhores avaliações), guarda como `free_store_sort_by`. Definições antigas são migradas automaticamente, por isso as duas apps entendem `free_sort_by` igual (ordem da lista).
- **Guardar mantém as definições da outra app:** a app Python já não descarta chaves que só a app Flutter conhece ao guardar `config.json`.
- **Tests:** 8 testes novos (`test_free_view.py`), 154 testes de Python no total.

## [0.4.1] – 2026-12-14

### Corrigido
- **Clique vazando para a janela maximizada atrás ao fechar (X) no Windows 10/11 HiDPI e multimonitor (`src/steam_idle/app.py`):**
  - Ativado o **Per-Monitor V2 DPI Awareness** nativo do Windows (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` com alternativa de recurso) antes de criar `tk.Tk()`; o tamanho da janela e a altura das linhas das tabelas são ajustados de forma limpa com `get_ui_scale()`. Isto elimina o erro do Windows 10/11 com ecrãs de DPI diferentes em que um clique no **X** em cima à direita de uma janela maximizada podia atravessá-la e fechar outra janela maximizada por trás (por exemplo, um navegador), e torna a interface nítida em ecrãs 4K/HiDPI.
  - Adicionadas uma proteção contra reentrada (`_closing`) e um `root.destroy()` adiado 50 ms em `on_close()`, para que o Windows termine sempre o ciclo de eventos `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` na nossa janela antes de ela desaparecer.

## [0.4.0] – 2026-12-14

### Adicionado e melhorado
- **Envio em tempo real de Pacotes Grátis para Tempo de jogo e Proezas (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Cada pacote resgatado com sucesso pelos **🎁 Pacotes grátis** — na sequência contínua, num teste que termina a espera mais cedo ou num resgate individual com o clique direito — é agora entregue **de imediato em tempo real (0 ms)** diretamente a `self.games` e às tabelas, contadores e tempos restantes de **⏱ Tempo de jogo** e **🏆 Proezas** (mesmo quando estes estão parados, sem esperar por um recarregamento manual nem pela cache da API Web do Steam).
  - Os agendadores de **⏱ Tempo de jogo** e **🏆 Proezas** em curso recebem o jogo acabado de resgatar diretamente nas suas filas em direto (respeitando a ordem das proezas escolhida); os agendadores parados em **⏸ Espera** acordam sozinhos após um curto intervalo de 2,5 s, para que o cliente Steam local já tenha registado a nova licença antes de `SteamAPI_Init`.
  - `_merge_live_library()` preserva jogos recém-adicionados mesmo com atraso da API Web do Steam, e importações só por SubID agendam reconciliação automática em segundo plano.

## [0.3.9] – 2026-12-14

### Adicionado e melhorado
- **Barra de título escura no Windows 10/11 que continua escura sem foco (`src/steam_idle/app.py`):**
  - Foram aplicados os atributos DWM nativos do Windows (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) à janela principal e a todos os diálogos (`tk.Toplevel`), o que elimina a barra superior branca e brilhante quando a janela perde o foco.
- **Seleção limpa nas listas pendentes, sem realce azul que fica colado (`src/steam_idle/app.py`):**
  - O `selectbackground` / `selectforeground` do `TCombobox` segue agora o tema escuro dos campos, e a seleção de texto é limpa automaticamente após `<<ComboboxSelected>>` em todas as listas pendentes (ordem das proezas, ordenação dos pacotes grátis, definições, nível de depuração, etc.).
- **Iniciar e obter um único item com o clique direito nos 3 modos (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Tempo de jogo:** clique direito em qualquer jogo → **▶ Fazer idle deste jogo agora** (inicia uma execução só com esse jogo ou passa-o para o início de uma fila de tempo de jogo ativa através de `enqueue_games(..., front=True)`).
  - **🏆 Proezas:** clique direito em qualquer jogo → **🏆 Desbloquear agora as proezas deste jogo** (começa de imediato ou passa o jogo para o início de uma fila de proezas ativa).
  - **🎁 Pacotes grátis:** clique direito em qualquer pacote → **➕ Resgatar este pacote agora** (determina o SubID se for preciso, obtém o pacote diretamente em segundo plano, atualiza a tabela em direto e o `claimed_free.json` e acorda o tempo de jogo e as proezas em curso).

## [0.3.8] – 2026-12-14

### Adicionado – Primeira versão estável multiplataforma (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 e ARM64)
- **Suporte completo para macOS Apple Silicon (ARM64) e Linux (x86_64 + ARM64):**
  - **Deteção multiplataforma do Steamworks (`src/steam_idle/steamworks.py`):** localiza e valida automaticamente as bibliotecas nativas do Steamworks adequadas ao sistema operativo e à arquitetura do processador — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (também dentro das árvores `.app` e `.bundle` do Unity) e **Linux** ELF64 (`x86_64` e `aarch64`) `libsteam_api.so`.
  - **Pastas do Steam, configuração e limpeza em todas as plataformas (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Deteta automaticamente o Steam no **macOS** (`~/Library/Application Support/Steam`) e no **Linux** (nativo em `~/.steam/steam`, `~/.local/share/Steam`, além das instalações **Flatpak** e **Snap**).
    - Caminhos de configuração próprios de cada sistema (`~/Library/Application Support/Steam Idle Automation` no macOS, `$XDG_CONFIG_HOME/steam-idle-automation` no Linux, `app_dir()` que reconhece o pacote `.app` do macOS).
    - Deteção do cliente Steam em todas as plataformas (`pgrep`) e **Reiniciar o Steam** de forma ordenada no macOS (`Steam.app`) e no Linux (nativo e Flatpak).
    - Procura alargada do mininavegador no macOS e no Linux (Chromium/Chrome/Edge/Brave/Vivaldi) e limpeza segura de perfis antigos em sistemas POSIX.
  - **Retoques da interface Tkinter no macOS e no Linux (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Clique direito nativo no macOS (`<Button-2>` e `Ctrl+Click`), deslocamento suave com o trackpad no macOS e com a roda do rato no Linux X11 (`<Button-4>`/`<Button-5>`) em todo o lado, tipos de letra adequados ao sistema, ícones de janela PNG (`root.iconphoto`), mensagens `dll_missing` neutras quanto à plataforma e um iniciador executável `start.sh` a partir do código-fonte.
- **Empacotamento automático para várias plataformas e CI em 4 sistemas (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Gerador de ícones feito só com a biblioteca padrão, que produz `assets/icon.ico`, `assets/icon.png` (256×256) e o `assets/icon.icns` da Apple (16–512 px).
  - Cada release compila, testa brevemente e publica agora **8 ficheiros** em 4 executores nativos do GitHub Actions (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` e `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (pacote `.app` com assinatura ad hoc + atalho `Applications` + nota para o primeiro arranque)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (portátil + `install.sh` / `uninstall.sh` / `.desktop`) e `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (portátil + `install.sh` / `uninstall.sh` / `.desktop`) e `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP do código-fonte e pacote GHCR:** `steam-idle-automation-0.3.8.zip` e `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Corrigido
- **Tabela de Proezas e fila de início agora coincidem 1:1 (sem saltos ao iniciar) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Antes, os jogos já gravados em `achievements_done.json` que ainda tinham proezas protegidas pelo servidor ou de DLC por desbloquear (por exemplo `244 / 1001`) apareciam como **`○ open`** no topo da tabela **🏆 Proezas** antes de clicar em Iniciar — e eram depois saltados ao iniciar, o que fazia a lista inteira saltar para jogos totalmente diferentes e voltar atrás ao parar.
  - Esses títulos já tratados têm agora um estado próprio e claro, **`✔ checked (protected)`** (`ROW_CHECKED`), diretamente por baixo dos títulos realmente em aberto. Assim, as linhas em aberto mostradas antes de iniciar correspondem 1:1 a `select_achievement_games()` (exatamente na ordem escolhida) e nunca saltam ao iniciar ou parar, e o cartão **Concluídos** mostra o número exato.
- **Menu de contexto com botão direito na tabela (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - O clique direito em qualquer jogo **`✔ checked (protected)`** / **`✔ done`** em **🏆 Proezas** oferece **↻ Verificar proezas de novo** (retira-o de `achievements_done.json` e coloca-o na fila em direto se as proezas estiverem a correr), além de **🌐 Abrir a página da loja Steam** e **📋 Copiar AppID**.

## [0.3.6] – 2026-12-14

### Adicionados
- **Ordem configurável para a visão geral e desbloqueio de proezas (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Novo seletor **Ordem** logo acima da tabela **🏆 Proezas** (sincronizado em **Definições → Extras**), guardado como `achievements_order` em `config.json`, com **7 modos**:
    - **📈 Progresso (mais perto de 100 %)** *(predefinição)*
    - **🏆 Mais proezas primeiro (maior → menor)**
    - **🏆 Menos proezas primeiro (menor → maior)**
    - **🎯 Mais proezas abertas primeiro**
    - **🔤 Nome (A → Z)** e **🔤 Nome (Z → A)**
    - **🎲 Aleatório** – estável nas atualizações com botão **🔀 Baralhar novamente**
  - **Reordenação da fila em direto e tabela sempre igual:** mudar a ordem (ou clicar em **🔀 Baralhar de novo**) atualiza de imediato a tabela, a pré-visualização da fila e qualquer fila de proezas **em curso** (`Scheduler.reorder_pending`) sem interromper os jogos ativos; os jogos acabados de resgatar ou encontrar entram no lugar certo da ordem escolhida, e as linhas à espera aparecem exatamente pela ordem de execução.

## [0.3.5] – 2026-12-14

### Corrigido
- **Sondas aleatórias e de cooldown que falham retornam imediatamente à posição original (sem linhas verdes presas) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Antes, os testes aleatórios em `run_deep_sanity_probe()` definiam `CLAIM_CLAIMING` (o que fixava o pacote a verde no topo da lista **🎁 Pacotes grátis**) e nunca o repunham quando o teste falhava; por isso, os testes aleatórios recusados acumulavam-se para sempre no topo da lista ao longo das esperas.
  - Agora, sondas aleatórias que falham (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) e sondas de cooldown em segundo plano emitem `waiting` imediatamente, devolvendo cada pacote à sua posição ordenada original (`○ Aguardando`).
  - Eliminada uma condição de corrida entre o processo de trabalho e a interface em `_upsert_free_row(..., update_state=False)`: um `CLAIM_CLAIMING` ainda por desenhar já não pode substituir um estado que o processo já repôs em `"waiting"`, e quaisquer estados `CLAIM_CHECKING` / `CLAIM_CLAIMING` restantes são limpos ao recomeçar após a espera ou ao parar a sequência.
- **Cores de estado mais claras na tabela Free Packages (`src/steam_idle/app.py`):**
  - **Âmbar (`#f0b429`)** indica agora pedidos em andamento (`⏳ Verificando…` / `▶ Adicionando…`), enquanto o **Verde (`#a4d007`)** fica reservado apenas para pacotes **realmente adicionados** (`✔ Adicionado`).

## [0.3.4] – 2026-12-14

### Melhorado
- **Teste aleatório em todo o catálogo contra grupos de 3 ou mais pacotes grátis bloqueados (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Antes de entrar na espera das 50/h após 3 recusas seguidas do Steam (`HTTP 500`), o programa experimenta agora até **2 pacotes aleatórios novos** tirados de **todo** o catálogo restante (em cada tentativa um pacote aleatório totalmente novo, sem nunca repetir os já experimentados).
  - Se um pacote aleatório resultar (`CLAIM_OK`), fica 100 % provado que o Steam **não** está em espera: as 3 falhas seguidas contam de imediato para o limite de 3× do salto automático e a obtenção continua sem uma falsa espera — mesmo que 3, 10 ou mais pacotes com bloqueio regional ou de idade estejam seguidos bem no topo do catálogo (e mesmo que o teste aleatório n.º 1 tenha o azar de apanhar outro bloqueado!).
  - Os testes automáticos durante a espera também escolhem ao acaso em todo o catálogo pendente, para que nenhum grupo no início possa travar a deteção antecipada do fim da espera.
- **Resumo das definições mais limpo no `debug_log.py`:** foi afinada a expressão regular que oculta `sessionid=` / `steamLoginSecure=`, para que marcadores já limpos como `free_sessionid=<set len=24>` não sejam reescritos duas vezes, enquanto todos os dados de acesso verdadeiros continuam ocultos.

## [0.3.3] – 2026-12-14

### Adicionados
- **Menu do clique direito para saltar pacotes grátis à mão (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - O clique direito em qualquer linha de **🎁 Pacotes grátis** seleciona-a de imediato e abre um menu escuro ao estilo do Steam com **⏭ Saltar pacote** (ou **↻ Desfazer salto**, se já estiver saltado), **🌐 Abrir a página da loja Steam** e **📋 Copiar AppID / SubID**.
  - **Funciona em direto até durante uma espera ativa:** uma camada segura entre threads passa os saltos manuais diretamente para qualquer processo de pacotes grátis ou ciclo de testes em curso, e assim um pacote encravado é saltado logo no teste seguinte, sem parar nem reiniciar.
  - **Categoria própria “👤 Saltado manualmente” (`SKIP_CAT_MANUAL`):** guardada em `claimed_free.json`, mostrada corretamente como *Saltado – Saltado manualmente* na tabela principal (mesmo após reiniciar) e listada com a sua própria cor, categoria e filtro no diálogo de detalhes que se abre ao clicar em **`X skipped ↗`** (com **↻ Repetir selecionados** num clique).

## [0.3.2] – 2026-12-14

### Melhorado
- **Barras de deslocamento sempre visíveis, maiores e com mais contraste para catálogos gigantes (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Tamanho mínimo do manípulo de 10 % (`MIN_THUMB_FRACTION = 0.10`):** mesmo com 25 000 a mais de 100 000 linhas em **🎁 Pacotes grátis**, o manípulo continua com um tamanho generoso (~35–45 px de altura) em vez de encolher até uma lasca microscópica de 1–2 px, e percorre a lista inteira de forma linear, da linha n.º 1 até à última.
  - **Aspeto permanente, mais largo (~19 px) e com muito contraste:** manípulo azul-aço (`#5a84ab` com 3 linhas de aderência, que clareia para `#7cc7f4` / `#66c0f4` ao passar por cima ou arrastar) sobre uma calha escura `#12161d` — nunca se confunde com o painel nem se esconde sozinho.
  - **Disposição que não corta nada, em todo o lado:** as barras verticais são colocadas primeiro (`side="right"`) na `VirtualTable`, nas definições, no diálogo dos saltados e nos diálogos das filas, e a barra nativa do `ScrolledText` no separador Registo, que se escondia sozinha, foi substituída pela mesma `ttk.Scrollbar` permanente.

## [0.3.1] – 2026-12-14

### Adicionados
- **Salto automático de pacotes grátis impossíveis de obter ou com bloqueio regional após 3 recusas confirmadas (`src/steam_idle/freepackages.py`):**
  - Se um único pacote grátis falhar **3 vezes** com um erro do Steam (por exemplo `HTTP 500` por restrição regional, limite de idade ou licença defeituosa; configurável em `Auto-skip after failures`, `0 = off` em **Definições → Pacotes grátis**), é saltado automaticamente e guardado em `claimed_free.json`, para deixar de bloquear o início da fila.
  - **100 % seguro durante a espera:** as recusas **só** contam quando uma obtenção posterior na mesma execução resulta (`CLAIM_OK`), o que prova que o Steam não está na espera das 50/h — pacotes válidos recusados em conjunto durante uma espera verdadeira nunca são saltados por engano. As repetições após uma única falha são intercaladas em segurança com pacotes que funcionam, e os testes durante a espera passam à frente dos que já falharam, para que nenhum pacote avariado trave a deteção antecipada do fim da espera.
- **Diálogo de detalhes “Saltados ↗”, clicável, por baixo de “Adicionados” (`src/steam_idle/app.py`):**
  - Um clique em **`X skipped ↗`** logo abaixo do cartão **Adicionados** em **🎁 Pacotes grátis** abre uma vista geral com pesquisa e filtro por categoria que lista **todos** os pacotes saltados com AppID/SubID, categoria (**✖ Recusado (3×)**, **🔒 Requer o jogo base**, **– Sem SubID gratuito**, **● Já na conta**), motivo exato e hora.
  - Inclui **duplo clique / `Enter`** para abrir a página do pacote na loja Steam e os botões **↻ Repetir selecionados** e **↻ Repetir todos os recusados**, cada um num clique.

## [0.3.0] – 2026-12-14

### Adicionados
- **Registo de depuração contínuo e configurável (`src/steam_idle/debug_log.py`):**
  - **Três níveis de registo** à escolha em **Definições → Extras** e diretamente na barra do separador **📜 Registo** (têm efeito imediato e ficam guardados em `config.json`):
    - **Desligado (`off`):** não escreve absolutamente nada no disco (não é criado nenhum ficheiro de registo).
    - **Só o importante (`important`, predefinição):** regista o início e o fim da sessão, as alterações das definições e do armazenamento, os carregamentos da biblioteca, arranques/paragens/modo de espera/resumos, avisos, erros e exceções não tratadas.
    - **Tudo (`all`):** rasto de diagnóstico completo de todos os subsistemas (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` com HTTP da loja/repetições/429/SubID/obtenção/testes de espera, `cleanup`, capturas de exceções `crash`/`tk`).
  - **Um só ficheiro contínuo com linhas em branco entre sessões:** todos os registos são acrescentados seguidos a `steam_idle.log` (nunca é substituído ao reiniciar); cada novo arranque insere **3 linhas em branco** e um cabeçalho de sessão claro (versão, PID, sistema, Python, nível, pasta de dados).
  - **Ocultação automática de segredos:** as chaves da Steam Web API, `sessionid`, `steamLoginSecure` e os tokens do Steam em bruto são sempre removidos (`<REDACTED>`) antes de serem escritos no disco ou mostrados na interface.
  - **Barra melhorada no separador 📜 Registo:** mudança de nível em direto, caixa opcional **Mostrar aqui os detalhes de depuração** (para ver os rastos `[DEBUG/...]` na janela), indicação em direto do caminho e do tamanho do ficheiro e os botões **📄 Abrir ficheiro de registo**, **📂 Abrir pasta**, **🧹 Limpar janela** e **🗑 Esvaziar ficheiro**, cada um num clique.

## [0.2.9] – 2026-12-14

### Corrigido
- **Captura dos cookies de início de sessão do mininavegador no Windows 11 com o Microsoft Edge (`src/steam_idle/steam_login.py`):**
  - No Windows 11, o relançador da camada de compatibilidade do Edge criava um processo filho (`--edge-skip-compat-layer-relaunch`) e terminava o PID inicial ao fim de ~0,3 s. Por isso, `capture_steam_login()` comunicava “cancelled” enquanto a janela de início de sessão continuava aberta, e os cookies nunca eram captados depois de iniciar sessão.
  - Agora são passados `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` e `--no-service-autorun`; o programa verifica se o mininavegador está vivo através do CDP (`/json/list` e WebSocket) em vez de confiar no PID do iniciador, fecha a instância isolada de forma ordenada com o `Browser.close` do CDP (sem deixar processos órfãos e com os cookies bem gravados), remove qualquer bloqueio antigo do `steam_login_profile` antes do arranque e abre a página inicial normal da loja Steam em vez de `/account/licenses/` antes de se fechar sozinho.

## [0.2.8] – 2026-12-14

### Adicionados
- **Mininavegador integrado de início de sessão Steam e renovação automática de 24 h (`src/steam_idle/steam_login.py`):**
  - **Botão de um clique `🌐 Steam Login`** em **🎁 Free Packages** e **Definições** – basta de copiar `sessionid` e `steamLoginSecure` manualmente no F12!
  - Abre um mininavegador limpo (Edge/Chrome/Brave) diretamente em `store.steampowered.com/login/` com perfil isolado (`steam_login_profile`), captura e valida os dois cookies automaticamente e fecha sozinho.
  - **Renovação noturna automática dos cookies de 24 horas:** se assinalar uma vez a caixa *“Lembrar-me”* do Steam no Mininavegador, os pacotes grátis renovam sozinhos e em silêncio, em segundo plano (`--headless=new`), os tokens `steamLoginSecure` de 24 horas expirados e continuam a correr 24 horas por dia sem interrupção. Inclui um botão **✖ Apagar perfil de início de sessão** nas Definições, para terminar sessão de forma limpa a qualquer momento.

## [0.2.7] – 2026-12-14

### Adicionados
- **Destaque de linha ao clicar e duplo clique para abrir a página do Steam (`VirtualTable`):**
  - Clicar em qualquer linha em **🎁 Free Packages**, **⏱ Tempo de jogo** ou **🏆 Proezas** destaca a linha inteira (`#2e5c8a`) acompanhando o item ao deslizar ou reordenar.
  - Duplo clique (ou `Enter`) abre diretamente a página da Steam Store (`/app/<appid>/` ou `/sub/<subid>/`).

### Corrigido
- **Falha `UnicodeEncodeError: 'charmap'` dos processos no `.exe` empacotado (`entry.py` e `worker.py`):** é imposto UTF-8 com `errors="replace"` em `stdout`/`stderr`, `say()` tem uma saída UTF-8 de reserva e o arranque com `--worker` está protegido, para que nomes de proezas com letras não latinas ou emojis nunca mais façam aparecer uma janela de erro do PyInstaller.
- **Cobertura de 100 % do catálogo dos pacotes grátis (`29,082 / 29,082` em vez de `20,704 / 29,082`):** nas análises completas por relevância ou por mais proezas, a paginação usa agora a ordem determinística `Released_DESC` da Valve (acabam os ~15–35 % de duplicados entre páginas causados pelo índice de relevância instável do Steam); as caches antigas incompletas são completadas automaticamente e todos os números de proezas guardados mantêm-se.
- **Sessão do Steam expirada durante a noite já não bloqueia nada, e `sessionid` renova-se sozinho:** antes de parar com `CLAIM_AUTH_ERROR`, `claim_free_license` verifica agora `verify_session()` mais uma vez, para renovar cookies `sessionid` trocados ou excluir falhas passageiras; se os cookies expirarem mesmo durante a noite (limite do Steam de ~24 h), os pacotes grátis mostram um aviso na linha de estado em vez de congelar a interface com uma janela, enquanto o tempo de jogo e as proezas continuam a correr.

## [0.2.6] – 2026-12-14

### Corrigido
- **A análise de Free Packages já não para após alguns milhares de itens (`src/steam_idle/freepackages.py`):**
  - **Retomada automática após `HTTP 429` com contagem decrescente:** Guarda a cache imediatamente, ajusta o ritmo adaptativamente (`0,4 s` base), aguarda o limite do Steam (`15 s → 30 s → 60 s …`) com contagem decrescente em direto e continua até 100 %.
  - **Recuperação de falhas de rede passageiras, `IncompleteRead` e páginas vazias a meio do catálogo:** apanha agora `http.client.HTTPException` (por exemplo `IncompleteRead`), repete automaticamente respostas `5xx`, fora de tempo ou com JSON cortado, repete páginas vazias recebidas a meio do catálogo em vez de dar a análise por concluída demasiado cedo, e apanha qualquer exceção inesperada, para que as análises nunca terminem em silêncio.

## [0.2.5] – 2026-12-14

### Adicionados
- **Atualização automática (ao iniciar e em execução) + Modo Standby / Pausa para novos jogos:**
  - **Biblioteca atualizada ao iniciar:** Clicar em **▶ Iniciar** em **⏱ Tempo de jogo** ou **🏆 Proezas** sempre recarrega a sua biblioteca Steam (incluindo o progresso de proezas).
  - **Atualização periódica em direto (`auto_refresh_minutes`, predefinição `3 min`, `0 = desativado`):** Enquanto ativo ou em standby, atualiza a biblioteca em segundo plano e enfileira novos jogos automaticamente.
  - **Despertar imediato pelo Free Packages:** Quando **🎁 Free Packages** adiciona novos jogos, uma atualização automática desperta **🏆 Proezas** e **⏱ Tempo de jogo** de imediato.
  - **Modo Standby / Pausa (`watch_for_new_games`, ativo por predefinição):** Ao concluir todos os jogos abertos, permanece em **⏸ Standby** (selo âmbar + contagem decrescente) a aguardar novos jogos até clicar em **■ Parar**. **Recarregar** agora também funciona em direto.

## [0.2.4] – 2026-12-14

### Adicionados
- **Tabelas virtualizadas completas (`src/steam_idle/virtual_table.py`) – TODOS os pacotes deslizáveis a 60 FPS:**
  - **🎁 Pacotes grátis:** acabou por completo o antigo limite de 450 linhas mostradas (limites `active`/`pending`/`done`). Todos os pacotes carregados e importados (10 000 a mais de 66 000) estão agora na lista deslizável – ativos → todos os que estão em aberto/à espera → todos os adicionados/saltados → todos os que já tem – com uma nova coluna de posição **`#`** e indicação em direto do intervalo visível (`Rows 1–18 of 66,122`).
  - **⏱ Tempo de jogo e 🏆 Proezas:** A tabela geral da biblioteca agora também usa `VirtualTable`, mantendo fluidez com mais de 10.000 jogos.
  - **Cache de propriedade local:** Consultas a `packageinfo.vdf` são armazenadas em cache por 30 s para que o streaming em tempo real de mais de 66.000 pacotes nunca bloqueie a interface.

## [0.2.3] – 2026-12-14

### Adicionados
- **ETA adaptativa nos 3 modos (`eta.py` + `eta_stats.json`):**
  - **⏱ Tempo de jogo:** mostra a duração restante e a data/hora prevista para o fim (`Today HH:MM`, `Tomorrow HH:MM`, dia da semana ou data), antes de iniciar e em direto durante a execução, tendo em conta a reserva partilhada de 32 vagas e o tempo extra medido dos processos (ou `∞` no modo infinito).
  - **🏆 Proezas:** Usa proezas abertas, atraso configurado e tempo real aprendido por jogo (`aprox.` → `a aprender` → `precisa`).
  - **🎁 Pacotes grátis:** cartão próprio **Tempo restante (todos em aberto)** com uma primeira estimativa logo no início, proteção contra picos nos primeiros 90 segundos da janela de 50/h e um ritmo aprendido (Bayes empírico) ao longo de horas e de vários dias, guardado em `Documents\Steam Idle Automation\eta_stats.json` (após 2 dias ou mais, a estimativa corresponde ao seu ritmo real a longo prazo, mesmo após reinícios), além de um **tempo restante da análise** em direto durante `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Adicionados
- **Reserva partilhada de 32 vagas do Steam (`SteamSlotPool`) e iniciar/parar totalmente independentes:**
  - **⏱ Tempo de jogo**, **🏆 Proezas** e **🎁 Pacotes grátis** podem agora ser iniciados e parados de forma totalmente independente – parar um deixa de parar os outros, e o tempo de jogo e as proezas podem correr ao mesmo tempo, a partilhar o limite rígido de 32 processos da Valve sem colisões de AppID.
  - **Aviso dos 32 vagas** em direto nas definições e no indicador do cabeçalho sempre que a ocupação conjunta chega a `32 / 32` (por exemplo `31 Playtime + 1 Achievements`): qualquer outro jogo verdadeiro iniciado no Steam não contará tempo de jogo.
- **Horas ilimitadas por passagem (`hours_per_game = 0`) e modo infinito:**
  - Com **Máx. de horas por passagem** em `0`, o limite por passagem fica desligado e só conta o **tempo de jogo pretendido** (cada jogo corre seguido até ao objetivo + 6 min).
  - Com **Máx. de horas por passagem** e **tempo de jogo pretendido** ambos em `0`, o idle não tem fim (`∞`) até parar, acompanhado de um aviso claro nas definições de que os jogos não mudam automaticamente.
- **Carregar TODOS os pacotes grátis em tempo real + cache permanente em disco (`Documents\\Steam Idle Automation\\free_cache.json`):**
  - Carrega **todos** os pacotes grátis correspondentes (sem limite de 250!) em páginas de 100, obtém as proezas em direto, reordena a tabela em direto por ordem decrescente à medida que chegam títulos com mais proezas, enche-se de imediato a partir da cache ao reiniciar ou ao mudar de filtro e permite pausar e continuar (`⚡ Load ALL` / `🔄 Rescan`).
  - A obtenção corre agora sem parar (`free_batch_size = 0` por predefinição), diretamente a partir do catálogo ordenado em direto enquanto chegam novas páginas, e em vez de `Batch x/50` há uma barra de progresso global sobre todos os pacotes correspondentes.

### Alterado
- **Removida a antiga caixa «Desbloquear proezas» de Definições → Extras.**

## [0.2.1] – 2026-12-13

### Adicionados
- **Teste automático da espera (`free_cooldown_probe_enabled`, por predefinição a cada 60 s):**
  - Configurável em **Definições → 🎁 Pacotes grátis – Sequência automática e espera**: durante a espera móvel de 50/hora da Valve, experimenta a cada N segundos (60 s por predefinição) o primeiro pacote recusado. Se as vagas ficarem livres mais cedo (por exemplo, por ter adicionado pacotes antes no navegador ou no SteamDB), a obtenção continua de imediato em vez de esperar 61 minutos completos.
- **Recomeço sem perdas desde o início após a espera (`probe_cooldown_ready` e `rejected_items`):**
  - Cada pacote recusado durante a espera ou logo antes dela (quer por limite explícito, quer por recusas HTTP 500 seguidas) é conservado e experimentado de novo a partir do índice 0, por ordem decrescente de proezas, assim que a espera termina – nenhum jogo fica para trás.

### Alterado
- **🎁 Pacotes grátis passou para a Visão geral como 3.ª vista (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Navegação principal mais limpa (`Overview`, `Settings`, `Log`) e uma vista geral dos pacotes grátis elegante e compacta com secção de pesquisa e filtros, que deixa o máximo de espaço para a tabela em direto de 6 colunas.
- **As definições da sessão web e da sequência automática passaram para as Definições:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, o armazenamento dos cookies, os limites de lote, espera e intervalo, o intervalo dos testes automáticos e as etapas da sequência estão agora arrumados em **Definições**, à distância de um clique em **⚙ Sessão e sequência**.

## [0.2.0] – 2026-12-13

### Adicionados
- **Vista geral detalhada em direto no separador 🎁 Pacotes grátis:**
  - Tabela completa de 6 colunas com cores (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`) que se atualiza em direto no próprio lugar (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`), com barra de progresso do lote e uma faixa bem visível com a contagem decrescente da espera.
- **🏆 Ordenação com mais proezas primeiro (`achievements_desc`, predefinição nos filtros rápidos de proezas):**
  - Obtém em ~2 s o número total exato de proezas dos pacotes grátis que ainda não estão na conta (`IPlayerService/GetTopAchievementsForGames/v1` em lotes de 100 com chave da API, ou `GetGlobalAchievementPercentagesForApp/v2` público em paralelo sem chave) e ordena os candidatos de forma estritamente decrescente, para que os jogos com mais proezas sejam obtidos primeiro.
- **Botão ✔ Testar sessão e verificação automática ao arrancar (`verify_session`):** confirma os seus cookies `sessionid` + `steamLoginSecure` junto de `store.steampowered.com/account/licenses/`, mostra o nome da conta com sessão iniciada e renova `g_sessionID` automaticamente.

### Corrigido
- **Sessão com CookieJar (corrige o ciclo de redirecionamentos 302 que fazia saltar todas as páginas da loja):** `SteamWebSession` usa agora um verdadeiro `http.cookiejar.CookieJar`; assim, os redirecionamentos `Set-Cookie` do Steam resultam, e cada página de um jogo grátis na loja com sessão iniciada dá o seu `AddFreeLicense(subid)` exato.
- **Deteção fiável da espera das 50/hora do Steam:** reconhece como espera HTTP 429, o JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, mensagens de limite em inglês e alemão e 3 recusas seguidas (por exemplo HTTP 500) – e nunca enterra para sempre em `claimed_free.json` os itens bloqueados pelo limite ou com erro.

## [0.1.9] – 2026-12-13

### Adicionados
- **Separador 🎁 Pacotes grátis e sequência automática (corre sempre em segundo plano – nunca faz pausa como um separador do navegador):**
  - **Pesquisa detalhada de pacotes grátis na loja Steam com filtros:**
    - Filtros rápidos num clique: **📦 TODOS os pacotes** (~66 mil+), **🎮 Todos sem demos** (~29 mil+), **🏆 Sem demos + proezas** (~10 mil+) e **🎯 Jogos + proezas** (~7,6 mil+).
    - Caixas de seleção detalhadas por tipo (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), filtros por característica (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), pesquisa opcional por palavra, ordenação (`Relevance`, `Newest first`, `Best rated`) e tabela de pré-visualização em direto.
  - **Importação do SteamDB / de SubIDs:** cole SubIDs ou o script de `https://steamdb.info/freepackages/` – os SubIDs são extraídos sem restos e os pacotes que já estão na conta são saltados diretamente através de `appcache/packageinfo.vdf` (<10 ms).
  - **Obtenção com `AddFreeLicense` que respeita os limites:** cumpre o limite da Valve de 50 pacotes grátis/hora, com tamanho de lote (45 por predefinição), espera (61 min por predefinição) e intervalo entre pedidos configuráveis, tratamento de HTTP 429 e memória em `claimed_free.json`.
  - **Sequência automática do princípio ao fim:** encadeia **1. Adicionar pacotes grátis → 2. Recarregar a biblioteca → 3. Desbloquear proezas → 4. Fazer idle do tempo de jogo** com um **ciclo contínuo** opcional que aguarda em segundo plano a espera horária e apanha automaticamente o lote seguinte.
  - **Sessão web do Steam com a privacidade em primeiro lugar:** por predefinição, `sessionid` e `steamLoginSecure` ficam só na RAM (nunca são registados e nunca são escritos em `config.json`, a não ser que o utilizador ative expressamente *Guardar cookies*).

## [0.1.8] – 2026-12-13

### Adicionados
- **Limpeza automática dos restos do Steam (`cleanup_steam_leftovers`, ligada por predefinição):**
  - Quando um processo termina um jogo **não instalado** (sem `appmanifest_<appid>.acf` em nenhuma biblioteca do Steam), a app remove automaticamente a pasta vazia `steamapps/shadercache/<appid>` (0 ficheiros) e a chave órfã do registo `HKCU\\Software\\Valve\\Steam\\Apps\\<appid>` criadas pelo Steam – os jogos realmente instalados e as caches com conteúdo nunca são tocados.
- **Botões de manutenção do Steam num clique, nas Definições:**
  - **🧹 Limpar agora os restos do Steam** remove as pastas vazias da cache de shaders e as chaves de registo órfãs que já se tinham acumulado em todas as bibliotecas do Steam.
  - **🔄 Reiniciar o Steam** reinicia o cliente Steam de forma ordenada (`steam.exe -shutdown` → novo arranque sem terminar sessão) para eliminar de imediato a mania do Steam de mostrar jogos como “instalados” na memória.
- Dica clara na interface (no painel, nas definições e no registo após uma execução): os jogos não instalados que aparecem por uns tempos como “instalados” no Steam ocupam 0 bytes no disco e voltam ao normal assim que o Steam é reiniciado.

### Alterado
- Os workers já não definem `SteamOverlayGameId`, evitando o hook desnecessário do Steam Overlay.

## [0.1.7] – 2026-12-13

### Adicionados
- **Chave de API e SteamID64 opcionais (funciona imediatamente sem configuração):**
  - Sem chave da Steam Web API, a app deteta automaticamente a conta ativa em `config/loginusers.vdf` (ou `userdata/`), carrega toda a biblioteca do cliente Steam local e lê proezas em cache de `appcache/stats/*.bin` em <1 s.
  - Com chave de API preenchida, o **modo híbrido** (Web API + cache local) continua ativo para horas na nuvem em todos os dispositivos e contagem completa de proezas.
- Indicação em direto do **modo ativo** e diálogo comparativo **ℹ️ Prós e contras** em **Definições → Conta Steam (opcional)**, além de uma tabela comparativa detalhada no `README.md`.

### Alterado
- A primeira execução sem chave de API já não força o separador Definições – a biblioteca local carrega imediatamente.

## [0.1.6] – 2026-12-13

### Adicionados
- Configuração separada **Jogos ao mesmo tempo (1–32)** para o modo de proezas (`achievements_max_parallel`, predefinição: **1**), totalmente independente do limite de tempo de jogo.
- A pré-visualização em direto do ritmo, o diálogo de confirmação e o cartão **A correr agora** (`0 / 1` na vista das proezas, `0 / 30` na do tempo de jogo) refletem agora o limite próprio de jogos simultâneos das proezas.

## [0.1.5] – 2026-12-13

### Corrigido
- Clicar em **Iniciar** na vista **🏆 Proezas** inicia agora diretamente o modo de proezas (em vez de voltar ao tempo de jogo), e o texto do botão adapta-se sozinho (**▶ Iniciar (Tempo de jogo)** / **▶ Iniciar (Proezas)**).
- Adicionada pré-visualização em direto em **Definições → Ritmo de proezas** para deixar claro de imediato `Máx. por jogo (0 = todas)` e `Intervalo (seg.)`.
- O modo de tempo de jogo com proezas ativadas agora salta jogos sem proezas abertas e proezas protegidas pelo servidor já não impedem a conclusão.

## [0.1.4] – 2026-12-13

### Adicionados
- **Vista geral das proezas** completa ao lado da do tempo de jogo, com mudança direta no separador Visão geral (**⏱ Tempo de jogo** | **🏆 Proezas**):
  - Mostra todos os títulos da sua biblioteca – primeiro os jogos em curso, depois os que têm proezas por desbloquear (os mais perto dos 100 % primeiro), os terminados (100 %), os que não têm proezas, os excluídos e os filtrados – com `unlocked / total`, barra de progresso por jogo e estado.
  - Barra de progresso global das proezas em todos os jogos contados com proezas, que mostra tanto os jogos terminados como o total de proezas `unlocked / total`.
  - Carregamento automático em segundo plano do número de proezas de toda a sua biblioteca através da API por lotes do Steam (`IPlayerService/GetTopAchievementsForGames/v1/`), além da atualização em direto da tabela e do progresso a cada proeza desbloqueada.
- **Mostrar lista** adapta-se agora à vista ativa (mostra a fila do tempo de jogo ou os jogos com proezas por desbloquear e quantas faltam).

### Alterado
- **🏆 Só proezas** salta automaticamente jogos já em 100% (e jogos com 0 proezas) sem abrir workers desnecessários e alterna para **🏆 Proezas**.

## [0.1.3] – 2026-12-13

### Adicionados
- Ritmo configurável para proezas (tanto em **Só proezas** quanto ao acumular horas):
  - **Máx. por jogo** (`--achievements-max`, `0 = todas`): limita quantas proezas são desbloqueadas por jogo por execução; jogos com proezas restantes não são marcados como concluídos em `achievements_done.json`.
  - **Intervalo (seg.)** (`--achievements-delay`, `0 = imediato`): aguarda os segundos definidos entre cada proeza e chama `StoreStats()` a cada desbloqueio para gerar horários distintos, respondendo imediatamente ao botão Parar.
- **Pasta de dados** partilhada, à escolha nas Definições (predefinição: `Documents\Steam Idle Automation` – partilhada entre o instalador, o `.exe` portátil e o código-fonte), com mudança entre **Documentos (partilhada)**, **Ao lado do programa (portátil)**, **AppData** e **Pasta personalizada…** e os botões **Procurar…** e **Abrir**. Os ficheiros `config.json` / `done.json` / `achievements_done.json` existentes são importados automaticamente no primeiro arranque, sem apagar os originais.

### Alterado
- O separador Definições agora possui deslocamento para manter Guardar e Redefinir sempre acessíveis em ecrãs menores ou com alto DPI.

## [0.1.2] – 2026-12-13

### Corrigido
- As proezas agora funcionam também com cópias de `steam_api64.dll` do SDK 1.35–1.49 que não exportam `SteamAPI_SteamUserStats_v011` nem `SteamUserStats()`: o wrapper agora obtém `ISteamUserStats` via `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` usando a versão ABI exata detetada nos exports da DLL.
- `load_stats()` agora aguarda o recebimento do estado real de proezas do utilizador no Steam (não apenas a contagem), tenta `StoreStats()` mais uma vez se necessário e ignora DLLs muito antigas sem API plana na pesquisa automática.

## [0.1.1] – 2026-12-13

### Corrigido
- O fluxo de release do Windows agora executa o teste rápido dos executáveis via `python packaging/build.py --smoke-test` (`subprocess.run`) em vez do PowerShell, garantindo o envio fiável do `.exe` portátil e do `Setup.exe` para o GitHub Releases.

## [0.1.0] – 2026-12-13

### Adicionados
- Leitor local da cache do cliente Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` e `userdata/<id>/config/localconfig.vdf`): encontra licenças gratuitas, jogos não jogados ou com poucos minutos e apps/ferramentas que a Steam Web API omite, com tempo de jogo local real e dados de proezas.
- Executáveis Windows prontos para uso – sem precisar de instalar Python:
  - **Portátil (Portable)** (`SteamIdleAutomation-v0.1.0-portable.exe`): um único `.exe` independente que guarda definições, progresso e registo na mesma pasta.
  - **Instalador (Installer)** (`SteamIdleAutomation-v0.1.0-setup.exe`): instalador Inno Setup com atalho no Menu Iniciar, atalho opcional na área de trabalho, desinstalador e dados guardados em `%APPDATA%\Steam Idle Automation`.
- Descoberta automática de `steam_api64.dll` nos seus jogos instalados do Steam (a preferir uma DLL moderna de 64 bits com apoio a proezas; uma DLL copiada manualmente ao lado do programa continua a ter prioridade).
- Ícone da aplicação (`assets/icon.ico`), script de build local (`packaging/build.py`) e builds automáticos de Windows no GitHub Actions.

### Alterado
- Os executáveis empacotados iniciam os workers em segundo plano com `--worker` em vez de `python -m steam_idle.worker`.
- O resumo da biblioteca no registo agora conta todas as apps e ferramentas encontrados localmente, não apenas os instalados.

## [0.0.9] – 2026-12-13

### Adicionados
- Mais fontes: licenças gratuitas (`include_free_sub`), títulos ainda não revistos pela Valve, todas as apps/ferramentas/programas instalados em qualquer pasta de biblioteca do Steam e os seus próprios AppIDs.
- Filtros na visão geral: Jogos, Grátis, Apps e ferramentas, AppIDs próprios, além de uma pesquisa por nome. Só correm os títulos que passam pelos filtros.
- Botão 🔄 Recarregar; a biblioteca carrega automaticamente ao abrir a janela.

### Alterado
- A visão geral sempre mostra a biblioteca inteira: tipo, horas (jogadas / alvo), progresso em percentagem e estado (a correr, a aguardar, aberto, concluído, excluído, filtrado) de cada título. Os títulos em execução aparecem primeiro.
- A barra de progresso geral agora abrange a biblioteca inteira (títulos excluídos e filtrados não contam).

### Corrigido
- Uma mensagem de erro ao carregar a biblioteca podia derrubar a janela em vez de ser mostrada.

## [0.0.8] – 2026-12-13

### Adicionados
- Botão “🏆 Só proezas”: desbloqueia todas as proezas de cada jogo que as tenha, sem acumular tempo de jogo. Cada jogo fica aberto só alguns segundos, até ao número definido ao mesmo tempo. A lista de exclusão continua a valer; jogos sem proezas são saltados.
- Ficheiro de progresso próprio `achievements_done.json`; a lista de concluídos mostra as proezas desbloqueadas por jogo e o registo o total da ronda.
- Opção do worker `--achievements-only`.

## [0.0.7] – 2026-12-13

### Alterado
- “Saltar acima de” agora é o **tempo de jogo alvo**: cada jogo corre só até passar um pouco do alvo (+6 minutos de margem), ex.: 12,5 h jogadas e alvo 13 h → corre 0,6 h. “Horas por jogo” agora é o limite de uma ronda.
- A fila começa pelos jogos mais próximos do alvo. A lista mostra quanto tempo cada jogo vai correr, e a estimativa do tempo restante usa a duração de cada jogo.
- Um jogo interrompido pelo limite não é marcado como concluído e continua na próxima ronda.

## [0.0.6] – 2026-12-13

### Adicionados
- Visão geral em direto: tabela dos jogos em execução com estado, tempo decorrido, tempo restante e barra de progresso; cartões para em execução, a aguardar, concluídos e tempo restante total; barra de progresso geral; listas “A seguir” e “Concluídos nesta ronda”.
- Design escuro moderno com separadores (Visão geral, Definições, Registo).

### Alterado
- As definições estão agrupadas e explicadas; o campo AppID de teste está claramente marcado como apenas para o botão Teste, e a visão geral explica que Iniciar carrega toda a biblioteca automaticamente.

## [0.0.5] – 2026-12-13

### Adicionados
- Interface gráfica (`start.bat`): campos para chave de API (oculta), SteamID64, horas por jogo, jogos simultâneos, limite de horas, lista de exclusão, proezas e idioma; botões Testar, Mostrar lista, Iniciar, Parar e Redefinir lista de concluídos; registo em direto e linha de estado.
- Carregamento da biblioteca via `IPlayerService/GetOwnedGames`, incluindo jogos grátis para jogar jogados, com mensagens claras para chave errada ou perfil privado.
- Fila com até 32 jogos simultâneos, saltando jogos concluídos, excluídos e muito jogados; progresso guardado em `done.json`, definições em `config.json`.
- Duração total estimada na visualização da lista.
- Encerramento correto de todos os jogos ao parar e ao fechar a janela.
- Ficheiros de registo `steam_idle.log` (interface) e `test_worker.log` (script de teste).

## [0.0.4] – 2026-12-13

### Adicionados
- Processo em segundo plano `steam_idle.worker`: regista-se no Steam com o AppID de um jogo via `steam_api64.dll` (ctypes), corre por um tempo definido e encerra corretamente.
- Apoio a várias versões do SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 e o acesso antigo; `RequestCurrentStats` opcional).
- Desbloqueio opcional de todas as proezas (`--achievements`, desativado por predefinição).
- Paragem por ficheiro de paragem, monitorização do processo pai ou Ctrl+C.
- `test_worker.bat`: teste com clique duplo usando o AppID 480 (Spacewar) por 2 minutos.
- Testes automatizados com bibliotecas Steam simuladas e um fluxo de testes.

## [0.0.3] – 2026-12-13

### Corrigido
- O fluxo de lançamento transfere agora o código com git diretamente, porque `actions/checkout` não suporta repositórios SHA-256.

## [0.0.2] – 2026-12-13

### Adicionados
- Estrutura do projeto: README, licença MIT, `.gitignore`, registo de alterações.
- Fluxo automático de lançamento e pacote (GitHub Actions).
- Guia de instalação e roteiro.
- Traduções do README e do registo de alterações para 16 idiomas (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Adicionados
- Primeiro commit: o repositório com o README.
