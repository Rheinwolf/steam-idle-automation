# Primeiros passos

## A primeira vez em 4 passos

1. **Abra a Steam** e faça login.
2. **Abra o Steam Idle Automation.** Sua conta é encontrada sozinha (`loginusers.vdf`) e a biblioteca carrega do cache local da Steam – sem chave de API.
3. **Teste:** clique em **Teste (2 min)**. Na sua lista de amigos da Steam deve aparecer «Jogando Spacewar» (AppID 480, o jogo de teste gratuito da Valve). Se sim, está tudo funcionando.
4. **Iniciar:** escolha ⏱ **Tempo de jogo** ou 🏆 **Conquistas** e clique em **▶ Iniciar**.

Você pode fechar a janela a qualquer momento. Os jogos em andamento param de forma limpa, e a próxima vez continua de onde parou.

## Assistente de configuração: as configurações mais importantes, passo a passo (2.9.1)

- **Na primeira vez** ele faz uma pergunta por vez, em nove passos curtos: idioma, conta Steam, tempo de jogo, aparência, celular, IA, imagens e o que acontece ao fechar a janela. Boas sugestões já vêm escolhidas ou marcadas como “recomendado”.
- **Nada é obrigatório:** “Pular” o fecha a qualquer momento, e tudo pode ser mudado depois nas configurações. Quem já usa o programa não é incomodado. Você o encontra de novo quando quiser nas configurações, em “Geral”.

## As abas

| Aba | O que tem |
|---|---|
| 📊 Visão geral | listas de Tempo de jogo e Conquistas, progresso, tempo restante, iniciar/parar |
| 🎁 Free Packages | buscar e resgatar pacotes grátis, lista de desejos, chaves |
| ⚙ Configurações | tudo o que é ajustável, mais ferramentas (saves, espaço em disco, coleções …) |
| 📜 Registro | o que o programa está fazendo, arquivo de log, limites do log |

## Com ou sem chave de API?

| | sem chave (local) | com chave *(recomendado)* |
|---|---|---|
| Configuração | nenhuma | chave grátis, 1 minuto |
| Perfil privado | funciona | *Detalhes de jogos* precisam ser públicos |
| Tempos de jogo | os sincronizados neste PC | tempos exatos na nuvem de todos os PCs |
| Contagem de conquistas | só jogos em cache da Steam | todos os jogos, na hora |
| Idle / desbloqueio | idêntico | idêntico |

**Pegar uma chave:** abra <https://steamcommunity.com/dev/apikey>, faça login, digite `localhost` como domínio, marque a caixa e clique em **Registrar**. Copie a chave de 32 caracteres em *Configurações → Chave de API* e clique em **Salvar**. Seu SteamID64 de 17 dígitos é preenchido sozinho.

> 🔐 Trate a chave como senha: nunca em chat nem em print.

## Boas configurações iniciais

- **Tempo alvo:** quantas horas cada jogo deve atingir (ex.: 26). Jogos acima disso são pulados.
- **Jogos ao mesmo tempo:** até 30 (a Steam permite 32 por conta; o programa deixa 2 livres para você).
- **Lista de exclusão:** mantenha os jogos com anti-cheat nela.

Detalhes de cada campo: [Referência de configurações](pt-BR-Settings-Reference).

## Nó vivo na visão geral (4.0.0)

- **Um olhar mostra o que está rodando:** cada jogo ativo é um ponto de luz que percorre os fios de aço, laranja para horas e azul para conquistas. Um ponto verde está a caminho enquanto pacotes grátis são adicionados. Enquanto algo roda, o próprio nó balança no espaço; sem nada rodando, ele fica parado como aço frio e não gasta processamento.
- **Novidades em forma de luz:** cada nova conquista manda um anel de luz azul por todo o nó, cada novo pacote grátis um verde.
- **Você escolhe:** nas configurações, em “Design”, o nó pode se mover, ficar parado ou ser desligado. Em uma janela pequena ele vai para o quadro “Rodando agora”, e a lista não perde nenhuma linha.

## A nova janela está fluida (2.0.7)

- **Temas e páginas:** um novo tema não congela mais a janela. O que você vê muda na hora, o resto vem em seguida. Páginas e menus abrem sem animação lenta, e grupos grandes de configurações se montam aos poucos.
- **Luz giratória:** um cometa lento agora desliza de modo uniforme em vez de andar aos trancos.
- **Listas:** todos os jogos em execução ficam verdes. Um clique no espaço vazio remove a seleção, e ela permanece no seu jogo quando a lista encurta ou cresce. Enter abre o jogo selecionado, o menu do jogo avisa quando falta uma licença, e a cópia de um AppID é confirmada.
