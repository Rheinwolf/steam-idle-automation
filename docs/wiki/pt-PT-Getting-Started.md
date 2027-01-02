# Primeiros passos

## A primeira vez em 4 passos

1. **Abra o Steam** e inicie sessão.
2. **Abra o Steam Idle Automation.** A sua conta é encontrada sozinha (`loginusers.vdf`) e a biblioteca carrega da cache local do Steam – sem chave de API.
3. **Teste:** clique em **Teste (2 min)**. Na sua lista de amigos do Steam deve aparecer «Jogando Spacewar» (AppID 480, o jogo de teste gratuito da Valve). Se sim, está tudo a funcionar.
4. **Iniciar:** escolha ⏱ **Tempo de jogo** ou 🏆 **Proezas** e clique em **▶ Iniciar**.

Pode fechar a janela a qualquer momento. Os jogos em andamento param de forma limpa, e a próxima vez continua de onde parou.

## Assistente de configuração: as definições mais importantes, passo a passo (2.9.1)

- **Na primeira vez** ele faz uma pergunta de cada vez, em nove passos curtos: idioma, conta Steam, tempo de jogo, aparência, telemóvel, IA, imagens e o que acontece ao fechar a janela. Boas sugestões já vêm escolhidas ou marcadas como “recomendado”.
- **Nada é obrigatório:** “Saltar” fecha-o a qualquer momento, e tudo pode ser mudado depois nas definições. Quem já usa o programa não é incomodado. Encontra-o de novo quando quiser nas definições, em “Geral”.

## Os separadores

| Separador | O que tem |
|---|---|
| 📊 Visão geral | listas de Tempo de jogo e Proezas, progresso, tempo restante, iniciar/parar |
| 🎁 Pacotes grátis | procurar e resgatar pacotes grátis, lista de desejos, chaves |
| ⚙ Definições | tudo o que é ajustável, mais ferramentas (saves, espaço em disco, coleções …) |
| 📜 Registo | o que o programa está a fazer, ficheiro de registo, limites do registo |

## Com ou sem chave de API?

| | sem chave (local) | com chave *(recomendado)* |
|---|---|---|
| Instalação | nenhum | chave grátis, 1 minuto |
| Perfil privado | funciona | *Detalhes de jogos* precisam de ser públicos |
| Tempos de jogo | os sincronizados neste PC | tempos exatos na nuvem de todos os PCs |
| Contagem de proezas | só jogos em cache do Steam | todos os jogos, de imediato |
| Idle / desbloqueio | idêntico | idêntico |

**Obter uma chave:** abra <https://steamcommunity.com/dev/apikey>, inicie sessão, escreva `localhost` como domínio, marque a caixa e clique em **Registar**. Copie a chave de 32 caracteres em *Definições → Chave de API* e clique em **Guardar**. O seu SteamID64 de 17 dígitos é preenchido sozinho.

> 🔐 Trate a chave como palavra-passe: nunca em chat nem em captura.

## Boas definições iniciais

- **Tempo alvo:** quantas horas cada jogo deve atingir (ex.: 26). Jogos acima disso são saltados.
- **Jogos ao mesmo tempo:** até 30 (o Steam permite 32 por conta; o programa deixa 2 livres para si).
- **Lista de exclusão:** mantenha os jogos com anti-cheat nela.

Detalhes de cada campo: [Referência de definições](pt-PT-Settings-Reference).

## Nó vivo na vista geral (4.0.0)

- **Um olhar mostra o que está a correr:** cada jogo ativo é um ponto de luz que percorre os fios de aço, laranja para horas e azul para proezas. Um ponto verde está a caminho enquanto são adicionados pacotes grátis. Enquanto algo corre, o próprio nó balança no espaço; sem nada a correr, fica parado como aço frio e não gasta processamento.
- **Novidades em forma de luz:** cada nova proeza envia um anel de luz azul por todo o nó, cada novo pacote grátis um verde.
- **A escolha é tua:** nas definições, em “Design”, o nó pode mover-se, ficar parado ou ser desligado. Numa janela pequena passa para o mosaico “A correr agora”, e a lista não perde nenhuma linha.

## A nova janela está fluida (2.0.7)

- **Temas e páginas:** um novo tema já não congela a janela. O que vê muda de imediato, o resto vem em seguida. Páginas e menus abrem sem animação lenta, e grupos grandes de definições montam-se aos poucos.
- **Luz giratória:** um cometa lento agora desliza de modo uniforme em vez de andar aos solavancos.
- **Listas:** todos os jogos em execução ficam verdes. Um clique no espaço vazio remove a seleção, e ela permanece no seu jogo quando a lista encurta ou cresce. Enter abre o jogo selecionado, o menu do jogo avisa quando falta uma licença, e a cópia de um AppID é confirmada.
