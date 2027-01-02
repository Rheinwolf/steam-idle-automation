# Controlo pelo telemóvel 📱

Controlo o programa do PC pelo telemóvel – sem nuvem, sem conta. O telemóvel fala diretamente com o seu PC.

## Duas formas

| | Página no navegador | App de telemóvel |
|---|---|---|
| Instalar | nada – abrir a página, *Adicionar ao ecrã principal* | `.apk` Android / `.ipa` iPhone da versão |
| Vários PCs | não | sim |
| Notificações em segundo plano | limitadas | sim |

## Ligar (PC)

*Definições → Controlo pelo telemóvel* (2.8.9)

**1. Ligar**

Veja e controlo este programa pelo telemóvel. Três passos e pronto.

**2. Onde quer usar o telemóvel?**

- **Só em casa:** O telemóvel e o PC estão no mesmo Wi-Fi. Não há mais nada para configurar.
- **Em casa e fora:** Em casa tudo continua pelo seu Wi-Fi. Fora, entra também a sua própria caixa de correio gratuita da Cloudflare. Emparelha o telemóvel uma única vez e depois ele troca de caminho sozinho.

## Emparelhar (telemóvel)

### Só em casa

1. O telemóvel precisa de estar no mesmo Wi-Fi que este PC.  
2. Abra a app, toque em “Adicionar PC” e digitalize este Código QR. Sem a app: digitalize com a câmara e abra o link no navegador.  
3. Se o Windows perguntar sobre o firewall, clique em “Permitir acesso”.  
Só faz isso uma vez por telemóvel.  

### Em casa e fora

1. Abra a app do telemóvel. Não importa onde está, dados móveis e VPN não atrapalham.  
2. Toque em “Adicionar PC” e digitalize este Código QR.  
Uma vez por telemóvel basta. Depois ele troca de caminho sozinho: o seu Wi-Fi em casa, a sua caixa de correio fora.  
Não mostre o código a mais ninguém, pois ele deixa um telemóvel entrar.  

## Instalar a app

- **Android:** transfira `SteamIdleAutomation-vX.Y.Z-Android.apk`, abra e permita uma vez *Instalar apps desconhecidas*. Atualizações instalam por cima.
- **iPhone:** transfira `…-iOS-unsigned.ipa` e instale com o [Sideloadly](https://sideloadly.io/) e o seu Apple ID gratuito. A Apple deixa essas apps correrem 7 dias; o Sideloadly renova-as enquanto corre no PC.

## O que dá para fazer

Visão geral com progresso e tempo restante; iniciar/parar Tempo de jogo, Proezas e Free Packages; listas com pesquisa; iniciar um jogo só; mudar quantos jogos ao mesmo tempo; ler o registo; receber notificações (alvo atingido, pacotes adicionados, ronda concluída). Proezas só começam após confirmação no telemóvel.

**Alarme offline:** se um PC ficar inacessível por 30 minutos (15–240, ajustável por PC), o telemóvel avisa uma vez, e de novo quando ele voltar.

## Segurança

- **Desligado por predefinição.**
- Cada pedido exige o código; 10 códigos errados bloqueiam o endereço por um minuto. *Novo código* desliga todos os telemóveis.
- **Encriptado (0.7.7):** HTTPS com um certificado que o próprio PC cria. O QR traz a impressão digital, por isso a app só aceita o *seu* PC (pinning) – ninguém no mesmo Wi-Fi consegue escutar. Desde a 0.8.2 o certificado é criado com a biblioteca comprovada `cryptography`/OpenSSL.
- **Novo certificado:** nunca / a cada início (predefinição) / a cada X dias ou semanas. Telemóveis emparelhados o assumem sozinhos.
- O navegador avisa uma vez por certificado (autoassinado) – é esperado.

## Continua emparelhado (1.2.2)

- Código de emparelhamento, palavra-passe de emparelhamento, chave da API Steam, chave IsThereAnyDeal e chave de IA ficam **encriptados** em `config.json` (DPAPI do Windows – só a sua conta do Windows neste PC pode abri-los). Valores em texto puro de versões antigas são encriptados no primeiro arranque. Depois de reiniciar a app ou o PC, o telemóvel simplesmente liga-se de novo.
- A app do telemóvel guarda os emparelhamentos no armazenamento seguro do telemóvel (Keystore / Keychain).
- **Novo endereço IP?** A app pergunta pelo seu PC na rede de casa (por um ID gerado da palavra-passe de emparelhamento) e adota o novo endereço sozinha. iPhone: apps instaladas por sideloading talvez não possam enviar essa pesquisa – escreva o novo endereço uma vez.

## Códigos de uso único (1.2.2)

- A app já não envia o código fixo, e sim um **código de uso único de 8 dígitos** (TOTP, RFC 6238, HMAC-SHA256) que muda a cada 30 segundos e é gerado da palavra-passe de emparelhamento. Um código intercetado não vale nada meio minuto depois.
- Um novo emparelhamento recebe uma **palavra-passe aleatória de 128 caracteres**. *🔑 Palavra-passe para códigos de uso único …* cria uma nova ou usa a sua (16–128 caracteres visíveis). Trocá-la desliga todos os telemóveis – digitalize o código QR de novo.
- Os relógios do telemóvel e do PC podem diferir um pouco; a app corrige sozinha. A página do navegador continua a usar o código de emparelhamento.

## Definições da app (1.2.2)

Ícone de engrenagem na app: **Ecrã principal** – automática (diretamente ao PC quando só um é mostrado), sempre a visão geral, o último PC aberto ou um PC fixo. **PCs mostrados** – oculte PCs que não usa; eles continuam emparelhados.

## App do telemóvel: diretamente ao PC principal (2.2.4)

- **A lista de PCs pode ser desativada:** Desativada, a app sempre abre no seu PC principal e a seta no canto superior esquerdo desaparece. Os seus outros PCs e a opção de adicionar um PC ficam então no separador de definições. A opção fica no topo das definições da app, no ecrã principal, onde também se escolhe o PC principal.
- **O caminho é mostrado:** Abaixo do nome do PC vê agora como o telemóvel está ligado: rede doméstica, Tailscale ou Cloudflare.

## App do telemóvel: ping e novidades (2.2.6)

- **Botão Ping:** Na visão geral, abaixo dos cartões. Toque, espere e aparecem os milissegundos da viagem inteira do telemóvel ao PC e de volta, junto com o caminho usado. Um toque no cartão mostra as últimas medições, o que é medido e as opções.
- **Novidades na app:** Toque na versão da app nas definições: todas as versões, a mais nova primeiro, no seu idioma, com pesquisa e marcas para a versão do telemóvel e a do PC. Uma cópia fica no telemóvel, por isso dá para ler também sem internet.

## App do telemóvel: histórico de pings (2.3.3)

- **Cada ping é guardado:** O PC anota cada medição no banco de cache, e o telemóvel carrega o histórico de lá, de um dia, uma semana ou tudo. Um telemóvel novo ou uma app reinstalada mostra as medições antigas de imediato. No PC pode desativar isso ou definir por quanto tempo os pings ficam.
- **Duas direções:** Do telemóvel para o PC quem cronometra é o telemóvel; do PC para o telemóvel, o PC. As duas são viagens de ida e volta, pois medir só a ida exigiria dois relógios iguais no milissegundo.

## App para telemóvel: o registo como mini terminal (2.4.8)

- **Carrega como em filme de hacker:** Abra *Registo* e o registo real do PC passa linha por linha. Cada linha de estado é medida: o caminho até ao PC, a encriptação, a rapidez da resposta do PC e quantas linhas já chegaram, em número e em percentagem.
- **Continua em direto:** As novas linhas aparecem em baixo sozinhas. Deslize para cima para ler com calma, e um toque leva-o de volta à linha mais recente. Dá para copiar o registo inteiro. Depois de reiniciar o programa, o PC também mostra as últimas linhas de antes.
- **Basta de “vazio” por engano:** A página dizia “O registo está vazio” mesmo enquanto carregava ou quando o PC não respondia. Agora ela diz o que está a acontecer e porquê. No iPhone, o fundo volta a ocupar toda a largura.
- **Tudo ajustável:** Velocidade (ou sem show), uma vez por visita ou sempre, verde, âmbar, branco ou a cor da app, número de linhas, tamanho da letra e quebra de linha.

### O registo no telemóvel é em direto e tão longo quanto quiser (2.7.4)

- **Em tempo real:** uma linha nova aparece no telemóvel de momento em que o PC a grava, também fora de casa pela sua caixa de correio Cloudflare. Até agora chegavam pacotes inteiros de linhas a cada poucos segundos.
- **Quantas linhas quiser:** escolha 100, 200, 500, 1000, 2000, 5000 ou todo o ficheiro de registo, no topo da página do registo. Tudo passa voando, e até um ficheiro enorme aparece rápido no ecrã.
- **O ficheiro de registo inteiro:** o telemóvel agora mostra o que o PC grava no ficheiro de registo, não só as linhas da janela do programa. Pode voltar atrás e escolher em direto, a cada 3, 5 ou 15 segundos, ou só manualmente.
- **O que é preciso:** PC e app a partir desta versão. Com um PC mais antigo, a página procura linhas novas a cada 3 segundos.

### O registo já não para no meio do carregamento (2.8.3)

- **Chega tudo mesmo:** com “Tudo”, o registo podia parar depois de alguns milhares de linhas, porque uma única resposta perdida encerrava todo o carregamento. Com dados móveis, por uma VPN ou pela sua caixa de correio Cloudflare, isso acontece fácil. Agora a app pergunta de novo sozinha e continua exatamente na mesma linha, sem falhas nem repetições.
- **Ele adapta-se à ligação:** os pedaços crescem quando ela é rápida e encolhem quando é mau. Se a ligação ficar fora por mais tempo, tudo o que já carregou permanece, e o registo continua sozinho assim que ela volta, ou com “Continuar a carregar”. Só a app de telemóvel precisa de ser novo.

## Diga ao seu PC o que fazer: comandos de voz na app do telemóvel (3.1.1)

- **Falar ou escrever:** um botão de microfone na visão geral abre a página. “Inicie Portal 2”, “Pare tudo” e “12 jogos ao mesmo tempo” funcionam, e o PC encontra o jogo mesmo que o nome tenha sido entendido pela metade.
- **Primeiro mostra, depois executa:** vê o que foi ouvido e o que o PC faria, e só o seu toque executa. Se quiser, corre após 3 segundos ou só pergunta em caso de dúvida. Desbloquear proezas sempre precisa de um toque próprio.
- **Sem serviço novo, sem custos:** o reconhecimento de fala do telemóvel escuta e o seu PC entende a frase, em 36 idiomas. A app Android não tem acesso ao microfone; o iPhone pergunta uma vez.
- **iPhone: também com Siri e Atalhos:** “Comando para GAMING-PC” pede a frase, repete o que entendeu e então executa.

## App Android: refeito do zero com o visual do Pixel (2.5.0)

- **As peças do próprio Google:** A app Android usa agora o design mais novo do Google, o Material 3 Expressive: as cores do seu papel de parede, números grandes, ondas de progresso em movimento e imagens reais dos jogos. Parece e move-se como as apps de um Pixel.
- **Está tudo de volta:** Todas as páginas, avisos e ajustes vieram junto, além do total de horas em direto com duas casas decimais e um bloco para as definições rápidas. O download cai de 58 MB para menos de 4 MB.
- **Emparelhar mais uma vez:** Instale por cima da app antiga e digitalize de novo o código QR do seu PC. A app lembra-o disso. No PC nada muda. O Android 17 também pergunta se a app pode falar com aparelhos da sua rede doméstica.
- **Duas apps de verdade:** As duas apps agora são escritos na linguagem do próprio telemóvel, o código Flutter em comum acabou. Por isso o ficheiro extra para iPhone com iOS anterior ao 17 termina na v2.4.9.

## A retrospetiva do ano agora também está no telemóvel (2.7.7)

- **A ficha de funcionário do seu PC para folhear com o dedo:** capa, ponto, turnos, tarefas, méritos e carta de recomendação, com os mesmos números da app para desktop. O carimbo também desce aqui, e sente.
- **Com o Steam Replay:** os números do Steam ficam ao lado dos do seu PC. Quem pergunta ao Steam é o PC, por isso o seu início de sessão fica no PC.
- **Onde encontrar:** o ano inteiro na página “Biblioteca” e, perto do Ano-Novo, logo na primeira página da app do telemóvel. Também dá para ver anos anteriores.
- **O que escolheu no PC vale aqui:** nomes ocultos, a carta sóbria e a página do Steam Replay são seguidos. O PC e a app do telemóvel precisam desta versão ou de uma mais nova.

## Painel informativo após uma queda da internet (2.5.1)

- **Painel no telemóvel:** Na próxima vez que abrir a aplicação do telemóvel, um painel aparece uma única vez: quanto tempo o PC ficou fora, o que continuou e o que chegou. Uma mensagem avisa quando o PC voltou e como a comparação terminou.

### Marcar as quedas da internet, consultá-las depois e ver todos os endereços IP (2.8.5)

- **Marcou, desapareceu:** o aviso de uma queda tem um botão “Marcar como lido”. Depois ele desaparece da visão geral, no PC e em cada telemóvel. Antes ficava lá um dia inteiro.
- **Histórico das quedas:** o PC anota quando a internet caiu, por quanto tempo e se depois tudo chegou ao Steam. PC e telemóvel mostram isso em “Internet e endereços IP”, com a quantidade, o tempo total e a mais longa. Pode decidir por quanto tempo guardar, se quedas curtas contam e se algo é gravado (*Definições → Cache*).
- **Qual aparelho tem qual IP:** a mesma página lista os endereços do PC e dos seus telemóveis: rede doméstica, rede móvel, VPN e o endereço que a internet vê, com o país. Um toque copia. O endereço na internet vem da Cloudflare; dá para desligar.
- **Cloudflare continua Cloudflare:** a app do telemóvel às vezes dizia “rede doméstica” mesmo ligada pela Cloudflare. Ele tomava “ainda não se sabe” por “em casa”. Agora mostra o caminho que a última resposta realmente tomou, e nada enquanto não houver nenhuma.

### Alarme: quanto falta, porquê e como resolver (2.8.6)

- **Basta de “algo está errado”:** o alarme informa cada jogo afetado, com as horas na aplicação, as horas no Steam, a diferença entre elas e o momento desde o qual o Steam já não conta. Abaixo está a causa provável, por exemplo uma queda de internet com os horários, no PC e no telemóvel.
- **Reparar com um toque:** “Reiniciar o jogo” encerra o jogo, inicia de novo e recupera o tempo que falta. Com “Reparar automaticamente”, a aplicação faz isso sozinha, no máximo duas vezes por jogo; depois diz o que mais ajuda. As duas coisas podem ser desativadas, e a página mostra o que foi reparado e se o Steam voltou a contar.
- **Alarme mais cedo:** uma atualização da aplicação já não faz a espera começar do zero. Num jogo já encerrado, 30 minutos em falta bastam para um aviso, em vez de três horas. Os dois limites estão nas definições.

## A app Android atualiza-se sozinha (2.5.2)

- **Atualizações automáticas (Android):** A app procura uma nova versão no GitHub, transfere-a e instala-a. Permita uma vez que ela instale apps; a partir do Android 12, ela já não pergunta. Em telemóveis mais antigos, o Android pergunta todas as vezes. O botão para fazer de imediato fica no topo das novidades.
- **À sua maneira:** Instalar sozinho, transferir e perguntar, só avisar ou desligado. Em “Avançado”: com que frequência verifica, só no Wi-Fi, quando pode instalar, só durante o carregamento.
- **Verificado antes de instalar:** A app compara a soma de verificação do ficheiro com a do GitHub e a assinatura com a própria. Um ficheiro que não verifica é apagado.
- **iPhone:** A Apple não permite que uma app instalada pelo computador substitua a si mesmo. A app avisa quando há uma nova versão e leva ao ficheiro.

## App Android: voltar para uma versão anterior, e um novo nome (2.7.5)

- **Voltar para uma versão anterior:** abra uma versão anterior no registo de mudanças da app Android e toque no botão para voltar. Um aviso diz o que pode correr mal e o que perde. “Continuar” fica bloqueado por 10 segundos. A app verifica o ficheiro do GitHub antes de usá-lo.
- **A partir da v2.7.5 fica tudo:** essas versões substituem-se nos dois sentidos, com PCs emparelhados, definições e mensagens. A app anota as suas definições antes e, na volta, repõe o que a versão antiga perdeu.
- **Antes da v2.7.5:** o Android só permite depois de desinstalar, e isso apaga os PCs emparelhados, definições e mensagens no telemóvel. A app coloca o ficheiro verificado em “Downloads” e mostra os três passos que faltam. No PC nada muda.
- **Atualizações automáticas depois:** por predefinição a app só avisa sobre novas versões e não sobe de novo sozinha. Pode escolher isso nas definições avançadas de atualização da app.
- **Novo nome:** a app de telemóvel chama-se agora *SIA: Remote Control* no Android e no iPhone, abreviado *SIA Remote* sob o ícone. SIA significa Steam Idle Automation. Os seus PCs emparelhados ficam. No iPhone não há volta, porque a Apple não permite.

## Android: um widget para o ecrã principal (3.1.0)

- **O seu PC no ecrã principal:** o widget mostra o progresso, o tempo restante e os jogos em andamento com a capa, que se enche de cor conforme a meta se aproxima. Adapta-se ao tamanho, de uma faixa estreita a uma lista inteira. Um toque abre a página certa ou o jogo, um botão pergunta de novo e outro inicia ou para. O widget só pode parar as proezas, porque a app pergunta antes de desbloqueá-las.
- **Cada widget com as próprias definições:** qual PC, tempo de jogo, proezas, pacotes grátis ou tudo de uma vez, claro ou escuro, transparência, tamanho do texto, número e ordem dos jogos e muito mais. Adicione-o nas definições da app ou segurando um espaço livre do ecrã principal; a partir do Android 12, segure o widget para alterá-lo.
- **Poupa a bateria, também fora de casa:** ele pergunta a cada 30 minutos (ajustável, ou só ao tocar), faz uma pausa com a bateria fraca e funciona também pela sua caixa de correio do Cloudflare. Enquanto a app ou “Avisar de imediato” estiver ativo, ela apenas escuta. Se o PC não responder, os últimos números ficam com o horário. Na demonstração ele mostra só o PC inventado.
- **Android: “Mostrar capas dos jogos” pode ser desativado:** nesse caso nem a app nem o widget carregam imagens do Steam. A política de privacidade já prometia essa opção, mas até agora só a app do iPhone a tinha.

## iPhone: o widget alcança o Android (3.1.3)

- **Versão grande, tempo restante e botões:** o widget agora também existe em tamanho grande, e extragrande no iPad, com a lista dos jogos em andamento cuja capa se enche de cor. Mostra o tempo restante. Um botão consulta de novo, outro inicia ou para, sem abrir a app. As proezas só podem ser paradas ali, porque a app pergunta antes de desbloquear.
- **Cada widget com os seus próprios ajustes:** segure-o e escolha “Editar Widget”. Qual PC, qual área ou tudo de relance, claro ou escuro, cor, tamanho do texto, número e ordem dos jogos, com que frequência consulta e muito mais.
- **Ele consulta o PC sozinho:** a cada 30 minutos ou como escolher, também pela sua caixa de correio Cloudflare. No Modo Pouca Energia ele faz uma pausa. Se o PC não puder ser alcançado, os últimos números ficam com o horário.
- **Um widget vazio diz porquê:** um toque leva a uma nova página da app com o motivo, instruções e uma pré-visualização. O ficheiro para iPhone agora indica o espaço comum da app e dos widgets, para que AltStore e SideStore possam criá-lo. Com Sideloadly e um Apple ID gratuito, o widget provavelmente continuará vazio.

## Definições do telemóvel reorganizadas, iguais em todo o lado desde o início (3.1.5)

- **Todas as definições do PC num só lugar:** no fim da página do PC na app há agora a entrada “Todas as definições do PC”. Ela inclui também a página de design do PC, e muitos botões funcionam dali, por exemplo uma nova verificação ou uma mensagem de teste. O que só dá para fazer no PC, como escrever chaves, entrar na conta e apagar, aparece ali pelo nome em vez de simplesmente faltar.
- **As mesmas definições em todo o lado, ligado desde o início:** logo acima pode escolher se algo é partilhado e o quê. O PC e os telemóveis dele acertam-se agora sozinhos. O telemóvel avisa uma vez, e um toque desfaz tudo e traz de volta as definições dele. Quem já disse não fica em paz.
- **Nova chave no PC:** “Sincronizar também os telemóveis” nas definições do controlo remoto, ligada desde o início. Telemóveis que não podem mudar definições ficam de fora.
- **Continuam nunca a ser partilhados:** design, cores e tudo o que é secreto. Aquilo com que um telemóvel poderia bloquear-se para fora continua a ser mudado só no PC.

## Apps de Android e iPhone no mesmo nível (3.1.4)

- **Android, sem abrir a app:** o progresso em direto pode limitar-se a tempo de jogo, proezas ou pacotes gratuitos, para tudo com um botão e mostra uma contagem decrescente até ao próximo jogo concluído. Segurar o ícone da app oferece estado, tempo de jogo, pacotes gratuitos e parar.
- **Android, na app:** inicie e pare um jogo diretamente da lista, partilhe a página da loja, filtre as proezas e veja quando as desbloqueou. Novos ajustes: com que frequência os números se renovam, pergunta antes de parar, vibração e pré-visualização oculta no seletor de apps (a partir do Android 13).
- **iPhone:** as listas continuam a carregar sozinhas quando chega ao fim. Se o iOS bloquear a câmara ou as notificações, a app agora avisa e leva ao ajuste certo em vez de mostrar uma imagem preta ou nada.
- **No mesmo passo:** esses ajustes agora viajam entre Android e iPhone, incluindo quais horas contam para o ranking. Cores e design continuam próprios de cada aparelho. O que só um sistema permite fica nele, por exemplo a atualização automática no Android.

## Um botão Guardar em vez de mudar tudo de imediato (3.1.6)

- **Botão Guardar:** as definições que refazem a lista em execução (minutos por jogo, meta, ordem, exclusões e mais) agora esperam até tocar em “Guardar”. Guardar para todos os jogos em execução e recomeça com as novas definições. O tempo já corrido conta.
- **Android e iPhone:** as mesmas definições têm lá o mesmo botão. Várias alterações vão juntas para o PC.

## Comparar proezas (3.2.6)

- **Também no Android e no iPhone:** “Comparar proezas” na página de estatísticas da aplicação e na página de cada jogo: o ranking, um amigo e cada proeza de um jogo com a data. No PC pode decidir quais telemóveis podem ver (`remote_friend_achievements`): como nas horas, todos, os com “Controlo”, só os de administrador ou nenhum. No caminho tudo é encriptado, e o telemóvel não guarda nada.

## Toda a app do telemóvel em tempo real (3.7.1)

- **O que acontece no PC aparece de imediato no telemóvel:** cada página que mostra algo do seu PC acompanha sozinha, até uma vez por segundo. Isso vale para a visão geral, as listas, as estatísticas, os downloads e todas as outras. Até agora cada página perguntava de novo a cada poucos segundos.
- **Só as mudanças viajam:** o PC espera até algo ficar diferente e então envia só essa parte. Enquanto nada acontece, quase nada é enviado.
- **De graça também fora de casa:** pela sua caixa de correio da Cloudflare, a app agora mantém uma linha aberta enquanto olha. A Cloudflare conta vinte mensagens nela como um pedido. O PC também faz a conta: depois de muitas horas no mesmo dia ele envia com menos frequência, a cada 5 e depois a cada 30 segundos, para o limite gratuito bastar.
- **Configure a caixa de correio mais uma vez:** a linha aberta precisa da nova versão dela. O PC avisa, são poucos cliques e nenhum telemóvel precisa de ser emparelhado de novo. Até lá, fora de casa a app pergunta a cada poucos segundos, como antes.
- **Android e iPhone:** as duas apps sabem fazer isso. Nas definições da app, “Atualizar em tempo real” oferece “Sempre”, “Só pelo caminho direto” e “Desativado”. Ainda não foi testado num iPhone de verdade.

## Uma noite de jogos com os seus amigos do Steam (3.6.7)

- **No Android e no iPhone:** os mesmos grupos, filtros e sorteio, também na demonstração. No PC pode decidir quais telemóveis podem ver (`remote_night`): como nas horas, todos, os com “Controlo”, só os de administrador ou nenhum. Os nomes viajam encriptados, e o telemóvel não guarda nada disso.
- Os nomes dos seus amigos e os jogos que eles têm vão então deste PC para o telemóvel, sempre pela linha encriptada. O Steam já mostra os dois a toda a gente, e o telemóvel não guarda nada disso.

## Compare o tempo de jogo com amigos também no telemóvel (3.2.1)

- **Android e iPhone:** a comparação com os seus amigos do Steam agora abre na página de estatísticas da app: a sua posição, quem está logo acima e logo abaixo, todos em ordem e cada jogo ao lado do amigo que mais jogou. Todas as horas ou as últimas duas semanas, com pesquisa.
- **Um amigo:** toque num nome para ver lado a lado cada jogo que os dois têm, todos ou só aqueles em que um está à frente. “Ler de novo” pergunta outra vez ao Steam, pelo PC.
- **Os nomes continuam nas suas mãos:** eles só vão para telemóveis emparelhados e só pela linha encriptada, e o telemóvel não guarda nada. No PC pode escolher quais telemóveis podem vê-los: todos, os que podem controlar, só os de administrador ou nenhum (`remote_friends`).

## Os dois tempos no telemóvel: para os jogos atuais e com todos os pacotes grátis (3.7.2)

- **Metade do caminho, sem enganação:** enquanto o Free Packages está a correr, a página Tempo de jogo do telemóvel mostra dois tempos, cada um com a sua percentagem, igual no Android e no iPhone: até os jogos atuais terminarem e até terminar também tudo o que o Free Packages ainda vai trazer. Abaixo aparece quantos pacotes ainda vão chegar e quando tudo deve estar pronto. A página do navegador também mostra isso.
- **Uma estimativa para todos:** a aplicação de desktop, os telemóveis e a página do navegador agora calculam com os mesmos números. Até agora os telemóveis não sabiam que o Free Packages continua a adicionar jogos nem que as proezas tiram vagas do tempo de jogo.

## O início de sessão no Steam pelo telemóvel funciona de novo, com aviso antes de expirar (3.7.3)

- **O Steam quer ver com os próprios olhos:** a app do Steam não aceita mais um link de início de sessão aberto por outra app, ela exige a leitura do código. Por isso o PC agora mostra o código QR grande à frente de tudo, e a app do telemóvel leva ao leitor do Steam, igual no Android e no iPhone. Se a app do Steam estiver num segundo aparelho, o próprio telemóvel pode mostrar o código.
- **Avisado antes de a luz apagar:** se o início de sessão já não consegue renovar-se sozinho, por exemplo depois de um Windows novo, o PC e o telemóvel avisam enquanto ele ainda vale, com as horas que restam. Até agora ele simplesmente parava um dia depois. As duas coisas podem ser desligadas.

## O tempo de jogo é montado com blocos, na própria página (3.1.7)

- **Blocos em vez de uma longa lista de definições:** o que corre, por quanto tempo e em que ordem escolhe-se agora na própria página Tempo de jogo. Um plano é feito de blocos que correm um depois do outro, por exemplo: primeiro os jogos pagos até 36 a 384 horas, depois todos os gratuitos até 10 horas. Pode guardar vários planos e alternar entre eles.
- **Android e iPhone:** os mesmos blocos abrem na página Tempo de jogo da aplicação.

## Vigia de cartas (3.3.1)

- **Também no Android e no iPhone:** a página das cartas mostra quando o PC olhou, quando vai olhar de novo e o que está a esperar. Todas as definições também estão lá.

## Acompanhar e guardar os seus mods da Workshop (3.5.9)

- **No Android e no iPhone:** a mesma lista com pesquisa e filtros, também na demo. Dali pode iniciar uma nova verificação ou uma cópia; os ficheiros ficam sempre no PC e pastas nunca são enviadas.
- Os telemóveis veem os mods com estado e tamanho, nunca uma pasta deste PC. As cópias ficam sempre no PC. Jogos ocultos continuam ocultos.

## Programas que começam e terminam com os seus jogos (3.5.8)

- **No Android e no iPhone:** vê quais programas estão abertos e o que aconteceu por último, também na demo, e pode ligar ou desligar cada um. Um telemóvel não pode adicionar nem iniciar programas e nunca vê ficheiros ou pastas.
- O telemóvel vê os nomes dos programas, se estão abertos e o que aconteceu, nunca um ficheiro ou pasta. Telemóveis que podem controlar ligam ou desligam um programa, mas não adicionam nem iniciam nenhum.

## Os seus jogos de outras lojas, comparados com o Steam (3.5.6)

- **No Android e no iPhone:** a mesma lista com pesquisa e filtros, também na demonstração. Pastas nunca são enviadas, jogos ocultos ficam de fora e pode decidir quais telemóveis podem ver.
- O telemóvel recebe os nomes, as lojas, se um jogo está instalado, as suas horas e a coincidência com o Steam. Nunca uma pasta. Jogos ocultos ficam de fora.

## As suas próprias notas, avaliações e estados para cada jogo (3.5.5)

- **No Android e no iPhone:** ler, escrever, avaliar e fixar do sofá, também na demonstração. Se a nota foi alterada no PC nesse meio-tempo, nada é substituído e é avisado. O telemóvel não guarda cópia, e pode decidir quais telemóveis veem as notas.
- O telemóvel recebe tudo o que escreveu, as suas avaliações, os estados e as suas horas, sempre encriptados. Não guarda nada. Telemóveis que podem controlar também podem escrever. Jogos ocultos ficam de fora.

## Ver os jogos guardados na sua Nuvem Steam e copiá-los para o PC (3.5.3)

- **No Android e no iPhone:** a mesma lista com pesquisa e filtro, também na demonstração, e um botão para o PC copiar um jogo ou todos. As cópias sempre ficam no PC, e o telemóvel não vê nomes de ficheiros.
- Os telemóveis veem os jogos com a quantidade e o tamanho dos ficheiros, nunca nomes ou conteúdo. As cópias vão sempre para o PC. Jogos ocultos ficam de fora.

## Quantas pessoas estão a jogar os seus jogos agora (3.5.2)

- **No Android e no iPhone:** a mesma lista com pesquisa e filtro, também na demonstração. Jogos ocultos ficam de fora.
- O telemóvel recebe os nomes dos seus jogos, quantas pessoas jogam e as suas horas. Jogos ocultos ficam de fora.

## Ver, mudar e recuperar as opções de arranque de todos os seus jogos (3.5.0)

- **No Android e no iPhone, só para ler:** uma opção de inicialização pode abrir qualquer programa, por isso nenhum telemóvel pode mudá-la. O PC oculta palavras-passe e chaves antes de enviar.
- Só para ler: uma opção pode iniciar qualquer programa, por isso elas só mudam no PC. Palavras-passe e chaves aparecem ocultas, jogos ocultos ficam de fora.

## Ver quais DLCs faltam nos seus jogos e quanto custam (3.4.9)

- **Também no Android e no iPhone:** a página “DLCs dos seus jogos” na biblioteca mostra as mesmas listas. O telemóvel não guarda nada disso.
- O telemóvel recebe os nomes e preços dos DLCs que faltam e quantos DLCs tem de cada jogo. Jogos ocultos ficam de fora.

## Ver quais dos seus jogos já não dá para comprar (3.4.7)

- **Também no Android e no iPhone:** a página “Fora de venda” na biblioteca mostra a mesma lista. O telemóvel não guarda nada disso.
- O telemóvel recebe os nomes desses jogos, desde quando desapareceram e as suas horas neles; se quiser, também os da lista de desejos. Jogos ocultos ficam de fora.

## Os downloads do Steam num relance (3.4.6)

- **No Android e no iPhone também:** a página “Downloads do Steam” na biblioteca mostra o mesmo. Um telemóvel que pode controlar pode fazer o idle dar lugar ou continuar. O telemóvel não guarda nada disso.
- O telemóvel recebe o nome e o tamanho do que o Steam transfere e transferiu, a velocidade e se o idle dá lugar. Nenhuma pasta. Um telemóvel com permissão de controlo pode fazer o idle dar lugar ou continuar.

## Dar conta da pilha da vergonha (3.4.4)

- **Também no Android e no iPhone:** a página “Pilha da vergonha” na biblioteca mostra as mesmas listas. Um telemóvel que pode controlar também pode definir o estado de um jogo. O telemóvel não guarda nada disso.
- O telemóvel recebe os nomes dos seus jogos com o estado, as suas próprias horas, a duração e quando realmente jogou pela última vez. Também pode definir o estado de um jogo.

## Uma estante com as suas proezas mais raras (3.4.3)

- **Também no Android e no iPhone:** a página “Estante de troféus” na biblioteca mostra as mesmas listas e a opção. O telemóvel não guarda nada disso.
- O telemóvel recebe os nomes das suas proezas mais raras com o jogo, os pontos e as somas. Jogos ocultos ficam de fora.

## Um diário do que jogou de verdade (3.4.1)

- **Também no Android e no iPhone:** a página “Diário de jogo” na biblioteca mostra as mesmas listas. O telemóvel não guarda nada disso e não pode eliminar nada.
- O telemóvel recebe quando e por quanto tempo jogou cada jogo, e as horas reais da sua biblioteca. Nada pode ser alterado ou apagado pelo telemóvel.

## Quais jogos podem sair quando um disco está cheio (3.4.0)

- **Também no Android e no iPhone:** a página “Libertar espaço” na biblioteca mostra cada disco e a mesma lista. Telemóveis que podem controlar o PC podem proteger um jogo. Nada pode ser desinstalado pelo telemóvel.
- O telemóvel recebe o nome curto de cada disco, o espaço livre e, por jogo, nome, tamanho, horas próprias, última partida e idade do backup dos saves. Nenhuma pasta. Nada pode ser desinstalado pelo telemóvel.

## As capturas de ecrã vão sozinhas para a sua própria pasta (3.3.8)

- **Também no Android e no iPhone:** a página “Capturas de ecrã” na biblioteca mostra quantas imagens cada jogo tem e quantas estão copiadas. Telemóveis que podem controlar o PC podem mandar copiar as novas. As miniaturas no telemóvel ficam desligadas até permitir no PC, porque capturas podem mostrar conversas ou nomes.
- Para esses telemóveis vão só os nomes dos jogos, quantidades, datas e tamanhos. Um telemóvel que pode controlar também pode mandar copiar as novas imagens.
- Desligado até ligar, porque capturas podem mostrar conversas ou nomes. Só é enviada a miniatura do Steam, com cerca de 200 píxeis de largura, pela ligação encriptada e só quando abre um jogo na app. O telemóvel não a guarda.

## A verificação do Steam percebe quando o Steam muda algo (3.3.7)

- **Também no Android e no iPhone:** a página “Verificação do Steam” na biblioteca mostra cada linha, com o que precisa de atenção primeiro. Telemóveis que podem controlar o PC podem iniciar uma verificação. No PC pode escolher quais telemóveis veem a página.
- A página só mostra quais respostas estão como esperado, nunca o que dizem.

## O seu nível Steam e o caminho mais barato para subir (3.3.5)

- **Também no Android e no iPhone:** a página “Nível Steam” na biblioteca mostra nível, meta e lista. Telemóveis que podem controlar o PC podem fazer com que ele pergunte de novo ao Steam e procure conjuntos mais baratos. No PC pode escolher quais telemóveis veem a página.
- Para esses telemóveis vão o seu nível, os seus XP e as medalhas do caminho mais barato. Um telemóvel que pode controlar também pode fazer o PC perguntar de novo ao Steam.

## Os jogos guardados fazem backup sozinhos (3.3.4)

- **Também no Android e no iPhone:** a página “Saves” na biblioteca mostra quais jogos têm backups, de quando são e o tamanho. Telemóveis que podem controlar o PC podem iniciar um backup ali. Nenhum ficheiro vai para o telemóvel, e a restauração é feita só no PC.
- Para esses telemóveis vão só os nomes dos jogos e a data e o tamanho dos backups, nunca um ficheiro. Um telemóvel que pode controlar também pode iniciar um backup.

## Preços desejados para a sua lista de desejos (3.3.3)

- **Também no Android e no iPhone:** a página “Lista de desejos e alerta de ofertas” na biblioteca mostra preços, menores preços e o fim das ofertas, com pesquisa e filtros. Telemóveis que podem controlar o PC podem definir preços desejados ali. No PC pode escolher quais telemóveis veem a lista, e o telemóvel não guarda nada.
- A lista, os preços e os seus desejos vão então deste PC para esses telemóveis, só pela linha encriptada. Para mudar um desejo, o telemóvel precisa de poder controlar.

## Comprar cartas que faltam (3.2.7)

- **Também no Android e no iPhone:** “Comprar cartas que faltam” nas estatísticas e na página das cartas. O PC faz as contas, o telemóvel abre a página do Steam no navegador, onde precisa de estar ligado.
- No Steam, verifique os preços e prima o botão lá. O Steam cria ordens de compra e precisa de saldo suficiente na sua Carteira Steam. As cartas compradas não podem ser vendidas nem trocadas por uma semana. Ordens de compra ainda abertas não são contadas aqui.
- **Todos, não só os dez primeiros:** o PC lê agora pouco a pouco os preços de todos os conjuntos adequados, com o telemóvel aberto ou não. Pergunta devagar o suficiente para a Steam, por isso uma lista longa demora algumas horas. Depois de reiniciar, continua onde parou. (3.9.8)
- **Um preço antigo continua visível, com a data:** antes desaparecia ao fim de seis horas e voltava a ser «preço desconhecido». O carrinho continua a nunca ser preenchido com preços antigos: antes disso, o PC volta a perguntar à Steam. (3.9.8)
- **Vê até onde chegou:** o PC e o telemóvel mostram, por exemplo, «120 de 507» e dizem porque é que ainda falta um preço. (3.9.8)
- **Primeiro, terminar o que foi começado:** a lista mostra agora apenas o que falta à próxima medalha de cada conjunto, por isso 22 cartas por conjunto passam a uma mão-cheia. A conta até ao nível de medalha escolhido fica a um toque. (4.0.1)
- **Ordenar à sua maneira:** menos cartas em falta, mais baratos, mais jogados ou por nome, agora também no telemóvel. (4.0.1)
- **O que isso rende:** a página diz quantas medalhas, e mais ou menos quanto dinheiro, exige o próximo nível do Steam, e quantos XP dão juntos todos os conjuntos abertos. Os conjuntos completos e as cartas que ainda podem cair de graça são contados à parte. (4.0.1)

## Invisível para os amigos (3.2.9)

- **Também no Android e no iPhone:** as páginas de tempo de jogo e proezas mostram se está oculto, e “Mostrar-me agora” ou “Esconder-me de novo” muda isso nesta sessão. Todas as definições também estão no telemóvel.
- Enquanto os jogos correm, o Steam mostra offline para os amigos. Depois, o seu estado anterior volta. O perfil não muda: as horas e os jogos recentes continuam visíveis lá, conforme as suas definições de privacidade.

## Preços pagos (3.3.0)

- **Também no Android e no iPhone:** a página “Preços pagos” na biblioteca mostra somas, compras e prazos, com pesquisa e filtros. Só telemóveis de administrador a veem enquanto não escolher outra coisa no PC, e o telemóvel não guarda nada.
- O que comprou e quanto custou vai então deste PC para esses telemóveis, só pela linha encriptada. Nenhum dado de pagamento é lido ou enviado.

## Vender o inventário inteiro no seu ritmo (3.2.5)

- **Android e iPhone:** enquanto o PC vende, a página inicial mostra o mesmo com pausa, parar e ritmo. O telemóvel nunca inicia uma venda nem confirma nenhuma.
- **Para o Steam Guard acompanhar:** se quiser, uma pausa maior após certo número de itens, uma espera enquanto houver demasiadas ofertas sem confirmação e a ordem à sua escolha (como na lista, mais caros ou mais baratos primeiro, jogo por jogo). Quem confirma continua a ser o próprio utilizador, na aplicação Steam.

## Ocultar jogos individuais em todas as listas (3.2.2)

- **Android e iPhone:** toque num jogo e depois em “Ocultar jogo”. A página *Listas* mostra quantos estão ocultos e traz de volta um ou todos.
- **Ele continua a correr:** um jogo oculto ainda acumula horas e ainda conta nos totais. Essa é a diferença para a lista de exclusão, que para um jogo mas continua a mostrar.

## App Android: experimente sem PC (2.9.0)

- **Demonstração:** *Experimentar a demonstração* na página inicial vazia (ou no fim das definições da app) abre um PC inventado com jogos inventados. Todas as páginas podem ser abertas e usadas, nada é enviado. A app para iPhone já tinha isso.
- **O que a app faz, num só lugar:** No fim das definições da app encontra agora para que ele serve, o que dizem as regras do Steam, a política de privacidade e o código-fonte.
- **Pronto para o Google Play:** Cada versão agora também traz o ficheiro para a loja (`Google-Play.aab`). A app dentro dele não tem atualização própria, porque lá o Google Play cuida disso. A app do GitHub continua a atualizar-se sozinha.
- **Na demonstração só vê a demonstração:** enquanto ela está aberta, as notificações, a mensagem permanente, o bloco e os widgets tratam só do PC inventado. O seu PC de verdade continua a trabalhar, mas o telemóvel não fala dele. Ao sair da demonstração ele volta sozinho, e o tempo nela não conta como queda. Se deixar a demonstração aberta e guardar o telemóvel, o seu PC volta a avisar depois de cerca de uma hora. (2.9.9)
- **Android: “Progresso em direto” desliga de imediato:** o progresso na barra de estado ficava até quatro minutos depois de desativado, porque o telemóvel ainda esperava uma resposta do PC. Agora ele desaparece logo e não volta, nem ao desativar e ativar as notificações. A pequena mensagem silenciosa pertence a “Avisar de imediato”; o Android exige-a enquanto a linha está aberta. (2.9.9)

## Gerir telemóveis: cada um com chave e permissões próprias (2.5.7)

- **Cada telemóvel por si:** *Definições → Controlo pelo telemóvel* lista todos os telemóveis emparelhados com nome, aparelho, quando foram vistos por último e por qual caminho. Cada um pode ser renomeado e desligado sozinho; os outros continuam emparelhados.
- **Permissões:** Só ver, Controlar ou Admin para cada telemóvel. Só um telemóvel admin pode gerir os outros. O PC verifica as permissões em cada pedido; a app apenas esconde o que não é permitido.
- **Desligado é fora, também na rua:** Cada telemóvel tem agora a sua própria chave para o PC e para a caixa de correio da Cloudflare. Até agora, um código novo não fechava a caixa para os telemóveis antigos. O PC pede para configurar uma caixa mais antiga mais uma vez; os telemóveis nem percebem.
- **Sem emparelhar de novo:** Telemóveis já emparelhados continuam a funcionar e procuram a chave sozinhos com a nova app. Um telemóvel desligado avisa com gentileza e oferece emparelhar de novo.
- **Também sem janela:** `steam-idle phones` faz o mesmo na linha de comando, e um telemóvel admin faz na app.

## As definições do programa no telemóvel (2.9.8)

- **Quase cada botão, número e opção do programa do PC agora está no telemóvel:** em *Definições → Definições do programa*, com as mesmas páginas da janela. O que muda vale de imediato no PC, em casa e fora.
- **Procurar em vez de deslizar:** uma pesquisa passa por todas as páginas. Cada definição diz o que faz e o que é recomendado, e um toque traz a recomendação de volta.
- **Pode decidir quem pode:** telemóveis só de leitura apenas olham. *Telemóveis com “Controlar” podem mudar as definições do programa* pode ser desligado. As páginas de acesso, inícios de sessão e outros serviços sempre precisam de um telemóvel admin.
- **Ainda só no PC:** tabelas, inícios de sessão, botões, o visual e algumas coisas que poderiam bloquear do lado de fora. Palavras-passe e chaves nunca viajam, o telemóvel só vê se há uma guardada. O resto vem aos poucos.

## Nome deste aparelho (2.7.3)

- **Basta de “iPhone” sem nome:** o PC agora mostra sozinho o modelo exato, por exemplo “iPhone 17 Pro”. Telemóveis já emparelhados informam isso no próximo contacto com o PC, sem emparelhar de novo.
- **O nome das Definições do iPhone:** a Apple esconde-o das apps. A app Atalhos pode lê-lo e repassá-lo: *Definições → Nome deste aparelho* na app do telemóvel mostra os quatro passos. Com uma automação, ele mantém-se atualizado sozinho.
- **Ou um nome seu:** no mesmo lugar pode escrever um ou mostrar sempre o modelo. Um nome dado no PC tem prioridade.

### Telemóveis Android mostram o modelo (2.8.7)

- **“Galaxy S24 Ultra” em vez de “SM-S928B”:** na lista de telemóveis, um aparelho Android agora aparece sozinho com o nome do modelo com que é vendido. A app traz mais de 12.000 telemóveis e tablets da lista pública do Google, nada é consultado online.
- **Pode decidir:** *Definições da app → Nome deste aparelho* oferece o modelo (recomendado), o nome das definições do Android ou um nome seu. Um nome dado no PC tem prioridade.
- **Com o fabricante, se quiser:** uma nova chave transforma “Pixel 8” em “Google Pixel 8” e “iPhone 17 Pro” em “Apple iPhone 17 Pro”. Existe no Android e no iPhone e começa desativada.
- **Sem emparelhar de novo:** telemóveis já emparelhados informam isso na próxima vez que alcançarem o PC. A partir de agora também informam um novo nome ou uma nova versão do Android.
- **iPhone: a opção do fabricante à vista:** “Mostrar o fabricante antes do modelo” agora fica diretamente em *Definições da app*, e não só atrás de “Nome deste aparelho”. Se o seu telemóvel usa um nome próprio, a opção avisa que de momento não muda nada. O Android também avisa. (2.9.3)

## Mensageiro entre o PC e os telemóveis, com encriptação de ponta a ponta (2.5.8)

- **Escrevam um para o outro:** A nova página *Mensageiro* envia mensagens do PC para o telemóvel e de volta. Com vários telemóveis há conversas individuais e grupos, também de telemóvel para telemóvel. Em casa pelo Wi-Fi, na rua pela sua própria caixa de correio do Cloudflare.
- **Encriptação de ponta a ponta:** O aparelho de quem envia lacra cada mensagem, e só os destinatários conseguem abri-la. Nem o Cloudflare nem, entre dois telemóveis, o PC no meio conseguem ler. Chaves antigas são deitadas fora regularmente, e um telemóvel desligado não recebe mensagens novas.
- **Ultrassecreto:** Cubra as mensagens até alguém tocar nelas, faça com que se destruam depois de lidas, compare um número de segurança de 60 dígitos ou destrua tudo com um botão.
- **Pode decidir:** O que uma notificação revela, se os outros veem que leu, por quanto tempo as mensagens ficam e com que frequência as chaves mudam. “O que é protegido” diz na app o que é seguro e o que não é.

**O que é protegido**

- Cada mensagem é selada no aparelho de quem envia e só abre no de quem recebe (HPKE com X25519 e AES-256, assinada com Ed25519). Nem a Cloudflare nem, entre dois telemóveis, o PC no meio conseguem ler.
- O PC vê quem escreve para quem, quando e mais ou menos quanto. A Cloudflare só vê que algo passa.
- As chaves das cartas são trocadas regularmente e deitadas fora. O que alguém gravar hoje já não abre daqui a algumas semanas, nem com um aparelho roubado.
- Não protegido: um aparelho desbloqueado ou infetado, capturas de ecrã, alguém a olhar por cima do ombro. Até comparar o número de segurança, a primeira chave vale na confiança. Futuros computadores quânticos poderiam abrir cartas gravadas.
- Com as mesmas definições em todos, os aparelhos participantes trocam as suas definições, seladas como qualquer mensagem. Nenhum participa sem um sim no próprio aparelho. Quem participa também pode mudar definições dos outros, por exemplo quando mensagens antigas são apagadas.
- Nenhum especialista externo verificou este mensageiro. Para códigos nucleares de verdade, continue a usar o telefone vermelho.

**Mensageiro: as mesmas definições em todos os aparelhos (2.9.5)**

- **Um botão, e todos os aparelhos ficam de acordo:** ative “Mesmas definições em todos os aparelhos” nas definições do mensageiro. O que muda num aparelho, por exemplo por quanto tempo as mensagens ficam, muda também no PC e em cada telemóvel que participa, tanto em conversas a dois quanto em grupos.
- **Uma pergunta só, e nunca mais:** cada um dos outros aparelhos mostra a pergunta uma vez, e nada muda ali antes do seu sim. Depois funciona sozinho, também fora de casa. Um aparelho que estava desligado se atualiza assim que voltar a ficar online.
- **Grupos também:** pode renomear um grupo e mudar quem está nele a partir de cada aparelho que participa, não só daquele que o criou.
- **Pode decidir o que é partilhado:** em “O que este aparelho partilha com os outros” cada aparelho pode guardar certas definições só para si ou sair a qualquer momento. As definições viajam seladas como cada mensagem. Todos os aparelhos precisam desta versão.

**As mesmas definições em todos os aparelhos, não só no mensageiro (2.9.7)**

- **Uma mudança, e vale em todo o lado:** “Mesmas definições em todos os aparelhos” agora tem página própria nas definições do PC e dos telemóveis. Além do mensageiro, inclui sobre o que é notificado, o registo, o ping, o histórico de mudanças, as atualizações, o caminho até ao PC e mais. O PC participa com as definições que tem em comum com os telemóveis.
- **O que fica em cada aparelho:** aparência, cores, tamanho do texto, inícios de sessão, chaves e pastas nunca são partilhados. Em “Partilhado das outras definições” cada aparelho também pode deixar assuntos inteiros de fora.
- **Já estava ativado?** Então cada aparelho pergunta mais uma vez se as outras definições também podem participar. Até ao seu sim, só o mensageiro é partilhado. Todos os aparelhos precisam desta versão.

## App de iPhone com Liquid Glass (1.4.2)

- Desde a 1.4.2 a app de iPhone é nativa (SwiftUI). No **iOS 26** ela aparece no *Liquid Glass* da Apple; no iOS 17–18, em vidro fosco. Instale `…-iOS-unsigned.ipa` com o Sideloadly como antes – os seus PCs emparelhados continuam.
- **Definições → Visual** escolhe o estilo (automático, Liquid Glass, vidro fosco, cartões sólidos), vidro transparente ou normal, cor de destaque, fundo (aurora, gradação, capa de jogo, liso), escuro/claro e vibração. **Avançado** abre raio, espaçamento, fusão, barra de separadores e de estado (iOS 26), capas, anel ou barra, atualização, tamanho do registo e *perguntar antes de parar*. Os valores recomendados estão marcados.
- O ícone segue o ecrã de início: claro, escuro, colorido e, no iOS 26, vidro transparente ou colorido. iPhones abaixo do iOS 17 podem usar a versão Flutter clássica (`…-iOS-Flutter-classic.ipa` no ZIP All-Files da v2.4.9, a última).

## App do iPhone com todos os detalhes e novo design (2.0.5)

- **Cada cartão se abre:** Tempo de jogo, proezas, Free Packages, biblioteca, horas totais, alarme e eventos do Steam agora têm cada um a sua página. Cada jogo também, com preço, duração, ProtonDB e as suas proezas. As secretas ficam cobertas até tocar nelas. A app Android tem as mesmas páginas.
- **Novo visual para o iOS 27:** As capas enchem-se de cor de baixo para cima até à meta, números grandes mostram de relance o que está a acontecer, e cartões e botões são de Liquid Glass. iPhones mais antigos, a partir do iOS 17, recebem vidro fosco.
- **Também fora da app:** Atividade em direto no ecrã bloqueado e na Dynamic Island, widgets, botões na Central de Controlo, Siri e Atalhos, e vibração. Tudo pode ser desligado ou ajustado nas definições.
- **Com sinceridade:** Instalados com o Sideloadly, os widgets provavelmente mostrarão só um aviso em vez de números, porque falta ao ficheiro sem assinatura a permissão da Apple para uma pasta partilhada. Até agora os extras só correram no simulador da Apple, não num iPhone real.

## App para iPhone: nome, demo e AltStore (2.0.6)

- **Novo nome no iPhone:** a app chama-se agora *Idle Remote*. Não é um produto oficial da Valve. O programa de PC e a app Android mantêm os seus nomes, e os seus PCs emparelhados continuam.
- **Testar sem PC:** a demo, no ecrã principal ou em *Sobre*, abre todas as páginas com um PC e jogos inventados. Um aviso diz isso, nada vai para o Steam, e um segundo conta como um minuto.
- **TestFlight e AltStore PAL estão preparados, mas ainda não abertos.** É preciso uma conta paga da Apple e a verificação de cada versão pela Apple. Até lá, instale com o Sideloadly como antes. O AltStore PAL só existe na UE, no Japão e no Brasil.

## Notificações – diretamente da app do telemóvel (2.3.7)

- **Android: de imediato e sem outra app:** A app do telemóvel mantém a sua própria linha com o PC, em casa diretamente e na rua pela sua própria caixa de correio. O Android mostra para isso um pequeno aviso silencioso, que pode ocultar. Pode escolher o que é avisado.
- **iPhone: preparado, ainda não pronto:** O push de verdade precisa de uma conta paga de programador da Apple e de uma chave na sua própria caixa de correio do Cloudflare. Até lá, o iOS decide quando a app pode verificar, por isso um aviso pode atrasar.
- **Botão de teste:** No PC e na app do telemóvel. A app ntfy continua como outro caminho, mas já não é necessário.
- **Usa-se a caixa de correio:** Configure-a mais uma vez no PC, e os avisos chegam de imediato também na rua. Os telemóveis continuam emparelhados.

**A app do telemóvel avisa sobre novas versões (4.0.2)**

- **O seu telemóvel avisa quando sai uma nova versão:** a notificação diz qual é a versão e, numa linha, o que há de novo, no idioma da app. Um toque abre a lista de novidades.
- **Sem outra enxurrada:** a primeira versão é comunicada de imediato, e tudo o que vier nas seis horas seguintes chega junto numa só notificação. Também pode ser uma vez por dia, cada uma em separado ou nenhuma.
- **Android e iPhone:** ambas as apps o fazem. Sem o push da Apple, é o iOS que decide quando um iPhone pode verificar, por isso a notificação pode chegar lá horas depois. A app di-lo ao lado do interruptor.
- **É o seu PC que encontra a versão:** a aplicação de ambiente de trabalho transmite-a assim que os ficheiros estão prontos, mesmo que se tenha acabado de atualizar. Para isso, a procura de atualizações tem de estar ligada.

**Notificações: uma mensagem em vez de 29 e definições mais arrumadas (2.9.6)**

- **Uma mensagem em vez de 29:** novos pacotes grátis e jogos concluídos são reunidos e chegam juntos, por exemplo “29 novos pacotes grátis 💸”, com os primeiros nomes em baixo. Os pacotes que o programa adiciona sozinho assim que aparecem agora também são contados.
- **Primeiro o quê, depois quando:** a página de notificações da app do telemóvel agora pergunta nesta ordem sobre o que quer ser avisado e quando: assim que tudo estiver calmo, em intervalos fixos, uma vez por dia ou de imediato. O “quando” vale para todos os telemóveis deste PC e pode ser mudado no telemóvel e no PC.
- **Para amigos do spam:** uma mensagem por pacote continua a existir, como “De imediato, um por um (muitas mensagens)”. Só já não é a predefinição.
- **O ntfy foi para o fundo:** a app extra está recolhido e mais bem explicado. No Android ninguém precisa dele, a app do telemóvel avisa sozinha. Só ajuda no iPhone, se as mensagens tiverem de chegar de imediato.

## Push no telemóvel (1.8.8)

Chega mesmo com a app do telemóvel fechada ou quando está fora de casa. A app gratuita ntfy mostra as mensagens. Passam pelo servidor dele, que pode lê-las e vê o endereço de internet deste PC.

1. Instale a app gratuita ntfy no telemóvel (App Store ou Google Play).
2. Toque em + e escreva o nome do canal abaixo.
3. Envie um teste.

- **Como funciona:** a Apple não permite push em apps instaladas com o Sideloadly, por isso a app gratuita *ntfy* (iPhone e Android) recebe as mensagens. Ative, escreva o canal privado uma vez no ntfy e envie um teste.
- **Alarme quando o PC se cala:** se o PC bloquear ou ficar sem energia ou internet, o telemóvel toca após 30 minutos (ajustável). O alarme fica pronto no servidor, e o PC vai adiando enquanto estiver vivo.
- **Também pelo telemóvel:** as apps móveis têm uma nova secção que ativa o push, mostra e copia o canal e envia um teste.
- **Pode decidir:** desativado por predefinição, porque as mensagens passam pelo servidor ntfy. Dá para ajustar o que é avisado, horas de silêncio, agrupamento, importância, limite diário, servidor próprio e mais, também no modo servidor sem janela.
- O ntfy.sh limita as mensagens por endereço de internet e dia. Atrás de uma VPN, divide esse limite com estranhos. Com uma conta ntfy gratuita e o token dela, tem a sua própria cota.

## Relatório de bom dia (1.9.6)

Uma mensagem curta todas as manhãs: horas somadas desde o último relatório, novos jogos grátis, proezas e erros. O que passa por um servidor push externo contém só números, a menos que permita nomes de jogos ali.

- **Todas as manhãs no seu telemóvel:** quantas horas se somaram desde o último relatório e em quais jogos, novos jogos grátis, proezas, erros e o que está a correr agora. O relatório chega na aplicação do telemóvel e também pelo ntfy, se as mensagens push estiverem ativadas.
- **Nada é contado duas vezes:** o programa guarda uma imagem da sua biblioteca e compara na manhã seguinte. Paradas, pausas e atualizações no meio não mudam nada.
- **Pouca coisa sai da sua casa:** o que passa pelo servidor ntfy contém só números. Nomes de jogos só vão para lá se o próprio utilizador ativar isso.
- **Pode decidir:** hora e dias, conteúdo, quantos nomes, com quanto atraso ainda pode chegar se o PC estava desligado, nenhuma mensagem se nada aconteceu. Um botão mostra o relatório a qualquer momento.

## Início de sessão no Steam pelo telemóvel (2.0.3)

Quando o Free Packages precisa de um novo início de sessão, um toque na app do telemóvel inicia-o. O PC mostra um código QR, o digitaliza com a app oficial do Steam e confirma lá. Nenhuma palavra-passe passa por este programa. Precisa do controlo remoto encriptado.

- **Começar no telemóvel, digitalizar no PC:** quando o início de sessão no Steam expira, a app do telemóvel mostra qual PC está a pedir. Um toque e esse PC mostra um código QR, o digitaliza e confirma na app oficial do Steam, e o Free Packages continua de onde parou.
- **A sua palavra-passe fica com o Steam:** Ela nunca passa por este programa. O link só circula pela ligação encriptada até ao telemóvel, nunca pelo ntfy nem para o registo. Confirme apenas se o próprio utilizador acabou de tocar.
- **Renova-se sozinho:** O PC guarda o início de sessão confirmado encriptado com AES-256 e renova-o sem navegador. Dá para desativar. Também se ajustam o aviso ao telemóvel, o tempo de espera e o nome que o Steam mostra.
- **Com sinceridade:** Pedir o link ao Steam foi testado de verdade. Tudo depois da confirmação só foi testado até agora com um Steam simulado.

## Steam Deck (1.9.2)

Um plugin para o [Decky Loader](https://decky.xyz/) mostra o estado do idle no Modo de Jogo. A Deck só observa e dá comandos; o idle continua a acontecer no PC.

1. **Obter o Decky:** instale o Decky Loader no Modo Desktop, se ainda não tiver.
2. **Transferir o plugin:** ainda no Modo Desktop, transfira `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` da versão. Não descomprima.
3. **Instalar:** de volta ao Modo de Jogo, botão **…** → Decky (ícone de tomada) → engrenagem. Ative o modo programador nas definições gerais e escolha *Developer → Install Plugin from ZIP File → Browse*.
4. **Emparelhar:** ative o controlo pelo telemóvel no PC. No plugin, escolha *Procurar na rede local* ou escreva o endereço, compare a impressão digital com a do PC e escreva o código de 8 caracteres.

- **Mostra:** tempo de jogo, proezas e pacotes grátis com progresso e tempo restante, os jogos em execução e porque é que algo está pausado. Um ponto no ícone resume: verde = em execução, amarelo = a aguardar, cinza = desligado, vermelho = PC inacessível.
- **Avisos:** meta atingida, tudo pronto, pacotes adicionados, parado; mais em *Definições* e outras opções em *Avançado*.
- **Segurança:** a mesma encriptação, verificação do certificado e códigos de uso único da app de telemóvel. O emparelhamento fica na Deck num ficheiro que só o utilizador da Deck pode ler; o ficheiro em si não é encriptado. *Novo código* ou uma nova palavra-passe no PC bloqueia uma Deck perdido.
- **Atualizações:** o Decky não atualiza sozinho plugins instalados por ZIP. Instale o novo ZIP da mesma forma; o emparelhamento permanece.
- **Com sinceridade:** até agora testado sem uma Steam Deck real. O uso com o controlo, o teclado no ecrã e a suspensão são os pontos mais prováveis para surpresas.

## Fora de casa

### Controlo remoto fora de casa (sem VPN) (2.1.6)

Aceda a este PC de qualquer lugar. O telemóvel e o PC encontram-se numa caixa de correio na sua própria conta gratuita da Cloudflare. A Cloudflare só transporta cartas seladas: elas são encriptadas, e só este PC e os seus telemóveis emparelhados têm a chave.

1. Crie uma conta gratuita na Cloudflare (ou use a que tem).
2. Abra a página do token. Tudo já está preenchido: "Continue to summary", depois "Create Token", e copie.
3. Cole aqui e configure. O programa usa o token uma única vez e não o guarda.
4. Depois emparelhe o seu telemóvel com o Código QR. Uma vez basta, para casa e para fora.

- **O seu PC ao alcance de qualquer lugar:** o telemóvel e o PC encontram-se numa pequena caixa de correio na sua própria conta gratuita da Cloudflare. Configure uma vez com poucos cliques nas definições, grupo do controlo pelo telemóvel. As apps aprendem o caminho sozinhos na próxima vez que os abrir em casa, sem novo Código QR. Em casa eles continuam a falar diretamente com o PC.
- **Ninguém lê:** cada mensagem é selada com AES-256 antes de sair do PC ou do telemóvel. A Cloudflare só transporta envelopes fechados. Nenhuma porta é aberta no router, e pode decidir se fora de casa o telemóvel pode controlar, entrar no Steam e ver o registo, ou só olhar.
- **Testado num iPhone real:** o caminho pela Cloudflare funciona na rede móvel, mesmo com o PC e o telemóvel cada um na sua própria VPN (Proton VPN). A VPN pode ficar ligada nos dois aparelhos.
- **Um cartão em vez de dois:** o Wi-Fi em casa e a Cloudflare fora de casa agora ficam juntos, com explicações mais simples. Depois que a caixa de correio está configurada, os passos de configuração desaparecem.
- **O endereço fica:** o programa lembra o endereço do Código QR. Outro só vale depois que confirma. Os telemóveis já emparelhados não são afetados.
- **Por onde está a passar?** O cartão mostra se o telemóvel está ligado pelo Wi-Fi, Tailscale ou Cloudflare agora, ou quando esteve pela última vez. Nas três janelas do PC.
- Normalmente deixa assim. Outro endereço só é necessário para o Tailscale ou uma segunda rede, e o programa pergunta antes de trocar. A Cloudflare não está na lista porque o telemóvel encontra esse caminho sozinho. (2.2.3)

### Emparelhar um telemóvel de qualquer lugar (2.7.2)

- **Sem rede doméstica:** *Definições → Controlo remoto → Em casa e fora* mostra um Código QR. Digitalize com a app, com dados móveis, noutro Wi-Fi ou com uma VPN ligada. Até agora o telemóvel precisava de estar uma vez no mesmo Wi-Fi.
- **Um convite, não uma chave mestra:** o Código QR deixa entrar um telemóvel, por 10 minutos, e não serve para mais nada. Os dois números podem ser ajustados. O código de emparelhamento comum não está nele. O telemóvel recebe logo uma chave própria, por isso pode dar permissões e desligá-lo como qualquer outro.
- **A VPN é chamada pelo nome:** se o PC não responde e há uma VPN ligada, a app diz isso e explica o que ajuda, em vez de só “inacessível”.
- **O que é preciso:** a caixa de correio na sua própria conta da Cloudflare. Se a sua for demasiado antiga e precisar de ser configurada de novo, o PC avisa.

### Um telemóvel pode ligar outro telemóvel (2.8.8)

- **Ninguém precisa de estar no PC:** um telemóvel administrador mostra um código QR em *Gerir telemóveis → Emparelhar outro telemóvel*. O outro telemóvel lê-o, ou envia-o como link. Funciona de qualquer lugar, pela sua própria caixa de correio da Cloudflare.
- **Pode decidir o que o novo pode fazer:** só olhar ou controlar, por quanto tempo o código QR vale e quantos telemóveis ele deixa entrar. Nunca cria um administrador; isso faz-se depois na lista. Se o telemóvel que convida perder os direitos de administrador, o código QR dele deixa de valer de imediato.
- **O que é preciso:** esta versão no PC e no telemóvel administrador, além da caixa de correio. O telemóvel novo precisa da versão 2.7.2 ou mais recente.

### Lista de telemóveis: de quando é a atualização de segurança do Android? (2.9.4)

- **A idade real de um telemóvel Android:** um Pixel sempre diz só “Android 17”, mesmo depois de grandes atualizações. A lista de telemóveis emparelhados no PC agora mostra também a data da atualização de segurança. A app de telemóvel envia-a só para o seu PC, e de novo depois de cada atualização.
- **Os atrasados chamam atenção:** se a atualização tem mais de 90 dias, aparece um ⚠. Pode mudar o número de dias (“Marcar atualizações de segurança com mais de tantos dias”) ou ocultar a data (“Mostrar a data da atualização de segurança em telemóveis Android”), na parte avançada das definições do controlo por telemóvel. A app no telemóvel também precisa desta versão.

### O outro caminho: Tailscale (VPN)

Instale o [Tailscale](https://tailscale.com/) no PC e no telemóvel e use o endereço marcado *Tailscale* (100.x.x.x). Não abra portas no router.

**Proton VPN e afins não ajudam aqui:** levam o telemóvel à internet, não aos seus próprios aparelhos, e o Android corre só uma VPN de cada vez. O Tailscale (grátis para uso pessoal) liga os seus aparelhos diretamente e com encriptação.

Programadores: a API está descrita em [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Uma pequena festa quando o seu tempo total de jogo atinge uma meta, no PC e no telemóvel (3.0.7)

- **20.000 horas só acontecem uma vez:** quando o seu tempo total de jogo atinge uma meta, o PC e a app do telemóvel avisam. Cada meta é comemorada exatamente uma vez, mesmo depois de reiniciar. Se passou dela até 7 dias antes desta atualização, a festa acontece depois.
- **Ela não atrapalha:** um pequeno aviso com o botão “Mostrar imagem”, nada mais. Espera enquanto o próprio utilizador joga, e à noite até de manhã.
- **Uma imagem para partilhar:** as suas horas, os dias seguidos, a data e o número de jogos, em formato largo, quadrado ou vertical. No PC guarda ou copia, no telemóvel partilha. Até lá, ela fica no seu aparelho. Todas as metas alcançadas ficam em *Metas alcançadas*.
