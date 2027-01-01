# Dados e privacidade

## Onde ficam os meus dados?

Por predefinição em **`Documentos/Steam Idle Automation`** – partilhado por todas as versões. *Definições → Pasta de dados* permite trocar para: ao lado do programa (portable), a pasta de dados de apps do sistema ou qualquer pasta. Os ficheiros existentes são copiados, nada é apagado.

## Ficheiros

| Ficheiro | Conteúdo |
|---|---|
| `config.json` | todas as definições |
| `done.json` / `achievements_done.json` | jogos concluídos (para parar e continuar) |
| `claimed_free.json` | pacotes grátis resgatados e saltados, contador de ativações |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | caches de dados da loja Steam; `free_cache.json` e `appdetails_cache.json` são guardados legíveis, um item por linha (0.9.5) |
| `steam_catalog.json` (1.1.9) | todas as caches, em pasta própria (predefinição `<pasta de dados>\cache`, alterável nas definições); novo na 1.1.9: `steam_catalog.json` = cada app do Steam com a sua contagem de proezas |
| `steam_cache.db` (1.3.1) | todas as caches num ficheiro SQLite na pasta de cache (catálogo, verificação do perfil, pesquisa de Free Packages, detalhes da loja, preços, tags, tipos de licença); as caches JSON acima são assumidas uma vez e depois apagadas. *Definições → Gestão de caches*: atualizar, apagar, exportar como JSON, só memória |
| `store_pictures.db` (2.1.4) | Imagens dos jogos (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Lista de jogos, Família Steam, Lista de desejos, Inventário, Preços do mercado, Reserva do bot de trocas, Versões mais recentes dos mods |
| `ping_history` / `steam_cache.db` (2.3.3) | Histórico de pings. Quanto tempo o telemóvel e o PC levaram para responder um ao outro. A app do telemóvel mostra isso. Só existe aqui: "Atualizar" não muda nada, e apagar é definitivo. |
| `net_history` / `steam_cache.db` (2.8.5) | Quedas da internet: início, fim, duração e o resultado da comparação com o Steam. Só existem aqui, portanto apagar é definitivo. |
| `store_pictures.db` (1.7.4) | Imagens de toda a loja Steam, só se as ligou |
| `family.json` (1.6.9) | Família Steam: membros, jogos partilhados, últimas partidas |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Registo de alterações, carregado do GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Catálogo de pacotes: todos os pacotes do Steam: nome, preço, conteúdo, também fora da loja. Atualizar pergunta preços e mudanças e não apaga nada. |
| `price_history` / `steam_cache.db` (2.3.8) | Históricos de preços: quanto os itens custavam e quanto valia o seu inventário. Atualizar marca-os como antigos e a próxima consulta pergunta de novo ao Steam; nada se perde. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Histórico do inventário: Quantos tinha de cada item e quando, com preços. Só existe aqui: “Atualizar” não muda nada e apagar é definitivo. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Mercado do Steam: cada item do mercado do Steam com preço e ofertas. Atualizar percorre o mercado de novo e não apaga nada. |
| `market_history.db` (2.4.4) | Históricos de preços do mercado: Quanto cada item do mercado do Steam custava antes, num ficheiro próprio (market_history.db). Atualizar continua a carregar o que falta. |
| `card_swaps` / `steam_cache.db` (2.6.5) | A sua lista de amigos e as cartas das pessoas com quem comparou. |
| `friend_hours` / `steam_cache.db` (3.1.2) | A sua lista de amigos e as horas dos seus amigos nos jogos deles, como o Steam as mostra a todos. Os nomes e as horas dos seus amigos vão então deste PC para o telemóvel, sempre pela linha encriptada. O telemóvel não guarda nada. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Quantas proezas os seus amigos têm nos jogos deles, como o Steam mostra a todos. Os nomes dos seus amigos e as proezas deles vão então deste PC para o telemóvel, sempre pela linha encriptada. O Steam já mostra os dois a toda a gente, e o telemóvel não guarda nada. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Os seus grupos guardados para a noite de jogos: um nome e os SteamIDs dos amigos nele, e quem estava marcado por último. O que a loja diz sobre um jogo fica guardado por algumas horas. Tudo permanece neste PC. Os nomes dos seus amigos e os jogos que eles têm vão então deste PC para o telemóvel, sempre pela linha encriptada. O Steam já mostra os dois a toda a gente, e o telemóvel não guarda nada disso. |
| `purchases.json` (3.3.0) | As suas compras no Steam: dia, nome, preço e número da transação, e qual jogo escolheu para um nome. Nenhum dado de pagamento. Fica neste PC. |
| `card_watch.json` (3.3.1) | Para cada conta Steam: quando foi a última verificação, quais jogos ainda tinham cartas e quais parou à mão. Fica neste PC. |
| `wish_prices.json` (3.3.3) | Para cada conta Steam: os seus preços desejados, os menores preços dos jogos da sua lista e quais ofertas já foram avisadas. Fica neste PC. |
| `steam_level.json` (3.3.5) | Para cada conta Steam: o seu nível, os seus XP dia a dia e quantas medalhas tem. Fica neste PC. |
| `steam_check.json` (3.3.7) | O que aconteceu com cada pergunta ao Steam, quanto a resposta demorou, quando esteve certa pela última vez e para qual conta Steam. Nunca o que as respostas dizem. Fica neste PC. |
| `shot_guard.json` (3.3.8) | Quais capturas foram copiadas, com quais nomes, e a pasta de cada jogo. Nenhuma imagem. Fica neste PC. |
| `room_guard.json` (3.4.0) | Quais discos foram avisados como quase cheios, e quando. Fica neste PC. |
| `play_diary.json` (3.4.1) | Quais jogos o próprio utilizador jogou, de quando até quando. Fica neste PC; telemóveis emparelhados podem ver, a menos que desligue isso. |
| `trophies.json` (3.4.3) | As suas proezas desbloqueadas com nome e raridade, uma lista por conta Steam. Fica neste PC; telemóveis emparelhados podem ver enquanto não desativar. |
| `shame_pile.json` (3.4.4) | Os estados que definiu à mão e a altura da pilha em cada dia, por conta Steam. Fica neste PC; telemóveis emparelhados podem ver a pilha, a menos que desative isso. |
| `gone_games.json` (3.4.7) | O que a loja do Steam disse por último sobre cada um dos seus jogos, desde quando um jogo desapareceu e as últimas mudanças, por conta Steam. Fica neste PC; telemóveis emparelhados podem ver a lista, a menos que desative isso. |
| `addons.json` (3.4.9) | Os DLCs dos seus jogos, os últimos preços conhecidos, quais são seus e quais são novos, por conta Steam. Fica neste PC; telemóveis emparelhados podem ver as listas, a menos que desligue isso. |
| `launch_options.json` (3.5.0) | As opções de arranque do Steam como o programa as leu pela última vez, o que espera para ser gravado e as mudanças do último ano, por conta Steam. A pasta `launch_backups` ao lado guarda cópias do ficheiro do Steam de antes de cada gravação. Os dois podem conter palavras-passe se colocou alguma numa opção. Ficam neste PC. |
| `players_now.json` (3.5.2) | Quantas pessoas jogavam cada um dos seus jogos: o último número, o melhor de cada dia, o máximo visto e os avisos sobre isso. O Steam só é consultado sobre o número de um jogo, nunca com a sua conta. |
| `cloud_saves.json` (3.5.3) | Quais dos seus jogos têm ficheiros na nuvem Steam, quantos e de que tamanho, e quais foram copiados e quando. As cópias em si ficam na pasta que escolheu. O programa consulta a própria página do Steam com o seu início de sessão web, e ninguém mais fica a saber. |
| `jotter.json` (3.5.5) | O que escreveu sobre cada jogo, a sua avaliação, se está fixado e quando alterou pela última vez. Das notas apagadas fica só o horário, para que uma cópia antiga não as traga de volta. Nada disso vai para o Steam nem para outro lugar. |
| `other_shops.json` (3.5.6) | Os jogos das outras lojas como foram lidos da última vez: nome, loja, se está instalado, as suas horas lá e quais coincidências já foram avisadas. Sem pastas e sem dados de início de sessão. Nada disso vai para o Steam, para as lojas ou para outro lugar. |
| `companions.json` (3.5.8) | Os programas que adicionou: nome, ficheiro, opções de arranque, pasta, jogos e o que acontece no fim, além do histórico de aberturas e fechamentos. Fica neste PC; os telemóveis recebem só nomes e estados. |
| `mod_watch.json` (3.5.9) | Os seus mods da Workshop: número, nome, jogo, tamanho, última mudança, desde quando um desapareceu e quais têm cópia. Fica neste PC; o Steam só recebe os números dos mods. As cópias ficam na pasta que escolheu. |
| `languages/` (3.6.0) | Idiomas transferidos depois. O programa carrega-os do GitHub. Também pode pôr ali ficheiros de idioma seus; as atualizações não mexem neles (3.6.5). |
| `downloads.json` (3.4.6) | Quais jogos o Steam transferiu, com tamanho, duração e velocidade, por um ano se não escolher outra coisa. Fica neste PC; telemóveis emparelhados podem ver isso se não desligar. |
| `friend_status.json` (3.2.9) | O seu estado do Steam antes da sessão, para cada conta Steam, para que ele volte mesmo após um bloqueio. Fica neste PC. |
| `card_buy` / `steam_cache.db` (3.2.7) | As suas medalhas, as cartas delas e quanto custam no mercado as que faltam. |
| `game_news` / `steam_cache.db` (3.2.4) | títulos e primeiras palavras dos últimos artigos sobre os seus jogos. Se for esvaziado, enche sozinho de novo; marcas de leitura e estrelas ficam. |
| `market_watch.json` (2.6.1) | Lista de observação / Alarme de preço |
| `own_games.json` (1.7.2) | os seus próprios jogos dos últimos minutos, para o próximo programa não encontrar que é outro dispositivo |
| `eta_stats.json` | o que a estimativa de tempo aprendeu |
| `window_python.json` | onde a janela estava da última vez (monitor, posição, tamanho, maximizada/ecrã inteiro) |
| `first_seen.json` | quando um jogo apareceu pela primeira vez (proteção de reembolso) |
| `own_prices.json` | os seus preços próprios (alvo preço por hora) |
| `own_times.json` (1.6.4) | os seus próprios tempos para terminar |
| `rank_hunter.json` (1.9.5) | tempo de jogo total medido e a última resposta do Steam Ladder; a sua posição a cada consulta (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | memória do vigia e do alarme de ofertas |
| `release_calendar.json` (2.8.1) | datas do calendário de lançamentos, avisos já dados, jogos silenciados |
| `news_marks.json` (3.2.4) | Novidades dos seus jogos: quais publicações leu, jogos com estrela e jogos ocultos |
| `perfect_games.json` (3.2.0) | jogos com 100 % e o seu número de proezas, e quais deles perderam |
| `free_live.json` (1.8.4) | encontrados em direto e pacotes grátis ainda não lançados (lista de mudanças do Steam) |
| `phone_push.json` (1.8.8) | mensagens push pendentes, contagem de hoje e horário do alarme offline |
| `morning_report.json` (1.9.6) | Imagem da sua biblioteca para o relatório de bom dia e o último relatório |
| `messenger.json`, `messenger_post.json` (2.5.8) | Mensageiro: chaves e conversas deste PC, encriptadas, e cartas seladas que ainda esperam o destinatário |
| `rgb_restore.json` (2.0.9) | A iluminação antiga do PC, para poder restaurá-la; só existe enquanto o programa a controla |
| `steam_login_profile/phone_login.json` (2.0.3) | Início de sessão no Steam pelo telemóvel: Guardar este início de sessão encriptado e renová-lo sozinho |
| `keys_redeemed.json` | chaves ativadas, **mascaradas** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificado do controlo pelo telemóvel |
| `steam_idle.log` (+ partes) | ficheiro de registo |
| `self_destruct_….log` (2.6.6) | Modo autodestruição: registos de queda, um por execução |
| `self_destruct_backup/` (2.6.6) | Modo autodestruição: cópias de definições, listas e bases de dados de antes dos três últimos inícios |
| `accounts/` (1.5.9) | listas e definições das contas que não estão em uso, uma pasta por conta, segredos encriptados; `steam_backup/` guarda os backups das definições do Steam. O pacote de transferência só contém os dados de início de sessão da conta em uso |
| `version_backups/`, `version_back_*.json` (2.2.0) | Voltar a uma versão anterior: Copiar definições e listas antes de voltar de versão |
| `screenshots/` (1.6.3) | backups das capturas apagadas (`shots_backup_dir` muda a pasta). Os nomes dos itens da Workshop são pedidos ao Steam sem a sua conta e ficam em cache |
| `control_….json` (1.5.5) | como a linha de comando encontra o programa em execução (porta e chave de uso único, legível só por si, apagado ao encerrar) |
| `savegames/`, `collections_backup/` | backups, também os automáticos (3.3.4) |
| `location.json` (por utilizador) | qual pasta de dados está ativa |

## Ficheiros legíveis e ordenados (1.1.7)

Todos os ficheiros JSON são guardados legíveis, uma entrada por linha, ordenadas de A a Z e de 0 ao infinito (AppIDs pelo valor: 9, 10, 100). Uma entrada nova, por exemplo um jogo recém-verificado, vai para o seu lugar em vez do final. Listas cuja ordem importa (regras de coleções, resultados de pesquisa, históricos) mantêm a sua ordem. O ficheiro de registo não é alterado.

## Gravação segura e recuperação (1.0.2)

- Cada ficheiro é gravado primeiro num ficheiro temporário com nome único, verificado e só então substituído. Uma falha, queda de energia ou disco cheio deixam a versão anterior intacta.
- Antes de cada gravação, a última versão boa fica guardada como `<ficheiro>.bak` (uma cópia por ficheiro). Se um ficheiro estiver danificado ao iniciar, o programa restaura-o automaticamente do `.bak`, guarda o danificado como `<ficheiro>.corrupt` e avisa-o.
- Se a gravação falhar (disco cheio, sem permissão de gravação), aparece uma mensagem clara – nunca é mostrado como guardado.

## O que vai para onde

- O programa fala **só** com o Steam (loja, comunidade, Web API) e – se usar – com IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder e GitHub (verificação de atualizações).
- Se escolher push para as atualizações (1.8.5), também com o ntfy.sh: ele vê o seu endereço IP e a versão do programa. Não recebe mais nada do programa.
- Sem telemetria, sem conta connosco, sem nuvem.
- Controlo pelo telemóvel: telemóvel ↔ PC direto, encriptado.
- Controlo fora de casa (2.1.6, só se configurar): mensagens seladas passam pela sua própria conta da Cloudflare. A Cloudflare vê endereços de internet, horário e tamanho, mas não o conteúdo.
- Internet e endereços IP (2.8.5): Pergunta à Cloudflare de qual endereço este PC vem, só quando alguém olha o resumo no PC ou no telemóvel. Nada mais é enviado.
- Notificações – diretamente da app do telemóvel (2.3.7): As notificações são opcionais. A própria app pergunta as novidades ao seu PC. Só se colocar uma chave push da Apple na sua própria caixa de correio do Cloudflare, essa caixa guarda o endereço push deste iPhone e a Apple entrega um aviso curto e geral, sem nomes de jogos. A app separada ntfy é outro caminho, com regras próprias.
- Mensageiro (2.5.8): Cada mensagem é selada no aparelho de quem envia e só abre no de quem recebe (HPKE com X25519 e AES-256, assinada com Ed25519). Nem a Cloudflare nem, entre dois telemóveis, o PC no meio conseguem ler. O PC vê quem escreve para quem, quando e mais ou menos quanto. A Cloudflare só vê que algo passa.
- As definições do programa no telemóvel (2.9.8): **Ainda só no PC:** tabelas, inícios de sessão, botões, o visual e algumas coisas que poderiam bloquear do lado de fora. Palavras-passe e chaves nunca viajam, o telemóvel só vê se há uma guardada. O resto vem aos poucos.
- Mensageiro (2.9.5): Com as mesmas definições em todos, os aparelhos participantes trocam as suas definições, seladas como qualquer mensagem. Nenhum participa sem um sim no próprio aparelho. Quem participa também pode mudar definições dos outros, por exemplo quando mensagens antigas são apagadas.
- Avisos no Discord, Telegram, Home Assistant ou num endereço seu (2.6.0, só se configurar): a mensagem sai diretamente do seu PC. O Discord e o Telegram podem lê-la e veem o seu endereço IP. Os nomes dos jogos podem ser omitidos.
- Jogos grátis na Epic, GOG e Prime Gaming (2.6.4, pode ser desligado): a app lê páginas públicas da Epic, da GOG e da Amazon, sem início de sessão e sem cookies. As lojas veem o seu endereço IP; a Epic e a GOG também recebem as duas letras do seu país.
- Steam Replay (2.6.8, pode ser desligado): ao abrir a retrospetiva do ano, a app pede o seu Replay ao Steam, com o seu início de sessão no Steam ou a sua chave Web API. O pedido vai só para o Steam, e nada da resposta é guardado.
- Carregar uma fonte (3.6.1): só quando clica em “Carregar” o programa pesquisa o ficheiro no Google (fonts.gstatic.com, e fonts.google.com se ele mudou de lugar). O Google vê então o seu endereço IP e qual é a fonte. Sem esse clique ninguém é consultado.

## Segredos

- **Palavra-passe do Steam:** nunca necessária, nunca guarda.
- **Todos os outros segredos** (chave de API, emparelhamento do telemóvel, chave de IA, chave do IsThereAnyDeal/SteamGridDB, início de sessão do Steam lembrado): no `config.json`, encriptados com AES-256-GCM (`sia1:…`). A chave mestra fica no cofre do sistema (Windows DPAPI, porta-chaves do macOS, Secret Service do Linux) ou, sem cofre, num ficheiro de chave que só consegue ler (`master_key.json`). O registo oculta chaves, cookies e códigos automaticamente.
- **Novo PC ou conta (1.3.6):** *Definições → Encriptação e mudança → Criar pacote de mudança*, escolha uma palavra-passe, copie a pasta de dados e o pacote e depois use *Importar pacote de mudança* no novo PC.
- Não partilhe o `config.json` nem capturas de ecrã das definições.

## Apagar tudo

Desinstale o programa e depois apague `Documentos/Steam Idle Automation` e a pasta da chave mestra: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (mais o item do porta-chaves `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## A olhar dentro de steam_cache.db (1.3.1)

`steam_cache.db` é um ficheiro SQLite comum que qualquer visualizador SQLite abre. O gratuito [DB Browser for SQLite](https://sqlitebrowser.org) funciona bem:

1. Instale o DB Browser for SQLite e escolha *Ficheiro → Abrir base de dados só de leitura…*, depois `steam_cache.db` na sua pasta de cache (*Definições → Pasta de cache → Abrir*). Só de leitura é seguro com a app aberta.
2. Separador *Navegar dados*, tabela `docs`: `doc` é a cache (por exemplo `steam_catalog`), `key` a entrada (muitas vezes um AppID), `value` a entrada em JSON. Escreva na linha de filtro acima de uma coluna para procurar, por exemplo `steam_catalog` em `doc` e `620` em `key`.
3. A tabela `doc_info` mostra quando cada cache mudou pela última vez, a tabela `meta` a versão do formato e a hora da última atualização de cada cache.
4. O separador *Executar SQL* responde perguntas, por exemplo `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Prefere um ficheiro simples? *Definições → Gestão de caches → Exportar como JSON* grava a cache escolhida em `<pasta de cache>\export\<cache>.json`. Não edite o banco com a app aberta.
