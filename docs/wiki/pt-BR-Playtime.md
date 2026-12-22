# Tempo de jogo ⏱

## Como funciona

Para cada jogo, o programa abre um pequeno processo invisível. Ele diz à Steam «sou o jogo 12345» pela própria biblioteca da Steam – a Steam mostra o jogo *em execução* e conta tempo de jogo. O jogo real nunca é aberto, nada é baixado, o jogo nem precisa estar instalado.

Como um casaco numa cadeira de café: o lugar conta como ocupado mesmo sem ninguém comendo.

## Quais jogos rodam?

A fila contém toda a sua biblioteca – jogos comprados, licenças grátis, apps/ferramentas instalados e AppIDs adicionados à mão – **menos**:

- jogos que já atingiram o **tempo alvo**,
- jogos da **lista de exclusão** (anti-cheat/multijogador por padrão),
- jogos que ainda podem ser **reembolsados** (proteção de reembolso, veja abaixo),
- jogos pulados com clique direito.

## Alvo e limites

| Configuração | Significado |
|---|---|
| Tempo alvo (`skip_above_hours`) | cada jogo roda até ter essas horas (mais ~6 minutos de folga) e para. `0` = sem alvo |
| Horas por jogo (`hours_per_game`) | limite de uma sessão, `0` = nenhum |
| Jogos ao mesmo tempo (`max_parallel`) | 1–32, padrão 30 |
| Ordem (`playtime_order`) | menos horas restantes primeiro (padrão), mais, nome A–Z / Z–A, aleatória |
| Modo de alvo (`target_mode`) | `hours` = um alvo fixo, `price` = por jogo até o **preço por hora** chegar a uma meta (desde 3.2.7) |

**Preço por hora (3.2.7):** um jogo de 0,49 € roda até que 0,49 € ÷ horas arredonde para 0,00 € → 98 h. Um limite superior (`price_max_hours`) evita que jogos caros precisem de milhares de horas. Fontes de preço: preço normal da Steam, preço atual, menor preço histórico (IsThereAnyDeal, chave grátis própria) ou seus próprios preços (clique direito › *Definir meu preço*, ou importar CSV).

**Combinado (3.5.1):** `target_mode` = `combo` roda os jogos com preço até a meta de preço por hora e tudo sem preço (jogos gratuitos, apps, ferramentas) até o tempo de jogo alvo fixo. Com tempo alvo 0, só rodam os jogos com preço.

**Idle pelo tempo necessário para zerar o jogo (4.0.7, `target_mode` = `beat`):** Cada jogo roda até atingir o tempo necessário para zerá-lo: história, história com extras ou 100 %. Uma porcentagem, horas extras e um limite mínimo e máximo fazem o ajuste. Do IGDB, o banco de dados de jogos da Twitch, com a sua própria chave gratuita, ou de você: clique direito em um jogo ou importação de CSV. Os seus tempos sempre vencem. O HowLongToBeat não deixa programas lerem os tempos dele, por isso o menu do clique direito só abre a busca no navegador.

**Troca ao vivo (3.5.1):** os quatro tipos de alvo (tempo fixo, infinito com os dois valores em 0, preço por hora, combinado) podem ser trocados com o Playtime rodando; o programa pergunta antes e só reinicia os jogos em execução cujo tempo restante muda.

## Vagas compartilhadas (tempo de jogo + conquistas) (4.0.9)

O tempo de jogo ocupa todas as vagas. Quando há jogos com novas conquistas esperando, os jogos necessários são pausados, as conquistas são desbloqueadas e a vaga é devolvida. Os dois modos precisam estar em execução.

- **Desativado por padrão, tudo ajustável:** número de vagas, qual jogo cede a vaga (por padrão o mais longe da meta), a partir de quantos jogos esperando, proteção para jogos quase prontos, quando a vaga volta e um limite próprio para desbloqueios lentos. Vários jogos de conquistas ao mesmo tempo pegam emprestadas tantas vagas quanto precisarem. Jogos pausados continuam primeiro (`slot_share*` em `config.json`).
- Se o jogo em espera já está em execução, ele usa a própria vaga.
- Todas as 32 vagas estão ocupadas: um jogo que você iniciar não contará tempo. Diminua o número ou ative a pausa enquanto você joga.

## Enquanto roda

- A lista mostra cada jogo com *horas atuais / alvo*, tempo restante e status (rodando, esperando, concluído).
- **Atualização automática** (a cada 3 minutos por padrão): recarrega a biblioteca, jogos novos entram sozinhos.
- **Espera:** quando tudo termina, o programa espera jogos novos em vez de encerrar (`watch_for_new_games`).
- **Pausa enquanto você joga** (3.1.6): se você abrir um jogo de verdade, o idle pausa e depois continua.
- **Jogando em outro dispositivo** (3.9.5): O idle pausa quando um jogo roda no seu Steam Deck, notebook ou segundo PC e continua dois minutos depois de você fechá-lo. Jogos em idle neste programa nunca contam, embora a Steam também os mostre como «jogando».
- **Clique direito** num jogo: iniciar só este, pular, abrir a loja, copiar o AppID, definir um preço próprio.

## Proteção

- **Proteção de reembolso** (3.0.6): jogos comprados há menos de 14 dias **e** jogados menos de 2 horas não são tocados, para você nunca perder o direito ao reembolso.
- **Lista de exclusão:** jogos com anti-cheat nunca são abertos.
- A Steam permite 32 jogos ao mesmo tempo por conta; o programa nunca passa disso.

## Tempo estimado (ETA)

O programa aprende a velocidade real e quando seu PC costuma ficar ligado. O horário de término é uma data real. Passe o mouse sobre o cartão ETA para ver o cálculo.

**Tempo restante total (todos os modos)** (3.5.0): a faixa no topo da visão geral (Flutter: o bloco *Total*) junta Free Packages, Conquistas e Tempo de jogo. Eles rodam lado a lado, então o total é o momento em que o modo mais lento – o *gargalo* – termina, não a soma. Jogos resgatados são desbloqueados primeiro e idlados depois; Conquistas e Tempo de jogo dividem as 32 vagas da Steam. Sem nada rodando, mostra uma prévia das etapas do Free Packages marcadas.
