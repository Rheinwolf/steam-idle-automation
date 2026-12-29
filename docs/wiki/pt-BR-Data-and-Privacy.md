# Dados e privacidade

## Onde ficam meus dados?

Por padrão em **`Documentos/Steam Idle Automation`** – compartilhado por todas as versões. *Configurações → Pasta de dados* permite trocar para: ao lado do programa (portable), a pasta de dados de apps do sistema ou qualquer pasta. Os arquivos existentes são copiados, nada é apagado.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `config.json` | todas as configurações |
| `done.json` / `achievements_done.json` | jogos concluídos (para parar e continuar) |
| `claimed_free.json` | pacotes grátis resgatados e pulados, contador de ativações |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | caches de dados da loja Steam; `free_cache.json` e `appdetails_cache.json` são salvos legíveis, um item por linha (0.9.5) |
| `steam_catalog.json` (1.1.9) | todos os caches, em pasta própria (padrão `<pasta de dados>\cache`, alterável nas configurações); novo na 1.1.9: `steam_catalog.json` = todo app da Steam com sua contagem de conquistas |
| `steam_cache.db` (1.3.1) | todos os caches em um arquivo SQLite na pasta de cache (catálogo, verificação do perfil, busca de Free Packages, detalhes da loja, preços, tags, tipos de licença); os caches JSON acima são assumidos uma vez e depois apagados. *Configurações → Gerenciamento de caches*: atualizar, apagar, exportar como JSON, só memória |
| `store_pictures.db` (2.1.4) | Imagens dos jogos (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Lista de jogos, Família Steam, Lista de desejos, Inventário, Preços do mercado, Estoque do bot de trocas, Versões mais novas dos mods |
| `ping_history` / `steam_cache.db` (2.3.3) | Histórico de pings. Quanto tempo o celular e o PC levaram para responder um ao outro. O app do celular mostra isso. Só existe aqui: "Atualizar" não muda nada, e apagar é definitivo. |
| `net_history` / `steam_cache.db` (2.8.5) | Quedas da internet: início, fim, duração e o resultado da comparação com o Steam. Só existem aqui, portanto apagar é definitivo. |
| `store_pictures.db` (1.7.4) | Imagens de toda a loja Steam, só se você as ligou |
| `family.json` (1.6.9) | Família Steam: membros, jogos compartilhados, últimas partidas |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Registro de alterações, carregado do GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Catálogo de pacotes: todos os pacotes da Steam: nome, preço, conteúdo, também fora da loja. Atualizar pergunta preços e mudanças e não exclui nada. |
| `price_history` / `steam_cache.db` (2.3.8) | Históricos de preços: quanto os itens custavam e quanto valia o seu inventário. Atualizar marca-os como antigos e a próxima consulta pergunta de novo à Steam; nada se perde. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Histórico do inventário: Quantos você tinha de cada item e quando, com preços. Só existe aqui: “Atualizar” não muda nada e apagar é definitivo. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Mercado da Steam: cada item do mercado da Steam com preço e ofertas. Atualizar percorre o mercado de novo e não exclui nada. |
| `market_history.db` (2.4.4) | Históricos de preços do mercado: Quanto cada item do mercado da Steam custava antes, em um arquivo próprio (market_history.db). Atualizar continua carregando o que falta. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Sua lista de amigos e as cartas das pessoas com quem você comparou. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Sua lista de amigos e as horas dos seus amigos nos jogos deles, como o Steam as mostra a todos. Os nomes e as horas dos seus amigos vão então deste PC para o celular, sempre pela linha criptografada. O celular não guarda nada. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Quantas conquistas seus amigos têm nos jogos deles, como o Steam mostra a todos. Os nomes dos seus amigos e as conquistas deles vão então deste PC para o celular, sempre pela linha criptografada. O Steam já mostra os dois a todo mundo, e o celular não guarda nada. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Seus grupos salvos para a noite de jogos: um nome e os SteamIDs dos amigos nele, e quem estava marcado por último. O que a loja diz sobre um jogo fica guardado por algumas horas. Tudo permanece neste PC. Os nomes dos seus amigos e os jogos que eles têm vão então deste PC para o celular, sempre pela linha criptografada. A Steam já mostra os dois a todo mundo, e o celular não guarda nada disso. |
| `purchases.json` (3.3.0) | Suas compras no Steam: dia, nome, preço e número da transação, e qual jogo você escolheu para um nome. Nenhum dado de pagamento. Fica neste PC. |
| `card_watch.json` (3.3.1) | Para cada conta Steam: quando foi a última verificação, quais jogos ainda tinham cartas e quais você parou à mão. Fica neste PC. |
| `wish_prices.json` (3.3.3) | Para cada conta Steam: seus preços desejados, os menores preços dos jogos da sua lista e quais ofertas já foram avisadas. Fica neste PC. |
| `steam_level.json` (3.3.5) | Para cada conta Steam: seu nível, seus XP dia a dia e quantas insígnias você tem. Fica neste PC. |
| `steam_check.json` (3.3.7) | O que aconteceu com cada pergunta ao Steam, quanto a resposta demorou, quando esteve certa pela última vez e para qual conta Steam. Nunca o que as respostas dizem. Fica neste PC. |
| `shot_guard.json` (3.3.8) | Quais capturas foram copiadas, com quais nomes, e a pasta de cada jogo. Nenhuma imagem. Fica neste PC. |
| `room_guard.json` (3.4.0) | Quais discos foram avisados como quase cheios, e quando. Fica neste PC. |
| `play_diary.json` (3.4.1) | Quais jogos você mesmo jogou, de quando até quando. Fica neste PC; celulares pareados podem ver, a menos que você desligue isso. |
| `trophies.json` (3.4.3) | Suas conquistas desbloqueadas com nome e raridade, uma lista por conta Steam. Fica neste PC; celulares pareados podem ver enquanto você não desativar. |
| `shame_pile.json` (3.4.4) | Os estados que você definiu à mão e a altura da pilha em cada dia, por conta Steam. Fica neste PC; celulares pareados podem ver a pilha, a menos que você desative isso. |
| `gone_games.json` (3.4.7) | O que a loja do Steam disse por último sobre cada um dos seus jogos, desde quando um jogo sumiu e as últimas mudanças, por conta Steam. Fica neste PC; celulares pareados podem ver a lista, a menos que você desative isso. |
| `addons.json` (3.4.9) | Os DLCs dos seus jogos, os últimos preços conhecidos, quais são seus e quais são novos, por conta Steam. Fica neste PC; celulares pareados podem ver as listas, a menos que você desligue isso. |
| `launch_options.json` (3.5.0) | As opções de inicialização da Steam como o programa as leu pela última vez, o que espera para ser gravado e as mudanças do último ano, por conta Steam. A pasta `launch_backups` ao lado guarda cópias do arquivo da Steam de antes de cada gravação. Os dois podem conter senhas se você colocou alguma em uma opção. Ficam neste PC. |
| `players_now.json` (3.5.2) | Quantas pessoas jogavam cada um dos seus jogos: o último número, o melhor de cada dia, o máximo visto e os avisos sobre isso. A Steam só é consultada sobre o número de um jogo, nunca com a sua conta. |
| `cloud_saves.json` (3.5.3) | Quais dos seus jogos têm arquivos na Nuvem Steam, quantos e de que tamanho, e quais foram copiados e quando. As cópias em si ficam na pasta que você escolheu. O programa consulta a própria página da Steam com o seu login web, e ninguém mais fica sabendo. |
| `jotter.json` (3.5.5) | O que você escreveu sobre cada jogo, sua avaliação, se está fixado e quando você alterou pela última vez. Das notas apagadas fica só o horário, para que uma cópia antiga não as traga de volta. Nada disso vai para a Steam nem para outro lugar. |
| `other_shops.json` (3.5.6) | Os jogos das outras lojas como foram lidos da última vez: nome, loja, se está instalado, suas horas lá e quais coincidências já foram avisadas. Sem pastas e sem dados de login. Nada disso vai para a Steam, para as lojas ou para outro lugar. |
| `companions.json` (3.5.8) | Os programas que você adicionou: nome, arquivo, opções de inicialização, pasta, jogos e o que acontece no fim, além do histórico de aberturas e fechamentos. Fica neste PC; os celulares recebem só nomes e estados. |
| `mod_watch.json` (3.5.9) | Seus mods da Oficina: número, nome, jogo, tamanho, última mudança, desde quando um sumiu e quais têm cópia. Fica neste PC; a Steam só recebe os números dos mods. As cópias ficam na pasta que você escolheu. |
| `languages/` (3.6.0) | Idiomas baixados depois. O programa os carrega do GitHub. Você também pode pôr ali arquivos de idioma seus; as atualizações não mexem neles (3.6.5). |
| `downloads.json` (3.4.6) | Quais jogos o Steam baixou, com tamanho, duração e velocidade, por um ano se você não escolher outra coisa. Fica neste PC; celulares pareados podem ver isso se você não desligar. |
| `friend_status.json` (3.2.9) | Seu status do Steam antes da sessão, para cada conta Steam, para que ele volte mesmo após um travamento. Fica neste PC. |
| `card_buy` / `steam_cache.db` (3.2.7) | Suas insígnias, as cartas delas e quanto custam no mercado as que faltam. |
| `game_news` / `steam_cache.db` (3.2.4) | títulos e primeiras palavras dos últimos artigos sobre seus jogos. Se for esvaziado, enche sozinho de novo; marcas de leitura e estrelas ficam. |
| `market_watch.json` (2.6.1) | Lista de observação / Alarme de preço |
| `own_games.json` (1.7.2) | seus próprios jogos dos últimos minutos, para o próximo programa não achar que é outro dispositivo |
| `eta_stats.json` | o que a estimativa de tempo aprendeu |
| `window_python.json` | onde a janela estava da última vez (monitor, posição, tamanho, maximizada/tela cheia) |
| `first_seen.json` | quando um jogo apareceu pela primeira vez (proteção de reembolso) |
| `own_prices.json` | seus preços próprios (alvo preço por hora) |
| `own_times.json` (1.6.4) | os seus próprios tempos para zerar |
| `rank_hunter.json` (1.9.5) | tempo de jogo total medido e a última resposta do Steam Ladder; sua posição a cada consulta (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | memória do vigia e do alarme de ofertas |
| `release_calendar.json` (2.8.1) | datas do calendário de lançamentos, avisos já dados, jogos silenciados |
| `news_marks.json` (3.2.4) | Novidades dos seus jogos: quais publicações você leu, jogos com estrela e jogos ocultos |
| `perfect_games.json` (3.2.0) | jogos com 100 % e seu número de conquistas, e quais deles perderam |
| `free_live.json` (1.8.4) | achados ao vivo e pacotes grátis ainda não lançados (lista de mudanças da Steam) |
| `phone_push.json` (1.8.8) | mensagens push pendentes, contagem de hoje e horário do alarme offline |
| `morning_report.json` (1.9.6) | Imagem da sua biblioteca para o relatório de bom dia e o último relatório |
| `messenger.json`, `messenger_post.json` (2.5.8) | Mensageiro: chaves e conversas deste PC, criptografadas, e cartas lacradas que ainda esperam o destinatário |
| `rgb_restore.json` (2.0.9) | A iluminação antiga do PC, para poder restaurá-la; só existe enquanto o programa a controla |
| `steam_login_profile/phone_login.json` (2.0.3) | Login na Steam pelo celular: Guardar este login criptografado e renová-lo sozinho |
| `keys_redeemed.json` | chaves ativadas, **mascaradas** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificado do controle pelo celular |
| `steam_idle.log` (+ partes) | arquivo de log |
| `self_destruct_….log` (2.6.6) | Modo autodestruição: registros de queda, um por execução |
| `self_destruct_backup/` (2.6.6) | Modo autodestruição: cópias de configurações, listas e bancos de dados de antes dos três últimos inícios |
| `accounts/` (1.5.9) | listas e configurações das contas que não estão em uso, uma pasta por conta, segredos criptografados; `steam_backup/` guarda os backups das configurações da Steam. O pacote de transferência só contém os dados de login da conta em uso |
| `version_backups/`, `version_back_*.json` (2.2.0) | Voltar a uma versão anterior: Copiar configurações e listas antes de voltar de versão |
| `screenshots/` (1.6.3) | backups das capturas excluídas (`shots_backup_dir` muda a pasta). Os nomes dos itens da Oficina são pedidos à Steam sem a sua conta e ficam em cache |
| `control_….json` (1.5.5) | como a linha de comando encontra o programa em execução (porta e chave de uso único, legível só por você, apagado ao encerrar) |
| `savegames/`, `collections_backup/` | backups, também os automáticos (3.3.4) |
| `location.json` (por usuário) | qual pasta de dados está ativa |

## Arquivos legíveis e ordenados (1.1.7)

Todos os arquivos JSON são salvos legíveis, uma entrada por linha, ordenadas de A a Z e de 0 ao infinito (AppIDs pelo valor: 9, 10, 100). Uma entrada nova, por exemplo um jogo recém-verificado, vai para o seu lugar em vez do final. Listas cuja ordem importa (regras de coleções, resultados de busca, históricos) mantêm sua ordem. O arquivo de log não é alterado.

## Salvamento seguro e recuperação (1.0.2)

- Cada arquivo é gravado primeiro num arquivo temporário com nome único, verificado e só então substituído. Uma falha, queda de energia ou disco cheio deixam a versão anterior intacta.
- Antes de cada salvamento, a última versão boa fica guardada como `<arquivo>.bak` (uma cópia por arquivo). Se um arquivo estiver danificado ao iniciar, o programa o restaura automaticamente do `.bak`, guarda o danificado como `<arquivo>.corrupt` e avisa você.
- Se o salvamento falhar (disco cheio, sem permissão de gravação), aparece uma mensagem clara – nunca é mostrado como salvo.

## O que vai para onde

- O programa fala **só** com a Steam (loja, comunidade, Web API) e – se você usar – com IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder e GitHub (verificação de atualizações).
- Se você escolher push para as atualizações (1.8.5), também com o ntfy.sh: ele vê o seu endereço IP e a versão do programa. Não recebe mais nada do programa.
- Sem telemetria, sem conta conosco, sem nuvem.
- Controle pelo celular: celular ↔ PC direto, criptografado.
- Controle fora de casa (2.1.6, só se você configurar): mensagens lacradas passam pela sua própria conta da Cloudflare. A Cloudflare vê endereços de internet, horário e tamanho, mas não o conteúdo.
- Internet e endereços IP (2.8.5): Pergunta à Cloudflare de qual endereço este PC vem, só quando alguém olha o resumo no PC ou no celular. Nada mais é enviado.
- Notificações – direto do app do celular (2.3.7): As notificações são opcionais. O próprio app pergunta as novidades ao seu PC. Só se você colocar uma chave push da Apple na sua própria caixa postal do Cloudflare, essa caixa guarda o endereço push deste iPhone e a Apple entrega um aviso curto e geral, sem nomes de jogos. O app separado ntfy é outro caminho, com regras próprias.
- Mensageiro (2.5.8): Cada mensagem é lacrada no aparelho de quem envia e só abre no de quem recebe (HPKE com X25519 e AES-256, assinada com Ed25519). Nem a Cloudflare nem, entre dois celulares, o PC no meio conseguem ler. O PC vê quem escreve para quem, quando e mais ou menos quanto. A Cloudflare só vê que algo passa.
- As configurações do programa no celular (2.9.8): **Ainda só no PC:** tabelas, logins, botões, o visual e algumas coisas que poderiam trancar você do lado de fora. Senhas e chaves nunca viajam, o celular só vê se há uma guardada. O resto vem aos poucos.
- Mensageiro (2.9.5): Com as mesmas configurações em todos, os aparelhos participantes trocam suas configurações, lacradas como qualquer mensagem. Nenhum participa sem um sim no próprio aparelho. Quem participa também pode mudar configurações dos outros, por exemplo quando mensagens antigas são apagadas.
- Avisos no Discord, Telegram, Home Assistant ou em um endereço seu (2.6.0, só se você configurar): a mensagem sai direto do seu PC. O Discord e o Telegram podem lê-la e veem seu endereço IP. Os nomes dos jogos podem ser omitidos.
- Jogos grátis na Epic, GOG e Prime Gaming (2.6.4, pode ser desligado): o app lê páginas públicas da Epic, da GOG e da Amazon, sem login e sem cookies. As lojas veem seu endereço IP; a Epic e a GOG também recebem as duas letras do seu país.
- Steam Replay (2.6.8, pode ser desligado): ao abrir a retrospectiva do ano, o app pede o seu Replay à Steam, com o seu login na Steam ou a sua chave Web API. O pedido vai só para a Steam, e nada da resposta é salvo.
- Carregar uma fonte (3.6.1): só quando você clica em “Carregar” o programa busca o arquivo no Google (fonts.gstatic.com, e fonts.google.com se ele mudou de lugar). O Google vê então o seu endereço IP e qual é a fonte. Sem esse clique ninguém é consultado.

## Segredos

- **Senha da Steam:** nunca necessária, nunca salva.
- **Todos os outros segredos** (chave de API, pareamento do celular, chave de IA, chave do IsThereAnyDeal/SteamGridDB, login da Steam lembrado): no `config.json`, criptografados com AES-256-GCM (`sia1:…`). A chave mestra fica no cofre do sistema (Windows DPAPI, chaveiro do macOS, Secret Service do Linux) ou, sem cofre, em um arquivo de chave que só você consegue ler (`master_key.json`). O log oculta chaves, cookies e códigos automaticamente.
- **Novo PC ou conta (1.3.6):** *Configurações → Criptografia e mudança → Criar pacote de mudança*, escolha uma senha, copie a pasta de dados e o pacote e depois use *Importar pacote de mudança* no novo PC.
- Não compartilhe o `config.json` nem capturas de tela das configurações.

## Apagar tudo

Desinstale o programa e depois apague `Documentos/Steam Idle Automation` e a pasta da chave mestra: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (mais o item do chaveiro `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Olhando dentro de steam_cache.db (1.3.1)

`steam_cache.db` é um arquivo SQLite comum que qualquer visualizador SQLite abre. O gratuito [DB Browser for SQLite](https://sqlitebrowser.org) funciona bem:

1. Instale o DB Browser for SQLite e escolha *Arquivo → Abrir banco de dados somente leitura…*, depois `steam_cache.db` na sua pasta de cache (*Configurações → Pasta de cache → Abrir*). Somente leitura é seguro com o app aberto.
2. Aba *Navegar dados*, tabela `docs`: `doc` é o cache (por exemplo `steam_catalog`), `key` a entrada (muitas vezes um AppID), `value` a entrada em JSON. Digite na linha de filtro acima de uma coluna para buscar, por exemplo `steam_catalog` em `doc` e `620` em `key`.
3. A tabela `doc_info` mostra quando cada cache mudou pela última vez, a tabela `meta` a versão do formato e a hora da última atualização de cada cache.
4. A aba *Executar SQL* responde perguntas, por exemplo `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Prefere um arquivo simples? *Configurações → Gerenciamento de caches → Exportar como JSON* grava o cache escolhido em `<pasta de cache>\export\<cache>.json`. Não edite o banco com o app aberto.
