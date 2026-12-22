# Primeiros passos

## A primeira vez em 4 passos

1. **Abra a Steam** e faça login.
2. **Abra o Steam Idle Automation.** Sua conta é encontrada sozinha (`loginusers.vdf`) e a biblioteca carrega do cache local da Steam – sem chave de API.
3. **Teste:** clique em **Teste (2 min)**. Na sua lista de amigos da Steam deve aparecer «Jogando Spacewar» (AppID 480, o jogo de teste gratuito da Valve). Se sim, está tudo funcionando.
4. **Iniciar:** escolha ⏱ **Tempo de jogo** ou 🏆 **Conquistas** e clique em **▶ Iniciar**.

Você pode fechar a janela a qualquer momento. Os jogos em andamento param de forma limpa, e a próxima vez continua de onde parou.

> 👋 No primeiro início abre uma tela de boas-vindas: escolha ali idioma, janela, design e conta, veja a breve introdução ou pule. Ela fica em *Configurações → Tela de boas-vindas*.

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
