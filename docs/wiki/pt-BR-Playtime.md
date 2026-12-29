# Tempo de jogo ⏱

## O tempo de jogo é montado com blocos, na própria página (3.1.7)

Um plano é feito de blocos que rodam um depois do outro. Cada bloco diz quais jogos, por quanto tempo e em que ordem.

- **Quais jogos?** Todos os jogos / Jogos pagos / Jogos gratuitos
- **Por quanto tempo?** Fixo: até cada jogo ter … horas / Ao acaso: cada jogo com suas horas, de … a … / Cada jogo … horas, tenha o que tiver / Até o preço por hora ficar baixo / Preço por hora, fixo para jogos sem preço / O tempo para zerar o jogo / Só alguns minutos, para nenhum ficar “nunca jogado” / Até eu parar
- **E depois?** Próximo bloco só quando todos terminarem / O próximo bloco já usa as vagas livres

- **Blocos em vez de uma longa lista de configurações:** o que roda, por quanto tempo e em que ordem agora se escolhe na própria página Tempo de jogo. Um plano é feito de blocos que rodam um depois do outro, por exemplo: primeiro os jogos pagos até 36 a 384 horas, depois todos os gratuitos até 10 horas. Você pode guardar vários planos e alternar entre eles.
- **Horas ao acaso que parecem reais:** cada jogo recebe a própria meta entre dois números que você escolhe, de 1 minuto a 1 milhão de horas. Quem sorteia é uma pequena rede neural que aprendeu com tempos de jogo reais: a maioria dos jogos fica perto do valor menor e poucos viram favoritos. Ela também conhece o tempo de jogo habitual de 4.623 jogos. Está tudo dentro do programa, nada é perguntado na internet.
- **Nova ordem:** maior progresso primeiro, em porcentagem da meta.
- **Suas configurações se mudam sozinhas:** a primeira inicialização as transforma em um plano que faz o mesmo que antes. O arquivo antigo fica ao lado como `config.before-plans.json`. Cada conta Steam tem os próprios dados.
- **Android e iPhone:** os mesmos blocos abrem na página Tempo de jogo do aplicativo.

## Ocultar jogos avulsos em todas as listas (3.2.2)

- **Fora de vista:** clique em um jogo com o botão direito e escolha “Ocultar jogo”. Ele some das listas e, por alguns segundos, um clique o traz de volta. Uma linha abaixo da lista diz quantos jogos estão ocultos e abre uma página para ocultar ou mostrar vários de uma vez.
- **Ele continua rodando:** um jogo oculto ainda acumula horas e ainda conta nos totais. Essa é a diferença para a lista de exclusão, que para um jogo mas continua mostrando.
- **Você escolhe:** ocultar só em alguns lugares (tempo de jogo e conquistas; estatísticas, relatórios e ferramentas; jogos salvos, capturas de tela e Oficina; celular, voz e IA), mostrar um jogo oculto enquanto ele roda, deixar os jogos ocultos totalmente em paz ou tirá-los dos totais. Cada conta Steam tem os próprios jogos ocultos.
- **Android e iPhone:** toque em um jogo e depois em “Ocultar jogo”. A página *Listas* mostra quantos estão ocultos e traz de volta um ou todos.

## Como funciona

Para cada jogo, o programa abre um pequeno processo invisível. Ele diz à Steam «sou o jogo 12345» pela própria biblioteca da Steam – a Steam mostra o jogo *em execução* e conta tempo de jogo. O jogo real nunca é aberto, nada é baixado, o jogo nem precisa estar instalado.

Como um casaco numa cadeira de café: o lugar conta como ocupado mesmo sem ninguém comendo.

## Quais jogos rodam?

A fila contém toda a sua biblioteca – jogos comprados, licenças grátis, apps/ferramentas instalados e AppIDs adicionados à mão – **menos**:

- jogos que já atingiram o **tempo alvo**,
- jogos da **lista de exclusão** (anti-cheat/multijogador por padrão),
- jogos que ainda podem ser **reembolsados** (proteção de reembolso, veja abaixo),
- jogos pulados com clique direito.

- **Abas acima da lista de tempo de jogo:** *Todos*, *Abertos*, *Concluídos* e *Pulados*, cada uma com o número de jogos, como em Conquistas e Free Packages.
- **Sempre ao vivo:** um jogo que atinge a meta passa sozinho de *Abertos* para *Concluídos*. A ordem escolhida permanece, e tempo de jogo e conquistas lembram cada um a sua própria aba.

## Alvo e limites

| Configuração | Significado |
|---|---|
| Tempo alvo (`skip_above_hours`) | cada jogo roda até ter essas horas (mais ~6 minutos de folga) e para. `0` = sem alvo |
| Horas por jogo (`hours_per_game`) | limite de uma sessão, `0` = nenhum |
| Jogos ao mesmo tempo (`max_parallel`) | 1–32, padrão 30 |
| Ordem (`playtime_order`) | menos horas restantes primeiro (padrão), mais, nome A–Z / Z–A, aleatória |
| Modo de alvo (`target_mode`) | `hours` = um alvo fixo, `price` = por jogo até o **preço por hora** chegar a uma meta (desde 0.8.3) |

**Preço por hora (0.8.3):** um jogo de 0,49 € roda até que 0,49 € ÷ horas arredonde para 0,00 € → 98 h. Um limite superior (`price_max_hours`) evita que jogos caros precisem de milhares de horas. Fontes de preço: preço normal da Steam, preço atual, menor preço histórico (IsThereAnyDeal, chave grátis própria) ou seus próprios preços (clique direito › *Definir meu preço*, ou importar CSV).

**Combinado (1.0.8):** `target_mode` = `combo` roda os jogos com preço até a meta de preço por hora e tudo sem preço (jogos gratuitos, apps, ferramentas) até o tempo de jogo alvo fixo. Com tempo alvo 0, só rodam os jogos com preço.

**Idle pelo tempo necessário para zerar o jogo (1.6.4, `target_mode` = `beat`):** Cada jogo roda até atingir o tempo necessário para zerá-lo: história, história com extras ou 100 %. Uma porcentagem, horas extras e um limite mínimo e máximo fazem o ajuste. Do IGDB, o banco de dados de jogos da Twitch, com a sua própria chave gratuita, ou de você: clique direito em um jogo ou importação de CSV. Os seus tempos sempre vencem. O HowLongToBeat não deixa programas lerem os tempos dele, por isso o menu do clique direito só abre a busca no navegador.

**Troca ao vivo (1.0.8):** os quatro tipos de alvo (tempo fixo, infinito com os dois valores em 0, preço por hora, combinado) podem ser trocados com o Playtime rodando; o programa pergunta antes e só reinicia os jogos em execução cujo tempo restante muda.

## Vagas compartilhadas (tempo de jogo + conquistas) (1.6.6)

O tempo de jogo ocupa todas as vagas. Quando há jogos com novas conquistas esperando, os jogos necessários são pausados, as conquistas são desbloqueadas e a vaga é devolvida. Os dois modos precisam estar em execução.

- **Desativado por padrão, tudo ajustável:** número de vagas, qual jogo cede a vaga (por padrão o mais longe da meta), a partir de quantos jogos esperando, proteção para jogos quase prontos, quando a vaga volta e um limite próprio para desbloqueios lentos. Vários jogos de conquistas ao mesmo tempo pegam emprestadas tantas vagas quanto precisarem. Jogos pausados continuam primeiro (`slot_share*` em `config.json`).
- Se o jogo em espera já está em execução, ele usa a própria vaga.
- Todas as 32 vagas estão ocupadas: um jogo que você iniciar não contará tempo. Diminua o número ou ative a pausa enquanto você joga.

### O jogo certo cede a vaga para as conquistas (2.2.7)

- **Um jogo quase pronto não espera mais:** enquanto o tempo de jogo empresta vagas para as conquistas, agora quem pausa é sempre o jogo mais distante da meta. Depois de um reinício, por exemplo por uma atualização, um jogo com poucos minutos restantes podia ficar esperando enquanto outro com muitas horas pela frente continuava rodando. Agora os dois trocam de lugar, e o jogo pausado continua primeiro assim que houver uma vaga. Jogos iniciados à mão mantêm a vaga.
- **O padrão para todos:** *O mais distante da meta* é o padrão para o jogo que cede a vaga, também em instalações novas. Se você escolheu outro jogo ou outra ordem nas configurações, isso fica como está e nada é trocado.

## Playlists e só jogos pagos (2.0.8)

Uma playlist comporta até 32 jogos favoritos. Um botão os inicia e eles rodam até você parar. A Steam não conta mais de 32 jogos ao mesmo tempo.

- **Playlists:** coloque até 32 jogos favoritos em uma lista com nome, aperte um botão e eles rodam até você parar. Quantas listas quiser; um clique direito em um jogo o adiciona a uma delas.
- **Só jogos pagos:** o tempo de jogo usa então só os jogos que têm preço, no Steam ou informado por você. Jogos grátis, títulos sem preço e jogos emprestados da família ficam de fora.
- **Você decide:** em vez de rodar até você parar, uma lista também pode ir até um número de horas por jogo. Ordem, jogos ao mesmo tempo e lista de exclusão são ajustados em cada lista. Dá para trocar enquanto os jogos rodam.
- **O que roda:** *Biblioteca inteira* / *Só jogos pagos* / *Playlists* → *Editar playlists …* → *Iniciar agora*
- **Por quanto tempo:**
  - até você parar
  - até cada jogo ter X h
  - X h por jogo e parar
  - meta das configurações
- **Rodar também jogos da lista de exclusão:** Cuidado: essa lista contém jogos online com antitrapaça, como Counter-Strike 2. Eles ficam de fora, a menos que você queira diferente.

## Jogos gratuitos e pagos um após o outro, e você escolhe a primeira lista (3.0.3)

- **Duas tabelas, uma acima da outra:** em “O que roda” agora há “Primeiro os gratuitos, depois os pagos” e “Primeiro os pagos, depois os gratuitos”. Cada tipo tem a própria tabela e eles nunca se misturam. A de baixo só começa quando a de cima termina. A ordem escolhida, por exemplo o mais perto da meta primeiro, vale dentro de cada tabela.
- **Só um tipo:** “Só jogos gratuitos” é novo, ao lado de “Só jogos pagos”.
- **Rodar cada jogo por alguns minutos:** nenhum jogo fica como “nunca jogado”. Cada um roda até ter 5 minutos e então vem o próximo. Você define os minutos (1 a 600) em Configurações → Tempo de jogo, e também funciona só para gratuitos ou pagos, ou um tipo após o outro.
- **A lista certa logo de cara:** Configurações → Geral → “Primeira lista de uma tela” decide qual aba fica selecionada ao trocar para tempo de jogo, conquistas ou pacotes grátis. De fábrica é “Todos”; com “Pendentes” você não precisa mais trocar. Cada tela pode ser diferente, e o app do celular acompanha.
- **Suas próprias regras:** escolha para onde vão os jogos sem preço e os emprestados da família, e se a tabela de baixo pode usar as vagas que a de cima deixar livres. A linha entre as tabelas pode ser arrastada.

## O que eu jogo hoje? (2.8.0)

O dado escolhe algo da sua própria biblioteca, para você jogar de vez em quando em vez de só acumular horas. Você decide o que pode sair.

- **O dado decide:** o novo botão da página Tempo de jogo sorteia de um a seis jogos e mostra imagem, horas, duração e análises. Dali você joga ou instala, abre a loja, faz idle ou coloca em uma playlist. “Nunca mais” deixa um jogo de fora para sempre.
- **Só conta jogar de verdade:** o tempo acumulado por este programa é descontado. Um jogo com 100 horas de idle que você nunca viu continua como “nunca jogado de verdade”.
- **Você vicia o dado:** jogos novos, começados ou esquecidos, sozinho ou juntos, gênero, duração, análises, instalado ou não. Em “Avançado” ficam o que sai mais, por quanto tempo uma sugestão não se repete e condições próprias como nas regras de coleções.
- **Bom saber:** as durações precisam da sua própria chave gratuita do IGDB. Jogos sem dados só participam se você quiser. Só dá para descontar sessões registradas por este programa, não as de outras ferramentas.

## Modo autodestruição (2.6.6)

- **A biblioteca inteira de uma vez, de verdade:** *Tempo de jogo → O que roda → Modo autodestruição*, ou o botão vermelho na primeira página do app do celular. Um aviso vermelho-fogo mostra quantos jogos são no seu caso, e “Iniciar” fica bloqueado por pelo menos 120 segundos, no PC e no celular. Quem mede o tempo é o próprio PC.
- **Um registro que sobrevive à queda:** cada linha vai direto para o disco: cada jogo iniciado e, a cada segundo, memória, processador e handles. Depois de uma queda, o app mostra quanto tempo o PC aguentou, quantos jogos rodavam e qual foi o último.
- **A rede de segurança:** antes do início, o app copia configurações, listas e bancos de dados. “Parar tudo” sempre funciona, também pelo celular. O modo nunca inicia nem continua sozinho depois de uma queda, reinício ou atualização, e não desbloqueia conquistas.
- Isto não é uma simulação. Seu tempo de jogo talvez seja salvo, mas o PC pode travar ou cair com uma tela azul. Salve tudo e feche os outros programas ANTES de iniciar. Sabe-se que a Steam conta 32 jogos ao mesmo tempo. Não há prova de que conte mais. Jogos excluídos, emprestados ou ainda reembolsáveis ficam de fora.

### Modo autodestruição: os jogos instalados de verdade, e nenhum celular pode iniciá-lo (3.0.2)

- **Agora também de verdade:** em “Tipo de autodestruição” você escolhe o que inicia: “Toda a biblioteca em idle” (como antes), “Todos os jogos instalados, de verdade” ou “Ambos: instalados de verdade, o resto em idle”. Os jogos reais abrem com janelas, gráficos e som. Ao parar, são fechados, à força se preciso: o progresso não salvo se perde.
- **Nenhum celular pode iniciá-lo, nem um celular admin:** é assim de fábrica. Em vez do aviso vermelho, o celular mostra uma página verde: “Ufa, que sorte! Você não pode iniciar este modo à distância. Seu PC continua vivo.” Só o PC pode permitir, com “Celulares podem iniciar este modo”. Parar sempre funciona.
- **Se você permitir, os dois avisam:** o aviso vermelho no celular continua como era. O PC também o mostra, com o nome do celular, o timer e um botão “Desarmar”.
- "De verdade" significa: a Steam inicia o jogo como se você tivesse clicado em Jogar. Ficam de fora programas, ferramentas, jogos que precisam de atualização e tudo o que as proteções excluem. Jogos que usam outro launcher talvez você precise fechar.

## Você mesmo inicia um 33º jogo (1.9.9)

- **Você mesmo inicia um 33º jogo:** o Steam conta no máximo 32 jogos ao mesmo tempo. Se o idle ocupar todos e você iniciar mais um, agora uma notificação do Windows, o app do celular e o registro avisam, pois o seu próprio jogo pode não receber tempo de jogo.
- **Ceder a vaga (opcional):** se você quiser, o jogo em idle mais distante da meta cede a vaga. Ele mantém as horas e continua assim que você fechar o seu jogo. Qual jogo sai, a partir de quantos jogos, em quanto tempo e com que frequência você é avisado: tudo ajustável.
- O Steam conta no máximo 32 jogos ao mesmo tempo, então o seu próprio jogo pode não receber tempo de jogo. Em jogos de tela cheia o Windows pode reter as mensagens; elas ficam na central de notificações.
- “Pausar enquanto eu mesmo jogo” está ativado: nesse caso todos os jogos em idle pausam de qualquer forma.

### Continuam 32 jogos quando você mesmo inicia um (2.1.7)

- **A vaga se abre sozinha:** se você iniciar um jogo com as 32 vagas ocupadas, o jogo em idle mais distante da meta agora cede a vaga sozinho, normalmente em poucos segundos. O seu jogo e os jogos em idle voltam a somar 32, e a lista mostra isso. Quando você fecha o seu jogo, o jogo em idle continua com as horas dele. Se “Pausar enquanto eu mesmo jogo” estiver ativado, todos os jogos em idle pausam como antes.
- **Suas configurações acompanham:** até agora o programa só avisava, a menos que você tivesse mudado isso. No primeiro início, cada instalação passa uma única vez a ceder a vaga. Se preferir só o aviso, escolha *Apenas avisar* nas configurações; essa escolha então fica.
- **Sem 33 depois de uma atualização:** ao reiniciar para uma atualização, o tempo de jogo dava a outro jogo a vaga de um jogo de conquistas que ainda rodava, e por um tempo rodavam 33. Jogos que continuam durante uma atualização agora mantêm a vaga.

## Jogos da família Steam (1.6.9)

- **Ver de quem é um jogo:** os jogos que a sua família Steam empresta agora aparecem na biblioteca com o dono. Uma tabela mostra quanto cada um possui, compartilha e pega emprestado, e quais jogos seus a família não pode jogar e por quê.
- **O idle de jogos emprestados vem desligado:** um jogo emprestado em execução ocupa uma cópia da família. Depois de ligado, o programa deixa em paz os jogos que outros jogaram nos últimos 14 dias, a menos que haja uma cópia livre. Dias, cópias, jogos ao mesmo tempo e membros excluídos são ajustáveis, e as conquistas têm chave própria (`family_*` em `config.json`).
- **Comportamento alterado:** até agora, jogos emprestados instalados rodavam junto sem ninguém notar. Agora esperam a sua permissão. Iniciar um único jogo à mão sempre funciona.
- **Somente leitura:** o programa não convida nem remove ninguém e não aprova nada. Ele precisa do login do Steam, e o Steam não diz quem está jogando agora. Até agora testado só com respostas simuladas, não com uma família real.
- Conquistas e tempo de jogo contam para a sua conta, não para o dono. Evite jogos multijogador com antitrapaça: um banimento também atinge o dono.
- O que conta são as cópias: se a família tem mais do que outros usaram recentemente, uma está livre e o jogo pode rodar.

## Enquanto roda

- A lista mostra cada jogo com *horas atuais / alvo*, tempo restante e status (rodando, esperando, concluído).
- **Atualização automática** (a cada 3 minutos por padrão): recarrega a biblioteca, jogos novos entram sozinhos.
- **Espera:** quando tudo termina, o programa espera jogos novos em vez de encerrar (`watch_for_new_games`).
- **Pausa enquanto você joga** (0.7.2): se você abrir um jogo de verdade, o idle pausa e depois continua.
- **Jogando em outro dispositivo** (1.5.2): O idle pausa quando um jogo roda no seu Steam Deck, notebook ou segundo PC e continua dois minutos depois de você fechá-lo. Jogos em idle neste programa nunca contam, embora a Steam também os mostre como «jogando».
- **Clique direito** num jogo: iniciar só este, pular, abrir a loja, copiar o AppID, definir um preço próprio.

## Alarme: vigiar o tempo de jogo (1.9.4)

- **Percebe sozinho:** a cada 10 minutos o aplicativo pergunta à Steam pelas horas dela. Ele avisa quando nada é somado por duas horas com jogos em execução, quando alguns jogos ficam sem tempo ou quando a diferença para a Steam passa de 3 horas. O aviso vai para o registro, o PC e o celular, e depois vem o fim do alarme.
- **Quase sem alarmes falsos:** a Steam costuma atualizar com atraso. Por isso só conta o tempo real de execução, são necessárias várias verificações seguidas, uma pausa, um PC suspenso ou a falta de resposta da Steam reiniciam a espera, e o aplicativo aprende o atraso habitual da Steam.
- **Você decide:** todos os limites estão nas configurações, em “Alarme”. É necessária a chave da Steam Web API; jogos emprestados da família não podem ser verificados.

### Alarme: quanto falta, por quê e como resolver (2.8.6)

- **Chega de “algo está errado”:** o alarme informa cada jogo afetado, com as horas no aplicativo, as horas na Steam, a diferença entre elas e o momento desde o qual a Steam não conta mais. Abaixo está a causa provável, por exemplo uma queda de internet com os horários, no PC e no celular.
- **Reparar com um toque:** “Reiniciar o jogo” encerra o jogo, inicia de novo e recupera o tempo que falta. Com “Reparar automaticamente”, o aplicativo faz isso sozinho, no máximo duas vezes por jogo; depois diz o que mais ajuda. As duas coisas podem ser desativadas, e a página mostra o que foi reparado e se a Steam voltou a contar.
- **Alarme mais cedo:** uma atualização do aplicativo não faz mais a espera começar do zero. Em um jogo já encerrado, 30 minutos faltando bastam para um aviso, em vez de três horas. Os dois limites estão nas configurações.

## Queda da internet: continuar e comparar depois (2.5.1)

- **Mantém a calma:** Quando a internet cai, o aplicativo percebe em vez de reclamar. Jogos e conquistas continuam, só o Free Packages espera. Uma vez por minuto (ajustável, 1–60) ele verifica se a internet voltou.
- **Lista de verificação depois:** Quando o PC volta a ficar on-line, o aplicativo compara com a Steam se o tempo de jogo e as conquistas chegaram e recupera o que falta. Ele mede em vez de prometer: a Valve documenta que as conquistas são enviadas depois, mas não diz nada sobre o tempo de jogo.
- **Painel no celular:** Na próxima vez que você abrir o aplicativo do celular, um painel aparece uma única vez: quanto tempo o PC ficou fora, o que continuou e o que chegou. Uma mensagem avisa quando o PC voltou e como a comparação terminou.
- **Alarme falso eliminado:** Durante uma queda, o aplicativo confundia a própria conexão de teste com um jogo iniciado por você (“Spacewar”) e reiniciava outro jogo a cada minuto.

### Marcar as quedas da internet, consultá-las depois e ver todos os endereços IP (2.8.5)

- **Marcou, sumiu:** o aviso de uma queda tem um botão “Marcar como lido”. Depois ele some da visão geral, no PC e em cada celular. Antes ficava lá um dia inteiro.
- **Histórico das quedas:** o PC anota quando a internet caiu, por quanto tempo e se depois tudo chegou ao Steam. PC e celular mostram isso em “Internet e endereços IP”, com a quantidade, o tempo total e a mais longa. Você decide por quanto tempo guardar, se quedas curtas contam e se algo é gravado (*Configurações → Cache*).
- **Qual aparelho tem qual IP:** a mesma página lista os endereços do PC e dos seus celulares: rede doméstica, rede móvel, VPN e o endereço que a internet vê, com o país. Um toque copia. O endereço na internet vem da Cloudflare; dá para desligar.

## Proteção

- **Proteção de reembolso** (0.6.3): jogos comprados há menos de 14 dias **e** jogados menos de 2 horas não são tocados, para você nunca perder o direito ao reembolso.
- **Lista de exclusão:** jogos com anti-cheat nunca são abertos.
- A Steam permite 32 jogos ao mesmo tempo por conta; o programa nunca passa disso.

## Suspensão do PC (2.7.9)

O PC não dorme sozinho enquanto algo estiver rodando. Quando tudo terminar, ele pode ir dormir, se você quiser.

- **Chega de cochilos:** enquanto tempo de jogo, conquistas, pacotes gratuitos ou cartas estiverem rodando, o PC não dorme sozinho. A tela ainda pode apagar e, assim que o trabalho acaba, o PC pode dormir como sempre. Na bateria isso fica desligado.
- **Uma venda também conta (3.2.8):** enquanto seu inventário é colocado à venda no mercado, o PC também não dorme nem desliga.
- **E depois, se quiser, luzes apagadas:** quando tudo terminar, o PC pode suspender, hibernar ou desligar. Desligado por padrão (*Configurações → Suspensão do PC*); depois de uma vez a opção se desliga sozinha, a menos que você queira sempre.
- **Nada se perde:** primeiro ninguém pode tocar no mouse e no teclado por 10 minutos, depois uma janela na frente de tudo conta 2 minutos: cancelar, mais tarde ou agora. Nenhum programa é fechado à força; se algo não foi salvo, o Windows pergunta e o PC continua ligado.
- **Atencioso:** ele espera enquanto você joga, enquanto outro programa mantém o PC acordado (filme, download) e, se quiser, por certos horários. O que você mesmo parou não conta como terminado. “Parar tudo” no celular também cancela.
- **Bom saber:** fechar a tampa ou suspender por conta própria sempre funciona. No Linux, desligar só funciona com GNOME e KDE, porque outros ambientes não perguntam antes aos programas abertos; o macOS não tem hibernação.

## Invisível para os amigos (3.2.9)

- Enquanto os jogos rodam, o Steam mostra você offline para os amigos. Depois, seu status anterior volta. O perfil não muda: as horas e os jogos recentes continuam visíveis lá, conforme suas configurações de privacidade.
- **Oculto antes de o primeiro jogo começar:** primeiro muda o seu status, depois vêm os jogos. Após o último jogo, o status anterior volta, mesmo que o programa tenha travado ou sido fechado no meio.
- **Desligado até você ligar:** *Configurações → Invisível para os amigos*. Você escolhe invisível ou offline, o status depois, para quais modos e entre quais horários. Um status que você mesmo mudar permanece.
- “Como antes” só funciona se o Steam informar seu status ao programa. Se não, nada é escondido e o registro avisa. Um status fixo sempre funciona.
- **Também no Android e no iPhone:** as páginas de tempo de jogo e conquistas mostram se você está oculto, e “Me mostrar agora” ou “Me esconder de novo” muda isso nesta sessão. Todas as configurações também estão no celular.
- Caso contrário, o primeiro jogo espera no máximo 12 segundos e começa mesmo que o Steam não colabore. (*Só iniciar jogos quando eu estiver escondido*)

## Preços pagos (3.3.0)

- Lê o seu próprio histórico de compras no Steam, para o preço por hora contar com o que você realmente pagou. Precisa do login web (sessionid e steamLoginSecure). O programa só lê: não compra nem devolve nada, e a lista fica neste PC.
- **O preço por hora finalmente conta com o seu dinheiro:** escolha “O que realmente paguei (histórico de compras)” como fonte de preços, e a meta e as estatísticas usam o que você pagou na promoção em vez do preço cheio. Se o programa não reconhecer um nome, você diz uma vez qual é o jogo.
- O Steam só mostra o total de um carrinho. O programa divide o valor e marca esses preços como estimativa (≈).
- **Reembolsos à vista:** o Steam aceita um jogo de volta em até 14 dias e com menos de 2 horas jogadas. A lista mostra o último dia, e o programa avisa antes que ele passe ou quando um jogo assim ficou bem mais barato. Quem decide e clica no Steam é você.
- **Também no Android e no iPhone:** a página “Preços pagos” na biblioteca mostra somas, compras e prazos, com busca e filtros. Só celulares de administrador a veem enquanto você não escolher outra coisa no PC, e o celular não guarda nada.

## Quanto o idle custa em eletricidade (3.0.9)

- **Um valor simples em vez de um palpite:** a página de estatísticas no PC e a de tempo de jogo no celular mostram quanto o idle custa hoje, em 7 dias, neste mês, neste ano e no total. As horas já registradas também contam. Muitos jogos ao mesmo tempo continuam sendo um só PC, então a energia dele é contada uma vez só.
- **Uma estimativa, e isso está escrito:** o programa não consegue medir o consumo. Ele começa com valores típicos (60 W, 0,373 € por kWh) e avisa até você informar os seus. Se você mudar um valor, o passado é recalculado.
- **Se o PC fica ligado de qualquer jeito:** aí só contam os poucos watts a mais do idle, sempre ou nos horários e dias que você escolher. Também dá para usar um segundo preço para a tarifa noturna, e há 30 moedas.

## Um só botão para tudo (1.9.7)

- **Parar tudo:** encerra com um clique tudo o que está em execução: jogos, conquistas, Free Packages, cartas colecionáveis, buscas e downloads. O programa continua aberto, e os inícios automáticos ficam suspensos até você iniciar algo.
- **Parar tudo e sair:** encerra tudo de forma limpa, salva e depois fecha o programa de verdade, com tudo o que está em segundo plano. Ao contrário do X, ele nunca vai apenas para perto do relógio.
- **Você escolhe:** o que é parado, se deve perguntar antes, por quanto tempo os inícios automáticos ficam suspensos e quanto tempo os jogos têm para fechar. Os dois botões também estão no menu do ícone perto do relógio.

## 🏆 Caçador de ranking (1.9.5)

- **Tempo de jogo total com contagem regressiva ao vivo:** a página de estatísticas soma offline as horas de toda a sua biblioteca e conta até o segundo quanto falta para a próxima meta: 10.000, 20.000, 50.000 … ou uma a cada 2.000 horas, como você quiser. A contagem só anda enquanto há jogos rodando.
- **Seu ritmo real:** o programa mede quantas horas por dia realmente se acumulam em vez de supor 32 jogos dia e noite. Se a sua meta de tempo de jogo for atingida antes do próximo marco, ele avisa. Também há um título, de “Novato” a “Senhor dos relógios”.
- **Sua posição no Steam Ladder (2.1.2):** com a sua própria chave do Steam Ladder você também vê a sua posição no mundo, na região e no país, e quem vai ultrapassar em seguida e quando. Sem chave, todo o resto funciona do mesmo jeito. A chave vem da sua conta em steamladder.com, é salva criptografada e não vai para nenhum outro lugar. Sozinho, o programa pergunta a cada 10 minutos (ajustável, 3.0.0), mais vezes só com o botão, e ao lado dos números há um link para steamladder.com.
- **Caçador de ranking: cada próxima posição, mesmo bem abaixo do top 100 (2.9.2):** Progresso todo dia: o app guarda sua posição no Steam Ladder a cada consulta. Ao lado de país, região e mundo você vê quantas posições ganhou desde o dia anterior (ou uma semana, um mês, a primeira consulta). As próximas posições: uma tabela mostra as posições logo acima da sua, quantas horas elas custam e quando você chega lá mais ou menos. Passos, número de linhas e comparação podem ser ajustados, até cada posição uma a uma. Números em vez de nomes: o Steam Ladder só informa ao app os nomes dos 100 melhores. As horas das posições abaixo são estimadas no início e seguem sua subida real depois de cerca de um dia. Para que sua posição realmente se mova, o app pede ao Steam Ladder que leia seu perfil de novo antes de consultar, no máximo a cada 4 horas; isso pode ser desligado.
- **Uma pequena festa quando seu tempo total de jogo atinge uma meta, no PC e no celular (3.0.7):** 20.000 horas só acontecem uma vez: quando seu tempo total de jogo atinge uma meta, o PC e o app do celular avisam. Cada meta é comemorada exatamente uma vez, mesmo depois de reiniciar. Se você passou dela até 7 dias antes desta atualização, a festa acontece depois. Ela não atrapalha: um pequeno aviso com o botão “Mostrar imagem”, nada mais. Ele espera enquanto você mesmo joga, e à noite até de manhã. Uma imagem para compartilhar: suas horas, os dias seguidos, a data e o número de jogos, em formato largo, quadrado ou vertical. No PC você salva ou copia, no celular você compartilha. Até lá, ela fica no seu aparelho. Todas as metas alcançadas ficam em Metas alcançadas. Suas metas: 20.000 horas são só o começo. Em Configurações → Caçador de ranking → Festa ao atingir uma meta você digita quantas quiser, também com nome, ou comemora as etapas da contagem regressiva. Confete, horário de silêncio, cores e o conteúdo da imagem também podem ser ajustados.
- **Consultar o Steam Ladder de novo com um toque, no celular e no PC (3.0.0):** Um botão bem ao lado dos números: “Perguntar de novo ao Steam Ladder” fica no celular em Horas totais e na janela do PC abaixo das suas posições. O celular passa o pedido ao PC, a chave fica lá. País, região e mundo de uma vez: a cada 10 minutos o PC carrega os três. Nas próximas posições você alterna entre eles sem uma nova consulta. Horas novas em horários fixos: às 0, 4, 8, 12, 16 e 20 h o app pede ao Steam Ladder que leia seu perfil de novo. Se ele recusar, o app tenta de novo a cada minuto. A primeira vez espera o próximo desses horários. Os dois intervalos podem ser ajustados. O limite à vista: embaixo você vê quantas das 1.000 consultas por hora este app usou e a partir de quando o Steam Ladder pode ler horas novas. O app conta as próprias consultas, porque o Steam Ladder não informa. Depois de “consultas demais” ele faz uma pausa de uma hora.
- **Calculadora para alcançar outros no ranking de tempo de um jogo (3.0.8):** Quando você passa quem: digite as horas de outros jogadores, várias de uma vez se quiser. O app mostra quanto tempo leva e em que dia você fica na frente: se o outro parar, se continuar assim e se jogar 24 horas por dia. Suas próprias horas já estão lá. Um link em vez de digitar: cole o link de um perfil público do Steam, e o PC busca as horas e o ritmo das últimas duas semanas direto no Steam. Para horas digitadas, o app calcula o ritmo assim que você as digitar de novo um dia depois. Ele também diz “nunca”: um jogo conta no máximo 24 horas por dia, então quem o deixa rodando sem parar não pode ser alcançado. O app também avisa quando o seu tempo de jogo alvo pararia o jogo antes disso. Onde fica: clique com o botão direito em um jogo na lista de tempo de jogo → “Alcançar no ranking …”, ou o botão “Calculadora de ultrapassagem” na página de estatísticas. O celular mostra o resultado na página do jogo. O app não lê os rankings de cada jogo no steamladder.com; um link os abre.
- **Caçador de ranking: posições e horas em uma só lista, cartões de números no topo (3.0.1):** Uma lista em vez de duas: as próximas posições e as metas em horas ficam em uma lista ordenada por horas. Cada linha mostra a posição e as horas lado a lado. Em uma meta como 20.000 h você também vê a que posição ela leva (≈ = estimado). Mais fácil de ler até o fim: uma linha sim, outra não é sombreada, e a linha sob o mouse se destaca. Configurações → Caçador de ranking → Sombrear alternadamente a lista de posições e metas oferece linhas, colunas, ambas ou nada. Primeiro o resumo: os cartões com títulos, tempo total, valor da conta e conquistas agora ficam acima do caçador de ranking. Isso pode ser desligado (Mostrar os cartões de números acima do caçador de ranking). Estimativa melhor: uma subida rápida ou lenta não distorce mais as posições perto do top 100, e cada linha usa o ritmo mostrado acima da lista.

### Comparar só jogos pagos, horas ao vivo no iPhone (2.4.9)

- **Dois totais um abaixo do outro:** O caçador de rankings mostra uma tabela com toda a biblioteca e com só os jogos pagos: horas, jogos, o que está rodando, ritmo e a próxima meta. Os dois avançam a cada segundo.
- **Um botão para tudo:** O número grande, a contagem regressiva e a tabela de metas alternam entre *Tudo* e *Só jogos pagos*. Você decide se jogos que não são mais vendidos contam como pagos.
- **(2.7.3) Nova visão do tempo de jogo total: “Conta para a Steam”.** Ela deixa de fora os jogos que a Steam ainda está conhecendo, no PC e nos apps de celular, com contagem regressiva e metas próprias. No celular, toque em uma linha para trocar.
- **(2.7.6) Tempo de jogo total com até 20 casas decimais:** a partir da quarta, ele é dividido em horas, minutos, segundos, milissegundos etc. até o attossegundo. Conta ao vivo, no PC e nos apps do celular.
- **Uma piada honesta:** o Steam só conta minutos, e o programa continua a partir daí. O relógio dele termina nos nanossegundos. Os três níveis abaixo são puro espetáculo, e a configuração diz isso.
- **(2.8.4) Contagem sem blocos:** o tempo até a próxima etapa agora aparece como o tempo de jogo total, em uma linha simples: 3 dias · 21 h · 47 min · 49 s. Toda a área ficou mais compacta.
- **(2.8.4) Duas metas ao mesmo tempo:** ao lado da próxima etapa, uma segunda contagem corre até uma meta distante, 100.000 horas se você não mudar (*Configurações → Caçador de ranking → Segunda meta ao lado, em horas*, 0 = desligado). Em uma janela estreita, uma fica abaixo da outra.
- **(2.8.4) O total em dias:** abaixo do tempo de jogo total aparece “= 730,4 dias no total”. É o mesmo tempo convertido, nada a somar. Se quiser, ele é dividido em dias, horas, minutos e segundos, ou desligado (*Converter abaixo o tempo de jogo total em dias*).
- **App para iPhone:** O total de horas tem duas casas decimais e avança ao vivo, com o mesmo botão para jogos pagos.

## Tempo estimado (ETA)

O programa aprende a velocidade real e quando seu PC costuma ficar ligado. O horário de término é uma data real. Passe o mouse sobre o cartão ETA para ver o cálculo.

**Tempo restante total (todos os modos)** (1.0.7): a faixa no topo da visão geral junta Free Packages, Conquistas e Tempo de jogo. Eles rodam lado a lado, então o total é o momento em que o modo mais lento – o *gargalo* – termina, não a soma. Jogos resgatados são desbloqueados primeiro e idlados depois; Conquistas e Tempo de jogo dividem as 32 vagas da Steam. Sem nada rodando, mostra uma prévia das etapas do Free Packages marcadas.
