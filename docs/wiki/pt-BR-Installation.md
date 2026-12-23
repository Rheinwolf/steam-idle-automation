# Instalação

## 1. Escolher o arquivo certo

Abra [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) e baixe o arquivo do seu sistema (`X.Y.Z` é a versão):

| Sistema | Arquivo | O que é |
|---|---|---|
| Windows – os dois programas | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | um instalador animado para os dois programas e as duas arquiteturas (x64/ARM64), marque o que quiser |
| Linux – os dois programas | `…-Linux-Setup.run` | um Setup para os dois programas: `sh <arquivo>`, escolha Python, Flutter ou ambos; mostra instalação nova ou atualização; animado, escolhe x86_64 ou ARM64 sozinho |
| macOS – os dois programas | `…-macOS-Setup.dmg` | os dois apps numa imagem de disco: arraste o(s) que quiser para *Aplicativos* |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | instalador / um arquivo, sem instalação |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | instalador / um arquivo, sem instalação |
| Windows ARM64 (ex.: Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | janela nativa ARM64; a parte do Steam roda na emulação x64 do Windows |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | arrastar para *Aplicativos* / descompactar e abrir |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | pacote / arquivo com `install.sh` / um arquivo |
| Linux arm64 | o mesmo com `arm64` | |
| Android | `…-Android.apk` | app de celular, veja [Controle pelo celular](pt-BR-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | instale com o Sideloadly |
| Código-fonte | `steam-idle-automation-….zip` | abrir com `start.bat` / `./start.sh` |
| Steam Deck | `…-Steam-Deck.zip` | plugin para o Decky Loader, não descompactar, veja [Steam Deck](pt-BR-Phone-Remote#steam-deck-435) |

**Setup ou Portable?** Setup = instalado como qualquer programa, com item no menu Iniciar e desinstalador. Portable = um arquivo que você coloca onde quiser (até num pendrive); apagou, sumiu.

## 2. Instalar

- **Setup do Windows:** clique duas vezes, confirme a pergunta do Windows (UAC) e clique em *Avançar* até *Concluir*. Um Setup mais novo simplesmente atualiza o programa: pula as páginas de licença e pasta e mostra só *Manter o atalho da área de trabalho* (marcada se o atalho estiver na área de trabalho – desmarque para removê-lo). Se o programa estiver rodando, o Setup pergunta antes e o fecha (com suavidade, à força após 6 segundos).
- **Setup do Windows (animado):** `…-Windows-Setup.exe` mostra para cada programa se será instalado do zero ou atualizado, fecha antes um programa em execução e copia com uma lista de arquivos ao vivo. Se a animação não puder abrir (ou com `/VERYSILENT`), roda o assistente clássico. Todos os outros arquivos da tabela – Setups avulsos, Portables, macOS, Linux – estão em `…-All-Files.zip` na página da versão.
- **Página de versão mais organizada (3.9.4):** cada plataforma tem uma linha com uma caixa Setup e outra Portable. Novo: um `…-Portable.zip` por plataforma com os dois programas. Os arquivos para Mac e iPhone vêm depois do lançamento.
- **Setup do Linux (.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`. Desde a 4.0.3, um único arquivo para x86_64 e ARM64 com a mesma janela animada do Windows. Sem área de trabalho, ou se a janela não abrir, um menu simples pergunta (`--classic` sempre o usa). Mostra para cada programa instalação nova ou atualização, pergunta qual(is) você quer (janela ou menu de texto), fecha antes um programa em execução e instala na sua pasta pessoal (sem `sudo`). Sem perguntas: `--yes --all` (ou `--python` / `--flutter`).
- **Portable do Windows:** clique duas vezes no `.exe`. O SmartScreen pode avisar («editor desconhecido») – *Mais informações → Executar assim mesmo*.
- **macOS:** abra o `.dmg`, arraste o app para *Aplicativos*. Primeira vez: clique direito → **Abrir** (o app não é assinado pela Apple). Ou no Terminal: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** descompacte e rode `./install.sh` (sem `sudo`).
- **Linux AppImage:** torne executável com `chmod +x` (ou *Propriedades → Permitir execução*) e clique duas vezes.

## 3. O que mais você precisa

- O **cliente Steam**, aberto e logado (para tempo de jogo e conquistas).
- Opcional: uma **chave da Steam Web API** para tempos exatos na nuvem – veja [Primeiros passos](pt-BR-Getting-Started).
- O programa usa **automaticamente** o `steamclient64.dll` da própria Steam (`steamclient.so` / `steamclient.dylib`) – nenhum jogo precisa estar instalado. O `steam_api64.dll` de um jogo é só uma opção de depuração nas configurações.

## Atualizações

Cada programa procura uma versão nova ao abrir (dá para desligar: `check_updates`). Ele mostra primeiro as mudanças comuns aos dois programas, depois as próprias, e baixa somente os próprios arquivos.

**Desde 3.6.8 – atualização em segundos, sem instalador:** uma atualização encontrada é baixada em segundo plano (`…-Update.zip`, configuração `update_mode`). Depois aparece **⟳ Update now**; um clique troca os arquivos do programa e reinicia o app em poucos segundos. Os jogos de Tempo de jogo e Conquistas em andamento continuam e são assumidos pela nova versão. Uma cópia portátil passa para uma pasta `Steam Idle Automation (Python)` / `(Flutter)` ao lado na primeira atualização.

**Desde a 3.9.3 – também quando instalado para todos os usuários (Arquivos de Programas):** o Windows pergunta uma vez se o programa pode fazer alterações; após *Sim*, a atualização funciona do mesmo jeito, sem Setup e com os jogos em execução. Uma cópia com os dados ao lado do programa e uma cópia executada a partir do código-fonte continuam usando o Setup ou a página de download.

**4.2.0 – Atualizações automáticas, como no celular:** **Três níveis:** desativadas, só baixar e avisar você (como antes) ou instalar sozinho. Os jogos em execução continuam; a janela some por alguns segundos e volta para o mesmo lugar, ou continua escondida se estava escondida. **Um bom momento:** a instalação automática espera até você não usar o programa por um tempo. Você também pode escolher: ninguém no PC, nenhum jogo em execução, só logo após a abertura ou na hora, e só em certos horários. Antes aparece um aviso com *Mais tarde*, e uma versão que falhou nunca é tentada de novo sozinha. **Quando e com que frequência procura:** de cada minuto até a cada alguns meses, ou em um horário e dia fixos. Com intervalos curtos, só o número da versão mais nova é lido, para não atingir o limite do GitHub. **Sem mais pergunta do Windows:** se o programa está instalado para todos os usuários, você pode permitir as atualizações uma vez nas configurações. Uma tarefa do Agendador de Tarefas do Windows faz então só uma coisa: baixar do GitHub a versão pronta mais nova deste programa, verificar e colocar no lugar. Você pode retirar a permissão a qualquer momento, e o programa em si continua rodando sem direitos de administrador. **Um último clique:** o passo para a 4.2.0 ainda precisa de você. Todas as opções estão em `config.json` (`update_mode`, `update_check_*`, `update_install_when` e outras).

**4.2.3 – Atualizações automáticas e Free Packages:** **O Free Packages não segura mais as atualizações:** um Free Packages em execução contava como ocupado mesmo quando só esperava o fim da pausa da Steam, o que muitas vezes leva horas. Por isso uma atualização automática nunca tinha a sua vez. Agora ela é instalada durante essa pausa; se pacotes estiverem sendo resgatados, espera no máximo dez minutos. **Ele continua de onde estava:** depois da atualização, o Free Packages segue sozinho, com o restante da pausa e o número de pacotes já resgatados.

**4.2.4 – Free Packages após uma atualização:** **Continua também sem login salvo:** se a opção de lembrar o login da Steam estivesse desligada, o Free Packages podia ficar desligado após uma atualização, porque duas partes do programa liam o login do mininavegador no mesmo momento e se atrapalhavam. Agora uma espera a outra. **Um início lento não atrapalha:** o aplicativo Flutter espera a biblioteca e o login em vez de deixar o Free Packages de fora em silêncio.

**4.2.5 – O tempo de jogo é contado uma só vez:** **Após uma atualização:** jogos que continuam rodando durante uma atualização voltam a mostrar as horas certas. Antes, o tempo já jogado podia ser contado duas vezes, e um jogo mostrava 29,5 horas embora tivesse só 22. Os jogos sempre terminaram na hora certa; só a exibição estava errada. No aplicativo Flutter isso só afetava jogos iniciados com 0 horas. **Após parar ou pausar:** uma sessão não é mais somada a horas que a Steam já atualizou. Antes, esses jogos eram dados como concluídos e ficavam de fora no início seguinte, até o programa ser reiniciado.

**4.3.7 – O aplicativo vigia o próprio tempo de jogo:** **Percebe sozinho:** a cada 10 minutos o aplicativo pergunta à Steam pelas horas dela. Ele avisa quando nada é somado por duas horas com jogos em execução, quando alguns jogos ficam sem tempo ou quando a diferença para a Steam passa de 3 horas. O aviso vai para o registro, o PC e o celular, e depois vem o fim do alarme. **Quase sem alarmes falsos:** a Steam costuma atualizar com atraso. Por isso só conta o tempo real de execução, são necessárias várias verificações seguidas, uma pausa, um PC suspenso ou a falta de resposta da Steam reiniciam a espera, e o aplicativo aprende o atraso habitual da Steam. **Você decide:** todos os limites estão nas configurações, em “Alarme”. Se quiser, o aplicativo reinicia uma vez um jogo parado. É necessária a chave da Steam Web API; jogos emprestados da família não podem ser verificados.

**4.2.6 – Um só lugar para todas as pastas:** **Cada pasta em seu próprio lugar:** configurações e progresso, caches, imagens da loja, cópias de jogos salvos, capturas de tela e registros ficam em uma única visão geral. Cada uma pode ter seu próprio lugar, ou tudo vai para uma só pasta. *Padrão* traz cada uma de volta a qualquer momento. **Copiar, comparar e só então apagar:** escolha os novos lugares e confirme. O programa copia cada arquivo, compara a cópia com o original e só depois apaga o original. Se algo der errado, tudo fica onde estava. Para configurações e caches o programa reinicia uma vez; os jogos em execução continuam. **Pronto para uma reinstalação:** se a pasta escolhida já tiver configurações ou caches do programa, ele pergunta se deve usá-los ou deixá-los de lado. Assim, caches em outra unidade podem ser usados de novo depois de reinstalar o Windows.

**4.1.6 – O Setup atualiza enquanto os jogos estão rodando:** **Os jogos continuam:** você pode iniciar um novo Setup do Windows ou Linux enquanto há jogos rodando. O programa entrega seus jogos e fecha só a janela, o Setup troca os arquivos, e o programa volta sozinho na nova versão e assume os jogos de novo. **Volta segura:** se o programa não responder ou houver duas janelas abertas, o Setup pergunta e fecha o programa primeiro, como antes. Se o Setup for cancelado ou travar, o programa volta mesmo assim. **A partir da próxima atualização:** o programa em execução precisa ser a 4.1.6 ou mais nova. A ida para a 4.1.6 pelo Setup o fecha uma última vez.

**4.1.4 – Janela de atualização com todo o registro de alterações:** Chega de atualização vazia: uma nova versão fica no GitHub de 10 a 30 minutos antes dos arquivos para Windows. Nesse tempo o programa só podia oferecer a página de download. Agora ele usa a última versão pronta, avisa que uma mais nova está sendo gerada e verifica de novo sozinho. Janela grande com todas as versões: primeiro todas as versões desde a sua, abaixo as mais antigas, com busca. Ela também abre sem atualização (Configurações, "Registro de alterações"). No seu idioma: o texto vem dos registros traduzidos no GitHub, em inglês onde falta tradução. Ele fica na pasta de cache e pode ser lido offline.

**4.2.8 – As atualizações avisam (push):** **Ser avisado em vez de perguntar:** nova opção em *Configurações → Atualizações → Durante a execução*: “Assim que sair uma versão (push)”. O programa mantém uma linha aberta com o serviço gratuito ntfy.sh e é avisado assim que uma versão fica pronta. Ele continua olhando, baixando e verificando tudo no GitHub, e olha sozinho uma vez por dia caso uma mensagem se perca. Fica desligado até você escolher, porque o ntfy.sh vê o seu endereço IP. **A cada 5 minutos quer dizer a cada 5 minutos:** o horário fixo com dia, hora e minuto acabou. Se você o tinha escolhido, agora vale o intervalo ao lado. **Só o que conta:** a janela clássica esconde as opções de atualização sem efeito com a sua escolha.

**4.2.9 – A janela volta como estava:** **Após uma atualização com a janela minimizada:** se a janela estava minimizada quando uma atualização era instalada, ela voltava pequena em vez de maximizada. Agora o programa lembra como ela estava antes de ser minimizada. **Movida ou oculta:** uma janela maximizada movida para outro monitor com Win + Shift + seta abre lá na próxima vez, e uma janela oculta ao lado do relógio mantém seu último lugar.

**4.3.1 – Mensagens push no celular:** **Chega mesmo com o app do celular fechado:** um jogo atingiu a meta, tudo terminou, algo parou, novos pacotes grátis foram adicionados. A mensagem agora chega também fora de casa, sem o app estar aberto. **Como funciona:** a Apple não permite push em apps instalados com o Sideloadly, por isso o app gratuito *ntfy* (iPhone e Android) recebe as mensagens. Ative, digite o canal privado uma vez no ntfy e envie um teste. **Alarme quando o PC se cala:** se o PC travar ou ficar sem energia ou internet, o celular toca após 30 minutos (ajustável). O alarme fica pronto no servidor, e o PC vai adiando enquanto estiver vivo. **Também pelo celular:** os apps móveis têm uma nova seção que ativa o push, mostra e copia o canal e envia um teste. **Você decide:** desativado por padrão, porque as mensagens passam pelo servidor ntfy. Dá para ajustar o que é avisado, horas de silêncio, agrupamento, importância, limite diário, servidor próprio e mais, também no modo servidor sem janela.

**4.3.5 – Status do idle no Steam Deck:** **Direto no Modo de Jogo:** um plugin para o Decky Loader mostra no menu de acesso rápido (botão …) o que o PC está fazendo: tempo de jogo, conquistas, pacotes grátis, tempo restante e jogos em execução. Ele pode iniciar e parar e avisa quando algo termina. **Criptografado como o app de celular:** a mesma verificação do certificado do PC e os mesmos códigos de uso único. Você compara a impressão digital uma vez e digita o código de 8 caracteres. **Do seu jeito:** o que aparece, quais avisos chegam, a frequência e o idioma são ajustáveis, com valores recomendados. **Ainda não testado em um Steam Deck real:** foi testado com a parte real do programa do PC e uma tela do Steam imitada. Avise o que estiver errado no seu Deck.

## Desinstalar

Windows: *Configurações → Aplicativos → Steam Idle Automation (…) → Desinstalar*. Configurações e progresso em `Documentos/Steam Idle Automation` continuam lá; apague a pasta manualmente se quiser remover tudo.
