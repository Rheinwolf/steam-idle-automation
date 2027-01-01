# Linha de comando e modo servidor ⌨️

Inicie, pare e acompanhe tudo com comandos de texto, ou deixe o programa a correr sem janela, por exemplo num servidor doméstico. O Steam precisa de estar aberto e ligado lá. Só este computador e a sua conta de utilizador podem usar isso.

Pense na janela como o painel de um carro. A linha de comando é a chave com controlo, e o modo servidor é o mesmo motor sem painel.

> Só o programa Python (desde 1.5.5), Windows, macOS e Linux. Usa as mesmas definições e o mesmo progresso da janela.

## Onde está o comando?

*Definições → Linha de comando e modo servidor* mostra a linha exata para o seu computador. Em geral:

| | Comando |
|---|---|
| Windows (na pasta do programa) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (a partir do código-fonte) | `python -m steam_idle.cli status` |

## Comandos

| Comando | O que faz |
|---|---|
| `steam-idle status` | mostra o que está a correr, em que ponto está e quando termina |
| `steam-idle start playtime` | inicia o tempo de jogo |
| `steam-idle start achievements --yes` | inicia o desbloqueio de proezas, só com `--yes` |
| `steam-idle stop` | para uma função ou tudo |
| `steam-idle game 220` | inicia um único jogo, ou para-o se estiver a correr |
| `steam-idle slots 10` | 10 jogos ao mesmo tempo |
| `steam-idle list` | lista os jogos; também `running`, `open`, `done`, `checked` |
| `steam-idle log` | mostra as últimas linhas do registo |
| `steam-idle remote on` | liga o controlo pelo telemóvel, mostra endereço, código e Código QR |
| `steam-idle relay show` | controlo fora de casa: também `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | Código QR que emparelha um telemóvel de qualquer lugar (`--no-qr`: só o link) |
| `steam-idle notify-test` | mensagem de teste para Discord, Telegram, Home Assistant ou o seu próprio endereço (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | lista os telemóveis emparelhados; também `role`, `rename` e `remove` para um só |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | lista as definições ou altera uma |
| `steam-idle check` | verifica Steam, início de sessão e pasta de dados |
| `steam-idle quit` | encerra o modo servidor e fecha os jogos dele corretamente |

`--json` dá a resposta para scripts, `--help` explica cada comando.

## Códigos de saída para scripts

| Código | Significado |
|---|---|
| 0 | concluído |
| 1 | recusado, ou ocorreu um erro |
| 2 | comando errado |
| 3 | nem a janela nem o modo servidor está a correr |
| 4 | o Steam não está aberto ou ninguém iniciou sessão |
| 5 | o programa já está a correr |

## Modo servidor: sem nenhuma janela

O Steam precisa de estar aberto e ligado neste computador. Depois:

```bash
steam-idle serve playtime
```

Todo o resto vem das definições; `steam-idle serve --help` lista as opções para uma única execução. Se o Steam fechar ou sair da conta, o servidor pausa e depois continua sozinho. *Ctrl+C* ou `steam-idle quit` encerra corretamente.

`steam-idle serve playtime --playlist "Name"` inicia uma playlist pelo nome. `paid` usa só jogos pagos e `library` a biblioteca inteira. (2.0.8) `free` obtém só jogos gratuitos, `free-first` e `paid-first` um tipo após o outro. `touch` corre cada jogo por alguns minutos. (3.0.3)

Início automático no Linux: guarde isto como `~/.config/systemd/user/steam-idle.service` e execute `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. Transfira [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) e inicie com `docker compose up -d`.
2. `docker compose logs` mostra a palavra-passe da janela do navegador.
3. Abra `http://localhost:6080/vnc.html`, aceite a instalação do Steam e inicie sessão por si, com “Lembrar-me”. O programa nunca faz esses passos por si e nunca vê a sua palavra-passe.
4. A partir daí funciona sozinho. Veja com `docker compose exec steam-idle steam-idle status`.
5. Atualizar: `docker compose pull && docker compose up -d`. Steam, início de sessão e progresso ficam no volume.

## O que não funciona

- **Não testado com uma conta real:** início, janela do Steam, página de início de sessão e encerramento correto foram testados no contentor. Iniciar sessão e acumular tempo lá não, porque a máquina de testes dos programadores não tem conta Steam.
- Sem o Steam nada funciona: precisa de estar aberto e ligado, também num servidor. Às vezes o Steam pede um novo início de sessão; então repita o passo 3.
- Free Packages e cartas colecionáveis precisam da janela, porque usam um início de sessão no navegador.
- A imagem precisa de um processador x86-64. Num Raspberry Pi ela não corre.
- O Steam cria a própria sandbox, por isso o contentor precisa de `seccomp=unconfined` (no Ubuntu 24.04 também `apparmor=unconfined`). As paredes do contentor ficam um pouco mais finas.

## Segurança

- Só este computador e a sua conta de utilizador podem usar a linha de comando.
- Desbloquear proezas exige `--yes` todas as vezes e pode ser totalmente proibido nas definições.
- Nunca abra a porta 6080 para a internet: quem entrar estará diante da sua conta Steam. De outro computador, use `ssh -L 6080:localhost:6080 user@server`.
- Chaves e palavras-passe nunca são mostradas. Escreva-as com `steam-idle config set KEY --stdin`, assim não ficam no histórico de comandos.
