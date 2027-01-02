# Referência de definições

Todas as definições ficam em `config.json` na pasta de dados. O nome em `code` é a chave no ficheiro.

Num ecrã largo a página de Definições mostra os seus grupos em até três colunas: Python a partir de cerca de 2100 px de largura de janela (duas a partir de 1300 px). Janelas mais estreitas mantêm uma coluna.

## Geral
| Chave | Predefinição | Significado |
|---|---|---|
| `api_key` | vazio | chave da Steam Web API (opcional, 32 caracteres) |
| `steam_id` | auto | o seu SteamID64 de 17 dígitos |
| `language` | auto | idioma do programa: vazio = idioma do sistema (senão inglês), ou um de `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; vale depois de reiniciar (1.4.0) |
| `language_autofetch` | sim | Transferir idiomas que faltam automaticamente. O idioma escolhido, um desatualizado após uma atualização e o de um telemóvel que pedir. Desligado: só quando mandar. (3.6.0) |
| `setup_show` | `first` | Mostrar o assistente de configuração: `first` (Só na primeira vez), `always` (A cada início), `never` (Nunca). Percorre as definições mais importantes passo a passo. Nunca abre sozinho ao iniciar com o computador ou após uma atualização. (2.9.1) |
| `steam_path` | auto | Pasta do Steam |
| `steam_library` | `steamclient` | `steamclient` = o `steamclient64.dll` do Steam (recomendado); `game` = depuração: o `steam_api64.dll` de um jogo, senão o do Steam. O antigo `auto` passa a `steamclient` |
| `check_updates` | sim | `update_mode` = `off`: Procurar novas versões mesmo assim e só me avisar |
| `update_mode` | `load` | Atualizações automáticas: `off` = Desativadas, `load` = Só transferir e me avisar quando a atualização estiver pronta (recomendado), `auto` = Instalar sozinho, os jogos em execução continuam (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Procurar atualizações ao iniciar o programa / Enquanto está aberto, procurar atualizações: `every` = De tempos em tempos (recomendado), `push` = Assim que sair uma versão (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Procurar a cada (1–999) / Unidade: `minutes` = minutos, `hours` = horas, `days` = dias, `weeks` = semanas, `months` = meses (30 dias) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: por segurança, procurar mesmo assim a cada (horas) / Push: depois da mensagem, esperar um tempo aleatório de até (segundos) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Bom momento: `unused` = Quando eu não usar este programa por um tempo (recomendado), `away` = Quando ninguém estiver no PC (sem rato nem teclado), `no_games` = Quando nenhum jogo estiver a correr aqui, `start` = Só logo após iniciar o programa, `now` = De imediato, assim que for transferida / Esperar este tempo sem uso (minutos) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Instalar só em certos horários do dia / Das (hora, 0 a 23) / Até (hora, 0 a 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Avisar com esta antecedência (segundos, 0 = não avisar) / “Mais tarde” significa: de novo após (horas) / Dizer-me depois o que foi instalado (1.7.7) |
| `qt_update_note` | `system` | Mostrar avisos de atualização: `system` = Como notificação do Windows, `window` = Na janela do programa, `both` = Ambos. Se o Windows segurar a notificação (desativada, sessão de foco), ela aparece na janela. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Botão de atualização na barra de título / Botão de novidades na barra de título (2.3.5) |
| `qt_title_click` | `now` | Clique em “Atualizar para v…”: `now` = Atualiza de imediato, `window` = Mostra primeiro as novidades (2.3.5) |
| `qt_update_card` | true | Pequeno cartão enquanto a janela desaparece para uma atualização. Avisa que uma atualização está em andamento. Não aparece se a janela estava oculta ou minimizada. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Instalar só versões lançadas há pelo menos (horas) / Deixar pelo menos este tempo entre duas atualizações automáticas (horas) (1.7.7) |
| `update_unfinished` | `previous` | Quando a versão mais recente ainda está a ser gerada: `previous` = Usar a versão pronta mais recente (recomendado), `wait` = Esperar pela versão mais recente, `early` = Usar assim que o ficheiro para este PC estiver pronto (1.7.1) |
| `update_pending_minutes` | 15 | Enquanto uma versão é gerada, verificar a cada (minutos) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Idioma do registo de alterações ("" = Igual ao programa) / Registo: mostrar também a app de telemóvel / Registo: mostrar também as linhas sobre novos testes (1.7.1) |
| `update_back_updates` | "stay" | Atualizações automáticas após voltar de versão: `stay` = Desativadas, mas avisar sobre novas versões / `quiet` = Desativadas, sem procurar novas versões / `keep` = Deixar como estão (pode voltar logo à versão nova) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Copiar definições e listas antes de voltar de versão / Quantas dessas cópias manter, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Um Setup iniciado por si pode atualizar o programa em uso: os jogos continuam e o programa reinicia sozinho. Desligado: o Setup pergunta e fecha o programa primeiro, como antes. Nesse caso os jogos param. / Esperar pelo Setup no máximo (minutos), 1–60 (1.7.3) |
| `autostart` | desligado | iniciar com o PC (uma entrada de início de sessão por edição) |
| `autostart_resume` | sim | após reiniciar, continuar os modos que estavam a correr |
| `autostart_minimized` | sim | iniciar minimizado ao iniciar com o PC |
| `autostart_delay` | 60 | segundos de espera após o início de sessão antes de continuar (0–900); também espera pelo Steam |
| `start_order` | `staged` | `staged` = primeiro janela e visão geral, o resto um a um, `together` = tudo de uma vez (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: segundos de espera depois da visão geral (0–120) |
| `start_pause_seconds` | `2` | `staged`: segundos entre duas partes (0–60) |
| `start_limit_seconds` | `90` | `staged`: continuar sem a visão geral após estes segundos (10–600) |
| `start_pages` | `quiet` | Páginas por trás da visão geral: `quiet` = Prepará-las num momento calmo após o início (recomendado) · `needed` = Só quando eu as abrir (poupa memória) · `together` = Todas antes de a janela aparecer (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Repouso do rato antes da página seguinte (segundos) (0–30) (2.5.6) |
| `close_action` | perguntar | o que o X da janela faz: `ask` (perguntar), `tray` (continuar ao lado do relógio) ou `quit` (sair) |
| `minimize_to_tray` | desligado | o botão Minimizar também esconde a janela ao lado do relógio |
| `tray_always` | sim | Mostrar sempre o ícone ao lado do relógio enquanto o programa estiver aberto (1.8.7) |
| `tray_keep_shown` | sim | Manter o ícone ativado nas definições da barra de tarefas (2.7.0) |
| `remember_window` | sim | reabrir no mesmo monitor, lugar e tamanho, maximizada/ecrã inteiro como da última vez |
| `stop_all_buttons` | `both` | Botões na janela (1.9.7): `both` = Ambos (recomendado) / `stop` = Só "Parar tudo" / `quit` = Só "Parar tudo e sair" / `none` = Nenhum (continuam no menu ao lado do relógio) |
| `stop_all_hold` | `manual` | Inícios automáticos depois: `manual` = Suspensos até eu iniciar algo (recomendado) / `minutes` = Suspensos por um tempo fixo / `none` = Permitidos de imediato (uma agenda pode reiniciar) |
| `stop_all_hold_minutes` | 60 | Minutos de pausa |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | O que "Parar tudo" para: `playtime` = Tempo de jogo / `achievements` = Proezas / `free` = Free Packages / `cards` = Cartas colecionáveis / `tools` = Mercado, chaves e limpeza de licenças / `events` = Assistente de eventos / `pictures` = Carregamento de imagens da loja / `scans` = Pesquisas (catálogo, lista grátis, preços, desejos) |
| `stop_all_ask` | `never` | Perguntar antes de parar: `never` = Nunca, um clique basta (recomendado) / `running` = Só quando algo está em execução / `always` = Sempre |
| `stop_quit_ask` | `never` | Perguntar antes de parar e sair: `never` = Nunca, um clique basta (recomendado) / `running` = Só quando algo está em execução / `always` = Sempre |
| `stop_quit_wait_seconds` | 15 | Segundos para os jogos encerrarem corretamente |
| `stop_quit_resume` | sim | O próximo início automático continua o que estava em execução |
| `stop_quit_server` | sim | Encerrar também um modo servidor em segundo plano |
| `ui_window` | `qt` | Python (1.5.8 a 2.2.7): qual janela abria. Sem efeito desde 2.2.8, só existe a janela Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): design, cores próprias e a luz em movimento (lugar, estilo, cores, velocidade, largura …) |
| `rgb_sync` (2.0.9) | desligado | Python: Sincronizar a iluminação do PC com a app. Experimental: ainda não testado com dispositivos RGB reais. Funcione ou não, conte-nos numa issue no GitHub. |
| `rgb_source` | `auto` | Ligação: `auto` = Automático: OpenRGB, senão Windows, `openrgb` = Só OpenRGB, `windows` = Só a iluminação dinâmica do Windows |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Endereço do servidor OpenRGB / Porta do servidor OpenRGB |
| `rgb_effect` | `app` | Efeito: `app` = Como na janela, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Cores: `app` = Como na janela, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Como a luz se distribui: `device` = Cada dispositivo mostra uma volta completa, `chain` = Uma luz percorre todos os dispositivos, `same` = Todas as lâmpadas na mesma cor |
| `rgb_when` | `always` | Quando o PC se ilumina: `always` = Sempre, `window` = Só enquanto esta janela está à frente, `games` = Só enquanto há jogos a correr |
| `rgb_brightness` | 100 | Brilho (por cento), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Segundos por volta (0 = como na janela) / Imagens por segundo (30 recomendado) |
| `rgb_reverse` / `rgb_restore` | não / sim | Girar ao contrário / Restaurar depois a iluminação antiga |
| `rgb_skip` | [] | Dispositivos que participam: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): deslocamento suave, paragem em linhas inteiras, linhas por passo da roda, altura da linha, tamanho do texto |
| `qt_font` | `""` | Fontes – Fonte do texto (3.6.1) |
| `qt_font_title` | `""` | Fontes – Fonte dos títulos (3.6.1) |
| `qt_font_list` | `""` | Fontes – Fonte das listas (3.6.1) |
| `qt_font_mono` | `""` | Fontes – Fonte do código e dos números (3.6.1) |
| `font_folders` | `[]` | Fontes – Pastas próprias (3.6.1) |
| `font_web` | sim | Fontes – Mostrar fontes livres para carregar (3.6.1) |
| `font_shuffle` | `false` | Fontes – Trocar a fonte ao acaso (3.6.6) |
| `font_shuffle_every` | `1` | Fontes – Trocar a cada (3.6.6) |
| `font_shuffle_unit` | `"days"` | Fontes – Unidade (3.6.6) |
| `font_shuffle_from` | `"program"` | Fontes – Entre quais fontes (3.6.6) |
| `font_shuffle_parts` | `"one"` | Fontes – O que muda (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Fontes – Quais tipos (3.6.6) |
| `font_shuffle_start` | `false` | Fontes – Também a cada início do programa (3.6.6) |
| `font_shuffle_fair` | `true` | Fontes – Nenhuma duas vezes antes de todas terem a vez (3.6.6) |
| `font_shuffle_tell` | `true` | Fontes – Dizer rapidamente qual é a fonte agora (3.6.6) |
| `font_favourites` | `[]` | Fontes – Favoritas (3.6.6) |
| `font_sample` | `""` | Fontes – O seu texto de teste (3.6.6) |
| `font_sample_size` | `22` | Fontes – O seu texto de teste (px) (3.6.6) |
| `font_sample_list` | `false` | Fontes – Também na lista (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zoom das listas e da janela inteira em por cento, menu com os nomes |
| `qt_zoom_snap` | `true` | Os passos de zoom encaixam em linhas inteiras (recomendado) (3.0.5) |
| `qt_zoom_rows` | `1` | Linhas a mais ou a menos por passo de zoom (1 recomendado), 1–5 (3.0.5) |
| `review_top` | 8 | Retrospetiva do ano: Jogos na lista de tarefas (3–12) (Python, 1.9.8) |
| `review_ach_runs` | sim | Retrospetiva do ano: Contar sessões que só desbloqueiam proezas (Python, 1.9.8) |
| `review_names` | sim | Retrospetiva do ano: Mostrar os nomes dos jogos (também nas imagens guardadas) (Python, 1.9.8) |
| `review_humor` | sim | Retrospetiva do ano: Carta com uma piscadela (Python, 1.9.8) |
| `review_animate` | sim | Retrospetiva do ano: Páginas e carimbo com movimento (Python, 1.9.8) |
| `review_remind` | sim | Retrospetiva do ano: Lembrar perto do Ano-Novo (Python, 1.9.8) |
| `review_steam` | sim | Retrospetiva do ano: Página com os números do Steam Replay. Pede o seu Replay ao Steam quando abre a retrospetiva do ano. Nada disso é guardado. (2.6.8) |
| `review_steam_compare` | sim | Retrospetiva do ano: Mostrar ao lado os números da app (2.6.8) |
| `review_steam_months` | sim | Retrospetiva do ano: Horas por mês, contadas pelo Steam (2.6.8) |
| `review_steam_top` | 5 | Retrospetiva do ano: Jogos mais jogados, contados pelo Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Retrospetiva do ano: Abrir a página do Steam: `browser` = no navegador, `steam` = no Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / sim | Python: Sensação do deslizamento: `direct` = Começa de imediato, termina suave (recomendado), `soft` = Começa e termina suave / Manter as linhas desenhadas prontas (deslocamento mais fluida, recomendado) (1.7.2) |
| `row_numbers` | sim | Python: Numerar as linhas das listas de jogos (só orientação ao deslizar, não ordena nada) (1.7.6) |
| `test_appid` | 480 | jogo do botão de teste |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | sim / não / não | Perguntar antes de trocar / Mostrar nomes de início de sessão / Permitir também contas sem início de sessão lembrado (o Steam pedirá a palavra-passe) |
| `account_after` | `none` (`same`, `last`) | Contas Steam – Depois da troca: `none` = Não iniciar nada, `same` = Continuar o que estava a correr, `last` = Iniciar o que correu por último nessa conta |
| `account_parts` | `lists, free, targets, library` | Separado para cada conta: `lists` = Jogos concluídos, `free` = Histórico dos Free Packages, `targets` = Definições de tempo de jogo e proezas, `library` = Exclusões e filtros da biblioteca |
| `account_start_steam` / `account_silent` / `account_go_online` | sim / sim / sim | Abrir o Steam de novo depois / Abrir o Steam minimizado / Desligar o modo offline do Steam para a conta |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | não / 60 / 120 / 10 | Forçar o encerramento do Steam se ele não fechar (saves na nuvem podem ficar incompletos) / Segundos de espera até o Steam fechar / Segundos de espera pelo início de sessão / Cópias a manter (0 = todas) |
| `shots_show` | `all` | Capturas de ecrã: `all` = Todas as imagens, `local` = Só as não enviadas, `uploaded` = Só as enviadas, `unlisted` = Só as que faltam na lista do Steam |
| `shots_sort` | `newest` | Capturas de ecrã – Ordem: `newest` = Mais recentes primeiro, `oldest` = Mais antigas primeiro, `largest` = Maiores primeiro, `smallest` = Menores primeiro |
| `shots_double` / `workshop_double` | `open` / `web` | Clique duplo: `open` = Abrir, `folder` = Abrir pasta, `steam` = Gestor de capturas do Steam / `web` = Página da Workshop, `steam` = Abrir no Steam, `folder` = Abrir pasta |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / sim / não | Largura da pré-visualização em píxeis / Ler ao abrir a página / Mostrar todas as contas Steam deste PC |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / sim / sim | Exportação: `zip` = Um ficheiro ZIP, `folder` = Uma pasta / Nomear ficheiros por jogo e data / Uma pasta por jogo |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Adicionar imagens: `file` = Usar a data do ficheiro, `now` = Usar a data de hoje / Qualidade JPG em percentagem / Lado maior em píxeis (0 = o máximo que o Steam permite) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Pasta de backup / Backups a manter (0 = todos) |
| `workshop_show` / `workshop_titles` | `all` / sim | Workshop: `all` = Todos os itens, `outdated` = Só com atualização pendente, `problems` = Só com algum problema, `orphan` = Só jogos não instalados / Perguntar ao Steam nomes e versões mais recentes |
| `event_mode` | `remind` (`off`, `auto`) | Eventos do Steam – O que a app pode fazer: `off` = Nada, `remind` = Só me lembrar (não muda nada no Steam), `auto` = Percorrer a lista e obter os itens gratuitos sozinha |
| `event_queue_type` | `new` (`soon`, `releases`) | Eventos do Steam – Qual lista: `new` = Novidades para si, `soon` = Em breve, `releases` = Todos os lançamentos |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | sim / não / sim / sim / sim | Eventos do Steam – Percorrer a lista de descobertas quando a promoção der algo por isso / Também sem promoção (não rende nada) / Obter o autocolante gratuito do dia, se a promoção tiver um / Mensagem neste PC / Mensagem no telemóvel |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Eventos do Steam – Horas entre duas verificações [1–48] / Não antes desta hora do dia (0–23) [0–23] / Máximo de listas por dia [1–10] / Pausa por jogo em segundos [1–60] / Anunciar com tantos dias de antecedência (0 = só no início) [0–14] / Avisar tantos dias antes do fim (0 = nunca) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Eventos do Steam – Avisar sobre: `sale` = Início de uma grande promoção, `open` = Itens que ainda faltam hoje, `ending` = Fim de uma promoção com itens em falta, `awards` = Steam Awards, `nextfest` = Next Fest com demos gratuitas, `fest` = Festivais temáticos |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | sim / sim / sim / sim / sim | Jogos grátis de outras lojas – Procurar jogos grátis de outras lojas / Verificar de novo logo após o início de um jogo anunciado / Mostrar também jogos anunciados / Mensagem neste PC / Mensagem no telemóvel |
| `gw_stores` | `epic, gog, prime` | Jogos grátis de outras lojas – Lojas: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Jogos grátis de outras lojas – Avisar sobre: `new` = novos jogos grátis, `ending` = ofertas que terminam em breve, `next` = jogos anunciados |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Jogos grátis de outras lojas – Verificar a cada (horas) [1–168] / "Termina em breve" a partir de (horas antes do fim) [1–72] |
| `gw_prime_days` | 34 | Jogos grátis de outras lojas – Manter jogos do Prime na lista por (dias) [7–120]. A Amazon só informa o dia em que um jogo começa, nunca o fim. Depois desses dias o jogo sai da lista; talvez ainda esteja disponível. |
| `gw_extras` / `gw_hide_done` | não / não | Jogos grátis de outras lojas – Mostrar também extras grátis (DLC) / Ocultar jogos que já tenho |
| `gw_country` | – | Jogos grátis de outras lojas – País da loja. Duas letras, define a moeda (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | sim / sim / sim / sim | Calendário de lançamentos – Acompanhar as datas de lançamento da lista de desejos / Verificar de novo pouco depois da hora prevista / Mensagem neste PC / Mensagem no telemóvel |
| `cal_tell` | `soon, out, moved, dated` | Calendário de lançamentos – Avisar sobre: `soon` = Lançamento próximo, `out` = Já saiu, `moved` = Data alterada, `dated` = Data anunciada |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Calendário de lançamentos – Lembrar tantos dias antes [1–60] / Lembrete extra, dias antes (0 = nenhum) [0–180] / Lembretes não antes das (hora) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | sim / sim / sim / sim | Calendário de lançamentos – Também DLCs, banda sonora e software / Também lançamentos em acesso antecipado / Também jogos só com mês, trimestre ou ano / Também jogos sem data nenhuma |
| `cal_hours` / `cal_past_days` | 12 / 30 | Calendário de lançamentos – Verificar a cada (horas) [1–168] / Continuar a mostrar jogos lançados por (dias) [0–365] |
| `cal_view` | `month` | Calendário de lançamentos – O calendário abre como: `month` = Mês, `list` = Lista |
| `cal_week` | `auto` | Calendário de lançamentos – A semana começa na: `auto` = Como no sistema, `monday` = Segunda-feira, `sunday` = Domingo |
| `gn_on` | sim | Novidades dos seus jogos – Reunir as novidades dos meus jogos (3.2.4) |
| `gn_games` | `all` | Novidades dos seus jogos – Ver em: `all` = todos os jogos da biblioteca / `played` = jogos que joguei / `recent` = jogos das últimas duas semanas (3.2.4) |
| `gn_notify` | `star` | Novidades dos seus jogos – Avisar sobre novidades de: `off` = nenhum jogo / `star` = jogos com estrela / `recent` = jogos das últimas duas semanas e com estrela / `played` = todos os jogos que joguei / `all` = todos os jogos (3.2.4) |
| `gn_tell` | `patch, news` | Novidades dos seus jogos – Avisar sobre: `patch` = Notas de atualização / `news` = Novidades / `press` = Imprensa (3.2.4) |
| `gn_hours_recent` | 6 | Novidades dos seus jogos – Jogos com estrela e das últimas duas semanas: a cada (horas) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Novidades dos seus jogos – Outros jogos que joguei: a cada (horas) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Novidades dos seus jogos – Todo o resto: a cada (horas) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Novidades dos seus jogos – Perguntas ao Steam por hora, no máximo [10–1200] (3.2.4) |
| `gn_pause` | 2 | Novidades dos seus jogos – Pausa entre duas perguntas (segundos) [1–60] (3.2.4) |
| `gn_each` | 5 | Novidades dos seus jogos – Artigos mais recentes por jogo [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Novidades dos seus jogos – Os artigos saem da lista após (dias) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Novidades dos seus jogos – Reunir novidades numa mensagem (minutos, 0 = de imediato) [0–1440] (3.2.4) |
| `gn_press` | desligado | Novidades dos seus jogos – Também artigos da imprensa (3.2.4) |
| `gn_guess` | sim | Novidades dos seus jogos – Títulos como "Update 1.2" contam como notas de atualização, mesmo sem a marca do Steam (3.2.4) |
| `gn_translate` | sim | Novidades dos seus jogos – Mostrar o texto traduzido quando houver (3.2.4) |
| `gn_open_reads` | sim | Novidades dos seus jogos – Abrir um artigo marca-o como lido (3.2.4) |
| `gn_unread` | desligado | Novidades dos seus jogos – Começar só com os não lidos (3.2.4) |
| `gn_view` | `all` | Novidades dos seus jogos – Mostrar primeiro: `all` = Tudo / `patch` = Notas de atualização / `news` = Novidades / `press` = Imprensa (3.2.4) |
| `gn_desktop` | sim | Novidades dos seus jogos – Mensagem neste PC (3.2.4) |
| `gn_phone` | sim | Novidades dos seus jogos – Mensagem no telemóvel (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | sim / sim / sim | Alarme – Vigiar o tempo de jogo (recomendado) / Avisar quando o Steam não somar tempo de jogo / Avisar quando a aplicação e o Steam mostrarem horas diferentes |
| `tripwire_minutes` | 120 | Alarme – Minutos sem tempo novo até ao aviso (30–1440, recomendado 120) |
| `tripwire_diff_hours` | 3 | Alarme – Diferença permitida em horas (0,5–100, recomendado 3) |
| `tripwire_check_minutes` | 10 | Alarme – Perguntar ao Steam a cada … minutos (5–120, recomendado 10) |
| `tripwire_confirm` | 3 | Alarme – Verificações seguidas até ao aviso (1–20, recomendado 3) |
| `tripwire_repeat_hours` | 24 | Alarme – Lembrar do mesmo problema após … horas (0 = nunca, recomendado 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | sim / sim / sim / sim | Alarme – Aprender o atraso habitual do Steam e esperar mais se preciso (recomendado) / Avisar também quando voltar ao normal / Mensagem neste PC / Mensagem no telemóvel |
| `tripwire_restart` | sim | Alarme – Fechar e reiniciar um jogo que o Steam já não conta (2.8.6) |
| `tripwire_catch_up` | sim | Alarme – Recuperar o tempo que falta no Steam (2.8.6) |
| `tripwire_tries` | 2 | Alarme – Tentativas por jogo antes de desistir (2.8.6) |
| `tripwire_done_minutes` | 30 | Alarme – Jogos terminados: diferença permitida em minutos (2.8.6) |
| `tripwire_ignore` | vazio | Alarme – Nunca verificar estes jogos (AppIDs separados por vírgulas) |
| `dice_state` | `any` | O que eu jogo hoje? – Quais jogos (2.8.0): `any` = todos, `new` = nunca jogados de verdade, `started` = começados, `forgotten` = esquecidos |
| `dice_players` | `any` | O que eu jogo hoje? – Quem joga: `any` = tanto faz, `solo` = sozinho, `coop` = juntos (co-op), `couch` = no mesmo sofá, `multi` = multijogador |
| `dice_installed` / `dice_genres` | `any` / `[]` | O que eu jogo hoje? – Instalados: `any`, `yes`, `no` / Género |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | O que eu jogo hoje? – Concluído em no máximo … horas [0–500] / Concluído em no mínimo … horas [0–500] / Pelo menos … % de análises positivas [0–100]; 0 = tanto faz |
| `dice_count` | 1 | O que eu jogo hoje? – Jogos por lançamento [1–6] |
| `dice_weight` | `equal` | O que eu jogo hoje? – Sai com mais frequência: `equal` = todos por igual, `new` = pouco jogados, `reviews` = bem avaliados, `short` = rápidos de concluir, `forgotten` = parados há muito tempo |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | O que eu jogo hoje? – “Nunca jogado de verdade” até … horas [0–100] / “Esquecido” após … dias sem jogar [1–3650] / Não repetir as últimas … sugestões [0–500] |
| `dice_real` / `dice_free` / `dice_family` | sim / sim / sim | O que eu jogo hoje? – Contar só o jogo de verdade: descontar o tempo acumulado por esta app / Também jogos gratuitos / Também jogos da família Steam |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | não / não / não / não / não / sim | O que eu jogo hoje? – Também programas / Também ferramentas / Também demos / Também bandas sonoras e outros extras / Também jogos sem dados / Fazer o dado girar |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Calculadora de ultrapassagem – As minhas horas por dia (3.0.8): `nonstop` = 24 horas por dia, `weeks` = como nas últimas duas semanas, `own` = número próprio [1–24] |
| `chase_lead` | 1 | Calculadora de ultrapassagem – Horas de vantagem que contam como ultrapassado |
| `chase_still` / `chase_same` / `chase_nonstop` | sim / sim / sim | Calculadora de ultrapassagem – Mostrar estes casos: Se ele parar / Se continuar assim / Se jogar 24 h por dia |
| `chase_sort` | `hours` | Calculadora de ultrapassagem – Ordem: `hours` = mais horas primeiro, `soon` = ultrapassado antes primeiro |
| `chase_refresh_hours` | 12 | Calculadora de ultrapassagem – Ler os perfis públicos de novo após … horas (0 = só com o botão) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Calculadora de ultrapassagem – Procurar um jogo (AppID) / Jogador |
| `dice_conds` / `dice_match` | `[]` / `all` | O que eu jogo hoje? – Condições próprias / Um jogo encaixa-se se cumprir: `all` = todas as condições, `any` = pelo menos uma condição |
| `dice_never` / `dice_last` | `[]` / `[]` | O que eu jogo hoje? – Nunca sugeridos (AppIDs) / Não repetir as últimas … sugestões (AppIDs) |
| `awake_on` | sim | Suspensão do PC – Manter o PC acordado enquanto algo estiver a correr (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Suspensão do PC – Manter acordado para: `playtime` = Tempo de jogo, `achievements` = Proezas, `free` = Pacotes grátis, `cards` = Farm de cartas |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | não / sim / não / não | Suspensão do PC – Manter o ecrã ligado também / Também enquanto algo só espera (o seu jogo, horário, internet, Steam) / Também enquanto só espera novos jogos / Também na bateria |
| `awake_battery_min` | 30 | Suspensão do PC – Na bateria, só até (%) [5–100] |
| `inv_on` | desligado | Invisível para os amigos – Esconder-me dos amigos enquanto os jogos correm (3.2.9) |
| `inv_status` | `invisible` | Invisível para os amigos – Estado enquanto isso: `invisible` = Invisível, o chat continua (recomendado) / `offline` = Offline, sem chat (3.2.9) |
| `inv_after` | `before` | Invisível para os amigos – Estado depois: `before` = Como antes (recomendado) / `online` = Online / `away` = Ausente / `busy` = Ocupado / `nothing` = Continuar escondido (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Invisível para os amigos – Esconder-me durante: `playtime` = Tempo de jogo / `achievements` = Proezas / `cards` = Farm de cartas (3.2.9) |
| `inv_paused` | sim | Invisível para os amigos – Continuar escondido nas pausas (3.2.9) |
| `inv_own` | desligado | Invisível para os amigos – Mostrar-me quando eu mesmo jogo (3.2.9) |
| `inv_delay` | 60 | Invisível para os amigos – Voltar após o último jogo (segundos) [0–3600] (3.2.9) |
| `inv_respect` | sim | Invisível para os amigos – Não mexer no meu estado se eu o mudei nesse meio-tempo (3.2.9) |
| `inv_strict` | desligado | Invisível para os amigos – Só iniciar jogos quando eu estiver escondido (3.2.9) |
| `inv_window` | desligado | Invisível para os amigos – Só em certos horários (3.2.9) |
| `inv_from` | 8 | Invisível para os amigos – Das (hora) [0–23] (3.2.9) |
| `inv_to` | 18 | Invisível para os amigos – Até (hora) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Invisível para os amigos – Aviso no PC e no telemóvel: `trouble` = Só se algo correr mal / `all` = Todas as vezes / `none` = Nunca (3.2.9) |
| `after_action` | `none` | Suspensão do PC – Quando tudo terminar: `none` = Continuar ligado, `sleep` = Suspender, `hibernate` = Hibernar, `shutdown` = Desligar |
| `after_parts` | `playtime, achievements, free, cards` | Suspensão do PC – Isto precisa de ter terminado |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Suspensão do PC – Ninguém no rato e teclado há (minutos, 0 = ignorar) [0–240] / Contagem para cancelar (segundos) [30–3600] / "Mais tarde" espera (minutos) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | não / sim / não | Suspensão do PC – O fim do horário conta como terminado / Esperar enquanto outro programa mantém o PC acordado (filme, download) / Sempre (senão só uma vez, depois continua ligado) |
| `after_window` / `after_from` / `after_to` | não / 22 / 7 | Suspensão do PC – Só em certos horários / Das (hora) / Até (hora) |
| `after_desktop` / `after_phone` | sim / sim | Suspensão do PC – Mensagem neste PC / Mensagem no telemóvel |
| `cost_on` | sim | Custo da eletricidade – Mostrar o custo da eletricidade (3.0.9) |
| `cost_watts` | 60 | Custo da eletricidade – Consumo do PC durante o idle (watts) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Custo da eletricidade – Preço por kWh [0–10000] / Moeda (3.0.9) |
| `cost_anyway` | `never` | Custo da eletricidade – O PC estaria ligado de qualquer forma?: `never` = Não, só fica ligado para o idle, `hours` = Sim, em certos horários, `always` = Sim, sempre (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Custo da eletricidade – Ligado de qualquer forma a partir de (hora) / Ligado de qualquer forma até (hora) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Custo da eletricidade – Nestes dias: `0` = Seg, `1` = Ter, `2` = Qua, `3` = Qui, `4` = Sex, `5` = Sáb, `6` = Dom (3.0.9) |
| `cost_extra_watts` | 5 | Custo da eletricidade – Consumo extra do idle quando o PC já está ligado (watts) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Custo da eletricidade – O que conta: `playtime` = Tempo de jogo, `achievements` = Proezas (3.0.9) |
| `cost_main` | `month` | Custo da eletricidade – Número grande: `today` = Hoje, `week` = Últimos 7 dias, `month` = Este mês, `year` = Este ano, `all` = Tudo o que foi registado (3.0.9) |
| `cost_night` | desligado | Custo da eletricidade – Segundo preço em certos horários (tarifa noturna) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Custo da eletricidade – Segundo preço por kWh [0–10000] / Segundo preço a partir de (hora) / Segundo preço até (hora) (3.0.9) |
| `net_watch` | sim | Queda da internet – Perceber quando a internet cai (recomendado) (2.5.1) |
| `net_check_minutes` | 1 | Queda da internet – Verificar a internet a cada … minutos (1–60, recomendado 1) (2.5.1) |
| `net_compare` | sim | Queda da internet – Comparar depois com o Steam (recomendado) (2.5.1) |
| `net_compare_minutes` | 120 | Queda da internet – Minutos que o Steam tem para indicar (30–720, recomendado 120) (2.5.1) |
| `net_catch_up` | sim | Queda da internet – Recuperar tempo de jogo e proezas que faltam (recomendado) (2.5.1) |
| `net_min_minutes` | 2 | Queda da internet – Avisar só de quedas a partir de … minutos (0–120, recomendado 2) (2.5.1) |
| `net_note_back` | sim | Queda da internet – Avisar quando a internet voltar (recomendado) (2.5.1) |
| `net_note_result` | sim | Queda da internet – Avisar o resultado da comparação (recomendado) (2.5.1) |
| `net_board` | sim | Queda da internet – Mostrar o resultado uma vez na app do telemóvel (recomendado) (2.5.1) |
| `net_desktop` | sim | Queda da internet – Mensagem neste PC (2.5.1) |
| `net_phone` | sim | Queda da internet – Mensagem no telemóvel (2.5.1) |
| `net_keep` | sim | Queda da internet – Guardar um histórico das quedas da internet. Cada queda é anotada na base de dados de cache deste PC com início, fim e duração, além do resultado da comparação com o Steam. PC e telemóvel mostram em "Internet e endereços IP". (2.8.5) |
| `net_keep_days` | 365 | Queda da internet – Guardar as quedas (dias). 0 = para sempre. Ficam no máximo as 5.000 quedas mais recentes. (2.8.5) |
| `net_keep_short` | sim | Queda da internet – Anotar também quedas curtas sem aviso (2.8.5) |
| `net_public_ip` | sim | Queda da internet – Descobrir o endereço na internet. Pergunta à Cloudflare de qual endereço este PC vem, só quando alguém olha o resumo no PC ou no telemóvel. Nada mais é enviado. (2.8.5) |

## Biblioteca
| Chave | Predefinição | Significado |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | sim | o que conta como biblioteca |
| `include_demos` | não | Demos. Desligado: nenhuma demo recebe tempo de jogo, seja como for iniciada. Quem diz o que é uma demo é o próprio Steam, não o nome. (4.0.6) |
| `include_unclear` | não | Títulos que o Steam não classifica. O Steam não diz se são demos. Enquanto isto estiver desligado, não recebem tempo de jogo. (4.0.6) |
| `extra_appids` | vazio | AppIDs adicionados à mão |
| `excluded` | jogos com anti-cheat | nunca abertos |
| `hidden_games` | `[]` | Jogos ocultos (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Ocultar em: `library` = Tempo de jogo e proezas, `tools` = Estatísticas, relatórios e ferramentas, `files` = Jogos guardados, capturas de ecrã e Workshop, `phone` = Apps do telemóvel, voz e IA (3.2.2) |
| `hide_running` | desligado | Mostrar um jogo oculto enquanto ele estiver em execução (3.2.2) |
| `hide_alone` | desligado | Não acumular horas nem desbloquear proezas nos jogos ocultos (3.2.2) |
| `hide_sums` | sim | Contar os jogos ocultos nos totais e no progresso (3.2.2) |
| `hide_note` | sim | Mostrar abaixo da lista quantos jogos estão ocultos (3.2.2) |
| `auto_refresh_minutes` | 3 | recarregar biblioteca durante a execução, 0 = não |
| `watch_for_new_games` | sim | espera em vez de encerrar |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | sim / sim / sim | Imagens dos jogos – Mostrar imagens na lista da biblioteca / Procurar no Steam a imagem de jogos recentes / Preencher as lacunas com o SteamGridDB (1.6.8) |
| `sgdb_key` | vazio | Chave do SteamGridDB. Grátis: entre lá com o Steam e copie a chave da página de API. É guardada encriptada. |
| `pic_sgdb_style` | `any` | Estilo das imagens do SteamGridDB: `any` = Mais bem avaliadas, qualquer estilo, `alternate` = Outra arte, `blurred` = Fundo desfocado, `white_logo` = Logo branco, `material` = Plano e simples, `no_logo` = Sem logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | não / não | Permitir imagens de piada / Permitir imagens marcadas como adultas |
| `pic_retry_days` | 14 | Procurar de novo imagens ausentes após (dias), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | sim / sim / 256 | Python: Carregar todas as imagens guardadas na memória após o início (recomendado) / Procurar do Steam em segundo plano as imagens que faltam de toda a biblioteca (recomendado) / Memória para imagens (MB, 256 recomendado), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | sim | Mostrar imagens também na pesquisa da loja e em Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | não / não | Imagens de toda a loja Steam / Pausado por si (1.7.4) |
| `spic_scope` | `store` | Quais imagens: `store` = Toda a loja (biblioteca e lista de desejos primeiro), `library` = Só a minha biblioteca, `wishlist` = Só a minha lista de desejos (1.7.4) |
| `spic_size` | `normal` | Tamanho das imagens: `small` = Pequeno, 231 x 87 (cerca de 12 KB cada), `normal` = Normal, 460 x 215 (cerca de 42 KB cada, recomendado), `large` = Grande, 920 x 430 (cerca de 95 KB cada) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | sim / sim / sim / sim / sim / sim | Imagens de jogos / Imagens de DLCs / Imagens de demos / Imagens de software / Todo o resto (banda sonora, vídeos, mods, hardware) / Também o que ainda não foi lançado (1.7.4) |
| `spic_min_reviews` | 0 | Só jogos com pelo menos estas análises (0 = todos) (1.7.4) |
| `spic_folder` | "" | Onde estas imagens ficam (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Espaço máximo para estas imagens (GB, 0 = sem limite) / Deixar sempre livre na unidade (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Imagens ao mesmo tempo (6 recomendado) / Imagens por segundo no máximo (20 recomendado, poupa os servidores do Steam) / Limite de velocidade (Mbit/s, 0 = nenhum) (1.7.4) |
| `spic_when` | `always` | Quando carregar: `always` = Sempre, em segundo plano (recomendado), `idle` = Só quando a app não faz mais nada, `window` = Só em certos horários (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Das (hora, 0–23) / Até (hora, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | sim / 90 | Pausar enquanto eu jogo (recomendado) / Procurar imagens alteradas após (dias, 0 = nunca) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | sim / sim / sim / sim / sim | Família Steam (jogos emprestados) (1.6.9) – Ler a família Steam / Família (emprestados) / Listar também jogos emprestáveis que nunca joguei / Mostrar a coluna "Dono" na biblioteca / Ler quem jogou o quê e quando |
| `family_idle` / `family_achievements` | não / não | Correr jogos emprestados (tempo de jogo) / Desbloquear proezas em jogos emprestados |
| `family_quiet_days` | 14 | Deixar um jogo em paz se outros o jogaram nos últimos … dias (0 = desligado) [0–365] |
| `family_min_copies` | 1 | Só jogos que a família possui pelo menos … vezes [1–6] |
| `family_max_parallel` | 0 | Jogos emprestados ao mesmo tempo (0 = sem limite próprio) [0–32] |
| `family_guard_own_days` | 0 | Deixar também os meus jogos partilhados em paz se outros os jogaram nos últimos … dias (0 = desligado) [0–365] |
| `family_skip_members` | vazio | Nunca correr jogos destas pessoas (Nomes ou SteamID64, separados por vírgulas) |
| `family_refresh_hours` | 24 | Perguntar de novo ao Steam após … horas [1–720] |

## Tempo de jogo
| Chave | Predefinição | Significado |
|---|---|---|
| `skip_above_hours` | 100 | tempo alvo, 0 = sem alvo |
| `hours_per_game` | 12 | limite por sessão, 0 = nenhum |
| `max_parallel` | 30 | jogos ao mesmo tempo (1–32) |
| `slot_share` | desligado | Usar vagas de proezas livres para tempo de jogo |
| `slot_share_total` | 32 | Vagas para os dois modos juntos (1–32) |
| `slot_share_pick` | `most_left` | Qual jogo cede a vaga: `most_left` = O mais distante da meta / `least_left` = O mais próximo da meta / `newest` = Iniciado por último / `longest_run` = Em execução há mais tempo |
| `slot_share_same_game` | sim | Se o jogo em espera já está em execução, ele usa a própria vaga |
| `playlist_active` | `""` | O que corre (2.0.8): `""` = Biblioteca inteira / `@paid` = Só jogos pagos / `@free` = Só jogos gratuitos / `@free_first` = Primeiro os gratuitos, depois os pagos / `@paid_first` = Primeiro os pagos, depois os gratuitos / `@touch` = Correr cada jogo por alguns minutos (3.0.3) / `id` = Playlists |
| `playlists` | `[]` | Playlists: `name`, `games` (≤ 32), `goal` = `endless` (até parar) / `total` (até cada jogo ter X h) / `each` (X h por jogo e parar) / `app` (meta das definições), `hours`, `parallel` (Jogos ao mesmo tempo (0 = automático)), `order` = `list` (como nesta lista) / `app` (como escolhido acima da biblioteca), `excluded` (Correr também jogos da lista de exclusão) |
| `playlist_paid` | `goal: app` | Só jogos pagos: `goal`, `hours`, `parallel`, `unsold` (Também jogos que o Steam já não vende (preço desconhecido)) |
| `playlist_split` | `goal: app` | Primeiro os gratuitos, depois os pagos / Primeiro os pagos, depois os gratuitos / Só jogos gratuitos: `goal`, `hours`, `parallel`, `fill` (A tabela de baixo pode usar as vagas que a de cima deixar livres), `unknown` (Jogos sem preço), `family` (Jogos emprestados da família) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Correr cada jogo por alguns minutos: Minutos por jogo, 1–600 (3.0.3) |
| `touch_games` | `all` | Quais jogos: `all` = Todos os jogos juntos / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Minutos extras, 0–30. O Steam conta minutos inteiros e com um pequeno atraso. Com uma pequena reserva a meta é atingida com certeza. (3.0.3) |
| `touch_parallel` | `0` | Correr cada jogo por alguns minutos: Jogos ao mesmo tempo (0 = automático), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Ao guardar com jogos em execução: `all` = Parar todos os jogos e recomeçar / `needed` = Reiniciar só os jogos cujo tempo muda. Para as definições com botão Guardar. O tempo já corrido conta de qualquer forma. (3.1.6) |
| `plan_active` | `""` | Qual plano corre: `id` (3.1.7) |
| `plans` | `[]` | Um plano é feito de blocos que correm um depois do outro. Cada bloco diz quais jogos, por quanto tempo e em que ordem. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Primeira lista de um ecrã: `all` = Todos / `open` = Pendentes / `done` = Concluídos / `skipped` = Ignorados (3.0.3) |
| `list_start_when` | `switch` | Quando selecionar: `switch` = Sempre que trocar de ecrã / `start` = Só ao iniciar o programa; depois cada ecrã lembra a sua lista (3.0.3) |
| `list_start_playtime` | `""` | Primeira lista de um ecrã – Tempo de jogo: `""` = Como em todos os ecrãs (3.0.3) |
| `list_start_achievements` | `""` | Primeira lista de um ecrã – Proezas: `""` = Como em todos os ecrãs / `checked` = Verificados (3.0.3) |
| `list_start_free` | `""` | Primeira lista de um ecrã – Pacotes grátis: `""` = Como em todos os ecrãs (3.0.3) |
| `slot_share_resume` | `first` | Jogos pausados continuam: `first` = primeiro, antes de todos os outros / `queue` = na ordem normal |
| `slot_share_batch` | 1 | Ceder a vaga quando este número de jogos esperar |
| `slot_share_wait_minutes` | 60 | … ou após tantos minutos de espera (0 = nunca) |
| `slot_share_keep_minutes` | 5 | Não pausar jogos que terminam em (minutos) |
| `slot_share_min_run_minutes` | 0 | Deixar cada jogo correr pelo menos (minutos) |
| `slot_share_return_seconds` | 30 | Devolver a vaga após (segundos) |
| `slot_share_slow_minutes` | 30 | O desbloqueio conta como lento a partir de (minutos por jogo) |
| `slot_share_slow_max` | 0 | Desbloqueios lentos ao mesmo tempo (0 = sem limite próprio) |
| `playtime_order` | `least_left` | ordem |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0,00 / 0 / `DE` / vazio | alvo preço por hora |
| `paid_on` | desligado | Preços pagos – Ler o histórico de compras sozinho (3.3.0) |
| `paid_days` | 1 | Preços pagos – Ler de novo após dias [1–30] (3.3.0) |
| `paid_else` | `regular` | Preços pagos – Jogos sem compra conhecida: `regular` = Usar o preço normal do Steam / `current` = Usar o preço do Steam de hoje / `none` = Deixar de fora (3.3.0) |
| `paid_split` | `price` | Preços pagos – Vários jogos numa compra: `price` = Dividir pelos preços normais / `even` = Dividir igualmente (3.3.0) |
| `paid_dlc` | desligado | Preços pagos – Somar DLCs e trilhas ao preço do jogo (3.3.0) |
| `paid_gifts` | sim | Preços pagos – Contar presentes para outros como gasto (3.3.0) |
| `paid_ingame` | sim | Preços pagos – Contar compras dentro de jogos como gasto (3.3.0) |
| `paid_guard` | sim | Preços pagos – A proteção de reembolso conta do dia real da compra (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Preços pagos – Avisar sobre: `deadline` = O prazo de reembolso termina em breve / `cheaper` = Um jogo que ainda posso devolver ficou mais barato (3.3.0) |
| `paid_tell_days` | 2 | Preços pagos – Avisar dias antes do prazo [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Preços pagos – Avisar a partir desta % mais barato [1–90] (3.3.0) |
| `paid_desktop` | sim | Preços pagos – Mensagem neste PC (3.3.0) |
| `paid_phone` | sim | Preços pagos – Mensagem no telemóvel (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | tempo para terminar como objetivo (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | acesso ao IGDB, coluna da biblioteca, dias até consultar o IGDB de novo (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | sim / 14 / 2,0 | proteção de reembolso |
| `licence_check` / `licence_retry_days` | sim / 7 | Saltar jogos sem licença / Perguntar ao Steam de novo após (dias) [1–365] (1.7.5) |
| `dlc_check` | sim | Saltar proezas de DLCs que não estão na conta (2.4.5) |
| `dlc_archived` | sim | Saltar também proezas arquivadas (2.4.5) |
| `dlc_button` | sim | Mostrar "DLCs em falta" acima da lista (2.4.5) |
| `dlc_prices` | sim | Consultar o preço dos DLCs em falta (2.4.5) |
| `dlc_retry_days` | 7 | Verificar esses jogos de novo após (dias) (2.4.5) |
| `dlc_click_minutes` | 10 | Verificar de novo após abrir um DLC no Steam (minutos) (2.4.5) |
| `dlc_price_hours` | 24 | Guardar preços dos DLCs em falta (horas) (2.4.5) |
| `achs_on` | sim | Página "Conjuntos" na janela de proezas (2.5.9) |
| `achs_run` | sim | O modo automático respeita as metas (2.5.9) |
| `achs_goal` | 100 | Meta por conjunto (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Meta por conjunto de DLC (%) (2.5.9) |
| `achs_pick` | common | Quais vêm primeiro abaixo de 100 %: `common` = Primeiro as mais comuns (recomendado), `rare` = Primeiro as mais raras, `order` = Na ordem do jogo, `random` = Aleatória (2.5.9) |
| `achs_sort` | steam | Ordem dos conjuntos: `steam` = Como no Steam, `name` = Por nome, `least` = Primeiro os menos avançados, `most` = Primeiro os mais avançados, `size` = Primeiro o maior (2.5.9) |
| `achs_show` | todos | Conjuntos mostrados ao abrir: `all` = Todos os conjuntos, `open` = Pendentes, `done` = Na meta, `closed` = Fora de alcance (2.5.9) |
| `achs_single` | sim | Também em jogos com um só conjunto (2.5.9) |
| `achs_column` | sim | Coluna "Conjunto" na lista de proezas (2.5.9) |
| `achs_english` | desligado | Nomes dos conjuntos em inglês (2.5.9) |
| `pause_when_playing` / `pause_ignore` | sim / vazio | pausa enquanto joga |
| `limit_watch` | sim | Avisar quando eu mesmo iniciar um jogo e todas as vagas do Steam estiverem ocupadas (1.9.9) |
| `limit_watch_action` | `room` | O que acontece então: `tell` = Apenas avisar / `room` = Avisar, e um jogo em idle cede a vaga |
| `limit_watch_pick` | `most_left` | Qual jogo cede a vaga: `most_left` = O mais distante da meta / `least_left` = O mais próximo da meta / `newest` = Iniciado por último / `longest_run` = Em execução há mais tempo |
| `limit_watch_total` | 32 | Cheio acima deste número de jogos (1–32) |
| `limit_watch_seconds` | 5 | Verificar a cada (segundos) |
| `limit_watch_after_seconds` | 0 | Só quando o meu jogo estiver a correr há (segundos) |
| `limit_watch_repeat_minutes` | 0 | Lembrar a cada (minutos, 0 = uma vez por jogo) |
| `limit_watch_desktop` | sim | Notificação neste PC |
| `limit_watch_phone` | sim | Mensagem na app do telemóvel |
| `limit_watch_room_default` | sim | A mudança única para `room` (2.1.7) foi feita |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | sim / `pause` (`notify`) / `playtime, achievements, cards` | A jogar noutro dispositivo |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Segundos entre duas verificações / Minutos de espera depois que o jogo termina / Continuar após estes minutos sem resposta (0 = continuar a esperar) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | sim / sim / não / vazio | Consultar os meus dispositivos Steam ligados (início de sessão no Steam) / Consultar o perfil Steam (chave Web API) / Contar também jogos de fora do Steam (só lista de dispositivos) / Dispositivos que não contam |
| `rank_card` | sim | Mostrar o caçador de ranking na página de estatísticas (1.9.5) |
| `rank_cards_first` | sim | Mostrar os cartões de números acima do caçador de ranking (3.0.1) |
| `rank_view` | `all` | Contagem decrescente e metas para: `all` = Tudo / `paid` = Só jogos pagos / `known` = Conta para o Steam (2.4.9) |
| `rank_table` | sim | Mostrar a tabela “tudo / só jogos pagos” (2.4.9) |
| `rank_goal_mode` | `list` | Metas: `list` = de uma lista / `step` = a cada tantas horas |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Lista de metas. Separadas por ponto e vírgula, 50k também vale. Com um nome torna-se um rival: Amigo = 40k. Rivais contam nos dois modos. |
| `rank_step_hours` | 2000 | Uma meta a cada … horas |
| `rank_step_rows` | 5 | Quantas mostrar |
| `rank_far_goal` | 100000 | Segunda meta ao lado, em horas (0–100000000). Uma meta distante com contagem decrescente própria, ao lado da próxima etapa. 0 desliga; ao ser alcançada, ela desaparece. |
| `rank_stripes` | `rows` | Sombrear alternadamente a lista de posições e metas: `rows` = linha sim, linha não / `columns` = coluna sim, coluna não / `both` = linhas e colunas / `off` = nada (3.0.1) |
| `rank_clock` | `seconds` | Contagem decrescente: `seconds` = até ao segundo / `minutes` = até ao minuto / `days` = em dias |
| `rank_titles` | sim | Mostrar o meu título |
| `rank_decimals` | 3 | Casas decimais do tempo de jogo total (0–20). Para o número grande na página de estatísticas e na app do telemóvel; os cartões pequenos continuam curtos. O Steam só conta minutos, e o programa conta em direto tudo o que é mais fino. O relógio dele termina nos nanossegundos: ps, fs e as são puro espetáculo. |
| `rank_split` | sim | A partir de 4 casas, dividir em horas, minutos, segundos, milissegundos etc. |
| `rank_live_rate` | 10 | Atualizações por segundo quando dividido (1–30) |
| `rank_days` | `total` | Converter abaixo o tempo de jogo total em dias: `total` = Dias com uma casa decimal (730,4 dias) / `split` = Dias, horas, minutos e segundos / `off` = Desligado |
| `rank_pace` | `auto` | Ritmo: `auto` = automático / `measured` = medido pela aplicação / `two_weeks` = últimas duas semanas segundo o Steam / `plan` = melhor caso (todas as vagas dia e noite) |
| `rank_window_days` | 7 | Medir os últimos … dias |
| `rank_min_hours` | 12 | Confiar na medição após … horas |
| `rank_history_days` | 0 | Guardar o histórico medido por … dias. 0 = para sempre. O histórico é um número por hora, depois um por dia. |
| `rank_count_free` | sim | Contar jogos gratuitos |
| `rank_count_apps` | sim | Contar programas |
| `rank_count_tools` | sim | Contar ferramentas (4.0.6) |
| `rank_count_family` | desligado | Contar jogos emprestados da família |
| `rank_paid_unsold` | desligado | Contar como pagos os jogos que já não são vendidos (2.4.9) |
| `rank_ladder` | desligado | Perguntar a minha posição ao Steam Ladder. Envia o seu ID Steam e a sua chave para steamladder.com, nada mais. Tudo acima funciona sem isso. (2.1.2) |
| `ladder_key` | `""` | Chave do Steam Ladder. Vem da sua conta em steamladder.com. É guarda encriptada. |
| `rank_ladder_area` | `country` | Mostrar rivais: `country` = do meu país / `region` = da minha região (3.0.0) / `world` = do mundo todo |
| `rank_ladder_minutes` | 10 | Recarregar os números do Steam Ladder a cada … minutos. 0 = só com o botão. (3.0.0) |
| `rank_ladder_rows` | 5 | Quantos rivais mostrar |
| `rank_ladder_patron` | desligado | Sou apoiante do Steam Ladder no Patreon. O Steam Ladder atualiza então o seu perfil sozinho a cada hora. A aplicação já não o desencadeia, apenas carrega os números. (4.0.7) |
| `rank_ladder_refresh` | sim | Pedir ao Steam Ladder que leia o meu perfil de novo antes de consultar. Sem isso, a sua posição pode basear-se em horas antigas. No máximo a cada 4 horas. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Pedir nova leitura das minhas horas a cada … horas. Em horários fixos, contados a partir da meia-noite. 4 = às 0, 4, 8, 12, 16 e 20 h. Se o Steam Ladder recusar, a app tenta de novo a cada minuto. (3.0.0) |
| `rank_places` | sim | Mostrar as próximas posições, mesmo bem abaixo do top 100 (2.9.2) |
| `rank_place_rows` | 5 | Quantas próximas posições mostrar (2.9.2) |
| `rank_place_step` | 0 | Passos entre as posições. 1 = cada posição. 0 = automático: números redondos adequados à sua posição. (2.9.2) |
| `rank_place_since` | `day` | Comparar a minha posição com: `day` = o dia anterior, `week` = uma semana atrás, `month` = um mês atrás, `start` = a primeira consulta (2.9.2) |
| `party_on` | sim | Comemorar quando o tempo de jogo total atingir uma meta (3.0.7) |
| `party_goals` | `20000` | Metas para comemorar. Separe com ; e dê um nome se quiser: 20k; Metade = 50000 (3.0.7) |
| `party_source` | `own` | Comemorar: `own` = só estas metas / `countdown` = as metas da contagem decrescente / `both` = ambas (3.0.7) |
| `party_view` | `all` | O total que conta: `all` = Tudo / `paid` = Só jogos pagos / `known` = Conta para o Steam (3.0.7) |
| `party_late_days` | 7 | Compensar uma festa até … dias depois. Para metas alcançadas antes que a app pudesse comemorá-las. 0 = nunca. (3.0.7) |
| `party_show` | `note` | No PC: `note` = um pequeno aviso com um botão / `open` = a imagem de imediato, se a janela estiver à frente / `off` = nada, só uma linha nas estatísticas (3.0.7) |
| `party_animate` | sim | Deixar cair um pouco de confete (3.0.7) |
| `party_wait_play` | sim | Esperar enquanto eu jogo (3.0.7) |
| `party_quiet` | sim | Esperar durante o horário de silêncio (3.0.7) |
| `party_quiet_from` | 22 | Silêncio a partir de (hora) (3.0.7) |
| `party_quiet_to` | 8 | Silêncio até (hora) (3.0.7) |
| `party_phone` | sim | Avisar também a app do telemóvel (3.0.7) |
| `party_humor` | sim | Uma frase irónica abaixo do número (3.0.7) |
| `party_pic_form` | `wide` | Formato: `wide` = largo (1920 × 1080) / `square` = quadrado (1080 × 1080) / `story` = vertical (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Cores: `auto` = como a janela / `dark` = escuro / `light` = claro (3.0.7) |
| `party_pic_name` | – | Nome na imagem. Deixe vazio para uma imagem sem nome. (3.0.7) |
| `party_pic_date` | sim | Data na imagem (3.0.7) |
| `party_pic_days` | sim | Dias sem parar na imagem (3.0.7) |
| `party_pic_games` | sim | Número de jogos na imagem (3.0.7) |

## Proezas
| Chave | Predefinição | Significado |
|---|---|---|
| `achievements_max_parallel` | 1 | jogos ao mesmo tempo |
| `achievements_max` | 0 | máximo por jogo, 0 = todas |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pausa entre proezas |
| `achievements_natural` | desligado | comuns primeiro |
| `ach_pace_mode` | `manual` | Ordem e pausas: `manual` = Manual (pausa própria em segundos) / `global` = Pelas taxas mundiais de desbloqueio / `friend` = Como o perfil público de um amigo |
| `ach_pace_basis` | `game` | Tempo definido como `game` = horas por jogo / `achievement` = minutos médios por proeza |
| `ach_pace_hours` | 10 | Horas para todas as proezas de um jogo |
| `ach_pace_minutes` | 15 | Minutos por proeza (média) |
| `ach_pace_even_share` | 25 | Parte do tempo distribuída por igual (%) |
| `ach_pace_jitter` | 30 | Variação aleatória de cada pausa (± %) |
| `ach_pace_min_gap_seconds` | 20 | Pausa mais curta (segundos) |
| `ach_pace_max_gap_minutes` | 180 | Pausa mais longa (minutos, 0 = sem limite) |
| `ach_pace_first_delay_minutes` | 5 | Espera antes da primeira proeza (minutos) |
| `ach_pace_friend` | – | Amigo (SteamID64, link do perfil ou nome personalizado) |
| `ach_pace_friend_speed` | 1 | Velocidade (2 = duas vezes mais rápido que o amigo) |
| `ach_pace_missing` | `global` | Proezas que o amigo não tem: `global` = desbloquear depois pela taxa mundial / `blend` = desbloquear no meio, onde a taxa mundial se encaixa / `skip` = deixar bloqueadas |
| `ach_pace_fallback` | `global` | Quando o perfil não mostra nada de um jogo: `global` = usar as taxas mundiais / `skip` = não mexer no jogo |
| `ach_pace_more` | – | Mais perfis (separados por vírgulas) (2.5.4) |
| `ach_pace_pick` | `first` | Com vários perfis: `first` = usar o primeiro que servir / `most` = usar o que tiver mais proezas (2.5.4) |
| `ach_pace_take` | `both` | Aproveitar do perfil: `both` = ordem e pausas / `order` = só a ordem (2.5.4) |
| `ach_pace_stretch` | `speed` | Duração de um jogo: `speed` = como no perfil, alterada pela velocidade / `total` = esticar ou encolher para o tempo definido abaixo (2.5.4) |
| `ach_pace_min_cover` | 20 | Proezas com horário que o perfil precisa de ter (%, 0 = tanto faz) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Ignorar um perfil se mais vieram de uma vez (%, 100 = nunca) (2.5.4) |
| `ach_pace_keep_days` | 30 | Guardar modelos (dias, 0 = perguntar ao Steam todas as vezes) (2.5.4) |
| `ach_pace_night` | desligado | Não desbloquear nada à noite (2.5.4) |
| `ach_pace_night_from` | 23 | Silêncio a partir de (hora) (2.5.4) |
| `ach_pace_night_to` | 7 | Silêncio até (hora) (2.5.4) |
| `ach_pace_night_spread` | 45 | Continuar ao acaso até … minutos depois da noite (2.5.4) |
| `ach_pace_games` | – | Perfil próprio para este jogo (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 100 % mais rápidos: ordem (`effort`, `rarest`, `open`, `progress`, `hours`), máximo de proezas em aberto, taxa mínima, progresso mínimo, jogos que ficam de fora, peso das raras |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Por quanto tempo as taxas mundiais valem, jogos lidos ao mesmo tempo, pausa entre duas consultas |
| `ach_guide_*` | `steam` | Pesquisa de guias: site (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), endereço próprio, palavras extras, frase exata, ordem no Steam |
| `ach_chart_*` | 90, `day`, `auto` | Gráfico: período em dias (0 = tudo), barra por `day`/`week`/`month`/`year`, fonte, escala logarítmica, total acumulado |
| `ach_count_library` | sim | contar todas as proezas da biblioteca |
| `ach_count_steam` | sim | contar como o perfil Steam (1.0.9) |
| `ach_table_on` | sim | Mostrar a tabela "biblioteca, pacotes grátis, todo o Steam" no separador Proezas (2.2.1) |
| `ach_table_games` | sim | Coluna com o número de jogos (2.2.1) |
| `ach_table_have` | sim | Coluna com o que já tem (2.2.1) |
| `ach_table_gone` | desligado | Contar também jogos que já não são vendidos (2.2.1) |
| `ach_table_only_games` | desligado | "Todos os jogos do Steam": só jogos de verdade, sem demos nem software (2.2.1) |
| `perfect_on` | `true` | Acompanhar os jogos com 100 % (3.2.0) |
| `perfect_hours` | `12` | Verificar a cada (horas) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Avisar sobre: `new` Novas proezas foram adicionadas / `gone` Proezas foram redefinidas / `back` Um jogo voltou a 100 % (3.2.0) |
| `perfect_min` | `1` | Avisar a partir de tantas proezas novas (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Quando o modo de proezas desbloqueia as novas: `run` Na próxima vez que correr / `wait` Só depois de alguns dias / `hand` Só quando eu mandar (3.2.0) |
| `perfect_wait_days` | `7` | Esperar tantos dias (1–90) (3.2.0) |
| `perfect_family` | `false` | Também jogos emprestados da família Steam (3.2.0) |
| `perfect_keep_days` | `365` | Manter na lista os jogos que voltaram a 100 % (dias) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Mensagem neste PC (3.2.0) |
| `perfect_phone` | `true` | Mensagem no telemóvel (3.2.0) |
| `catalog_cache` | desligado | faz cache das respostas para cada app do Steam, não só da sua biblioteca (1.1.9) |
| `cache_dir` | vazio | pasta própria para todas as caches; vazio = `<pasta de dados>\cache` (1.1.9) |
| `log_dir` | vazio | pasta própria para os registos; vazio = pasta de dados (1.8.3) |
| `move_compare` | `content` | como uma cópia movida é comparada: `content` (conteúdo) ou `size` (tamanho) (1.8.3) |
| `move_originals` | `delete` | originais depois de mover: `delete` (apagar) ou `keep` (manter) (1.8.3) |
| `connect_settings` | `old` | quais definições valem ao ligar uma pasta antiga: `old` (as da pasta) ou `new` (as deste PC) (2.1.5) |
| `achievements_order` | `progress` | ordem |

## Pacotes grátis
| Chave | Predefinição | Significado |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | sim/não/sim/sim/não/não | tipos |
| `free_only_achievements` / `free_only_trading_cards` | sim / não | características |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | sim | verificações antes de resgatar |
| `free_only_wishlist` / `free_only_promos` | desligado | restringir |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | sim / sim / sim / não | Janela 🔄 Recarregar: o que é apagado (a última escolha é lembrada) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | limite de ativações do Steam |
| `free_random_checks` | 2 | pacotes aleatórios que decidem após uma recusa, 0 = até um funcionar |
| `free_request_delay` | 1.5 | segundos entre pedidos |
| `free_include_playtests` / `free_playtest_request` | não / não | playtests como tipo; pedir acesso aos fechados |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / não / sim | avaliação mínima em %, número mínimo de análises, manter títulos sem análises, usar a avaliação do jogo base |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | IDs de tags do Steam desejadas / indesejadas; `any` (uma) ou `all` (todas) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / não / sim | números de idioma do Steam; `any` ou `all`, só com dobragem completa, manter títulos sem dados |
| `free_pause_when_playing` / `free_pause_resume_minutes` | sim / 0 | pausar o resgate enquanto joga; minutos extras depois de fechar o jogo |
| `free_watch_hours` / `free_watch_claim` | 0 / sim | vigia |
| `free_live` / `free_live_minutes` | sim / 5 | ler a lista de mudanças do Steam; minutos entre duas leituras (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | o que vai para o começo / o que é avisado: `all`, `timed` (só com data de término), `off` |
| `free_live_claim` | desligado | adicionar os encontrados de imediato, mesmo com o Free Packages parado |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | sim / 6 / 30 | lembrar dos pacotes ainda não lançados; revê-los a cada … horas; esquecer um encontrado após … dias |
| `free_live_catalog` | sim | gravar os jogos alterados no catálogo do Steam (precisa de `catalog_cache`) |
| `free_dlc` | sim | Procurar DLCs grátis de cada jogo (2.4.6) |
| `free_dlc_own` | sim | Também jogos que já tem (2.4.6) |
| `free_dlc_first` | nova | No início da fila: `new` = DLCs de jogos recém-adicionados, `all` = Todos os DLCs grátis, `off` = Nenhum, manter a ordem da lista (2.4.6) |
| `free_dlc_claim` | nova | Adicionar sem "Iniciar": `new` = Logo após o jogo ser adicionado, `all` = Todos, `off` = Nunca, só enquanto o Free Packages corre (2.4.6) |
| `free_dlc_always` | sim | Mesmo com DLCs desativados acima (2.4.6) |
| `free_dlc_steam` | desligado | Abrir no Steam os DLCs que só o Steam pode adicionar (2.4.6) |
| `free_dlc_tell` | sim | Avisar quando encontrar (2.4.6) |
| `free_dlc_days` | 14 | Verificar um jogo de novo após (dias) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pausa entre duas consultas (ms) (2.4.6) |
| `pipeline_loop` | sim | loop contínuo: próximos pacotes depois da espera (as outras etapas da pipeline foram removidas na 1.0.5) |

## Ferramentas
| Chave | Predefinição | Significado |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | cartas colecionáveis |
| `cards_order` | fewest_drops | Ordem: `fewest_drops` menos cartas restantes primeiro, `most_drops` mais cartas restantes primeiro, `least_played` menos jogados primeiro, `most_played` mais jogados primeiro, `name` por nome, `appid` por AppID, `random` aleatória (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Aquecimento: correr primeiro juntos os jogos abaixo destas horas (0 = desativado) / Jogos ao mesmo tempo no aquecimento (1.6.1) |
| `cards_mode` | `sweep` | Cartas colecionáveis – Como: `sweep` = De uma vez só (recomendado) / `all` = Todos ao mesmo tempo / `own` = Os meus próprios valores (3.0.4) |
| `cards_sweep_hours` | 3.0 | Cartas colecionáveis – Horas que um jogo precisa antes (3.0.4) |
| `cards_quick_minutes` | 5 | Cartas colecionáveis – Procurar novas cartas a cada (minutos) (3.0.4) |
| `cards_skip_hours` | 6.0 | Cartas colecionáveis – Horas sem carta até os outros passarem à frente (3.0.4) |
| `cards_hold_others` | sim | Cartas colecionáveis – Pausar Tempo de jogo e Proezas enquanto isso (3.0.4) |
| `cards_tell` | `card` | Cartas colecionáveis – Aviso no telemóvel: `card` = a cada carta / `game` = a cada jogo concluído / `end` = só quando tudo terminar / `off` = nunca (3.0.4) |
| `cw_on` | desligado | Vigia de cartas – Procurar cartas pendentes sozinho (3.3.1) |
| `cw_hours` | 12 | Vigia de cartas – Verificar a cada (horas) [1–168] (3.3.1) |
| `cw_do` | `start` | Vigia de cartas – Quando houver cartas: `start` = Recolher / `tell` = Só me avisar (3.3.1) |
| `cw_which` | `all` | Vigia de cartas – Quais cartas contam: `all` = Todas as cartas pendentes / `new` = Só as que surgiram desde a última verificação (3.3.1) |
| `cw_only` | desligado | Vigia de cartas – Só os jogos com cartas novas (3.3.1) |
| `cw_min` | 1 | Vigia de cartas – Começar só a partir de tantas cartas [1–100] (3.3.1) |
| `cw_busy` | `now` | Vigia de cartas – Se tempo de jogo ou proezas estiverem a correr: `now` = Começar as cartas mesmo assim / `wait` = Esperar terminarem (3.3.1) |
| `cw_refund` | sim | Vigia de cartas – Não mexer em jogos que ainda podem ser reembolsados (3.3.1) |
| `cw_desktop` | sim | Vigia de cartas – Mensagem neste PC (3.3.1) |
| `cw_phone` | sim | Vigia de cartas – Mensagem no telemóvel (3.3.1) |
| `market_sell_enabled` | desligado | Permitir vender (sempre com pré-visualização e pergunta) (1.6.1) |
| `market_strategy` | lowest | Regra de preço: `lowest` igual à oferta mais barata, `undercut` logo abaixo da oferta mais barata, `median` mediana das vendas recentes, `higher` o maior entre oferta e mediana (1.6.1) |
| `market_undercut` | 1 | Reduzir em (centavos) (1.6.1) |
| `market_adjust_percent` | 0 | Aumentar ou reduzir o preço (%) (1.6.1) |
| `market_min_price` | 0.05 | Menor preço que o comprador paga (1.6.1) |
| `market_review_above` | 2 | Acima deste preço só um de cada vez (0 = desativado) (1.6.1) |
| `market_keep_copies` | 1 | Cópias de cada item que ficam (1.6.1) |
| `market_keep_foil` | sim | Nunca vender cartas brilhantes (1.6.1) |
| `market_kinds` | card | “Sugerir” escolhe: `card` Carta, `foil` Carta brilhante, `booster` Pacote de cartas, `background` Fundo, `emoticon` Emoticon, `gems` Gemas, `other` Outro (1.6.1) |
| `market_exclude` | "" | Nunca vender itens destes jogos (AppIDs) (1.6.1) |
| `market_daily_items` | 50 | Unidades por dia no máximo (0 = sem limite) (1.6.1) |
| `market_daily_value` | 0 | Valor por dia no máximo (0 = sem limite) (1.6.1) |
| `market_price_pause` | 4 | Pausa entre preços (segundos) (1.6.1) |
| `market_sell_pause` | 10 | Pausa entre vendas (segundos) (1.6.1) |
| `market_sell_block` | 0 | Pausa maior após esta quantidade de itens (0 = nunca) (3.2.5) |
| `market_sell_rest` | 5 | Duração dessa pausa (minutos) (3.2.5) |
| `market_sell_waiting` | 0 | Esperar enquanto houver tantas ofertas sem confirmação (0 = não verificar) (3.2.5) |
| `market_sell_order` | `list` | Ordem da venda: `list` = como na lista, `dear` = mais caros primeiro, `cheap` = mais baratos primeiro, `game` = jogo por jogo (3.2.5) |
| `market_backoff_minutes` | 5 | Espera após “demasiados pedidos” (minutos) (1.6.1) |
| `market_price_hours` | 12 | Usar um preço por (horas) (1.6.1) |
| `market_currency` | 3 | Moeda enquanto a carteira é desconhecida (1.6.1) |
| `market_destroy_enabled` | desligado | Permitir gemas, medalhas e pacotes (irreversível) (1.6.1) |
| `market_orders_with_prices` | desligado | “Obter preços” também pesquisa a maior ordem de compra (1.8.9) |
| `market_order_min_percent` | 70 | Vender para uma ordem de compra só a partir desta parte da oferta mais barata (%, 0 = sempre) (1.8.9) |
| `market_order_levels` | 1 | Quantos níveis de preço das ordens de compra usar (1.8.9) |
| `market_reprice_raise` | sim | Novos preços também podem ser maiores (1.8.9) |
| `market_reprice_max_drop` | 50 | Nunca transferir um preço em mais de (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Ignorar mudanças de preço menores (centavos) (1.8.9) |
| `market_reprice_min_days` | 0 | Só anúncios com pelo menos estes dias (1.8.9) |
| `market_booster_keep` | 0 | Pacotes de cada jogo que ficam fechados (1.8.9) |
| `market_booster_gems_keep` | 0 | Gemas a guardar (1.8.9) |
| `market_booster_untradable` | desligado | Usar também gemas que geram um pacote não trocável (1.8.9) |
| `market_booster_max` | 10 | Máximo de pacotes criados de uma vez (0 = sem limite) (1.8.9) |
| `market_trade_bot` | sim | Mostrar as cartas que faltam no bot de troca (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | todos | A lista de medalhas mostra: `all` todas as medalhas, `some` só com cartas no bot, `complete` só se o bot tiver todas as cartas que faltam (1.9.1) |
| `market_trade_max_missing` | 0 | Com este filtro: máximo de cartas que faltam (0 = qualquer) (1.9.1) |
| `market_trade_max_credits` | 0 | Com este filtro: máximo de créditos por carta (0 = qualquer) (1.9.1) |
| `market_trade_auto` | desligado | Consultar o bot sempre que as medalhas forem carregadas (1.9.1) |
| `market_trade_details` | sim | “Cartas que faltam” também lê a página do jogo no bot (1.9.1) |
| `market_trade_hours` | 6 | Usar o reserva do bot por (horas) (1.9.1) |
| `inventory_filter` | {} | Filtros (1.9.3) |
| `inventory_protect` | [] | Proteger / desproteger (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “Vender tudo” inclui (1.9.3) |
| `inventory_keep_copies` | 0 | Cópias de cada item que ficam (1.9.3) |
| `inventory_keep_foil` | desligado | Nunca vender cartas brilhantes (1.9.3) |
| `inventory_min_price` | 0.03 | Menor preço que o comprador paga (1.9.3) |
| `inventory_review_above` | 2.0 | Acima deste preço só um de cada vez (0 = desativado) (1.9.3) |
| `inventory_daily_items` | 0 | Unidades por dia no máximo (0 = sem limite) (1.9.3) |
| `inventory_daily_value` | 0.0 | Valor por dia no máximo (0 = sem limite) (1.9.3) |
| `inventory_fresh_hours` | 6 | Antes de vender, pedir de novo preços com mais de (horas) (1.9.3) |
| `inventory_autoload` | sim | Carregar o inventário ao abrir esta página (1.9.3) |
| `inventory_autoprice` | desligado | Procurar os preços logo após carregar (1.9.3) |
| `inventory_skip_games` | "" | Não carregar os inventários destes jogos (AppIDs) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pausa entre dois inventários (segundos) (1.9.3) |
| `inventory_double` | market | Clique duplo (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Colunas (1.9.3) |
| `inventory_old_prices` | sim | Continuar a mostrar preços antigos (em cinza) até haver novos (2.3.8) |
| `inventory_worth` | sim | Anotar uma vez por dia quanto vale o inventário (2.3.8) |
| `inventory_history_auto` | desligado | Carregar o histórico junto com os preços (uma pergunta a mais por item) (2.3.8) |
| `inventory_update_days` | 1 | Os meus itens (conteúdo e preços) (2.4.4) |
| `inventory_history_hours` | 168 | Perguntar de novo por um histórico após (horas) (2.3.8) |
| `inventory_history_days` | 0 | Dias de histórico a guardar por item (0 = tudo) (2.3.8) |
| `inventory_log_keep` | desligado | Por quanto tempo guardar (2.4.0) |
| `inventory_log_own_days` | 60 | Número próprio de dias (entradas mais antigas são apagadas) (2.4.0) |
| `inventory_log_counts` | sim | Anotar quando a quantidade mudar (2.4.0) |
| `inventory_log_prices` | sim | Anotar quando o preço mudar (2.4.0) |
| `inventory_log_step` | change | Com que detalhe acompanhar os preços (2.4.0) |
| `inventory_log_auto_hours` | 24 | Ler o inventário sozinho a cada … horas (0 = só ao clicar em Carregar) (2.4.0) |
| `inventory_log_auto_prices` | desligado | Perguntar também os preços nessa hora (uma pergunta por item) (2.4.0) |
| `inventory_log_items` | {} | Guardar este item (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | alarme de ofertas |
| `wp_scope` | `all` | Lista de desejos e alerta de ofertas – Avisar sobre: `all` = todos os jogos da lista / `own` = só jogos com preço desejado próprio (3.3.3) |
| `wp_low` | `off` | Lista de desejos e alerta de ofertas – Todos os jogos: também no menor preço: `off` = não / `match` = quando for atingido / `new` = só quando for superado para baixo (3.3.3) |
| `wp_ends` | 0 | Lista de desejos e alerta de ofertas – Lembrar … horas antes do fim de uma oferta (0 = não) [0–168] (3.3.3) |
| `wp_desktop` | sim | Lista de desejos e alerta de ofertas – Mensagem neste PC (3.3.3) |
| `wp_phone` | sim | Lista de desejos e alerta de ofertas – Mensagem no telemóvel (3.3.3) |
| `savegame_dir` / `savegame_keep` | pasta de dados / 10 | saves |
| `asv_on` | desligado | Backup automático dos jogos guardados – Fazer backup depois de jogar (3.3.4) |
| `asv_keep` | 5 | Backup automático dos jogos guardados – Backups automáticos por jogo (0 = todos) [0–999] (3.3.4) |
| `asv_scope` | `all` | Backup automático dos jogos guardados – Quais jogos: `all` = Todos os que eu jogo / `only` = Só os da lista / `except` = Todos, menos os da lista (3.3.4) |
| `asv_games` | `[]` | Backup automático dos jogos guardados – Lista de jogos (AppIDs) (3.3.4) |
| `asv_wait` | 20 | Backup automático dos jogos guardados – Segundos de espera depois que o jogo fecha [5–600] (3.3.4) |
| `asv_start` | desligado | Backup automático dos jogos guardados – Fazer backup também quando um jogo começa (3.3.4) |
| `asv_every` | 0 | Backup automático dos jogos guardados – Também durante o jogo, a cada … minutos (0 = não) [0–240] (3.3.4) |
| `asv_min` | 0 | Backup automático dos jogos guardados – Só depois de pelo menos … minutos de jogo [0–120] (3.3.4) |
| `asv_days` | 0 | Backup automático dos jogos guardados – Apagar backups automáticos depois de … dias (0 = nunca) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Backup automático dos jogos guardados – Saltar jogos com jogos guardados acima de … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Backup automático dos jogos guardados – Espaço para todos os backups automáticos em MB (0 = sem limite) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Backup automático dos jogos guardados – Avisos sobre os backups automáticos: `trouble` = Só quando algo correu mal / `all` = Depois de cada backup / `none` = Nunca (3.3.4) |
| `asv_desktop` | sim | Backup automático dos jogos guardados – Mensagem neste PC (3.3.4) |
| `asv_phone` | sim | Backup automático dos jogos guardados – Mensagem no telemóvel (3.3.4) |
| `lv_on` | desligado | Nível Steam – Verificar o meu nível regularmente (3.3.5) |
| `lv_hours` | 12 | Nível Steam – Verificar a cada (horas) [1–168] (3.3.5) |
| `lv_goal` | `next` | Nível Steam – Meta: `next` = O próximo nível / `ten` = A próxima dezena (nova montra) / `own` = Um nível escolhido por mim (3.3.5) |
| `lv_own` | 100 | Nível Steam – A minha meta: nível [1–5000] (3.3.5) |
| `lv_badge` | 5 | Nível Steam – Criar medalhas até este nível [1–5] (3.3.5) |
| `lv_foil` | desligado | Nível Steam – Também medalhas brilhantes (caras) (3.3.5) |
| `lv_skip_drops` | sim | Nível Steam – Deixar de fora jogos que ainda dão cartas de graça (3.3.5) |
| `lv_step` | 0 | Nível Steam – Máximo por um nível de medalha (0 = sem limite) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Nível Steam – Máximo no total (0 = sem limite) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Nível Steam – Calcular tantos conjuntos de uma vez [1–200] (3.3.5) |
| `lv_tell` | `up` | Nível Steam – Avisar-me: `up` = A cada novo nível / `goal` = Só quando a minha meta for alcançada / `none` = Nunca (3.3.5) |
| `lv_desktop` | sim | Nível Steam – Mensagem neste PC (3.3.5) |
| `lv_phone` | sim | Nível Steam – Mensagem no telemóvel (3.3.5) |
| `sc_on` | desligado | Verificação do Steam – Verificar o Steam regularmente (3.3.7) |
| `sc_tell` | `changed` | Verificação do Steam – Avisar sobre: `changed` = Só quando o Steam mudou algo / `all` = Também com início de sessão vencido, chave errada ou falha / `none` = Nunca (3.3.7) |
| `sc_hours` | 24 | Verificação do Steam – Verificar a cada (horas) [1–336] (3.3.7) |
| `sc_sure` | 2 | Verificação do Steam – Avisar só após tantas verificações seguidas [1–5] (3.3.7) |
| `sc_well` | sim | Verificação do Steam – Avisar também quando voltar a funcionar (3.3.7) |
| `sc_pause` | 1 | Verificação do Steam – Pausa entre duas perguntas (segundos) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Verificação do Steam – Uma resposta é lenta a partir de (segundos, 0 = nunca) [0–60] (3.3.7) |
| `sc_probes` | `all` | Verificação do Steam – O que perguntar ao Steam: `price` = Preços da loja / `dlcs` = DLCs de um jogo (3.4.9) / `details` = Detalhes de um jogo / `page` = Página da loja de um jogo / `search` = Pesquisa de jogos grátis / `tags` = Nomes das tags / `rare` = Raridade das proezas / `sets` = Lista de proezas com conjuntos / `news` = Notícias de um jogo / `players` = Quantos jogam um jogo (3.5.2) / `mods` = Versões dos mods da Workshop (3.5.9) / `servers` = Lista de servidores do Steam / `market` = Preços do mercado / `library` = Os seus jogos e as horas / `counts` = As suas proezas por jogo / `trophies` = Quão raras são suas proezas (3.4.3) / `level` = O seu nível e as suas medalhas / `profile` = O seu perfil / `wishes` = A sua lista de desejos / `friends` = A sua lista de amigos / `owned` = O que a sua conta possui / `licences` = As suas licenças / `history` = O seu histórico de compras / `cloud` = Ficheiros na nuvem Steam (3.5.3) / `badges` = A sua página de medalhas e cartas / `inventory` = O seu inventário / `wallet` = Moeda e taxas da sua carteira / `listings` = As suas ofertas no mercado / `boosters` = Página para criar pacotes / `family` = A sua família Steam / `devices` = Dispositivos ligados ao Steam (3.3.7) |
| `sc_desktop` | sim | Verificação do Steam – Mensagem neste PC (3.3.7) |
| `sc_phone` | sim | Verificação do Steam – Mensagem no telemóvel (3.3.7) |
| `ssg_on` | desligado | Copiar capturas automaticamente – Copiar sozinho as novas capturas (3.3.8) |
| `ssg_dir` | `""` | Copiar capturas automaticamente – Pasta das cópias. Vazio = “Steam-Screenshots” nas suas imagens. Se escolher uma pasta sincronizada pela sua nuvem, por exemplo Proton Drive ou OneDrive, as imagens chegam lá sozinhas. (3.3.8) |
| `ssg_layout` | `game` | Copiar capturas automaticamente – Como as cópias são organizadas: `game` = Uma pasta por jogo / `game_year` = Jogo e, dentro, ano / `year_game` = Ano e, dentro, jogo / `month` = Uma pasta por mês / `flat` = Tudo numa pasta (3.3.8) |
| `ssg_scope` | `all` | Copiar capturas automaticamente – Quais jogos: `all` = Todos os que eu jogo / `only` = Só os da lista / `except` = Todos, menos os da lista (3.3.8) |
| `ssg_games` | `[]` | Copiar capturas automaticamente – Lista de jogos (AppIDs) (3.3.8) |
| `ssg_play` | sim | Copiar capturas automaticamente – Verificar quando eu fecho um jogo (3.3.8) |
| `ssg_wait` | 10 | Copiar capturas automaticamente – Segundos de espera depois que o jogo fecha [5–600] (3.3.8) |
| `ssg_every` | 60 | Copiar capturas automaticamente – Verificar também a cada … minutos (0 = não) [0–1440] (3.3.8) |
| `ssg_start` | sim | Copiar capturas automaticamente – Verificar também depois de iniciar o programa (3.3.8) |
| `ssg_past` | sim | Copiar capturas automaticamente – Copiar também as imagens antigas (3.3.8) |
| `ssg_readable` | sim | Copiar capturas automaticamente – Nomear ficheiros por jogo e data (3.3.8) |
| `ssg_hidden` | desligado | Copiar capturas automaticamente – Copiar também as imagens de jogos ocultos (3.3.8) |
| `ssg_accounts` | desligado | Copiar capturas automaticamente – As imagens de todas as contas Steam deste PC (3.3.8) |
| `ssg_free_mb` | 1000 | Copiar capturas automaticamente – Deixar pelo menos … MB livres na unidade (0 = não verificar) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Copiar capturas automaticamente – Avisos sobre capturas copiadas: `trouble` = Só quando algo correu mal / `all` = Sempre que algo for copiado / `none` = Nunca (3.3.8) |
| `ssg_desktop` | sim | Copiar capturas automaticamente – Mensagem neste PC (3.3.8) |
| `ssg_phone` | sim | Copiar capturas automaticamente – Mensagem no telemóvel (3.3.8) |
| `room_on` | desligado | Libertar espaço em discos cheios – Vigiar os discos e me avisar quando um estiver quase cheio (3.4.0) |
| `room_mode` | `gb` | Libertar espaço em discos cheios – Um disco está quase cheio: `gb` = abaixo de um número de GB / `percent` = abaixo de uma parte do disco (3.4.0) |
| `room_gb` | 50 | Libertar espaço em discos cheios – Avisar abaixo de … GB livres [1–100000] (3.4.0) |
| `room_percent` | 10 | Libertar espaço em discos cheios – Avisar abaixo de … % livre [1–90] (3.4.0) |
| `room_goal` | 100 | Libertar espaço em discos cheios – GB que devem ficar livres no final [1–100000]. O programa marca só os jogos necessários para isso. Em discos pequenos ele pede no máximo 90 %. (3.4.0) |
| `room_order` | `mix` | Libertar espaço em discos cheios – Sugerir primeiro: `mix` = Grandes e sem jogar há muito tempo / `old` = Há mais tempo sem jogar / `size` = Os maiores / `hours` = Os com menos horas próprias (3.4.0) |
| `room_real` | sim | Libertar espaço em discos cheios – Descontar antes o meu idle. Só dá para descontar as sessões anotadas por este programa. Sem isso, um jogo em idle ontem conta como jogado ontem. (3.4.0) |
| `room_rest` | 90 | Libertar espaço em discos cheios – Ficam os jogos realmente jogados nos últimos … dias (0 = tanto faz) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Libertar espaço em discos cheios – Jogos nunca testados ficam … dias após instalar ou atualizar [0–365] (3.4.0) |
| `room_hours` | 0 | Libertar espaço em discos cheios – Ficam os jogos com … horas próprias ou mais (0 = tanto faz) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Libertar espaço em discos cheios – Não sugerir jogos abaixo de … MB [0–1000000] (3.4.0) |
| `room_leftovers` | sim | Libertar espaço em discos cheios – Contar primeiro o que o Steam esqueceu. Cache de shaders, ficheiros da Workshop e downloads de jogos que já não estão instalados. No separador de restos eles vão para a Reciclagem, e menos jogos precisam de sair. (3.4.0) |
| `room_never` | `[]` | Libertar espaço em discos cheios – Nunca sugerir estes jogos. AppIDs separados por vírgulas. A lista na janela e a app do telemóvel têm um botão para isso. (3.4.0) |
| `room_skip` | `""` | Libertar espaço em discos cheios – Deixar estes discos em paz. Por exemplo D: ou /media/games, vários separados por ponto e vírgula. (3.4.0) |
| `room_every` | 60 | Libertar espaço em discos cheios – Verificar a cada … minutos [5–1440] (3.4.0) |
| `room_again` | 7 | Libertar espaço em discos cheios – Lembrar de novo após … dias (0 = só uma vez) [0–365] (3.4.0) |
| `room_desktop` | sim | Libertar espaço em discos cheios – Mensagem neste PC (3.4.0) |
| `room_phone` | sim | Libertar espaço em discos cheios – Mensagem no telemóvel (3.4.0) |
| `diary_on` | sim | Diário de jogo – Manter o diário (3.4.1) |
| `diary_min` | 3 | Diário de jogo – Sessões mais curtas não contam (minutos) [0–120] (3.4.1) |
| `diary_gap` | 10 | Diário de jogo – Uma pausa de até … minutos ainda é a mesma sessão [0–240]. Para uma reinicialização ou bloqueio. A pausa em si não é contada. (3.4.1) |
| `diary_break` | 0 | Diário de jogo – Lembrar de uma pausa após … minutos (0 = nunca) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Diário de jogo – Avisar quando eu tiver jogado … minutos num dia (0 = nunca) [0–1440] (3.4.1) |
| `diary_report` | `none` | Diário de jogo – Enviar um resumo: `none` = Nunca / `week` = Todas as semanas, na segunda-feira / `month` = Todos os meses, no dia primeiro (3.4.1) |
| `diary_max` | 24 | Diário de jogo – Sessões mais longas não contam (horas) [0–168]. Alguém esqueceu de fechar o jogo. 0 = cada sessão conta. (3.4.1) |
| `diary_day` | 0 | Diário de jogo – Um dia começa às … horas [0–12]. Com 5, uma noite a jogar até às quatro pertence à véspera. (3.4.1) |
| `diary_never` | `[]` | Diário de jogo – Fora do diário. AppIDs separados por vírgulas: por exemplo, programas do Steam que ficam abertos o dia todo. (3.4.1) |
| `diary_keep` | 0 | Diário de jogo – Esquecer as sessões após … dias [0–36500]. 0 = guardar para sempre. O que foi esquecido não volta. (3.4.1) |
| `diary_break_again` | 30 | Diário de jogo – … e de novo a cada … minutos (0 = só uma vez) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Diário de jogo – Resumo não antes das … horas [0–23] (3.4.1) |
| `diary_desktop` | sim | Diário de jogo – Mensagem neste PC (3.4.1) |
| `diary_phone` | sim | Diário de jogo – Mensagem no telemóvel (3.4.1) |
| `trophy_own` | desligado | Estante de troféus – Só jogos sem ajuda deste programa. Deixa de fora cada jogo em que o modo de proezas já correu ou que ele concluiu, até onde o programa se lembra. (3.4.3) |
| `trophy_on` | desligado | Estante de troféus – Procurar novas automaticamente (3.4.3) |
| `trophy_hours` | 24 | Estante de troféus – Verificar a cada … horas [1–336] (3.4.3) |
| `trophy_tell` | `none` | Estante de troféus – Avisar quando chegar uma rara: `none` = Nunca / `own` = Só jogos sem ajuda deste programa / `all` = Todos os jogos (3.4.3) |
| `trophy_rare` | 5 | Estante de troféus – Rara para um aviso: até … % dos jogadores [0.1–50] (3.4.3) |
| `trophy_secret` | sim | Estante de troféus – Mostrar o texto das proezas ocultas (3.4.3) |
| `trophy_zero` | sim | Estante de troféus – Contar proezas com 0,0 %. O Steam também mostra 0,0 % quando a proeza é novíssima ou os seus números estão errados. (3.4.3) |
| `trophy_per_game` | 0 | Estante de troféus – No máximo … por jogo na lista [0–50]. 0 = as 50 mais raras de cada jogo. As somas sempre contam todas. (3.4.3) |
| `trophy_most` | 0 | Estante de troféus – Deixar de fora jogos com mais de … proezas [0–10000]. 0 = sem limite. Alguns jogos dão milhares por nada. (3.4.3) |
| `trophy_skip` | `[]` | Estante de troféus – Deixar de fora estes jogos. AppIDs separados por vírgulas. Não contam nem na lista nem nas somas. (3.4.3) |
| `trophy_days` | 30 | Estante de troféus – Ler as percentagens de novo após … dias [1–365]. Nesse meio-tempo só se pergunta por jogos com novas proezas. Numa biblioteca grande isso poupa muita espera. (3.4.3) |
| `trophy_batch` | 50 | Estante de troféus – Jogos por consulta ao Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Estante de troféus – Pausa entre duas consultas, segundos [0.5–30] (3.4.3) |
| `trophy_desktop` | sim | Estante de troféus – Mensagem neste PC (3.4.3) |
| `trophy_phone` | sim | Estante de troféus – Mensagem no telemóvel (3.4.3) |
| `pile_on` | sim | Pilha da vergonha – Ficar de olho na pilha. Olha algumas vezes por dia e anota uma vez por dia a altura da pilha, para o gráfico e as mensagens. Nada é perguntado ao Steam para isso. (3.4.4) |
| `pile_touch` | 15 | Pilha da vergonha – Menos de … minutos realmente jogados = nunca tocado [0–600] (3.4.4) |
| `pile_rest` | 60 | Pilha da vergonha – Largado após … dias sem jogar [1–3650] (3.4.4) |
| `pile_time` | `main` | Pilha da vergonha – Qual duração conta: `main` = História (recomendado) / `extra` = História com extras / `full` = Tudo (100 %). Se faltar, vale a mais próxima. As suas próprias durações sempre vencem. (3.4.4) |
| `pile_done` | 100 | Pilha da vergonha – Terminado a partir de … % da duração [10–500]. O Steam não diz se viu os créditos, por isso as horas têm de bastar. Se um jogo estiver errado, defina-o à mão na lista. (3.4.4) |
| `pile_full` | sim | Pilha da vergonha – Todas as proezas = dominado. Só se o próprio utilizador as desbloqueou. Jogos em que este programa desbloqueou proezas não contam, nem os que nunca jogou. (3.4.4) |
| `pile_guess` | 0 | Pilha da vergonha – Jogos sem duração conhecida: supor … horas (0 = deixar em aberto) [0–1000]. Vale para o tempo restante e para "terminado". Essas durações levam um ~. (3.4.4) |
| `pile_igdb` | sim | Pilha da vergonha – Perguntar ao IGDB pelas durações que faltam. Só com a sua própria chave gratuita do IGDB, a mesma das durações na biblioteca. Sem ela, só contam as guardadas e as suas. (3.4.4) |
| `pile_going` | sim | Pilha da vergonha – O que estou a jogar agora também está na pilha (3.4.4) |
| `pile_free` | desligado | Pilha da vergonha – Contar jogos gratuitos (3.4.4) |
| `pile_family` | desligado | Pilha da vergonha – Contar jogos emprestados da família Steam (3.4.4) |
| `pile_never` | `[]` | Pilha da vergonha – Fora da pilha. AppIDs separados por vírgulas: por exemplo, benchmarks e ferramentas. (3.4.4) |
| `pile_order` | `near` | Pilha da vergonha – O que terminar em seguida: `near` = Primeiro o mais avançado / `short` = Primeiro o que termina mais rápido / `old` = Primeiro o que espera há mais tempo / `long` = Primeiro o mais longo (3.4.4) |
| `pile_next_max` | 0 | Pilha da vergonha – Sugerir só jogos com no máximo … horas restantes (0 = todos) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Pilha da vergonha – Eu jogo … horas por semana (0 = calcular) [0–168]. Calculado pelo seu diário de jogo, ou pelas últimas duas semanas do Steam enquanto o diário for novo. Idle não é jogar. (3.4.4) |
| `pile_pace_days` | 30 | Pilha da vergonha – Calcular pelos últimos … dias [7–365] (3.4.4) |
| `pile_cheer` | desligado | Pilha da vergonha – Avisar quando eu terminar um jogo (3.4.4) |
| `pile_report` | `none` | Pilha da vergonha – Enviar um resumo: `none` = Nunca / `week` = Todas as semanas, na segunda-feira / `month` = Todos os meses, no dia primeiro (3.4.4) |
| `pile_hour` | 9 | Pilha da vergonha – Resumo não antes das … horas [0–23] (3.4.4) |
| `pile_desktop` | sim | Pilha da vergonha – Mensagem neste PC (3.4.4) |
| `pile_phone` | sim | Pilha da vergonha – Mensagem no telemóvel (3.4.4) |
| `gone_on` | sim | Fora de venda – Vigiar a loja automaticamente. Só assim se sabe o dia em que um jogo desaparece. Custa uma consulta ao Steam para cada 200 jogos, sem chave nem início de sessão. (3.4.7) |
| `gone_tell` | `none` | Fora de venda – Enviar uma mensagem: `none` = Nunca / `gone` = Quando um jogo desaparece / `both` = Quando um desaparece ou volta (3.4.7) |
| `gone_order` | `newest` | Fora de venda – Ordem da lista: `newest` = Primeiro os que desapareceram por último / `name` = Por nome / `hours` = Primeiro os mais jogados (3.4.7) |
| `gone_wishes` | desligado | Fora de venda – Vigiar também a minha lista de desejos. O que desaparece de lá já não consegue comprar no Steam. Esses jogos têm um coração na lista. (3.4.7) |
| `gone_elsewhere` | sim | Fora de venda – Verificar se ainda é vendido noutro país. Pergunta à loja dos EUA (nos EUA, à britânica) sobre os jogos que faltam. O que é vendido lá aparece como "não no seu país". O seu país é o definido para a lista de desejos. (3.4.7) |
| `gone_apps` / `gone_tools` | não / não | Fora de venda – Também programas / Também ferramentas (4.0.6) |
| `gone_demos` | não | Fora de venda – Também demos e versões de teste. Nunca foram vendidos sozinhos. Quando a página desaparece, só o nome diz o que era, por exemplo "Playtest" ou "Demo". (4.0.6) |
| `gone_family` | desligado | Fora de venda – Contar jogos emprestados da família Steam (3.4.7) |
| `gone_sure` | 12 | Fora de venda – Verificar de novo após … horas antes de contar [0–72]. A loja do Steam tem um dia mau de vez em quando. 0 = vale a primeira verificação. (3.4.7) |
| `gone_hours` | 24 | Fora de venda – Verificar a cada … horas [6–336] (3.4.7) |
| `gone_batch` | 200 | Fora de venda – Jogos por consulta ao Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Fora de venda – Pausa entre duas consultas, segundos [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Fora de venda – Deixar de fora estes jogos. AppIDs separados por vírgulas. Não contam nem na lista nem nas somas. (3.4.7) |
| `gone_desktop` | sim | Fora de venda – Mensagem neste PC (3.4.7) |
| `gone_phone` | sim | Fora de venda – Mensagem no telemóvel (3.4.7) |
| `addon_on` | sim | DLCs dos seus jogos – Manter os preços atualizados sozinho. Uma consulta ao Steam a cada 200 jogos e a cada 200 DLCs, sem chave nem início de sessão. (3.4.9) |
| `addon_tell` | `none` | DLCs dos seus jogos – Enviar uma mensagem: `none` = Nunca / `sale` = Quando um DLC que falta estiver em promoção / `new` = Quando houver um DLC novo / `both` = Ambos (3.4.9) |
| `addon_cut` | 50 | DLCs dos seus jogos – A partir deste desconto em % [1–100] (3.4.9) |
| `addon_max` | 0 | DLCs dos seus jogos – Só até este preço (0 = qualquer) [0–1000]. Na moeda da sua loja. Só vale para as mensagens, a lista sempre mostra tudo. (3.4.9) |
| `addon_order` | `cut` | DLCs dos seus jogos – Ordem da lista: `cut` = Maior desconto primeiro / `price` = Mais barato primeiro / `name` = Por nome / `game` = Por jogo / `newest` = Lançamentos mais novos primeiro (3.4.9) |
| `addon_games_order` | `near` | DLCs dos seus jogos – Ordem dos jogos: `near` = Primeiro onde falta menos / `cost` = Primeiro o mais barato de completar / `name` = Por nome / `hours` = Primeiro os mais jogados (3.4.9) |
| `addon_music` | sim | DLCs dos seus jogos – Contar banda sonora (3.4.9) |
| `addon_soon` | desligado | DLCs dos seus jogos – Mostrar também DLCs anunciados (3.4.9) |
| `addon_off` | desligado | DLCs dos seus jogos – Mostrar também DLCs que não estão à venda. Nunca contam como em falta, porque assim ninguém conseguiria completar um jogo. (3.4.9) |
| `addon_family` | desligado | DLCs dos seus jogos – Contar jogos emprestados da família Steam (3.4.9) |
| `addon_played` | 0 | DLCs dos seus jogos – Só jogos com pelo menos … horas [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLCs dos seus jogos – Verificar a cada … horas [6–336] (3.4.9) |
| `addon_days` | 7 | DLCs dos seus jogos – Procurar DLCs novos a cada … dias [1–90] (3.4.9) |
| `addon_batch` | 200 | DLCs dos seus jogos – Jogos por consulta ao Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLCs dos seus jogos – Pausa entre duas consultas, segundos [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLCs dos seus jogos – Deixar de fora estes jogos. AppIDs de jogos ou de DLCs individuais, separados por vírgulas. Não contam na lista nem nas somas. (3.4.9) |
| `addon_desktop` | sim | DLCs dos seus jogos – Mensagem neste PC (3.4.9) |
| `addon_phone` | sim | DLCs dos seus jogos – Mensagem no telemóvel (3.4.9) |
| `lo_on` | sim | Opções de arranque – Verificar sozinho. Lê esse único ficheiro neste PC. Nada é perguntado ao Steam. (3.5.0) |
| `lo_auto` | sim | Opções de arranque – Gravar as mudanças assim que o Steam fechar. Desligado: elas esperam até premir “Gravar agora”. O Steam nunca é fechado para isso. (3.5.0) |
| `lo_notice` | sim | Opções de arranque – Anotar o que é mudado fora deste programa. Sem isso, nada do que o Steam esqueceu pode ser recuperado. (3.5.0) |
| `lo_order` | `name` | Opções de arranque – Ordem da lista: `name` = Por nome / `hours` = Primeiro os mais jogados / `changed` = Mudados por último primeiro (3.5.0) |
| `lo_minutes` | 60 | Opções de arranque – Verificar a cada … minutos [5–1440] (3.5.0) |
| `lo_wait` | 10 | Opções de arranque – Esperar … segundos depois que o Steam fechar [0–120] (3.5.0) |
| `lo_hints` | sim | Opções de arranque – Avisar o que parece um engano. Aspas abertas, uma palavra repetida, falta %command%. São só dicas: o que um jogo entende, só ele sabe. (3.5.0) |
| `lo_tools` | desligado | Opções de arranque – Também o que não está na sua biblioteca. Jogos reembolsados e ferramentas costumam deixar as suas opções para trás. O Steam só dá o número deles aqui. (3.5.0) |
| `lo_keep` | 365 | Opções de arranque – Guardar as mudanças por … dias (0 = para sempre) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Opções de arranque – Cópias do ficheiro do Steam [1–50]. Uma é feita antes de cada gravação. Se houver mais, a mais antiga sai. (3.5.0) |
| `lo_desktop` | sim | Opções de arranque – Mensagem neste PC (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Opções de arranque – Guardar como modelo (3.5.0) |
| `players_on` | sim | Número de jogadores – Verificar sozinho. O Steam responde sobre um jogo por pergunta. Por isso uma biblioteca grande é consultada em pequenas porções ao longo do dia, sem chave nem início de sessão. (3.5.2) |
| `players_hours` | 24 | Número de jogadores – Verificar a cada … horas [3–336] (3.5.2) |
| `players_tell` | `none` | Número de jogadores – Enviar uma mensagem: `none` = Nunca / `wake` = Quando um jogo desperta / `fall` = Quando um jogo adormece / `both` = Ambos (3.5.2) |
| `players_order` | `most` | Número de jogadores – Ordem da lista: `most` = Mais jogadores primeiro / `least` = Menos jogadores primeiro / `change` = Maior diferença primeiro / `name` = Por nome / `hours` = Primeiro os mais jogados (3.5.2) |
| `players_tiny` | 20 | Número de jogadores – Quase ninguém: menos de … jogadores [2–1000] (3.5.2) |
| `players_big` | 10000 | Número de jogadores – Cheio: a partir de … jogadores [100–1000000] (3.5.2) |
| `players_rise` | 200 | Número de jogadores – Desperta: pelo menos … % acima do habitual [20–5000] (3.5.2) |
| `players_fall` | 70 | Número de jogadores – Adormece: pelo menos … % abaixo do habitual [20–95] (3.5.2) |
| `players_least` | 50 | Número de jogadores – … e em pelo menos tantos jogadores [1–100000]. Senão, passar de um jogador para quatro seria uma invasão de 300 %. (3.5.2) |
| `players_days` | 14 | Número de jogadores – Habitual é a mediana dos últimos … dias [3–60]. O programa precisa de três dias próprios antes de poder dizer o que é habitual num jogo. (3.5.2) |
| `players_sure` | 3 | Número de jogadores – Só conta se continuar assim após … horas [0–72]. Às quatro da manhã cada jogo está calmo. 0 = a primeira olhadela já conta. (3.5.2) |
| `players_played` | desligado | Número de jogadores – Só jogos que já joguei (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | não / não / não | Número de jogadores – Também programas / Também ferramentas / Também demos (4.0.6) |
| `players_family` | sim | Número de jogadores – Contar jogos emprestados da família Steam (3.5.2) |
| `players_skip` | `[]` | Número de jogadores – Deixar de fora estes jogos. AppIDs separados por vírgulas. Não contam nem na lista nem nas somas. (3.5.2) |
| `players_batch` | 200 | Número de jogadores – Jogos por verificação [20–2000]. Uma verificação automática pergunta por essa quantidade de jogos, os próximos vêm 15 minutos depois. O botão pergunta por todos. (3.5.2) |
| `players_pause` | 1.5 | Número de jogadores – Pausa entre duas consultas, segundos [0.5–30] (3.5.2) |
| `players_keep` | 60 | Número de jogadores – Guardar os números diários por … dias [7–365] (3.5.2) |
| `players_desktop` | sim | Número de jogadores – Mensagem neste PC (3.5.2) |
| `players_phone` | sim | Número de jogadores – Mensagem no telemóvel (3.5.2) |
| `cl_on` | sim | Jogos guardados na nuvem Steam – Manter a lista atualizada. Precisa do início de sessão web dos pacotes gratuitos e de uma única consulta ao Steam de cada vez. (3.5.3) |
| `cl_days` | 3 | Jogos guardados na nuvem Steam – Verificar a cada … dias [1–90] (3.5.3) |
| `cl_copy` | desligado | Jogos guardados na nuvem Steam – Copiar sozinho os ficheiros novos e alterados. Na primeira vez pode demorar: cada jogo custa uma consulta, cada ficheiro um download. (3.5.3) |
| `cl_dir` | `""` | Jogos guardados na nuvem Steam – Pasta das cópias. Vazio = “Steam-Cloud” nos seus documentos. Cada jogo ganha a própria pasta. (3.5.3) |
| `cl_scope` | `all` | Jogos guardados na nuvem Steam – Quais jogos: `all` = Todos com ficheiros na nuvem / `only` = Só os da lista / `except` = Todos, menos os da lista / `absent` = Só jogos não instalados neste PC (3.5.3) |
| `cl_games` | `[]` | Jogos guardados na nuvem Steam – Lista de jogos (AppIDs). Números separados por vírgulas, por exemplo 620, 440. O AppID está no endereço da página da loja. (3.5.3) |
| `cl_hidden` | desligado | Jogos guardados na nuvem Steam – Copiar também os ficheiros de jogos ocultos. O nome deles ficaria então visível para todos numa pasta. (3.5.3) |
| `cl_keep` | 3 | Jogos guardados na nuvem Steam – Versões antigas a guardar por ficheiro [0–50]. Ficam na pasta “_old” do jogo. 0 = a versão nova substitui a antiga. (3.5.3) |
| `cl_recheck` | 14 | Jogos guardados na nuvem Steam – Rever cada jogo depois de … dias [1–365]. A lista do Steam só mostra a quantidade e o tamanho arredondado. Assim também se acha um ficheiro que mudou sem crescer. (3.5.3) |
| `cl_file_mb` | 500 | Jogos guardados na nuvem Steam – Deixar de fora ficheiros acima de … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Jogos guardados na nuvem Steam – Deixar pelo menos … MB livres na unidade (0 = não verificar) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Jogos guardados na nuvem Steam – Pausa entre duas consultas, segundos [0.5–30] (3.5.3) |
| `cl_order` | `size` | Jogos guardados na nuvem Steam – Ordem da lista: `size` = Maiores primeiro / `name` = Por nome / `files` = Mais ficheiros primeiro / `copied` = Copiados por último primeiro (3.5.3) |
| `cl_tell` | `trouble` | Jogos guardados na nuvem Steam – Mensagens sobre ficheiros copiados: `trouble` = Só quando algo correu mal / `all` = Sempre que algo for copiado / `none` = Nunca (3.5.3) |
| `cl_desktop` | sim | Jogos guardados na nuvem Steam – Mensagem neste PC (3.5.3) |
| `cl_phone` | sim | Jogos guardados na nuvem Steam – Mensagem no telemóvel (3.5.3) |
| `jot_tell` | `none` | Notas dos jogos – Lembrar: `none` = Nunca / `start` = Quando um jogo começa / `stop` = Quando um jogo termina / `both` = Ambos. Ao iniciar um jogo, a nota dele aparece; no fim, é perguntado onde parou. Jogos que este programa mantém abertos não contam. (3.5.5) |
| `jot_scale` | `stars` | Notas dos jogos – Avaliações em: `stars` = Cinco estrelas, com meias / `ten` = 1 a 10 / `hundred` = 1 a 100 (3.5.5) |
| `jot_order` | `changed` | Notas dos jogos – Ordem da lista: `changed` = Alterados por último primeiro / `name` = Por nome / `rating` = Melhor avaliação primeiro / `hours` = Primeiro os mais jogados (3.5.5) |
| `jot_pinned` | desligado | Notas dos jogos – Lembrar só dos jogos fixados (3.5.5) |
| `jot_known` | desligado | Notas dos jogos – No fim, perguntar só se o jogo já tiver uma nota (3.5.5) |
| `jot_after` | 10 | Notas dos jogos – Perguntar só depois de tantos minutos de jogo [0–600] (3.5.5) |
| `jot_again` | 60 | Notas dos jogos – Mostrar a mesma nota de novo só depois de … minutos [0–1440] (3.5.5) |
| `jot_show` | 300 | Notas dos jogos – Caracteres da nota num aviso [20–1000] (3.5.5) |
| `jot_never` | `[]` | Notas dos jogos – Nunca lembrar destes jogos (AppIDs separados por vírgulas) (3.5.5) |
| `jot_desktop` | sim | Notas dos jogos – Mensagem neste PC (3.5.5) |
| `jot_phone` | desligado | Notas dos jogos – Mensagem no telemóvel. O aviso traz o nome do jogo e diz que há uma nota. O que escreveu não aparece. (3.5.5) |
| `shops_on` | desligado | Jogos de outras lojas – Ler as listas automaticamente. Só é preciso para as mensagens. Sem isso, os ficheiros são lidos quando abre a página. (3.5.6) |
| `shops_hours` | 24 | Jogos de outras lojas – Verificar a cada … horas [1–336] (3.5.6) |
| `shops_tell` | `none` | Jogos de outras lojas – Enviar uma mensagem: `none` = Nunca / `double` = Quando tenho um jogo repetido / `wish` = Quando já tenho um desejado noutra loja / `both` = Ambos (3.5.6) |
| `shops_order` | `name` | Jogos de outras lojas – Ordem da lista: `name` = Por nome / `shop` = Por loja / `hours` = Primeiro os mais jogados (3.5.6) |
| `shops_epic` | sim | Jogos de outras lojas – Epic Games Launcher. Conhece os seus jogos instalados e geralmente também o resto da sua biblioteca da Epic. (3.5.6) |
| `shops_galaxy` | sim | Jogos de outras lojas – GOG Galaxy (3.5.6) |
| `shops_linked` | sim | Jogos de outras lojas – Também o que está associado ao GOG Galaxy. Se associou Epic, Xbox, Ubisoft ou outras no Galaxy, os jogos delas também aparecem. O Steam fica de fora. (3.5.6) |
| `shops_heroic` | sim | Jogos de outras lojas – Heroic Games Launcher. Conhece Epic, GOG e Amazon, também no Linux e no Mac. (3.5.6) |
| `shops_amazon` | sim | Jogos de outras lojas – Amazon Games (3.5.6) |
| `shops_loose` | sim | Jogos de outras lojas – Ignorar a edição ao comparar. "Ultimate Edition" ou "GOTY" depois do nome não conta. Essas coincidências levam "provavelmente". Remasters continuam a ser jogos à parte. (3.5.6) |
| `shops_family` | desligado | Jogos de outras lojas – Contar jogos emprestados da família Steam (3.5.6) |
| `shops_wishes` | sim | Jogos de outras lojas – Comparar com a minha lista de desejos do Steam. Usa a lista de desejos como este programa a leu por último; o Steam não é consultado para isso. (3.5.6) |
| `shops_apart` | `[]` | Jogos de outras lojas – Nunca comparar estes jogos. Nomes separados por vírgulas, para jogos que só por acaso têm o mesmo nome. Um clique direito na lista faz o mesmo. (3.5.6) |
| `shops_desktop` | sim | Jogos de outras lojas – Mensagem neste PC (3.5.6) |
| `shops_phone` | sim | Jogos de outras lojas – Mensagem no telemóvel (3.5.6) |
| `comp_on` | sim | Programas para os seus jogos – Iniciar e fechar os programas sozinho. Desligado: nada mais inicia. O que está aberto ainda é fechado depois do jogo. (3.5.8) |
| `comp_linger` | 15 | Programas para os seus jogos – Esperar depois do jogo (segundos) [0–600]. Se um jogo bloquear ou reiniciar nesse tempo, os programas continuam abertos. (3.5.8) |
| `comp_grace` | 10 | Programas para os seus jogos – Tempo para fechar (segundos) [1–120]. Depois conta como não fechado. À força só onde escolheu isso para o programa. (3.5.8) |
| `comp_keep` | 100 | Programas para os seus jogos – Itens no histórico (0 = nenhum) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programas para os seus jogos – Enviar uma mensagem: `none` = Nunca / `trouble` = Só quando algo corre mal / `all` = A cada início e fechamento (3.5.8) |
| `comp_never` | `[]` | Programas para os seus jogos – Jogos que nunca iniciam um programa (AppIDs separados por vírgulas) (3.5.8) |
| `comp_desktop` | sim | Programas para os seus jogos – Mensagem neste PC (3.5.8) |
| `comp_phone` | desligado | Programas para os seus jogos – Mensagem no telemóvel (3.5.8) |
| `mods_on` | sim | Mods da Workshop – Vigiar os meus mods. Uma consulta ao Steam a cada 100 mods, sem chave e sem início de sessão. (3.5.9) |
| `mods_hours` | 12 | Mods da Workshop – Olhar a cada … horas [1–336] (3.5.9) |
| `mods_fresh` | 14 | Mods da Workshop – Conta como atualizado há pouco por … dias [1–365] (3.5.9) |
| `mods_sure` | 6 | Mods da Workshop – Avisar de um mod desaparecido só após … horas [0–72]. Até lá, uma segunda olhadela precisa de dizer o mesmo. Alguns autores só escondem um mod por um instante enquanto mexem nele. (3.5.9) |
| `mods_skip` | `[]` | Mods da Workshop – Deixar de fora os mods destes jogos. Números separados por vírgulas, por exemplo 620, 440. O AppID está no endereço da página da loja. (3.5.9) |
| `mods_copy` | desligado | Mods da Workshop – Copiar sozinho os mods novos e alterados. Precisa de mais o mesmo espaço dos próprios mods. A lista mostra quanto é. (3.5.9) |
| `mods_dir` | `` | Mods da Workshop – Pasta das cópias. Vazio = “Steam-Workshop” nos seus documentos. Dentro, uma pasta por jogo e, nela, uma por mod. (3.5.9) |
| `mods_scope` | `all` | Mods da Workshop – Copiar os mods de quais jogos: `all` = Todos os jogos com mods / `only` = Só os da lista / `except` = Todos, menos os da lista (3.5.9) |
| `mods_games` | `[]` | Mods da Workshop – Lista de jogos (AppIDs). Números separados por vírgulas, por exemplo 620, 440. O AppID está no endereço da página da loja. (3.5.9) |
| `mods_gone_only` | desligado | Mods da Workshop – Copiar só os mods que desapareceram. Poupa muito espaço, mas o Steam pode ser mais rápida e apagar os ficheiros antes que o programa perceba. (3.5.9) |
| `mods_hidden` | desligado | Mods da Workshop – Copiar também os mods de jogos ocultos. O nome deles ficaria então visível para todos numa pasta. (3.5.9) |
| `mods_keep` | 1 | Mods da Workshop – Versões antigas a guardar por mod [0–20]. Ficam na pasta “_old” do jogo: o caminho de volta quando uma atualização quebra o seu save. 0 = a versão nova substitui a antiga. (3.5.9) |
| `mods_item_mb` | 5000 | Mods da Workshop – Deixar de fora mods com mais de … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Mods da Workshop – Deixar pelo menos … MB livres na unidade (0 = não verificar) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Mods da Workshop – Ordem da lista: `state` = Primeiro o que pede atenção / `changed` = Últimos alterados primeiro / `name` = Por nome / `game` = Por jogo / `size` = Maiores primeiro (3.5.9) |
| `mods_tell` | `none` | Mods da Workshop – Avisos sobre mods: `none` = Nunca / `gone` = Só quando um desaparecer / `update` = Só sobre atualizações / `both` = Sobre os dois (3.5.9) |
| `mods_desktop` | sim | Mods da Workshop – Mensagem neste PC (3.5.9) |
| `mods_phone` | sim | Mods da Workshop – Mensagem no telemóvel (3.5.9) |
| `dl_on` | sim | Downloads do Steam – Ficar de olho nos downloads do Steam. Lê o que o Steam já grava neste PC e mantém uma lista do que terminou. Nada é perguntado online ao Steam. (3.4.6) |
| `dl_yield` | desligado | Downloads do Steam – O idle dá lugar aos downloads. Só quando o Steam retém um download por causa do idle. Tempo de jogo, proezas e cartas pausam até tudo ser transferido e depois continuam sozinhos. Se permite downloads durante o jogo no Steam, isso não é necessário. (3.4.6) |
| `dl_power` | `wait` | Downloads do Steam – Downloads e suspensão do PC: `off` = Não têm nada a ver um com o outro / `wait` = O PC fica acordado até tudo ser transferido (recomendado) / `alone` = … e só os downloads também podem desligá-lo depois. O que acontece no fim pode decidir em “Suspensão do PC”; enquanto nada for escolhido lá, o PC só fica acordado. Downloads que pausou ou que o Steam planeou para depois não contam. (3.4.6) |
| `dl_tell` | `none` | Downloads do Steam – Avisar quando algo terminar: `none` = Nunca / `each` = Cada jogo / `all` = Uma vez, quando tudo chegar (3.4.6) |
| `dl_held` | desligado | Downloads do Steam – Avisar quando o Steam reter um download (3.4.6) |
| `dl_unit` | `bytes` | Downloads do Steam – Mostrar a velocidade em: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Downloads do Steam – Agir após … minutos de espera [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Downloads do Steam – Dar lugar por no máximo … minutos [5–1440]. Depois o idle continua e só dá lugar de novo para outro download. Se mesmo assim nada for transferido, ele continua após 15 minutos. (3.4.6) |
| `dl_yield_from` | 0 | Downloads do Steam – Dar lugar só a partir das … h [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Downloads do Steam – … até às … h [0–23]. A mesma hora duas vezes significa o dia todo. (3.4.6) |
| `dl_every` | 15 | Downloads do Steam – Enquanto houver algo pendente: olhar a cada … segundos [5–600] (3.4.6) |
| `dl_calm` | 60 | Downloads do Steam – Caso contrário: olhar a cada … segundos [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Downloads do Steam – Avisar só a partir de … MB [0–1000000] (3.4.6) |
| `dl_tools` | desligado | Downloads do Steam – Contar as ferramentas do Steam (Proton, redistribuíveis) (3.4.6) |
| `dl_never` | `[]` | Downloads do Steam – Ignorar estes jogos. AppIDs separados por vírgulas. Não são mostrados nem avisados, e o idle não lhes dá lugar. (3.4.6) |
| `dl_keep` | 365 | Downloads do Steam – Manter a lista por … dias (0 = para sempre) [0–3650] (3.4.6) |
| `dl_desktop` | sim | Downloads do Steam – Mensagem neste PC (3.4.6) |
| `dl_phone` | sim | Downloads do Steam – Mensagem no telemóvel (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | jogos guardados (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Procurar também os saves deles (recomendado) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Jogos que o próprio utilizador adicionou ao Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Também os ocultos no Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Mostrar mesmo sem local de save conhecido (2.5.5) |
| `savegame_nonsteam_match` | pasta | Encontrar na base de dados (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Verificar também locais só da versão Steam (2.5.5) |
| `savegame_nonsteam_folders` | [] | Pastas com outros jogos (separadas por ;) (2.5.5) |
| `savegame_own_games` | [] | Jogos próprios (2.5.5) |
| `savegame_registry_machine` | true | Também chaves de todos os utilizadores do PC (restaurar exige direitos de administrador) (2.5.5) |
| `savegame_registry_mode` | merge | Ao restaurar (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Bloqueia de segurança – no máximo KB por jogo (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | editor de saves (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Saves (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Jogos guardados em texto claro, menu de batotas e mods (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | organizar coleções |
| `collections_auto_rules` | [] | regras automáticas próprias para coleções (1.5.3) |
| `collections_min_size` | 2 | menor coleção das regras incorporadas (1.5.3) |
| `store_search_facts_limit` | 200 | jogos consultados por clique em “Carregar tempos e ProtonDB” na pesquisa da loja (1.9.0) |
| `proton_cache_days` | 30 | dias até perguntar de novo ao ProtonDB sobre um jogo (1.9.0) |
| `proton_pause_ms` | 300 | pausa entre duas perguntas ao ProtonDB em milissegundos (1.9.0) |
| `bundles_auto` | sim | Atualizar automaticamente quando a lista estiver velha (2.1.1) |
| `bundles_cache_hours` | 24 | Velha depois de (horas) (2.1.1) |
| `bundles_full_days` | 14 | Percorrer todos os números de novo após (dias) (2.1.1) |
| `bundles_pause_ms` | 500 | Pausa entre duas perguntas (ms) (2.1.1) |
| `bundles_limit` | 5000 | Linhas mostradas no máximo (0 = todas, recomendado 5000) (2.1.1) |
| `bundles_double` | store | Clique duplo (2.1.1) |
| `cart_max_items` | 50 | No máximo por clique (2.1.1) |
| `cart_batch` | 10 | Enviados juntos (2.1.1) |
| `cart_pause_ms` | 1000 | Pausa entre dois envios (ms) (2.1.1) |
| `cart_confirm` | sim | Mostrar antes a lista com os preços de hoje (2.1.1) |
| `cart_warn_total` | 50 | Perguntar de novo acima de (€, 0 = nunca) (2.1.1) |
| `cart_unmark` | sim | Tirar as marcas depois (2.1.1) |
| `cart_open` | browser | Depois (2.1.1) |
| `pkgs_on` | desligado | Guardar o catálogo inteiro de pacotes na cache (2.1.9) |
| `pkgs_scope` | hidden | Quanto (2.1.9) |
| `pkgs_stream` | sim | Atualizar pacotes alterados pela lista de mudanças do Steam (2.1.9) |
| `pkgs_minutes` | 5 | Olhar a lista de mudanças a cada (minutos) (2.1.9) |
| `pkgs_full_days` | 30 | Percorrer tudo de novo após (dias) (2.1.9) |
| `pkgs_recent` | 100000 | Números mais novos na passada curta (2.1.9) |
| `pkgs_pause_ms` | 500 | Pausa entre duas perguntas (ms) (2.1.9) |
| `pkgs_single` | desligado | Mostrar também pacotes com um só jogo na pesquisa de pacotes (2.1.9) |
| `mkt_on` | desligado | Manter o mercado inteiro do Steam na cache (2.3.8) |
| `mkt_scope` | todos | O que carregar (2.3.8) |
| `mkt_auto` | sim | Atualizar automaticamente (2.3.8) |
| `mkt_days` | 7 | Atualizar a cada (dias) (2.3.8) |
| `mkt_pause` | 5 | Pausa entre duas perguntas (segundos) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pausa após “demasiados pedidos” (minutos, dobra a cada vez) (2.3.8) |
| `mkt_only` | "" | Só estes jogos (AppIDs) (2.3.8) |
| `mkt_skip` | "" | Deixar de fora estes jogos (AppIDs) (2.3.8) |
| `mkt_points` | 60 | Preços anteriores a guardar por item (2.3.8) |
| `mkt_results` | 1000 | Máximo de resultados mostrados (2.3.8) |
| `mkt_convert` | sim | Converter os preços para a minha moeda (2.3.8) |
| `mh_on` | desligado | Carregar o histórico de preços de todos os itens (2.4.4) |
| `mh_scope` | todos | O que carregar (2.4.4) |
| `mh_own_first` | sim | Os meus próprios itens antes de todo o resto (2.4.4) |
| `mh_order` | offers | O que vem primeiro (2.4.4) |
| `mh_days` | 0 | Perguntar de novo ao Steam por um histórico (2.4.4) |
| `mh_keep_days` | 0 | Quanto histórico guardar (2.4.4) |
| `mh_min_offers` | 0 | Só itens com pelo menos esta quantidade de ofertas (2.4.4) |
| `mh_min_price` | 0.0 | Só itens a partir deste preço (dólares) (2.4.4) |
| `mh_only` | "" | Só estes jogos (AppIDs) (2.4.4) |
| `mh_skip` | "" | Deixar de fora estes jogos (AppIDs) (2.4.4) |
| `mh_pause` | 8 | Pausa entre duas perguntas (segundos) (2.4.4) |
| `mh_adapt` | sim | Ficar mais lento sozinho depois de “demasiados pedidos” (2.4.4) |
| `mh_rest_minutes` | 5 | Pausa após “demasiados pedidos” (minutos, dobra a cada vez) (2.4.4) |
| `mh_cap_gb` | 10 | Tamanho máximo deste ficheiro (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Deixar sempre livre na unidade (GB) (2.4.4) |
| `swap_need` | missing | Trocar cartas – Recebe (2.6.5) |
| `swap_fair` | missing | Trocar cartas – A outra pessoa recebe (2.6.5) |
| `swap_keep` | 1 | Trocar cartas – Quantas de cada carta guarda (2.6.5) |
| `swap_max` | 20 | Trocar cartas – Máximo de trocas por oferta (0 = todas) (2.6.5) |
| `swap_foil` | sim | Trocar cartas – Trocar também cartas brilhantes (só brilhante por brilhante) (2.6.5) |
| `swap_skip_full` | sim | Trocar cartas – Saltar medalhas que já estão no nível máximo (2.6.5) |
| `swap_keep_theirs` | 1 | Trocar cartas – Quantas de cada carta a outra pessoa guarda (2.6.5) |
| `swap_max_loss` | 0.0 | Trocar cartas – A sua carta pode valer no máximo isto a mais (0 = tanto faz) (2.6.5) |
| `swap_skip_games` | – | Trocar cartas – Saltar estes jogos (AppIDs) (2.6.5) |
| `swap_remember_days` | 3 | Trocar cartas – Reservar as cartas de uma oferta aberta por tantos dias (0 = não) (2.6.5) |
| `swap_most` | 50 | Trocar cartas – Máximo de pessoas por pesquisa (0 = todas) (2.6.5) |
| `swap_pause` | 8 | Trocar cartas – Pausa entre duas perguntas (segundos) (2.6.5) |
| `swap_login` | desligado | Trocar cartas – Ler com o seu início de sessão (mostra também inventários só para amigos) (2.6.5) |
| `swap_fill` | sim | Trocar cartas – Citar as cartas no link para a página de troca (2.6.5) |
| `swap_only` | desligado | Trocar cartas – Mostrar só pessoas com trocas possíveis (2.6.5) |
| `swap_hours` | 12 | Trocar cartas – As cartas dos amigos valem como atuais por tantas horas (2.6.5) |
| `swap_people` | [] | Trocar cartas – Adicionar pessoa (2.6.5) |
| `swap_hidden` | [] | Trocar cartas – Nunca perguntar a esta pessoa (2.6.5) |
| `buy_goal` | `set` | Comprar cartas que faltam – Objetivo: `set` = completar cada conjunto uma vez / `level` = até ao nível de medalha escolhido (4.0.1) |
| `buy_level` | 5 | Comprar cartas que faltam – Juntar cartas até este nível de medalha [1–5] (3.2.7) |
| `buy_foil` | desligado | Comprar cartas que faltam – Também medalhas brilhantes (caras) (3.2.7) |
| `buy_min_have` | 1 | Comprar cartas que faltam – Só conjuntos com pelo menos esta quantidade de cartas diferentes (0 = também os nunca iniciados) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Comprar cartas que faltam – Só conjuntos completos em pelo menos esta percentagem [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Comprar cartas que faltam – Só jogos com pelo menos estas horas [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Comprar cartas que faltam – Conjuntos de uma vez (0 = todos) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Comprar cartas que faltam – Quais conjuntos vêm primeiro: `fewest` = menos cartas em falta / `cheap` = mais baratos / `played` = mais jogados primeiro / `name` = por nome (3.2.7) |
| `buy_max_card` | 0 | Comprar cartas que faltam – Deixar de fora conjuntos com uma carta mais cara que (0 = sem limite) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Comprar cartas que faltam – Deixar de fora conjuntos que custem no total mais que (0 = sem limite) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Comprar cartas que faltam – Não passar deste valor de uma vez (0 = sem limite) [0–100000] (3.2.7) |
| `buy_skip_drops` | desligado | Comprar cartas que faltam – Deixar de fora jogos que ainda dão cartas de graça (3.2.7) |
| `buy_skip_games` | – | Comprar cartas que faltam – Saltar estes jogos (AppIDs) (3.2.7) |
| `buy_again_days` | 1 | Comprar cartas que faltam – Não sugerir de novo um conjunto aberto no Steam por estes dias [0–60] (3.2.7) |
| `buy_per_page` | 15 | Comprar cartas que faltam – Cartas diferentes numa página do Steam [1–100] (3.2.7) |
| `buy_open` | sim | Comprar cartas que faltam – Ao abrir a página, ler o que estiver demasiado antigo (3.2.7) |
| `buy_pause` | 3 | Comprar cartas que faltam – Pausa entre duas perguntas (segundos) [1–60] (3.2.7) |
| `buy_hours` | 6 | Comprar cartas que faltam – Cartas e preços valem como atuais por estas horas [1–720] (3.2.7) |
| `buy_all` | sim | Comprar cartas que faltam – Ler aos poucos, em segundo plano, os preços de todos os conjuntos que servem (3.9.8) |
| `buy_all_pause` | 8 | Comprar cartas que faltam – Pausa entre duas perguntas em segundo plano (segundos) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Comprar cartas que faltam – Ler os preços de novo em segundo plano depois destes dias [1–90] (3.9.8) |
| `fc_by` | `total` | Comparar com amigos – As posições contam: `total` = todas as horas / `recent` = as últimas duas semanas (3.1.2) |
| `fc_view` | `friends` | Comparar com amigos – Mostrar primeiro: `friends` = Amigos / `together` = Um amigo / `games` = Jogo a jogo (3.1.2) |
| `fc_open` | sim | Comparar com amigos – Ao abrir a página, ler o que estiver demasiado antigo (3.1.2) |
| `fc_free` | sim | Comparar com amigos – Contar jogos gratuitos jogados (3.1.2) |
| `fc_private` | sim | Comparar com amigos – Mostrar também amigos sem horas visíveis (3.1.2) |
| `fc_played` | desligado | Comparar com amigos – Só jogos que os dois jogaram (3.1.2) |
| `fc_min_hours` | 0 | Comparar com amigos – Jogos: só a partir destas horas (0 = todos) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Comparar com amigos – Saltar estes jogos (AppIDs) (3.1.2) |
| `fc_most` | 0 | Comparar com amigos – No máximo estes amigos de cada vez (0 = todos) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Comparar com amigos – Pausa entre duas perguntas (segundos) [0–60] (3.1.2) |
| `fc_hours` | 24 | Comparar com amigos – As horas dos amigos valem como atuais por estas horas [1–720] (3.1.2) |
| `fc_hidden` | [] | Comparar com amigos – Nunca perguntar a esta pessoa (3.1.2) |
| `ng_kind` | `any` | Noite de jogos – O que ele permite: `any` = Todos os jogos multijogador / `online` = Online / `coop` = Juntos (cooperativo) / `versus` = Uns contra os outros / `couch` = No mesmo sofá / `lan` = Em rede local (3.6.7) |
| `ng_show` | `any` | Noite de jogos – Quem tem: `any` = Tudo o que dá / `all` = Todos têm / `share` = Uma cópia basta / `buy` = Falta para alguém (3.6.7) |
| `ng_sort` | `played` | Noite de jogos – Ordem: `played` = Mais horas juntos / `fresh` = Os menos jogados primeiro / `liked` = Melhores análises primeiro / `name` = Por nome / `price` = Os mais baratos primeiro (3.6.7) |
| `ng_played` | `any` | Noite de jogos – Jogado até agora: `any` = Novos e conhecidos / `new` = Novo para todos / `known` = Todos conhecem (3.6.7) |
| `ng_missing` | 1 | Noite de jogos – Sugerir a compra se o jogo faltar para no máximo tantas pessoas (0 = nunca) [0–10] (3.6.7) |
| `ng_price` | 0 | Noite de jogos – Sugerir a compra até este preço por pessoa (0 = tanto faz) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Noite de jogos – Análises: pelo menos esta percentagem positiva (0 = tanto faz) [0–100] (3.6.7) |
| `ng_share` | sim | Noite de jogos – Contar jogos com Remote Play Together, em que uma cópia basta (3.6.7) |
| `ng_free` | sim | Noite de jogos – Mostrar jogos grátis que alguém ainda precisa de adicionar (3.6.7) |
| `ng_most` | 2000 | Noite de jogos – Perguntar à loja sobre no máximo tantos jogos [100–20000] (3.6.7) |
| `ng_open` | sim | Noite de jogos – Ler o que falta assim que o grupo muda (3.6.7) |
| `ng_names` | sim | Noite de jogos – Dizer no texto copiado para quem falta um jogo (3.6.7) |
| `ng_skip` | – | Noite de jogos – Saltar estes jogos (AppIDs) (3.6.7) |
| `ng_hours` | 24 | Noite de jogos – Os dados da loja valem por tantas horas [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Comparar proezas – As posições contam: `unlocked` = proezas desbloqueadas / `perfect` = jogos com 100 % / `average` = progresso médio (3.2.6) |
| `fa_view` | `friends` | Comparar proezas – Mostrar primeiro: `friends` = Amigos / `together` = Um amigo / `games` = Jogo a jogo (3.2.6) |
| `fa_show` | `all` | Comparar proezas – De um amigo, mostrar: `all` = todos os jogos / `theirs` = o seu amigo tem mais / `mine` = tem mais (3.2.6) |
| `fa_open` | sim | Comparar proezas – Ao abrir a página, ler o que estiver demasiado antigo (3.2.6) |
| `fa_secret` | desligado | Comparar proezas – Mostrar o texto das proezas ocultas (3.2.6) |
| `fa_started` | desligado | Comparar proezas – Só jogos que os dois começaram (3.2.6) |
| `fa_min_total` | 0 | Comparar proezas – Jogos: só a partir de tantas proezas (0 = todos) [0–5000] (3.2.6) |
| `fa_unplayed` | desligado | Comparar proezas – Perguntar também por jogos sem tempo de jogo (mais consultas ao Steam) (3.2.6) |
| `fa_most` | 0 | Comparar proezas – No máximo estes amigos de cada vez (0 = todos) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Comparar proezas – Pausa entre duas perguntas (segundos) [0–60] (3.2.6) |
| `fa_single` | 50 | Comparar proezas – Se o Steam só responder jogo por jogo: no máximo tantos jogos por amigo (0 = nenhum) [0–500] (3.2.6) |
| `fa_hours` | 72 | Comparar proezas – As proezas de amigos valem como atuais por tantas horas [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Modo autodestruição – Temporizador de segurança (segundos, no mínimo 120) (2.6.6) |
| `boom_what` | `idle` | Modo autodestruição – Tipo de autodestruição. "De verdade" significa: o Steam inicia o jogo como se tivesse clicado em Jogar. Ficam de fora programas, ferramentas, jogos que precisam de atualização e tudo o que as proteções excluem. Jogos que usam outro launcher talvez precise de fechar. `idle` = Toda a biblioteca em idle / `real` = Todos os jogos instalados, de verdade / `both` = Ambos: instalados de verdade, o resto em idle (3.0.2) |
| `boom_phone` | desligado | Modo autodestruição – Telemóveis podem iniciar este modo. Desligado (recomendado): nenhum telemóvel pode iniciar, nem um telemóvel admin. Parar sempre funciona. Só pode ser alterado aqui no PC. (3.0.2) |
| `boom_real_pause` | 5.0 | Modo autodestruição – Jogos reais: pausa entre dois (segundos) (3.0.2) |
| `boom_real_max` | 0 | Modo autodestruição – Jogos reais: no máximo (0 = todos) (3.0.2) |
| `boom_real_grace` | 10 | Modo autodestruição – Jogos reais: tempo para fechar sozinhos (segundos) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Modo autodestruição – O que inicia (2.6.6) |
| `boom_excluded` | desligado | Modo autodestruição – Iniciar também jogos excluídos (2.6.6) |
| `boom_wave` | 10 | Modo autodestruição – Jogos por onda (2.6.6) |
| `boom_wave_pause` | 1.0 | Modo autodestruição – Pausa entre ondas (segundos) (2.6.6) |
| `boom_minutes` | 0 | Modo autodestruição – Encerrar após (minutos, 0 = até eu parar) (2.6.6) |
| `boom_min_free_mb` | 0 | Modo autodestruição – Travão de emergência: encerrar abaixo de (MB livres, 0 = desligado) (2.6.6) |
| `boom_low_priority` | sim | Modo autodestruição – Deixar o processador primeiro para o Windows e o registo (2.6.6) |
| `boom_resume` | sim | Modo autodestruição – Depois continuar com o que corria antes (2.6.6) |
| `boom_backup` | sim | Modo autodestruição – Copiar definições e bases de dados antes de iniciar (2.6.6) |
| `boom_beat_seconds` | 1.0 | Modo autodestruição – Registo: anotar o estado a cada (segundos) (2.6.6) |
| `boom_keep_logs` | 10 | Modo autodestruição – Registos a manter (2.6.6) |
| `mw_on` | sim | Alarme de preço – Verificar os preços da lista de observação (recomendado) (2.6.1) |
| `mw_minutes` | 30 | Alarme de preço – Verificar a cada … minutos (2.6.1) |
| `mw_desktop` | sim | Alarme de preço – Mensagem neste PC (2.6.1) |
| `mw_phone` | sim | Alarme de preço – Mensagem no telemóvel (2.6.1) |
| `mw_quiet` | desligado | Alarme de preço – Horas de silêncio: nenhum alarme nesse período (2.6.1) |
| `mw_quiet_from` | 22 | Alarme de preço – Silêncio a partir de (hora) (2.6.1) |
| `mw_quiet_to` | 8 | Alarme de preço – Silêncio até (hora) (2.6.1) |
| `mw_quiet_do` | later | Alarme de preço – Alarmes das horas de silêncio (2.6.1) |
| `mw_new_drop` | 10 | Alarme de preço – Avisar quando cair … % (0 = não) (2.6.1) |
| `mw_new_rise` | 0 | Alarme de preço – Avisar quando subir … % (0 = não) (2.6.1) |
| `mw_new_days` | 7 | Alarme de preço – A mudança conta dentro de (2.6.1) |
| `mw_new_once` | desligado | Alarme de preço – Avisar só uma vez e depois desligar (2.6.1) |
| `mw_source` | lowest | Alarme de preço – Qual preço conta (2.6.1) |
| `mw_confirm` | 1 | Alarme de preço – Avisar só depois de tantas verificações seguidas (2.6.1) |
| `mw_rearm` | 3 | Alarme de preço – Pronto de novo quando o preço tiver voltado … % (2.6.1) |
| `mw_more` | 10 | Alarme de preço – Avisar de novo se o preço mudar mais … % (0 = não) (2.6.1) |
| `mw_repeat_hours` | 0 | Alarme de preço – Lembrar a cada … horas enquanto durar (0 = não) (2.6.1) |
| `mw_min_sold` | 0 | Alarme de preço – Avisar só se pelo menos tantos foram vendidos em 24 horas (2.6.1) |
| `mw_pause` | 8 | Alarme de preço – Pausa entre duas perguntas (segundos) (2.6.1) |
| `mw_adapt` | sim | Alarme de preço – Ficar mais lento sozinho depois de “demasiados pedidos” (2.6.1) |
| `mw_rest_minutes` | 5 | Alarme de preço – Pausa após “demasiados pedidos” (minutos, dobra a cada vez) (2.6.1) |
| `mw_log_most` | 200 | Alarme de preço – Quantos alarmes anteriores guardar (2.6.1) |
| `cleanup_steam_leftovers` | sim | sobras do Steam |

## Controlo pelo telemóvel
| Chave | Predefinição | Significado |
|---|---|---|
| `remote_enabled` | desligado | ligado/desligado |
| `remote_port` | 8765 | porta |
| `remote_address` (2.2.3) | – | Endereço no Código QR; vazio = o primeiro (rede de casa) |
| `remote_tls` | sim | encriptação |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | renovação do certificado |
| `remote_relay` (2.1.6) | desligado | Em casa e fora |
| `remote_relay_url` | – | Endereço da caixa de correio |
| `remote_relay_access` / `remote_relay_key` | – | As duas chaves da caixa de correio, guardadas encriptadas |
| `remote_relay_actions` | sim | Controlar também fora de casa (desligado: só olhar) |
| `remote_relay_login` | sim | Início de sessão no Steam também fora de casa |
| `remote_relay_log` | sim | Mostrar o registo também fora de casa |
| `remote_phones` (2.5.7) | – | Os telemóveis emparelhados com chaves e permissões, guardados encriptados |
| `remote_new_role` | `control` | Permissões de telemóveis recém-pareados (`read`, `control`) |
| `remote_relay_admin` | sim | Telemóveis admin também podem gerir telemóveis fora de casa |
| `remote_control_login` | sim | Telemóveis com “Controlar” também podem entrar no Steam |
| `remote_control_settings` (2.9.8) | sim | Telemóveis com “Controlar” podem mudar as definições do programa. As páginas de acesso, inícios de sessão e outros serviços sempre precisam de um telemóvel admin. |
| `remote_sync_phones` (3.1.5) | sim | Telemóveis emparelhados que podem mudar definições partilham as deste PC |
| `remote_friends` (3.2.1) | `all` | Telemóveis podem ver a comparação com amigos: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. Os nomes e as horas dos seus amigos vão então deste PC para o telemóvel, sempre pela linha encriptada. O telemóvel não guarda nada. |
| `remote_friend_achievements` (3.2.6) | `same` | Telemóveis podem ver a comparação de proezas: `same` = Igual às horas / `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. Os nomes dos seus amigos e as proezas deles vão então deste PC para o telemóvel, sempre pela linha encriptada. O Steam já mostra os dois a toda a gente, e o telemóvel não guarda nada. |
| `remote_night` (3.6.7) | `same` | Telemóveis podem ver a noite de jogos: `same` = Igual às horas / `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. Os nomes dos seus amigos e os jogos que eles têm vão então deste PC para o telemóvel, sempre pela linha encriptada. O Steam já mostra os dois a toda a gente, e o telemóvel não guarda nada disso. |
| `remote_paid` (3.3.0) | `admin` | Quais telemóveis podem ver os preços pagos: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O que comprou e quanto custou vai então deste PC para esses telemóveis, só pela linha encriptada. Nenhum dado de pagamento é lido ou enviado. |
| `remote_wishes` (3.3.3) | `all` | Quais telemóveis podem ver a lista de desejos: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. A lista, os preços e os seus desejos vão então deste PC para esses telemóveis, só pela linha encriptada. Para mudar um desejo, o telemóvel precisa de poder controlar. |
| `remote_saves` (3.3.4) | `all` | Quais telemóveis podem ver os backups dos jogos guardados: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. Para esses telemóveis vão só os nomes dos jogos e a data e o tamanho dos backups, nunca um ficheiro. Um telemóvel que pode controlar também pode iniciar um backup. |
| `remote_level` (3.3.5) | `all` | Quais telemóveis podem ver o nível Steam: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. Para esses telemóveis vão o seu nível, os seus XP e as medalhas do caminho mais barato. Um telemóvel que pode controlar também pode fazer o PC perguntar de novo ao Steam. |
| `remote_steam_check` (3.3.7) | `all` | Telemóveis podem ver a verificação do Steam: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. A página só mostra quais respostas estão como esperado, nunca o que dizem. |
| `remote_shots` (3.3.8) | `all` | Quais telemóveis podem ver quantas capturas existem: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. Para esses telemóveis vão só os nomes dos jogos, quantidades, datas e tamanhos. Um telemóvel que pode controlar também pode mandar copiar as novas imagens. |
| `remote_shot_pics` (3.3.8) | `off` | Quais telemóveis podem ver miniaturas das capturas: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. Desligado até ligar, porque capturas podem mostrar conversas ou nomes. Só é enviada a miniatura do Steam, com cerca de 200 píxeis de largura, pela ligação encriptada e só quando abre um jogo na app. O telemóvel não a guarda. |
| `remote_room` (3.4.0) | `all` | Quem vê os discos e os jogos instalados: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel recebe o nome curto de cada disco, o espaço livre e, por jogo, nome, tamanho, horas próprias, última partida e idade do backup dos saves. Nenhuma pasta. Nada pode ser desinstalado pelo telemóvel. |
| `remote_diary` (3.4.1) | `all` | Quem vê o diário de jogo: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel recebe quando e por quanto tempo jogou cada jogo, e as horas reais da sua biblioteca. Nada pode ser alterado ou apagado pelo telemóvel. |
| `remote_trophies` (3.4.3) | `all` | Estante de troféus nos telemóveis: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel recebe os nomes das suas proezas mais raras com o jogo, os pontos e as somas. Jogos ocultos ficam de fora. |
| `remote_pile` (3.4.4) | `all` | Quem vê a pilha da vergonha: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel recebe os nomes dos seus jogos com o estado, as suas próprias horas, a duração e quando realmente jogou pela última vez. Também pode definir o estado de um jogo. |
| `remote_gone` (3.4.7) | `all` | Jogos fora de venda nos telemóveis: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel recebe os nomes desses jogos, desde quando desapareceram e as suas horas neles; se quiser, também os da lista de desejos. Jogos ocultos ficam de fora. |
| `remote_addons` (3.4.9) | `all` | DLCs dos seus jogos nos telemóveis: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel recebe os nomes e preços dos DLCs que faltam e quantos DLCs tem de cada jogo. Jogos ocultos ficam de fora. |
| `remote_launch` (3.5.0) | `control` | Opções de arranque nos telemóveis: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. Só para ler: uma opção pode iniciar qualquer programa, por isso elas só mudam no PC. Palavras-passe e chaves aparecem ocultas, jogos ocultos ficam de fora. |
| `remote_players` (3.5.2) | `all` | Número de jogadores nos telemóveis: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel recebe os nomes dos seus jogos, quantas pessoas jogam e as suas horas. Jogos ocultos ficam de fora. |
| `remote_cloud` (3.5.3) | `all` | Nuvem Steam nos telemóveis: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. Os telemóveis veem os jogos com a quantidade e o tamanho dos ficheiros, nunca nomes ou conteúdo. As cópias vão sempre para o PC. Jogos ocultos ficam de fora. |
| `remote_jotter` (3.5.5) | `control` | Notas dos jogos nos telemóveis: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel recebe tudo o que escreveu, as suas avaliações, os estados e as suas horas, sempre encriptados. Não guarda nada. Telemóveis que podem controlar também podem escrever. Jogos ocultos ficam de fora. |
| `remote_shops` (3.5.6) | `all` | Jogos de outras lojas nos telemóveis: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel recebe os nomes, as lojas, se um jogo está instalado, as suas horas e a coincidência com o Steam. Nunca uma pasta. Jogos ocultos ficam de fora. |
| `remote_companions` (3.5.8) | `control` | Programas para jogos em telemóveis: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel vê os nomes dos programas, se estão abertos e o que aconteceu, nunca um ficheiro ou pasta. Telemóveis que podem controlar ligam ou desligam um programa, mas não adicionam nem iniciam nenhum. |
| `remote_mods` (3.5.9) | `all` | Mods da Workshop nos telemóveis: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. Os telemóveis veem os mods com estado e tamanho, nunca uma pasta deste PC. As cópias ficam sempre no PC. Jogos ocultos continuam ocultos. |
| `remote_downloads` (3.4.6) | `all` | Quem vê os downloads do Steam: `all` = Todos os telemóveis emparelhados / `control` = Só telemóveis com “Controlar” ou “Admin” / `admin` = Só telemóveis admin / `off` = Nenhum telemóvel, só este PC. O telemóvel recebe o nome e o tamanho do que o Steam transfere e transferiu, a velocidade e se o idle dá lugar. Nenhuma pasta. Um telemóvel com permissão de controlo pode fazer o idle dar lugar ou continuar. |
| `remote_read_log` | sim | Telemóveis com “Só ver” podem ver o registo |
| `remote_phone_note` | sim | Mensagem neste PC quando um telemóvel é emparelhado |
| `remote_away_days` | 0 | Desligar telemóveis ausentes por tantos dias (0 = nunca) |
| `remote_patch_show` (2.9.4) | sim | Mostrar a data da atualização de segurança em telemóveis Android |
| `remote_patch_days` | 90 | Marcar atualizações de segurança com mais de tantos dias (0 = nunca) |
| `remote_relay_pair` (2.7.2) | sim | Emparelhar novos telemóveis pela caixa de correio |
| `remote_invite_minutes` | 10 | Emparelhar de qualquer lugar: minutos até o Código QR expirar |
| `remote_invite_phones` | 1 | Emparelhar de qualquer lugar: telemóveis que um Código QR deixa entrar |
| `chat_on` (2.5.8) | sim | Mensageiro entre este PC e os telemóveis |
| `chat_between` | sim | Os telemóveis podem escrever entre si |
| `chat_read_only` | sim | Telemóveis que só podem ver podem escrever |
| `chat_road` | sim | Também fora de casa, pela sua caixa da Cloudflare |
| `chat_receipts` | sim | Mostrar aos outros o que eu li |
| `chat_sound` | sim | Som para novas mensagens |
| `chat_secret` | desligado | Cobrir novas mensagens (ultrassecreto) |
| `chat_enter` | sim | Enter envia, Shift + Enter salta uma linha |
| `chat_note` | `name` | Aviso de novas mensagens (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Novas mensagens autodestroem-se após a leitura (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Apagar mensagens deste aparelho após (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Mensagens não entregues esperam (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Nova chave de cartas após (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Mesmas definições em todos os aparelhos: Partilhado do mensageiro (`note` = Aviso de novas mensagens, `receipts` = Mostrar aos outros o que eu li, `secret` = Cobrir novas mensagens (ultrassecreto), `burn` = Novas mensagens autodestroem-se após a leitura, `keep` = Apagar mensagens deste aparelho após, `keys` = Nova chave de cartas após, `groups` = Alterar grupos em qualquer aparelho) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Mesmas definições em todos os aparelhos: Partilhado das outras definições (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | sim | Guardar um histórico dos pings |
| `ping_keep_days` | 365 | Guardar os pings (dias). 0 = para sempre. São guardadas no máximo as 4.000 medições mais recentes. |
| `nb_way` (2.9.6) | `calm` | Quando a mensagem deve chegar? `calm` = Agrupada, assim que nada de novo chegar (recomendado), `every` = Agrupada, em intervalos fixos, `daily` = Agrupada, uma vez por dia, `each` = De imediato, um por um (muitas mensagens) |
| `nb_kinds` | `free, game` | O que é agrupado: `free` = Novos pacotes grátis adicionados, `game` = Um jogo atingiu a meta, `other` = Todo o resto (eventos do Steam, preços, queda da internet…) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nada de novo há (minutos) / Mas esperar no máximo (minutos) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Intervalo (minutos) / A que horas (0–23) |
| `nb_names` | 5 | Quantos pacotes ou jogos citar (0 = só a quantidade) |
| `nb_ver_way` (4.0.2) | `pace` | Novas versões deste programa: `pace` = A primeira de imediato, as seguintes juntas (recomendado), `daily` = Agrupada, uma vez por dia, `each` = De imediato, um por um (muitas mensagens) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Próximo aviso só depois de (horas) / A que horas (0–23) |
| `push_enabled` (1.8.8) | desligado | Enviar mensagens para o telemóvel |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | O que avisar: `game` = Um jogo atingiu a meta, `finished` = Tudo concluído, `stopped` = Parado com trabalho pendente, `standby` = A aguardar novos jogos, `free` = Novos pacotes grátis adicionados, `notice` = Eventos do Steam (promoções, autocolantes, datas), `offline` = Alarme: o PC já não está acessível, `started` = Algo foi iniciado |
| `push_topic` | – | Canal privado (mantenha em segredo como uma palavra-passe) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | Servidor ntfy / Token de acesso (opcional) |
| `push_offline_minutes` / `push_offline_running` | 30 / sim | Alarme de perda de ligação após (minutos) / Alarme de perda de ligação só enquanto algo estiver a correr |
| `push_names` / `push_pc_name` | sim / não | Mencionar os nomes dos jogos / Mencionar o nome deste PC |
| `push_collect_minutes` | 5 | Agrupar jogos concluídos por (minutos, 0 = de imediato) |
| `push_priority` | 3 | Importância (1 = sem som, 5 = urgente) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | não / 22 / 8 | Horário de silêncio: chegam sem som / Silêncio a partir de (hora) / Silêncio até (hora) |
| `push_alarm_loud` | desligado | O alarme de perda de ligação pode tocar mesmo assim |
| `push_day_max` | 100 | Máximo de mensagens por dia |
| `push_click` | sim | Tocar numa mensagem abre o nosso app |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | desligado | Avisos no Discord, Telegram e mais – Enviar avisos para cá (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | O que avisar: `game` = Um jogo atingiu a meta, `finished` = Tudo concluído, `stopped` = Parado com trabalho pendente, `standby` = A aguardar novos jogos, `free` = Novos pacotes grátis adicionados, `event` = Eventos do Steam (promoções, autocolantes, datas), `check` = Alarme: vigiar o tempo de jogo, `limit` = Todas as vagas do Steam estão ocupadas, `net` = Queda da internet, `morning` = Relatório de bom dia, `price` = Alarme de preço, `giveaway` = Jogos grátis de outras lojas, `release` = Calendário de lançamentos, `news` = Novidades dos seus jogos, `power` = Suspensão do PC, `started` = Algo foi iniciado, `paid` = Preços pagos (3.3.0), `cards` = Vigia de cartas (3.3.1), `wish` = Lista de desejos e alerta de ofertas (3.3.3), `saves` = Backup automático dos jogos guardados (3.3.4), `level` = Nível Steam (3.3.5), `steam` = Verificação do Steam (3.3.7), `shots` = Copiar capturas automaticamente (3.3.8), `room` = Libertar espaço em discos cheios (3.4.0), `diary` = Diário de jogo (3.4.1), `trophy` = Estante de troféus (3.4.3), `pile` = Pilha da vergonha (3.4.4), `download` = Downloads do Steam (3.4.6), `gone` = Fora de venda (3.4.7), `addon` = DLCs dos seus jogos (3.4.9), `players` = Número de jogadores (3.5.2), `cloud` = Jogos guardados na nuvem Steam (3.5.3), `mods` = Mods da Workshop (3.5.9), `shops` = Jogos de outras lojas (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | sim | Mencionar os nomes dos jogos |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | desligado | Chegar sempre sem som |
| `out_discord_url` / `out_discord_card` | – / sim | Discord: URL do webhook (mantenha em segredo) / Como cartão colorido em vez de texto simples |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token do seu bot / Número do chat ou @canal / Tópico de um grupo (número, 0 = nenhum) |
| `out_home_way` | `panel` | Home Assistant: Chega como: `panel` = Aviso no Home Assistant, `notify` = Mensagem para um aparelho (notify), `event` = Evento para automações, `webhook` = Webhook (sem token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Endereço do Home Assistant / Token de acesso de longa duração / Serviço, por exemplo mobile_app_meu_celular / ID do webhook (mantenha em segredo) |
| `out_web_url` / `out_web_token` | – | O seu próprio endereço (webhook): Endereço (https://…) / Token de acesso (opcional, enviado como Bearer) |
| `out_web_form` | `json` | Formato: `json` = JSON com todos os detalhes, `slack` = Slack (também Mattermost, Rocket.Chat), `text` = Texto simples |
| `out_home_alive` / `out_web_alive` | 0 | Sinal de vida a cada (minutos, 0 = nenhum) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | não / 22 / 8 | Horário de silêncio: chegam sem som / Silêncio a partir de (hora) / Silêncio até (hora) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / não / 200 | Agrupar jogos concluídos por (minutos, 0 = de imediato) / Mencionar o nome deste PC / Máximo de mensagens por dia |
| `phone_login` (2.0.3) | sim | Início de sessão no Steam pelo telemóvel: Permitir início de sessão pelo telemóvel |
| `phone_login_keep` | sim | Guardar este início de sessão encriptado e renová-lo sozinho |
| `phone_login_notify` | sim | Avisar o telemóvel quando for preciso iniciar sessão |
| `phone_login_screen` | sim | Mostrar o código QR no ecrã do PC |
| `phone_login_warn` | sim | Avisar cedo quando o início de sessão já não puder se renovar sozinho |
| `phone_login_minutes` | 5 | Esperar pela confirmação (minutos) (1–30) |
| `phone_login_name` | – | Nome que o Steam mostra para este PC (vazio = automático) |
| `morning_enabled` (1.9.6) | sim | Relatório de bom dia: Enviar o relatório |
| `morning_hour` / `morning_minute` | 8 / 0 | Hora (0–23) / Minuto (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Nestes dias |
| `morning_late_hours` | 6 | PC desligado: ainda enviar até tantas horas depois (0 = só no horário) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | O que ele contém: `hours` = Horas jogadas, `games` = Jogos com mais horas, `free` = Novos jogos grátis, `ach` = Novas proezas, `errors` = Erros, `now` = O que está a correr agora, `total` = Tempo de jogo total, `joke` = Uma frase no final |
| `morning_top` | 3 | Máximo de nomes por linha |
| `morning_skip_empty` | desligado | Não enviar nada se nada aconteceu |
| `morning_phone` / `morning_desktop` | sim / não | Mensagem no telemóvel / Mensagem neste PC |
| `morning_push_names` | desligado | Enviar também os nomes dos jogos pelo servidor push externo (ntfy) |

## Assistentes de IA (MCP)
| Chave | Predefinição | Significado |
|---|---|---|
| `ai_enabled` | desligado | assistentes de IA sim/não |
| `ai_control` | desligado | permitir controlo (não = só de leitura) |
| `ai_port` | 8766 | porta (só 127.0.0.1) |
| `ai_key` | – | chave da interface |
| `ai_blocked_tools` | `[]` | O que uma IA pode usar: Desmarque algo e nenhuma app de IA o verá mais. Tudo marcado = recomendado. |
| `ai_max_page` | 200 | Máximo de itens por resposta (10–1000) |
| `ai_lock_tries` | 10 | Chaves erradas até bloquear (3–100) |
| `ai_lock_seconds` | 60 | Tempo de bloqueio em segundos (10–3600) |
| `ai_plugin_link` | desligado | A extensão/o plugin do Claude encontra sozinho o endereço e a chave (um ficheiro só para a sua conta de utilizador) |

## Extensão do navegador (2.7.8)

Mostra nas páginas do Steam no navegador como está um jogo aqui: horas, meta, proezas, em execução ou não. Um clique inicia ou para.

| Chave | Predefinição | Significado |
|---|---|---|
| `browser_enabled` | desligado | Deixar a extensão do navegador entrar |
| `browser_control` | sim | A extensão pode iniciar e parar jogos. Desligado: ela só olha. Nunca pode desbloquear proezas, e jogos excluídos continuam excluídos. |
| `browser_port` | 8767 | porta (só 127.0.0.1) |
| `browser_key` | – | chave da interface |
| `browser_lock_tries` | 10 | Chaves erradas até bloquear (3–100) |
| `browser_lock_seconds` | 60 | Tempo de bloqueio em segundos (10–3600) |

## Linha de comando e modo servidor (1.5.5)
| Chave | Predefinição | Significado |
|---|---|---|
| `cli_enabled` | sim | Esta janela responde à linha de comando (recomendado) |
| `cli_achievements` | sim | Comandos podem iniciar o desbloqueio de proezas (sempre só com --yes) |
| `server_start` | `playtime` | O modo servidor inicia `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minutos à espera do Steam e do início de sessão ao iniciar (0 = sem limite) |
| `server_check_seconds` | 60 | Segundos entre duas verificações se o Steam ainda está lá (0 = nunca) |
| `server_status_minutes` | 30 | Minutos entre duas linhas de estado no registo (0 = nunca) |
| `server_exit_when_done` | desligado | Encerrar o modo servidor quando não houver mais nada a fazer |
| `server_remote` | sim | O modo servidor atende também o controlo pelo telemóvel (se estiver ligado) |
| `server_ai` | sim | O modo servidor atende também assistentes de IA (se estiverem ligados) |

## Caches
**Tudo em Definições → “Cache e catálogo do Steam”:** as opções de inventário, histórico, preços do mercado, pacotes de jogos, ProtonDB, tempo para terminar, taxas de proezas, família, rankings, pings e imagens estavam espalhadas por outras páginas e janelas. Agora estão aqui, organizadas por tema; todos os seus valores continuam iguais. (2.4.3)

| Chave | Predefinição | Significado |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = só memória, reconstruído a cada início (1.3.1) |
| `catalog_memory` | `auto` | quanto do catálogo do Steam fica na RAM: `full` = tudo, `part` = só a parte ativa, `auto` = conforme a RAM instalada (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: tudo na RAM a partir destes GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: apps cujos dados completos ficam na RAM (500–400000) |
| `cache_refresh` | `{}` | regra de atualização por cache: `auto`, `never` ou a cada N `minutes`/`hours`/`days` quando completo; mínimo 60 min (catálogo, verificação do perfil, Free Packages) ou 15 min (1.3.1) |
| `catalog_prices` | `false` | guardar o preço atual e o menor histórico de cada app paga do catálogo, no máximo uma vez por dia (1.3.1) |
| `profile_scan_scope` | `catalog` | quais jogos a verificação do perfil do Steam cobre: `library` = só a sua biblioteca, `catalog` = a sua biblioteca, depois o resto do catálogo do Steam (recomendado); as respostas valem pelo menos 7 dias, seja o que for que `cache_refresh` diga (1.4.6) |
| `profile_page_delay` | `2.0` | segundos entre duas páginas da loja na verificação do perfil do Steam, 1–60 (1.4.6) |

## Agendamentos de idle
| Chave | Predefinição | Significado |
|---|---|---|
| `schedule_enabled` | `false` | agendas ligadas/desligadas (1.3.8) |
| `schedule_rules` | `[]` | até 50 regras: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = segunda), `start`/`end` (`HH:MM`, fim antes do início = passa da meia-noite, igual = dia todo), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`AAAA-MM-DD[ HH:MM]`), `max_parallel` (0 = sem mudança) |
| `schedule_modes` | `{}` | por função: `outside` (`pause`, `stop`, `ignore`) e `auto_start` |
| `schedule_log` | `true` | registar cada troca no registo |
| `schedule_apply_parallel` | `true` | regras podem reduzir o número de jogos ao mesmo tempo |

## Registo
| Chave | Predefinição | Significado |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | dividir o registo neste tamanho, 0 = nunca |
| `log_keep_files` | 3 | partes antigas mantidas, 0 = todas |

## Editor de estatísticas e proezas (1.3.7)
| Chave | Predefinição | Significado |
|---|---|---|
| `stats_editor_enabled` | `true` | oferecer o editor de estatísticas (clique direito → *Editar estatísticas*) |
| `stats_confirm` | `always` | perguntar antes de guardar: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | respeitar mín./máx. do jogo |
| `stats_respect_increment_only` | `true` | respeitar “só pode aumentar” (`false` = só avisar) |
| `stats_respect_max_change` | `true` | avisar sobre saltos maiores do que o jogo permite por gravação |
| `stats_edit_protected` | `false` | alterar mesmo assim estatísticas protegidas |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | mostrar estatísticas protegidas / médias |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | avisar a partir de uma mudança desta percentagem / deste valor, 0 = nunca |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | backup antes de guardar / backups mantidos por jogo, 0 = todos |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | mostrar *Redefinir tudo* / redefinir também as proezas |
| `stats_save_wait_seconds` | 5 | segundos de espera até o Steam guardar |
| `stats_float_decimals` | 2 | casas decimais mostradas |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | perguntar antes de desbloquear/bloquear / carregar percentagens globais |
| `achv_default_filter` | `all` | filtro ao abrir: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | alterar mesmo assim proezas protegidas |
| `achv_allow_closed` | `false` | Tentar também proezas de DLCs em falta e arquivadas (2.5.9) |
