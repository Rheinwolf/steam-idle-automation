# Controle pelo celular 📱

Controle o programa do PC pelo celular – sem nuvem, sem conta. O celular fala direto com o seu PC.

## Duas formas

| | Página no navegador | App de celular |
|---|---|---|
| Instalação | nada – abrir a página, *Adicionar à tela inicial* | `.apk` Android / `.ipa` iPhone da versão |
| Vários PCs | não | sim |
| Notificações em segundo plano | limitadas | sim |

## Ligar (PC)

*Configurações → Controle pelo celular* (2.8.9)

**1. Ligar**

Veja e controle este programa pelo celular. Três passos e pronto.

**2. Onde você quer usar o celular?**

- **Só em casa:** O celular e o PC estão no mesmo Wi-Fi. Não há mais nada para configurar.
- **Em casa e fora:** Em casa tudo continua pelo seu Wi-Fi. Fora, entra também a sua própria caixa postal gratuita da Cloudflare. Você pareia o celular uma única vez e depois ele troca de caminho sozinho.

## Parear (celular)

### Só em casa

1. O celular precisa estar no mesmo Wi-Fi que este PC.  
2. Abra o app, toque em “Adicionar PC” e escaneie este QR code. Sem o app: escaneie com a câmera e abra o link no navegador.  
3. Se o Windows perguntar sobre o firewall, clique em “Permitir acesso”.  
Você só faz isso uma vez por celular.  

### Em casa e fora

1. Abra o app do celular. Não importa onde você está, dados móveis e VPN não atrapalham.  
2. Toque em “Adicionar PC” e escaneie este QR code.  
Uma vez por celular basta. Depois ele troca de caminho sozinho: seu Wi-Fi em casa, sua caixa postal fora.  
Não mostre o código a mais ninguém, pois ele deixa um celular entrar.  

## Instalar o app

- **Android:** baixe `SteamIdleAutomation-vX.Y.Z-Android.apk`, abra e permita uma vez *Instalar apps desconhecidos*. Atualizações instalam por cima.
- **iPhone:** baixe `…-iOS-unsigned.ipa` e instale com o [Sideloadly](https://sideloadly.io/) e seu Apple ID gratuito. A Apple deixa esses apps rodarem 7 dias; o Sideloadly os renova enquanto roda no PC.

## O que dá para fazer

Visão geral com progresso e tempo restante; iniciar/parar Tempo de jogo, Conquistas e Free Packages; listas com busca; iniciar um jogo só; mudar quantos jogos ao mesmo tempo; ler o log; receber notificações (alvo atingido, pacotes adicionados, rodada concluída). Conquistas só começam após confirmação no celular.

**Alarme offline:** se um PC ficar inacessível por 30 minutos (15–240, ajustável por PC), o celular avisa uma vez, e de novo quando ele voltar.

## Segurança

- **Desligado por padrão.**
- Cada pedido exige o código; 10 códigos errados bloqueiam o endereço por um minuto. *Novo código* desconecta todos os celulares.
- **Criptografado (0.7.7):** HTTPS com um certificado que o próprio PC cria. O QR traz a impressão digital, então o app só aceita o *seu* PC (pinning) – ninguém no mesmo Wi-Fi consegue escutar. Desde a 0.8.2 o certificado é criado com a biblioteca comprovada `cryptography`/OpenSSL.
- **Novo certificado:** nunca / a cada início (padrão) / a cada X dias ou semanas. Celulares pareados o assumem sozinhos.
- O navegador avisa uma vez por certificado (autoassinado) – é esperado.

## Continua pareado (1.2.2)

- Código de pareamento, senha de pareamento, chave da API Steam, chave IsThereAnyDeal e chave de IA ficam **criptografados** em `config.json` (DPAPI do Windows – só a sua conta do Windows neste PC pode abri-los). Valores em texto puro de versões antigas são criptografados na primeira inicialização. Depois de reiniciar o app ou o PC, o celular simplesmente se conecta de novo.
- O app do celular guarda os pareamentos no armazenamento seguro do celular (Keystore / Keychain).
- **Novo endereço IP?** O app pergunta pelo seu PC na rede de casa (por um ID gerado da senha de pareamento) e adota o novo endereço sozinho. iPhone: apps instalados por sideloading talvez não possam enviar essa busca – digite o novo endereço uma vez.

## Códigos de uso único (1.2.2)

- O app não envia mais o código fixo, e sim um **código de uso único de 8 dígitos** (TOTP, RFC 6238, HMAC-SHA256) que muda a cada 30 segundos e é gerado da senha de pareamento. Um código interceptado não vale nada meio minuto depois.
- Um novo pareamento recebe uma **senha aleatória de 128 caracteres**. *🔑 Senha para códigos de uso único …* cria uma nova ou usa a sua (16–128 caracteres visíveis). Trocá-la desconecta todos os celulares – escaneie o código QR de novo.
- Os relógios do celular e do PC podem diferir um pouco; o app corrige sozinho. A página do navegador continua usando o código de pareamento.

## Configurações do app (1.2.2)

Ícone de engrenagem no app: **Tela inicial** – automática (direto ao PC quando só um é mostrado), sempre a visão geral, o último PC aberto ou um PC fixo. **PCs mostrados** – oculte PCs que você não usa; eles continuam pareados.

## App do celular: direto ao PC principal (2.2.4)

- **A lista de PCs pode ser desativada:** Desativada, o app sempre abre no seu PC principal e a seta no canto superior esquerdo some. Seus outros PCs e a opção de adicionar um PC ficam então na aba de configurações. A opção fica no topo das configurações do app, na tela inicial, onde também se escolhe o PC principal.
- **O caminho é mostrado:** Abaixo do nome do PC você vê agora como o celular está conectado: rede doméstica, Tailscale ou Cloudflare.

## App do celular: ping e novidades (2.2.6)

- **Botão Ping:** Na visão geral, abaixo dos cartões. Toque, espere e aparecem os milissegundos da viagem inteira do celular ao PC e de volta, junto com o caminho usado. Um toque no cartão mostra as últimas medições, o que é medido e as opções.
- **Novidades no app:** Toque na versão do app nas configurações: todas as versões, a mais nova primeiro, no seu idioma, com busca e marcas para a versão do celular e a do PC. Uma cópia fica no celular, então dá para ler também sem internet.

## App do celular: histórico de pings (2.3.3)

- **Cada ping é guardado:** O PC anota cada medição no banco de cache, e o celular carrega o histórico de lá, de um dia, uma semana ou tudo. Um celular novo ou um app reinstalado mostra as medições antigas na hora. No PC você pode desativar isso ou definir por quanto tempo os pings ficam.
- **Duas direções:** Do celular para o PC quem cronometra é o celular; do PC para o celular, o PC. As duas são viagens de ida e volta, pois medir só a ida exigiria dois relógios iguais no milissegundo.

## App para celular: o registro como mini terminal (2.4.8)

- **Carrega como em filme de hacker:** Abra *Registro* e o registro real do PC passa linha por linha. Cada linha de status é medida: o caminho até o PC, a criptografia, a rapidez da resposta do PC e quantas linhas já chegaram, em número e em porcentagem.
- **Continua ao vivo:** As novas linhas aparecem embaixo sozinhas. Role para cima para ler com calma, e um toque leva você de volta à linha mais recente. Dá para copiar o registro inteiro. Depois de reiniciar o programa, o PC também mostra as últimas linhas de antes.
- **Chega de “vazio” por engano:** A página dizia “O registro está vazio” mesmo enquanto carregava ou quando o PC não respondia. Agora ela diz o que está acontecendo e por quê. No iPhone, o fundo volta a ocupar toda a largura.
- **Tudo ajustável:** Velocidade (ou sem show), uma vez por visita ou sempre, verde, âmbar, branco ou a cor do app, número de linhas, tamanho da letra e quebra de linha.

### O log no celular é ao vivo e tão longo quanto você quiser (2.7.4)

- **Em tempo real:** uma linha nova aparece no celular no momento em que o PC a grava, também fora de casa pela sua caixa de correio Cloudflare. Até agora chegavam pacotes inteiros de linhas a cada poucos segundos.
- **Quantas linhas você quiser:** escolha 100, 200, 500, 1000, 2000, 5000 ou todo o arquivo de log, no topo da página do log. Tudo passa voando, e até um arquivo enorme aparece rápido na tela.
- **O arquivo de log inteiro:** o celular agora mostra o que o PC grava no arquivo de log, não só as linhas da janela do programa. Você pode voltar atrás e escolher ao vivo, a cada 3, 5 ou 15 segundos, ou só manualmente.
- **O que é preciso:** PC e app a partir desta versão. Com um PC mais antigo, a página procura linhas novas a cada 3 segundos.

### O log não para mais no meio do carregamento (2.8.3)

- **Chega tudo mesmo:** com “Tudo”, o log podia parar depois de alguns milhares de linhas, porque uma única resposta perdida encerrava todo o carregamento. Com dados móveis, por uma VPN ou pela sua caixa de correio Cloudflare, isso acontece fácil. Agora o app pergunta de novo sozinho e continua exatamente na mesma linha, sem falhas nem repetições.
- **Ele se adapta à conexão:** os pedaços crescem quando ela é rápida e encolhem quando é ruim. Se a conexão ficar fora por mais tempo, tudo o que já carregou permanece, e o log continua sozinho assim que ela volta, ou com “Continuar carregando”. Só o app de celular precisa ser novo.

## Diga ao seu PC o que fazer: comandos de voz no app do celular (3.1.1)

- **Falar ou digitar:** um botão de microfone na visão geral abre a página. “Inicie Portal 2”, “Pare tudo” e “12 jogos ao mesmo tempo” funcionam, e o PC encontra o jogo mesmo que o nome tenha sido entendido pela metade.
- **Primeiro mostra, depois executa:** você vê o que foi ouvido e o que o PC faria, e só o seu toque executa. Se quiser, roda após 3 segundos ou só pergunta em caso de dúvida. Desbloquear conquistas sempre precisa de um toque próprio.
- **Sem serviço novo, sem custos:** o reconhecimento de fala do celular escuta e o seu PC entende a frase, em 41 idiomas. O app Android não tem acesso ao microfone; o iPhone pergunta uma vez.
- **iPhone: também com Siri e Atalhos:** “Comando para GAMING-PC” pede a frase, repete o que entendeu e então executa.

## App Android: refeito do zero com o visual do Pixel (2.5.0)

- **As peças do próprio Google:** O app Android usa agora o design mais novo do Google, o Material 3 Expressive: as cores do seu papel de parede, números grandes, ondas de progresso em movimento e imagens reais dos jogos. Ele parece e se move como os apps de um Pixel.
- **Está tudo de volta:** Todas as páginas, avisos e ajustes vieram junto, além do total de horas ao vivo com duas casas decimais e um bloco para as configurações rápidas. O download cai de 58 MB para menos de 4 MB.
- **Parear mais uma vez:** Instale por cima do app antigo e escaneie de novo o código QR do seu PC. O app lembra você disso. No PC nada muda. O Android 17 também pergunta se o app pode falar com aparelhos da sua rede doméstica.
- **Dois apps de verdade:** Os dois apps agora são escritos na linguagem do próprio celular, o código Flutter em comum acabou. Por isso o arquivo extra para iPhone com iOS anterior ao 17 termina na v2.4.9.

## A retrospectiva do ano agora também está no celular (2.7.7)

- **A ficha funcional do seu PC para folhear com o dedo:** capa, ponto, turnos, tarefas, méritos e carta de recomendação, com os mesmos números do app para desktop. O carimbo também desce aqui, e você sente.
- **Com o Steam Replay:** os números da Steam ficam ao lado dos do seu PC. Quem pergunta à Steam é o PC, então seu login fica no PC.
- **Onde encontrar:** o ano inteiro na página “Biblioteca” e, perto do Ano-Novo, logo na primeira página do app do celular. Também dá para ver anos anteriores.
- **O que você escolheu no PC vale aqui:** nomes ocultos, a carta sóbria e a página do Steam Replay são seguidos. O PC e o app do celular precisam desta versão ou de uma mais nova.

## Painel informativo após uma queda da internet (2.5.1)

- **Painel no celular:** Na próxima vez que você abrir o aplicativo do celular, um painel aparece uma única vez: quanto tempo o PC ficou fora, o que continuou e o que chegou. Uma mensagem avisa quando o PC voltou e como a comparação terminou.

### Marcar as quedas da internet, consultá-las depois e ver todos os endereços IP (2.8.5)

- **Marcou, sumiu:** o aviso de uma queda tem um botão “Marcar como lido”. Depois ele some da visão geral, no PC e em cada celular. Antes ficava lá um dia inteiro.
- **Histórico das quedas:** o PC anota quando a internet caiu, por quanto tempo e se depois tudo chegou ao Steam. PC e celular mostram isso em “Internet e endereços IP”, com a quantidade, o tempo total e a mais longa. Você decide por quanto tempo guardar, se quedas curtas contam e se algo é gravado (*Configurações → Cache*).
- **Qual aparelho tem qual IP:** a mesma página lista os endereços do PC e dos seus celulares: rede doméstica, rede móvel, VPN e o endereço que a internet vê, com o país. Um toque copia. O endereço na internet vem da Cloudflare; dá para desligar.
- **Cloudflare continua Cloudflare:** o app do celular às vezes dizia “rede doméstica” mesmo conectado pela Cloudflare. Ele tomava “ainda não se sabe” por “em casa”. Agora mostra o caminho que a última resposta realmente tomou, e nada enquanto não houver nenhuma.

### Alarme: quanto falta, por quê e como resolver (2.8.6)

- **Chega de “algo está errado”:** o alarme informa cada jogo afetado, com as horas no aplicativo, as horas na Steam, a diferença entre elas e o momento desde o qual a Steam não conta mais. Abaixo está a causa provável, por exemplo uma queda de internet com os horários, no PC e no celular.
- **Reparar com um toque:** “Reiniciar o jogo” encerra o jogo, inicia de novo e recupera o tempo que falta. Com “Reparar automaticamente”, o aplicativo faz isso sozinho, no máximo duas vezes por jogo; depois diz o que mais ajuda. As duas coisas podem ser desativadas, e a página mostra o que foi reparado e se a Steam voltou a contar.
- **Alarme mais cedo:** uma atualização do aplicativo não faz mais a espera começar do zero. Em um jogo já encerrado, 30 minutos faltando bastam para um aviso, em vez de três horas. Os dois limites estão nas configurações.

## O app Android se atualiza sozinho (2.5.2)

- **Atualizações automáticas (Android):** O app procura uma nova versão no GitHub, baixa e instala. Permita uma vez que ele instale apps; a partir do Android 12, ele não pergunta mais. Em celulares mais antigos, o Android pergunta toda vez. O botão para fazer na hora fica no topo das novidades.
- **Do seu jeito:** Instalar sozinho, baixar e perguntar, só avisar ou desligado. Em “Avançado”: com que frequência verifica, só no Wi-Fi, quando pode instalar, só durante o carregamento.
- **Verificado antes de instalar:** O app compara a soma de verificação do arquivo com a do GitHub e a assinatura com a própria. Um arquivo que não confere é excluído.
- **iPhone:** A Apple não permite que um app instalado pelo computador substitua a si mesmo. O app avisa quando há uma nova versão e leva ao arquivo.

## App Android: voltar para uma versão anterior, e um novo nome (2.7.5)

- **Voltar para uma versão anterior:** abra uma versão anterior no registro de mudanças do app Android e toque no botão para voltar. Um aviso diz o que pode dar errado e o que você perde. “Continuar” fica bloqueado por 10 segundos. O app verifica o arquivo do GitHub antes de usá-lo.
- **A partir da v2.7.5 fica tudo:** essas versões se substituem nos dois sentidos, com PCs pareados, configurações e mensagens. O app anota suas configurações antes e, na volta, repõe o que a versão antiga perdeu.
- **Antes da v2.7.5:** o Android só permite depois de desinstalar, e isso apaga os PCs pareados, configurações e mensagens no celular. O app coloca o arquivo verificado em “Downloads” e mostra os três passos que faltam. No PC nada muda.
- **Atualizações automáticas depois:** por padrão o app só avisa sobre novas versões e não sobe de novo sozinho. Você escolhe isso nas configurações avançadas de atualização do app.
- **Novo nome:** o app de celular agora se chama *SIA: Remote Control* no Android e no iPhone, abreviado *SIA Remote* sob o ícone. SIA significa Steam Idle Automation. Seus PCs pareados ficam. No iPhone não há volta, porque a Apple não permite.

## Android: um widget para a tela inicial (3.1.0)

- **O seu PC na tela inicial:** o widget mostra o progresso, o tempo restante e os jogos em andamento com a capa, que se enche de cor conforme a meta se aproxima. Ele se adapta ao tamanho, de uma faixa estreita a uma lista inteira. Um toque abre a página certa ou o jogo, um botão pergunta de novo e outro inicia ou para. O widget só pode parar as conquistas, porque o app pergunta antes de desbloqueá-las.
- **Cada widget com as próprias configurações:** qual PC, tempo de jogo, conquistas, pacotes grátis ou tudo de uma vez, claro ou escuro, transparência, tamanho do texto, número e ordem dos jogos e muito mais. Adicione-o nas configurações do app ou segurando um espaço livre da tela inicial; a partir do Android 12, segure o widget para alterá-lo.
- **Poupa a bateria, também fora de casa:** ele pergunta a cada 30 minutos (ajustável, ou só ao tocar), faz uma pausa com a bateria fraca e funciona também pela sua caixa de correio do Cloudflare. Enquanto o app ou “Avisar na hora” estiver ativo, ele apenas escuta. Se o PC não responder, os últimos números ficam com o horário. Na demonstração ele mostra só o PC inventado.
- **Android: “Mostrar capas dos jogos” pode ser desativado:** nesse caso nem o app nem o widget carregam imagens da Steam. A política de privacidade já prometia essa opção, mas até agora só o app do iPhone a tinha.

## iPhone: o widget alcança o Android (3.1.3)

- **Versão grande, tempo restante e botões:** o widget agora também existe em tamanho grande, e extragrande no iPad, com a lista dos jogos em andamento cuja capa se enche de cor. Ele mostra o tempo restante. Um botão consulta de novo, outro inicia ou para, sem abrir o app. As conquistas só podem ser paradas ali, porque o app pergunta antes de desbloquear.
- **Cada widget com seus próprios ajustes:** segure-o e escolha “Editar Widget”. Qual PC, qual área ou tudo de relance, claro ou escuro, cor, tamanho do texto, número e ordem dos jogos, com que frequência consulta e muito mais.
- **Ele consulta o PC sozinho:** a cada 30 minutos ou como você escolher, também pela sua caixa de correio Cloudflare. No Modo Pouca Energia ele faz uma pausa. Se o PC não puder ser alcançado, os últimos números ficam com o horário.
- **Um widget vazio diz por quê:** um toque leva a uma nova página do app com o motivo, instruções e uma prévia. O arquivo para iPhone agora indica o espaço comum do app e dos widgets, para que AltStore e SideStore possam criá-lo. Com Sideloadly e um Apple ID gratuito, o widget provavelmente continuará vazio.

## Configurações do celular reorganizadas, iguais em todo lugar desde o início (3.1.5)

- **Todas as configurações do PC em um só lugar:** no fim da página do PC no app há agora a entrada “Todas as configurações do PC”. Ela inclui também a página de design do PC, e muitos botões funcionam dali, por exemplo uma nova verificação ou uma mensagem de teste. O que só dá para fazer no PC, como digitar chaves, entrar na conta e apagar, aparece ali pelo nome em vez de simplesmente faltar.
- **As mesmas configurações em todo lugar, ligado desde o início:** logo acima você escolhe se e o que é compartilhado. O PC e os celulares dele agora se acertam sozinhos. O celular avisa uma vez, e um toque desfaz tudo e traz de volta as configurações dele. Quem já disse não fica em paz.
- **Nova chave no PC:** “Sincronizar também os celulares” nas configurações do controle remoto, ligada desde o início. Celulares que não podem mudar configurações ficam de fora.
- **Continuam nunca sendo compartilhados:** design, cores e tudo o que é secreto. Aquilo com que um celular poderia se trancar para fora continua sendo mudado só no PC.

## Apps de Android e iPhone no mesmo nível (3.1.4)

- **Android, sem abrir o app:** o progresso ao vivo pode se limitar a tempo de jogo, conquistas ou pacotes gratuitos, para tudo com um botão e mostra uma contagem regressiva até o próximo jogo concluído. Segurar o ícone do app oferece status, tempo de jogo, pacotes gratuitos e parar.
- **Android, no app:** inicie e pare um jogo direto da lista, compartilhe a página da loja, filtre as conquistas e veja quando você as desbloqueou. Novos ajustes: com que frequência os números se renovam, pergunta antes de parar, vibração e prévia oculta no seletor de apps (a partir do Android 13).
- **iPhone:** as listas continuam carregando sozinhas quando você chega ao fim. Se o iOS bloquear a câmera ou as notificações, o app agora avisa e leva ao ajuste certo em vez de mostrar uma imagem preta ou nada.
- **No mesmo passo:** esses ajustes agora viajam entre Android e iPhone, inclusive quais horas contam para o ranking. Cores e design continuam próprios de cada aparelho. O que só um sistema permite fica nele, por exemplo a atualização automática no Android.

## Um botão Salvar em vez de mudar tudo na hora (3.1.6)

- **Botão Salvar:** as configurações que refazem a lista em execução (minutos por jogo, meta, ordem, exclusões e mais) agora esperam até você tocar em “Salvar”. Salvar para todos os jogos em execução e recomeça com as novas configurações. O tempo já rodado conta.
- **Android e iPhone:** as mesmas configurações têm lá o mesmo botão. Várias alterações vão juntas para o PC.

## Comparar conquistas (3.2.6)

- **Também no Android e no iPhone:** “Comparar conquistas” na página de estatísticas do aplicativo e na página de cada jogo: o ranking, um amigo e cada conquista de um jogo com a data. No PC você decide quais celulares podem ver (`remote_friend_achievements`): como nas horas, todos, os com “Controle”, só os de administrador ou nenhum. No caminho tudo é criptografado, e o celular não guarda nada.

## O app de celular inteiro em tempo real (3.7.1)

- **O que acontece no PC aparece na hora no celular:** cada página que mostra algo do seu PC acompanha sozinha, até uma vez por segundo. Isso vale para a visão geral, as listas, as estatísticas, os downloads e todas as outras. Até agora cada página perguntava de novo a cada poucos segundos.
- **Só as mudanças viajam:** o PC espera até algo ficar diferente e então envia só essa parte. Enquanto nada acontece, quase nada é enviado.
- **De graça também fora de casa:** pela sua caixa postal da Cloudflare, o app agora mantém uma linha aberta enquanto você olha. A Cloudflare conta vinte mensagens nela como uma requisição. O PC também faz a conta: depois de muitas horas no mesmo dia ele envia com menos frequência, a cada 5 e depois a cada 30 segundos, para o limite gratuito bastar.
- **Configure a caixa postal mais uma vez:** a linha aberta precisa da nova versão dela. O PC avisa, são poucos cliques e nenhum celular precisa ser pareado de novo. Até lá, fora de casa o app pergunta a cada poucos segundos, como antes.
- **Android e iPhone:** os dois apps sabem fazer isso. Nas configurações do app, “Atualizar em tempo real” oferece “Sempre”, “Só pelo caminho direto” e “Desativado”. Ainda não foi testado em um iPhone de verdade.

## Uma noite de jogos com seus amigos da Steam (3.6.7)

- **No Android e no iPhone:** os mesmos grupos, filtros e sorteio, também na demonstração. No PC você decide quais celulares podem ver (`remote_night`): como nas horas, todos, os com “Controle”, só os de administrador ou nenhum. Os nomes viajam criptografados, e o celular não guarda nada disso.
- Os nomes dos seus amigos e os jogos que eles têm vão então deste PC para o celular, sempre pela linha criptografada. A Steam já mostra os dois a todo mundo, e o celular não guarda nada disso.

## Compare o tempo de jogo com amigos também no celular (3.2.1)

- **Android e iPhone:** a comparação com seus amigos do Steam agora abre na página de estatísticas do app: sua posição, quem está logo acima e logo abaixo, todos em ordem e cada jogo ao lado do amigo que mais jogou. Todas as horas ou as últimas duas semanas, com busca.
- **Um amigo:** toque em um nome para ver lado a lado cada jogo que vocês dois têm, todos ou só aqueles em que um está na frente. “Ler de novo” pergunta outra vez ao Steam, pelo PC.
- **Os nomes continuam nas suas mãos:** eles só vão para celulares pareados e só pela linha criptografada, e o celular não guarda nada. No PC você escolhe quais celulares podem vê-los: todos, os que podem controlar, só os de administrador ou nenhum (`remote_friends`).

## Os dois tempos no celular: para os jogos atuais e com todos os pacotes grátis (3.7.2)

- **Metade do caminho, sem enganação:** enquanto o Free Packages está rodando, a página Tempo de jogo do celular mostra dois tempos, cada um com sua porcentagem, igual no Android e no iPhone: até os jogos atuais terminarem e até terminar também tudo o que o Free Packages ainda vai trazer. Abaixo aparece quantos pacotes ainda vão chegar e quando tudo deve estar pronto. A página do navegador também mostra isso.
- **Uma estimativa para todos:** o aplicativo de desktop, os celulares e a página do navegador agora calculam com os mesmos números. Até agora os celulares não sabiam que o Free Packages continua adicionando jogos nem que as conquistas tiram vagas do tempo de jogo.

## O login na Steam pelo celular funciona de novo, com aviso antes de expirar (3.7.3)

- **A Steam quer ver com os próprios olhos:** o app da Steam não aceita mais um link de login aberto por outro app, ele exige a leitura do código. Por isso o PC agora mostra o código QR grande na frente de tudo, e o app do celular leva ao leitor da Steam, igual no Android e no iPhone. Se o app da Steam estiver em um segundo aparelho, o próprio celular pode mostrar o código.
- **Avisado antes de a luz apagar:** se o login não consegue mais se renovar sozinho, por exemplo depois de um Windows novo, o PC e o celular avisam enquanto ele ainda vale, com as horas que restam. Até agora ele simplesmente parava um dia depois. As duas coisas podem ser desligadas.

## O tempo de jogo é montado com blocos, na própria página (3.1.7)

- **Blocos em vez de uma longa lista de configurações:** o que roda, por quanto tempo e em que ordem agora se escolhe na própria página Tempo de jogo. Um plano é feito de blocos que rodam um depois do outro, por exemplo: primeiro os jogos pagos até 36 a 384 horas, depois todos os gratuitos até 10 horas. Você pode guardar vários planos e alternar entre eles.
- **Android e iPhone:** os mesmos blocos abrem na página Tempo de jogo do aplicativo.

## Vigia de cartas (3.3.1)

- **Também no Android e no iPhone:** a página das cartas mostra quando o PC olhou, quando vai olhar de novo e o que está esperando. Todas as configurações também estão lá.

## Acompanhar e guardar seus mods da Oficina (3.5.9)

- **No Android e no iPhone:** a mesma lista com busca e filtros, também na demo. Dali você pode iniciar uma nova verificação ou uma cópia; os arquivos ficam sempre no PC e pastas nunca são enviadas.
- Os celulares veem os mods com estado e tamanho, nunca uma pasta deste PC. As cópias ficam sempre no PC. Jogos ocultos continuam ocultos.

## Programas que começam e terminam com seus jogos (3.5.8)

- **No Android e no iPhone:** você vê quais programas estão abertos e o que aconteceu por último, também na demo, e pode ligar ou desligar cada um. Um celular não pode adicionar nem iniciar programas e nunca vê arquivos ou pastas.
- O celular vê os nomes dos programas, se estão abertos e o que aconteceu, nunca um arquivo ou pasta. Celulares que podem controlar ligam ou desligam um programa, mas não adicionam nem iniciam nenhum.

## Seus jogos de outras lojas, comparados com a Steam (3.5.6)

- **No Android e no iPhone:** a mesma lista com busca e filtros, também na demonstração. Pastas nunca são enviadas, jogos ocultos ficam de fora e você decide quais celulares podem ver.
- O celular recebe os nomes, as lojas, se um jogo está instalado, suas horas e a coincidência com a Steam. Nunca uma pasta. Jogos ocultos ficam de fora.

## Suas próprias notas, avaliações e estados para cada jogo (3.5.5)

- **No Android e no iPhone:** ler, escrever, avaliar e fixar do sofá, também na demonstração. Se a nota foi alterada no PC nesse meio-tempo, nada é sobrescrito e você é avisado. O celular não guarda cópia, e você decide quais celulares veem as notas.
- O celular recebe tudo o que você escreveu, suas avaliações, os estados e suas horas, sempre criptografados. Ele não guarda nada. Celulares que podem controlar também podem escrever. Jogos ocultos ficam de fora.

## Ver os jogos salvos na sua Nuvem Steam e copiá-los para o PC (3.5.3)

- **No Android e no iPhone:** a mesma lista com busca e filtro, também na demonstração, e um botão para o PC copiar um jogo ou todos. As cópias sempre ficam no PC, e o celular não vê nomes de arquivos.
- Os celulares veem os jogos com a quantidade e o tamanho dos arquivos, nunca nomes ou conteúdo. As cópias vão sempre para o PC. Jogos ocultos ficam de fora.

## Quantas pessoas estão jogando os seus jogos agora (3.5.2)

- **No Android e no iPhone:** a mesma lista com busca e filtro, também na demonstração. Jogos ocultos ficam de fora.
- O celular recebe os nomes dos seus jogos, quantas pessoas jogam e suas horas. Jogos ocultos ficam de fora.

## Ver, mudar e recuperar as opções de inicialização de todos os seus jogos (3.5.0)

- **No Android e no iPhone, só para ler:** uma opção de inicialização pode abrir qualquer programa, então nenhum celular pode mudá-la. O PC oculta senhas e chaves antes de enviar.
- Só para ler: uma opção pode iniciar qualquer programa, por isso elas só mudam no PC. Senhas e chaves aparecem ocultas, jogos ocultos ficam de fora.

## Ver quais DLCs faltam nos seus jogos e quanto custam (3.4.9)

- **Também no Android e no iPhone:** a página “DLCs dos seus jogos” na biblioteca mostra as mesmas listas. O celular não guarda nada disso.
- O celular recebe os nomes e preços dos DLCs que faltam e quantos DLCs você tem de cada jogo. Jogos ocultos ficam de fora.

## Ver quais dos seus jogos não dá mais para comprar (3.4.7)

- **Também no Android e no iPhone:** a página “Fora de venda” na biblioteca mostra a mesma lista. O celular não guarda nada disso.
- O celular recebe os nomes desses jogos, desde quando sumiram e suas horas neles; se quiser, também os da lista de desejos. Jogos ocultos ficam de fora.

## Os downloads do Steam num relance (3.4.6)

- **No Android e no iPhone também:** a página “Downloads do Steam” na biblioteca mostra o mesmo. Um celular que pode controlar pode fazer o idle dar lugar ou continuar. O celular não guarda nada disso.
- O celular recebe o nome e o tamanho do que o Steam baixa e baixou, a velocidade e se o idle dá lugar. Nenhuma pasta. Um celular com permissão de controle pode fazer o idle dar lugar ou continuar.

## Dar conta da pilha da vergonha (3.4.4)

- **Também no Android e no iPhone:** a página “Pilha da vergonha” na biblioteca mostra as mesmas listas. Um celular que pode controlar também pode definir o estado de um jogo. O celular não guarda nada disso.
- O celular recebe os nomes dos seus jogos com o estado, suas próprias horas, a duração e quando você realmente jogou pela última vez. Ele também pode definir o estado de um jogo.

## Uma estante com as suas conquistas mais raras (3.4.3)

- **Também no Android e no iPhone:** a página “Estante de troféus” na biblioteca mostra as mesmas listas e a opção. O celular não guarda nada disso.
- O celular recebe os nomes das suas conquistas mais raras com o jogo, os pontos e as somas. Jogos ocultos ficam de fora.

## Um diário do que você jogou de verdade (3.4.1)

- **Também no Android e no iPhone:** a página “Diário de jogo” na biblioteca mostra as mesmas listas. O celular não guarda nada disso e não pode excluir nada.
- O celular recebe quando e por quanto tempo você jogou cada jogo, e as horas reais da sua biblioteca. Nada pode ser alterado ou excluído pelo celular.

## Quais jogos podem sair quando um disco está cheio (3.4.0)

- **Também no Android e no iPhone:** a página “Liberar espaço” na biblioteca mostra cada disco e a mesma lista. Celulares que podem controlar o PC podem proteger um jogo. Nada pode ser desinstalado pelo celular.
- O celular recebe o nome curto de cada disco, o espaço livre e, por jogo, nome, tamanho, horas próprias, última partida e idade do backup dos saves. Nenhuma pasta. Nada pode ser desinstalado pelo celular.

## As capturas de tela vão sozinhas para a sua própria pasta (3.3.8)

- **Também no Android e no iPhone:** a página “Capturas de tela” na biblioteca mostra quantas imagens cada jogo tem e quantas estão copiadas. Celulares que podem controlar o PC podem mandar copiar as novas. As miniaturas no celular ficam desligadas até você permitir no PC, porque capturas podem mostrar conversas ou nomes.
- Para esses celulares vão só os nomes dos jogos, quantidades, datas e tamanhos. Um celular que pode controlar também pode mandar copiar as novas imagens.
- Desligado até você ligar, porque capturas podem mostrar conversas ou nomes. Só é enviada a miniatura do Steam, com cerca de 200 pixels de largura, pela conexão criptografada e só quando você abre um jogo no app. O celular não a guarda.

## A verificação do Steam percebe quando o Steam muda algo (3.3.7)

- **Também no Android e no iPhone:** a página “Verificação do Steam” na biblioteca mostra cada linha, com o que precisa de atenção primeiro. Celulares que podem controlar o PC podem iniciar uma verificação. No PC você escolhe quais celulares veem a página.
- A página só mostra quais respostas estão como esperado, nunca o que dizem.

## Seu nível Steam e o caminho mais barato para subir (3.3.5)

- **Também no Android e no iPhone:** a página “Nível Steam” na biblioteca mostra nível, meta e lista. Celulares que podem controlar o PC podem fazer com que ele pergunte de novo ao Steam e procure conjuntos mais baratos. No PC você escolhe quais celulares veem a página.
- Para esses celulares vão seu nível, seus XP e as insígnias do caminho mais barato. Um celular que pode controlar também pode fazer o PC perguntar de novo ao Steam.

## Os jogos salvos fazem backup sozinhos (3.3.4)

- **Também no Android e no iPhone:** a página “Saves” na biblioteca mostra quais jogos têm backups, de quando são e o tamanho. Celulares que podem controlar o PC podem iniciar um backup ali. Nenhum arquivo vai para o celular, e a restauração é feita só no PC.
- Para esses celulares vão só os nomes dos jogos e a data e o tamanho dos backups, nunca um arquivo. Um celular que pode controlar também pode iniciar um backup.

## Preços desejados para sua lista de desejos (3.3.3)

- **Também no Android e no iPhone:** a página “Lista de desejos e alerta de ofertas” na biblioteca mostra preços, menores preços e o fim das ofertas, com busca e filtros. Celulares que podem controlar o PC podem definir preços desejados ali. No PC você escolhe quais celulares veem a lista, e o celular não guarda nada.
- A lista, os preços e os seus desejos vão então deste PC para esses celulares, só pela linha criptografada. Para mudar um desejo, o celular precisa poder controlar.

## Comprar cartas que faltam (3.2.7)

- **Também no Android e no iPhone:** “Comprar cartas que faltam” nas estatísticas e na página das cartas. O PC faz as contas, o celular abre a página do Steam no navegador, onde você precisa estar conectado.
- No Steam, confira os preços e aperte o botão lá. O Steam cria ordens de compra e precisa de saldo suficiente na sua Carteira Steam. As cartas compradas não podem ser vendidas nem trocadas por uma semana. Ordens de compra ainda abertas não são contadas aqui.
- **Todos, não só os dez primeiros:** o PC agora lê aos poucos os preços de todos os conjuntos que servem, com o celular aberto ou não. Ele pergunta devagar o bastante para a Steam, então uma lista longa leva algumas horas. Depois de reiniciar, continua de onde parou. (3.9.8)
- **Um preço antigo continua visível, com a data:** antes ele sumia depois de seis horas e voltava a ser “preço desconhecido”. O carrinho continua nunca sendo preenchido com preços antigos: antes disso o PC pergunta de novo à Steam. (3.9.8)
- **Você vê até onde chegou:** PC e celular mostram, por exemplo, “120 de 507” e dizem por que um preço ainda falta. (3.9.8)
- **Primeiro, terminar o que foi começado:** a lista agora mostra só o que falta para a próxima insígnia de cada conjunto, então 22 cartas por conjunto viram um punhado. A conta até o nível de insígnia escolhido fica a um toque. (4.0.1)
- **Ordene do seu jeito:** menos cartas faltando, mais baratos, mais jogados ou por nome, agora também no celular. (4.0.1)
- **O que isso rende:** a página diz quantas insígnias, e mais ou menos quanto dinheiro, o próximo nível do Steam exige, e quantos XP todos os conjuntos abertos dão juntos. Conjuntos completos e cartas que ainda caem de graça são contados à parte. (4.0.1)

## Invisível para os amigos (3.2.9)

- **Também no Android e no iPhone:** as páginas de tempo de jogo e conquistas mostram se você está oculto, e “Me mostrar agora” ou “Me esconder de novo” muda isso nesta sessão. Todas as configurações também estão no celular.
- Enquanto os jogos rodam, o Steam mostra você offline para os amigos. Depois, seu status anterior volta. O perfil não muda: as horas e os jogos recentes continuam visíveis lá, conforme suas configurações de privacidade.

## Preços pagos (3.3.0)

- **Também no Android e no iPhone:** a página “Preços pagos” na biblioteca mostra somas, compras e prazos, com busca e filtros. Só celulares de administrador a veem enquanto você não escolher outra coisa no PC, e o celular não guarda nada.
- O que você comprou e quanto custou vai então deste PC para esses celulares, só pela linha criptografada. Nenhum dado de pagamento é lido ou enviado.

## Vender o inventário inteiro no seu ritmo (3.2.5)

- **Android e iPhone:** enquanto o PC vende, a página inicial mostra o mesmo com pausa, parar e ritmo. O celular nunca inicia uma venda nem confirma nenhuma.
- **Para o Steam Guard acompanhar:** se quiser, uma pausa maior após certo número de itens, uma espera enquanto houver ofertas demais sem confirmação e a ordem à sua escolha (como na lista, mais caros ou mais baratos primeiro, jogo por jogo). Quem confirma continua sendo você, no aplicativo Steam.

## Ocultar jogos avulsos em todas as listas (3.2.2)

- **Android e iPhone:** toque em um jogo e depois em “Ocultar jogo”. A página *Listas* mostra quantos estão ocultos e traz de volta um ou todos.
- **Ele continua rodando:** um jogo oculto ainda acumula horas e ainda conta nos totais. Essa é a diferença para a lista de exclusão, que para um jogo mas continua mostrando.

## App Android: experimente sem PC (2.9.0)

- **Demonstração:** *Experimentar a demonstração* na página inicial vazia (ou no fim das configurações do app) abre um PC inventado com jogos inventados. Todas as páginas podem ser abertas e usadas, nada é enviado. O app para iPhone já tinha isso.
- **O que o app faz, em um só lugar:** No fim das configurações do app você encontra agora para que ele serve, o que dizem as regras da Steam, a política de privacidade e o código-fonte.
- **Pronto para o Google Play:** Cada versão agora também traz o arquivo para a loja (`Google-Play.aab`). O app dentro dele não tem atualização própria, porque lá o Google Play cuida disso. O app do GitHub continua se atualizando sozinho.
- **Na demonstração você só vê a demonstração:** enquanto ela está aberta, as notificações, a mensagem permanente, o bloco e os widgets tratam só do PC inventado. O seu PC de verdade continua trabalhando, mas o celular não fala dele. Ao sair da demonstração ele volta sozinho, e o tempo nela não conta como queda. Se você deixar a demonstração aberta e guardar o celular, o seu PC volta a avisar depois de cerca de uma hora. (2.9.9)
- **Android: “Progresso ao vivo” desliga na hora:** o progresso na barra de status ficava até quatro minutos depois de desativado, porque o celular ainda esperava uma resposta do PC. Agora ele some logo e não volta, nem ao desativar e ativar as notificações. A pequena mensagem silenciosa pertence a “Avisar na hora”; o Android a exige enquanto a linha está aberta. (2.9.9)

## Gerenciar celulares: cada um com chave e permissões próprias (2.5.7)

- **Cada celular por si:** *Configurações → Controle pelo celular* lista todos os celulares pareados com nome, aparelho, quando foram vistos por último e por qual caminho. Cada um pode ser renomeado e desconectado sozinho; os outros continuam pareados.
- **Permissões:** Só ver, Controlar ou Admin para cada celular. Só um celular admin pode gerenciar os outros. O PC confere as permissões em cada pedido; o app apenas esconde o que não é permitido.
- **Desconectado é fora, também na rua:** Cada celular tem agora sua própria chave para o PC e para a caixa postal da Cloudflare. Até agora, um código novo não fechava a caixa para os celulares antigos. O PC pede para configurar uma caixa mais antiga mais uma vez; os celulares nem percebem.
- **Sem parear de novo:** Celulares já pareados continuam funcionando e buscam a chave sozinhos com o novo app. Um celular desconectado avisa com gentileza e oferece parear de novo.
- **Também sem janela:** `steam-idle phones` faz o mesmo na linha de comando, e um celular admin faz no app.

## As configurações do programa no celular (2.9.8)

- **Quase todo botão, número e opção do programa do PC agora está no celular:** em *Configurações → Configurações do programa*, com as mesmas páginas da janela. O que você muda vale na hora no PC, em casa e fora.
- **Buscar em vez de rolar:** uma busca passa por todas as páginas. Cada configuração diz o que faz e o que é recomendado, e um toque traz a recomendação de volta.
- **Você decide quem pode:** celulares somente leitura apenas olham. *Celulares com “Controlar” podem mudar as configurações do programa* pode ser desligado. As páginas de acesso, logins e outros serviços sempre precisam de um celular admin.
- **Ainda só no PC:** tabelas, logins, botões, o visual e algumas coisas que poderiam trancar você do lado de fora. Senhas e chaves nunca viajam, o celular só vê se há uma guardada. O resto vem aos poucos.

## Nome deste aparelho (2.7.3)

- **Chega de “iPhone” sem nome:** o PC agora mostra sozinho o modelo exato, por exemplo “iPhone 17 Pro”. Celulares já pareados informam isso no próximo contato com o PC, sem parear de novo.
- **O nome dos Ajustes do iPhone:** a Apple o esconde dos apps. O app Atalhos pode lê-lo e repassá-lo: *Configurações → Nome deste aparelho* no app do celular mostra os quatro passos. Com uma automação, ele se mantém atualizado sozinho.
- **Ou um nome seu:** no mesmo lugar você pode digitar um ou mostrar sempre o modelo. Um nome dado no PC tem prioridade.

### Celulares Android mostram o modelo (2.8.7)

- **“Galaxy S24 Ultra” em vez de “SM-S928B”:** na lista de celulares, um aparelho Android agora aparece sozinho com o nome do modelo com que é vendido. O app traz mais de 12.000 celulares e tablets da lista pública do Google, nada é consultado online.
- **Você decide:** *Configurações do app → Nome deste aparelho* oferece o modelo (recomendado), o nome das configurações do Android ou um nome seu. Um nome dado no PC tem prioridade.
- **Com o fabricante, se quiser:** uma nova chave transforma “Pixel 8” em “Google Pixel 8” e “iPhone 17 Pro” em “Apple iPhone 17 Pro”. Ela existe no Android e no iPhone e começa desativada.
- **Sem parear de novo:** celulares já pareados informam isso na próxima vez que alcançarem o PC. A partir de agora também informam um novo nome ou uma nova versão do Android.
- **iPhone: a opção do fabricante à vista:** “Mostrar o fabricante antes do modelo” agora fica direto em *Configurações do app*, e não só atrás de “Nome deste aparelho”. Se o seu celular usa um nome próprio, a opção avisa que no momento não muda nada. O Android também avisa. (2.9.3)

## Mensageiro entre o PC e os celulares, com criptografia de ponta a ponta (2.5.8)

- **Escrevam um para o outro:** A nova página *Mensageiro* envia mensagens do PC para o celular e de volta. Com vários celulares há conversas individuais e grupos, também de celular para celular. Em casa pelo Wi-Fi, na rua pela sua própria caixa postal do Cloudflare.
- **Criptografia de ponta a ponta:** O aparelho de quem envia lacra cada mensagem, e só os destinatários conseguem abri-la. Nem o Cloudflare nem, entre dois celulares, o PC no meio conseguem ler. Chaves antigas são jogadas fora regularmente, e um celular desconectado não recebe mensagens novas.
- **Ultrassecreto:** Cubra as mensagens até alguém tocar nelas, faça com que se destruam depois de lidas, compare um número de segurança de 60 dígitos ou destrua tudo com um botão.
- **Você decide:** O que uma notificação revela, se os outros veem que você leu, por quanto tempo as mensagens ficam e com que frequência as chaves mudam. “O que é protegido” diz no app o que é seguro e o que não é.

**O que é protegido**

- Cada mensagem é lacrada no aparelho de quem envia e só abre no de quem recebe (HPKE com X25519 e AES-256, assinada com Ed25519). Nem a Cloudflare nem, entre dois celulares, o PC no meio conseguem ler.
- O PC vê quem escreve para quem, quando e mais ou menos quanto. A Cloudflare só vê que algo passa.
- As chaves das cartas são trocadas regularmente e jogadas fora. O que alguém gravar hoje não abre mais daqui a algumas semanas, nem com um aparelho roubado.
- Não protegido: um aparelho desbloqueado ou infectado, capturas de tela, alguém olhando por cima do ombro. Até você comparar o número de segurança, a primeira chave vale na confiança. Futuros computadores quânticos poderiam abrir cartas gravadas.
- Com as mesmas configurações em todos, os aparelhos participantes trocam suas configurações, lacradas como qualquer mensagem. Nenhum participa sem um sim no próprio aparelho. Quem participa também pode mudar configurações dos outros, por exemplo quando mensagens antigas são apagadas.
- Nenhum especialista externo verificou este mensageiro. Para códigos nucleares de verdade, continue usando o telefone vermelho.

**Mensageiro: as mesmas configurações em todos os aparelhos (2.9.5)**

- **Um botão, e todos os aparelhos ficam de acordo:** ative “Mesmas configurações em todos os aparelhos” nas configurações do mensageiro. O que você muda em um aparelho, por exemplo por quanto tempo as mensagens ficam, muda também no PC e em cada celular que participa, tanto em conversas a dois quanto em grupos.
- **Uma pergunta só, e nunca mais:** cada um dos outros aparelhos mostra a pergunta uma vez, e nada muda ali antes do seu sim. Depois funciona sozinho, também fora de casa. Um aparelho que estava desligado se atualiza assim que voltar a ficar online.
- **Grupos também:** você pode renomear um grupo e mudar quem está nele a partir de cada aparelho que participa, não só daquele que o criou.
- **Você decide o que é compartilhado:** em “O que este aparelho compartilha com os outros” cada aparelho pode guardar certas configurações só para si ou sair a qualquer momento. As configurações viajam lacradas como cada mensagem. Todos os aparelhos precisam desta versão.

**As mesmas configurações em todos os aparelhos, não só no mensageiro (2.9.7)**

- **Uma mudança, e vale em todo lugar:** “Mesmas configurações em todos os aparelhos” agora tem página própria nas configurações do PC e dos celulares. Além do mensageiro, inclui sobre o que você é notificado, o registro, o ping, o histórico de mudanças, as atualizações, o caminho até o PC e mais. O PC participa com as configurações que tem em comum com os celulares.
- **O que fica em cada aparelho:** aparência, cores, tamanho do texto, logins, chaves e pastas nunca são compartilhados. Em “Compartilhado das outras configurações” cada aparelho também pode deixar assuntos inteiros de fora.
- **Já estava ativado?** Então cada aparelho pergunta mais uma vez se as outras configurações também podem participar. Até o seu sim, só o mensageiro é compartilhado. Todos os aparelhos precisam desta versão.

## App de iPhone com Liquid Glass (1.4.2)

- Desde a 1.4.2 o app de iPhone é nativo (SwiftUI). No **iOS 26** ele aparece no *Liquid Glass* da Apple; no iOS 17–18, em vidro fosco. Instale `…-iOS-unsigned.ipa` com o Sideloadly como antes – seus PCs pareados continuam.
- **Ajustes → Visual** escolhe o estilo (automático, Liquid Glass, vidro fosco, cartões sólidos), vidro transparente ou normal, cor de destaque, fundo (aurora, degradê, capa de jogo, liso), escuro/claro e vibração. **Avançado** abre raio, espaçamento, fusão, barra de abas e de status (iOS 26), capas, anel ou barra, atualização, tamanho do registro e *perguntar antes de parar*. Os valores recomendados estão marcados.
- O ícone segue a tela de início: claro, escuro, colorido e, no iOS 26, vidro transparente ou colorido. iPhones abaixo do iOS 17 podem usar a versão Flutter clássica (`…-iOS-Flutter-classic.ipa` no ZIP All-Files da v2.4.9, a última).

## App do iPhone com todos os detalhes e novo design (2.0.5)

- **Cada cartão se abre:** Tempo de jogo, conquistas, Free Packages, biblioteca, horas totais, alarme e eventos da Steam agora têm cada um a sua página. Cada jogo também, com preço, duração, ProtonDB e suas conquistas. As secretas ficam cobertas até você tocar nelas. O app Android tem as mesmas páginas.
- **Novo visual para o iOS 27:** As capas se enchem de cor de baixo para cima até a meta, números grandes mostram de relance o que está acontecendo, e cartões e botões são de Liquid Glass. iPhones mais antigos, a partir do iOS 17, recebem vidro fosco.
- **Também fora do app:** Atividade ao vivo na tela bloqueada e na Dynamic Island, widgets, botões na Central de Controle, Siri e Atalhos, e vibração. Tudo pode ser desligado ou ajustado nas configurações.
- **Com sinceridade:** Instalados com o Sideloadly, os widgets provavelmente mostrarão só um aviso em vez de números, porque falta ao arquivo sem assinatura a permissão da Apple para uma pasta compartilhada. Até agora os extras só rodaram no simulador da Apple, não em um iPhone real.

## App para iPhone: nome, demo e AltStore (2.0.6)

- **Novo nome no iPhone:** o app agora se chama *Idle Remote*. Não é um produto oficial da Valve. O programa de PC e o app Android mantêm seus nomes, e seus PCs pareados continuam.
- **Testar sem PC:** a demo, na tela inicial ou em *Sobre*, abre todas as páginas com um PC e jogos inventados. Um aviso diz isso, nada vai para a Steam, e um segundo conta como um minuto.
- **TestFlight e AltStore PAL estão preparados, mas ainda não abertos.** É preciso uma conta paga da Apple e a verificação de cada versão pela Apple. Até lá, instale com o Sideloadly como antes. O AltStore PAL só existe na UE, no Japão e no Brasil.

## Notificações – direto do app do celular (2.3.7)

- **Android: na hora e sem outro app:** O app do celular mantém sua própria linha com o PC, em casa diretamente e na rua pela sua própria caixa postal. O Android mostra para isso um pequeno aviso silencioso, que você pode ocultar. Você escolhe o que é avisado.
- **iPhone: preparado, ainda não pronto:** O push de verdade precisa de uma conta paga de desenvolvedor da Apple e de uma chave na sua própria caixa postal do Cloudflare. Até lá, o iOS decide quando o app pode verificar, então um aviso pode atrasar.
- **Botão de teste:** No PC e no app do celular. O app ntfy continua como outro caminho, mas não é mais necessário.
- **Se você usa a caixa postal:** Configure-a mais uma vez no PC, e os avisos chegam na hora também na rua. Os celulares continuam pareados.

**O app do celular avisa sobre novas versões (4.0.2)**

- **Seu celular avisa quando sai uma nova versão:** a notificação diz qual é a versão e, em uma linha, o que há de novo, no idioma do app. Um toque abre a lista de novidades.
- **Sem outra enxurrada:** a primeira versão é avisada na hora, e tudo o que vier nas seis horas seguintes chega junto em uma só notificação. Também pode ser uma vez por dia, cada uma separada ou nenhuma.
- **Android e iPhone:** os dois apps fazem isso. Sem o push da Apple, é o iOS que decide quando um iPhone pode verificar, então lá a notificação pode chegar horas depois. O app diz isso ao lado do botão.
- **É o seu PC que encontra a versão:** o aplicativo para desktop a repassa assim que os arquivos estão prontos, mesmo que ele tenha acabado de se atualizar. Para isso, a busca por atualizações dele precisa estar ligada.

**Notificações: uma mensagem em vez de 29 e configurações mais arrumadas (2.9.6)**

- **Uma mensagem em vez de 29:** novos pacotes grátis e jogos concluídos são reunidos e chegam juntos, por exemplo “29 novos pacotes grátis 💸”, com os primeiros nomes embaixo. Os pacotes que o programa adiciona sozinho assim que aparecem agora também são contados.
- **Primeiro o quê, depois quando:** a página de notificações do app do celular agora pergunta nesta ordem sobre o que você quer ser avisado e quando: assim que tudo estiver calmo, em intervalos fixos, uma vez por dia ou na hora. O “quando” vale para todos os celulares deste PC e pode ser mudado no celular e no PC.
- **Para amigos do spam:** uma mensagem por pacote continua existindo, como “Na hora, um por um (muitas mensagens)”. Só não é mais o padrão.
- **O ntfy foi para o fundo:** o app extra está recolhido e mais bem explicado. No Android ninguém precisa dele, o app do celular avisa sozinho. Ele só ajuda no iPhone, se as mensagens tiverem de chegar na hora.

## Push no celular (1.8.8)

Chega mesmo com o app do celular fechado ou quando você está fora de casa. O app gratuito ntfy mostra as mensagens. Elas passam pelo servidor dele, que pode lê-las e vê o endereço de internet deste PC.

1. Instale o app gratuito ntfy no celular (App Store ou Google Play).
2. Toque em + e digite o nome do canal abaixo.
3. Envie um teste.

- **Como funciona:** a Apple não permite push em apps instalados com o Sideloadly, por isso o app gratuito *ntfy* (iPhone e Android) recebe as mensagens. Ative, digite o canal privado uma vez no ntfy e envie um teste.
- **Alarme quando o PC se cala:** se o PC travar ou ficar sem energia ou internet, o celular toca após 30 minutos (ajustável). O alarme fica pronto no servidor, e o PC vai adiando enquanto estiver vivo.
- **Também pelo celular:** os apps móveis têm uma nova seção que ativa o push, mostra e copia o canal e envia um teste.
- **Você decide:** desativado por padrão, porque as mensagens passam pelo servidor ntfy. Dá para ajustar o que é avisado, horas de silêncio, agrupamento, importância, limite diário, servidor próprio e mais, também no modo servidor sem janela.
- O ntfy.sh limita as mensagens por endereço de internet e dia. Atrás de uma VPN, você divide esse limite com estranhos. Com uma conta ntfy gratuita e o token dela, você tem a sua própria cota.

## Relatório de bom dia (1.9.6)

Uma mensagem curta toda manhã: horas somadas desde o último relatório, novos jogos grátis, conquistas e erros. O que passa por um servidor push externo contém só números, a menos que você permita nomes de jogos ali.

- **Toda manhã no seu celular:** quantas horas se somaram desde o último relatório e em quais jogos, novos jogos grátis, conquistas, erros e o que está rodando agora. O relatório chega no aplicativo do celular e também pelo ntfy, se as mensagens push estiverem ativadas.
- **Nada é contado duas vezes:** o programa guarda uma imagem da sua biblioteca e compara na manhã seguinte. Paradas, pausas e atualizações no meio não mudam nada.
- **Pouca coisa sai da sua casa:** o que passa pelo servidor ntfy contém só números. Nomes de jogos só vão para lá se você mesmo ativar isso.
- **Você decide:** hora e dias, conteúdo, quantos nomes, com quanto atraso ainda pode chegar se o PC estava desligado, nenhuma mensagem se nada aconteceu. Um botão mostra o relatório a qualquer momento.

## Login na Steam pelo celular (2.0.3)

Quando o Free Packages precisa de um novo login, um toque no app do celular o inicia. O PC mostra um código QR, você o escaneia com o app oficial da Steam e confirma lá. Nenhuma senha passa por este programa. Precisa do controle remoto criptografado.

- **Começar no celular, escanear no PC:** quando o login na Steam expira, o app do celular mostra qual PC está pedindo. Um toque e esse PC mostra um código QR, você o escaneia e confirma no app oficial da Steam, e o Free Packages continua de onde parou.
- **Sua senha fica com a Steam:** Ela nunca passa por este programa. O link só trafega pela conexão criptografada até o celular, nunca pelo ntfy nem para o registro. Confirme apenas se você mesmo acabou de tocar.
- **Renova-se sozinho:** O PC guarda o login confirmado criptografado com AES-256 e o renova sem navegador. Dá para desativar. Também se ajustam o aviso ao celular, o tempo de espera e o nome que a Steam mostra.
- **Com sinceridade:** Pedir o link à Steam foi testado de verdade. Tudo depois da confirmação só foi testado até agora com uma Steam simulada.

## Steam Deck (1.9.2)

Um plugin para o [Decky Loader](https://decky.xyz/) mostra o status do idle no Modo de Jogo. O Deck só observa e dá comandos; o idle continua acontecendo no PC.

1. **Obter o Decky:** instale o Decky Loader no Modo Desktop, se ainda não tiver.
2. **Baixar o plugin:** ainda no Modo Desktop, baixe `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` da versão. Não descompacte.
3. **Instalar:** de volta ao Modo de Jogo, botão **…** → Decky (ícone de tomada) → engrenagem. Ative o modo desenvolvedor nas configurações gerais e escolha *Developer → Install Plugin from ZIP File → Browse*.
4. **Parear:** ative o controle pelo celular no PC. No plugin, escolha *Procurar na rede local* ou digite o endereço, compare a impressão digital com a do PC e digite o código de 8 caracteres.

- **Mostra:** tempo de jogo, conquistas e pacotes grátis com progresso e tempo restante, os jogos em execução e por que algo está pausado. Um ponto no ícone resume: verde = em execução, amarelo = aguardando, cinza = desligado, vermelho = PC inacessível.
- **Avisos:** meta atingida, tudo pronto, pacotes adicionados, parado; mais em *Configurações* e outras opções em *Avançado*.
- **Segurança:** a mesma criptografia, verificação do certificado e códigos de uso único do app de celular. O pareamento fica no Deck em um arquivo que só o usuário do Deck pode ler; o arquivo em si não é criptografado. *Novo código* ou uma nova senha no PC bloqueia um Deck perdido.
- **Atualizações:** o Decky não atualiza sozinho plugins instalados por ZIP. Instale o novo ZIP do mesmo jeito; o pareamento permanece.
- **Com sinceridade:** até agora testado sem um Steam Deck real. O uso com o controle, o teclado na tela e a suspensão são os pontos mais prováveis para surpresas.

## Fora de casa

### Controle remoto fora de casa (sem VPN) (2.1.6)

Acesse este PC de qualquer lugar. O celular e o PC se encontram em uma caixa postal na sua própria conta gratuita da Cloudflare. A Cloudflare só transporta cartas lacradas: elas são criptografadas, e só este PC e seus celulares pareados têm a chave.

1. Crie uma conta gratuita na Cloudflare (ou use a que você tem).
2. Abra a página do token. Tudo já está preenchido: "Continue to summary", depois "Create Token", e copie.
3. Cole aqui e configure. O programa usa o token uma única vez e não o guarda.
4. Depois pareie seu celular com o QR code. Uma vez basta, para casa e para fora.

- **Seu PC ao alcance de qualquer lugar:** o celular e o PC se encontram em uma pequena caixa postal na sua própria conta gratuita da Cloudflare. Configure uma vez com poucos cliques nas configurações, grupo do controle pelo celular. Os apps aprendem o caminho sozinhos na próxima vez que você os abrir em casa, sem novo QR code. Em casa eles continuam falando direto com o PC.
- **Ninguém lê:** cada mensagem é lacrada com AES-256 antes de sair do PC ou do celular. A Cloudflare só transporta envelopes fechados. Nenhuma porta é aberta no roteador, e você decide se fora de casa o celular pode controlar, entrar na Steam e ver o registro, ou só olhar.
- **Testado em um iPhone real:** o caminho pela Cloudflare funciona na rede móvel, mesmo com o PC e o celular cada um na sua própria VPN (Proton VPN). A VPN pode ficar ligada nos dois aparelhos.
- **Um cartão em vez de dois:** o Wi-Fi em casa e a Cloudflare fora de casa agora ficam juntos, com explicações mais simples. Depois que a caixa postal está configurada, os passos de configuração somem.
- **O endereço fica:** o programa lembra o endereço do QR code. Outro só vale depois que você confirma. Os celulares já pareados não são afetados.
- **Por onde está passando?** O cartão mostra se o celular está conectado pelo Wi-Fi, Tailscale ou Cloudflare agora, ou quando esteve pela última vez. Nas três janelas do PC.
- Normalmente você deixa assim. Outro endereço só é necessário para o Tailscale ou uma segunda rede, e o programa pergunta antes de trocar. A Cloudflare não está na lista porque o celular encontra esse caminho sozinho. (2.2.3)

### Parear um celular de qualquer lugar (2.7.2)

- **Sem rede doméstica:** *Configurações → Controle remoto → Em casa e fora* mostra um QR code. Escaneie com o app, com dados móveis, em outro Wi-Fi ou com uma VPN ligada. Até agora o celular precisava estar uma vez no mesmo Wi-Fi.
- **Um convite, não uma chave mestra:** o QR code deixa entrar um celular, por 10 minutos, e não serve para mais nada. Os dois números podem ser ajustados. O código de pareamento comum não está nele. O celular recebe logo uma chave própria, então você pode dar permissões e desconectá-lo como qualquer outro.
- **A VPN é chamada pelo nome:** se o PC não responde e há uma VPN ligada, o app diz isso e explica o que ajuda, em vez de só “inacessível”.
- **O que é preciso:** a caixa postal na sua própria conta da Cloudflare. Se a sua for antiga demais e precisar ser configurada de novo, o PC avisa.

### Um celular pode conectar outro celular (2.8.8)

- **Ninguém precisa estar no PC:** um celular administrador mostra um código QR em *Gerenciar celulares → Parear outro celular*. O outro celular o escaneia, ou você o envia como link. Funciona de qualquer lugar, pela sua própria caixa postal da Cloudflare.
- **Você decide o que o novo pode fazer:** só olhar ou controlar, por quanto tempo o código QR vale e quantos celulares ele deixa entrar. Ele nunca cria um administrador; isso se faz depois na lista. Se o celular que convida perder os direitos de administrador, o código QR dele deixa de valer na hora.
- **O que é preciso:** esta versão no PC e no celular administrador, além da caixa postal. O celular novo precisa da versão 2.7.2 ou mais recente.

### Lista de celulares: de quando é a atualização de segurança do Android? (2.9.4)

- **A idade real de um celular Android:** um Pixel sempre diz só “Android 17”, mesmo depois de grandes atualizações. A lista de celulares pareados no PC agora mostra também a data da atualização de segurança. O app de celular a envia só para o seu PC, e de novo depois de cada atualização.
- **Os atrasados chamam atenção:** se a atualização tem mais de 90 dias, aparece um ⚠. Você pode mudar o número de dias (“Marcar atualizações de segurança com mais de tantos dias”) ou ocultar a data (“Mostrar a data da atualização de segurança em celulares Android”), na parte avançada das configurações do controle por celular. O app no celular também precisa desta versão.

### O outro caminho: Tailscale (VPN)

Instale o [Tailscale](https://tailscale.com/) no PC e no celular e use o endereço marcado *Tailscale* (100.x.x.x). Não abra portas no roteador.

**Proton VPN e afins não ajudam aqui:** levam o celular à internet, não aos seus próprios aparelhos, e o Android roda só uma VPN por vez. O Tailscale (grátis para uso pessoal) conecta seus aparelhos diretamente e com criptografia.

Desenvolvedores: a API está descrita em [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Uma pequena festa quando seu tempo total de jogo atinge uma meta, no PC e no celular (3.0.7)

- **20.000 horas só acontecem uma vez:** quando seu tempo total de jogo atinge uma meta, o PC e o app do celular avisam. Cada meta é comemorada exatamente uma vez, mesmo depois de reiniciar. Se você passou dela até 7 dias antes desta atualização, a festa acontece depois.
- **Ela não atrapalha:** um pequeno aviso com o botão “Mostrar imagem”, nada mais. Ele espera enquanto você mesmo joga, e à noite até de manhã.
- **Uma imagem para compartilhar:** suas horas, os dias seguidos, a data e o número de jogos, em formato largo, quadrado ou vertical. No PC você salva ou copia, no celular você compartilha. Até lá, ela fica no seu aparelho. Todas as metas alcançadas ficam em *Metas alcançadas*.
