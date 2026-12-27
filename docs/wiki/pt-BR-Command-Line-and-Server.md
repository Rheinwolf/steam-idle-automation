# Linha de comando e modo servidor ⌨️

Inicie, pare e acompanhe tudo com comandos de texto, ou deixe o programa rodando sem janela, por exemplo num servidor doméstico. O Steam precisa estar aberto e conectado lá. Só este computador e a sua conta de usuário podem usar isso.

Pense na janela como o painel de um carro. A linha de comando é a chave com controle, e o modo servidor é o mesmo motor sem painel.

> Só o programa Python (desde 1.5.5), Windows, macOS e Linux. Usa as mesmas configurações e o mesmo progresso da janela.

## Onde está o comando?

*Configurações → Linha de comando e modo servidor* mostra a linha exata para o seu computador. Em geral:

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
| `steam-idle status` | mostra o que está rodando, em que ponto está e quando termina |
| `steam-idle start playtime` | inicia o tempo de jogo |
| `steam-idle start achievements --yes` | inicia o desbloqueio de conquistas, só com `--yes` |
| `steam-idle stop` | para uma função ou tudo |
| `steam-idle game 220` | inicia um único jogo, ou o para se estiver rodando |
| `steam-idle slots 10` | 10 jogos ao mesmo tempo |
| `steam-idle list` | lista os jogos; também `running`, `open`, `done`, `checked` |
| `steam-idle log` | mostra as últimas linhas do registro |
| `steam-idle remote on` | liga o controle pelo celular, mostra endereço, código e QR code |
| `steam-idle relay show` | controle fora de casa: também `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR code que pareia um celular de qualquer lugar (`--no-qr`: só o link) |
| `steam-idle notify-test` | mensagem de teste para Discord, Telegram, Home Assistant ou seu próprio endereço (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | lista os celulares pareados; também `role`, `rename` e `remove` para um só |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | lista as configurações ou altera uma |
| `steam-idle check` | verifica Steam, login e pasta de dados |
| `steam-idle quit` | encerra o modo servidor e fecha os jogos dele corretamente |

`--json` dá a resposta para scripts, `--help` explica cada comando.

## Códigos de saída para scripts

| Código | Significado |
|---|---|
| 0 | feito |
| 1 | recusado, ou ocorreu um erro |
| 2 | comando errado |
| 3 | nem a janela nem o modo servidor está rodando |
| 4 | a Steam não está aberta ou ninguém fez login |
| 5 | o programa já está rodando |

## Modo servidor: sem nenhuma janela

A Steam precisa estar aberta e conectada neste computador. Depois:

```bash
steam-idle serve playtime
```

Todo o resto vem das configurações; `steam-idle serve --help` lista as opções para uma única execução. Se a Steam fechar ou sair da conta, o servidor pausa e depois continua sozinho. *Ctrl+C* ou `steam-idle quit` encerra corretamente.

`steam-idle serve playtime --playlist "Name"` inicia uma playlist pelo nome. `paid` usa só jogos pagos e `library` a biblioteca inteira. (2.0.8) `free` pega só jogos gratuitos, `free-first` e `paid-first` um tipo após o outro. `touch` roda cada jogo por alguns minutos. (3.0.3)

Início automático no Linux: salve isto como `~/.config/systemd/user/steam-idle.service` e execute `systemctl --user enable --now steam-idle`.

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

1. Baixe [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) e inicie com `docker compose up -d`.
2. `docker compose logs` mostra a senha da janela do navegador.
3. Abra `http://localhost:6080/vnc.html`, aceite a instalação da Steam e faça login você mesmo, com “Lembrar-me”. O programa nunca faz esses passos por você e nunca vê a sua senha.
4. A partir daí funciona sozinho. Veja com `docker compose exec steam-idle steam-idle status`.
5. Atualizar: `docker compose pull && docker compose up -d`. Steam, login e progresso ficam no volume.

## O que não funciona

- **Não testado com uma conta real:** início, janela da Steam, página de login e encerramento correto foram testados no contêiner. Fazer login e acumular tempo lá não, porque a máquina de testes dos desenvolvedores não tem conta Steam.
- Sem a Steam nada funciona: ela precisa estar aberta e conectada, também em um servidor. Às vezes a Steam pede um novo login; então repita o passo 3.
- Free Packages e cartas colecionáveis precisam da janela, porque usam um login no navegador.
- A imagem precisa de um processador x86-64. Em um Raspberry Pi ela não roda.
- A Steam cria a própria sandbox, por isso o contêiner precisa de `seccomp=unconfined` (no Ubuntu 24.04 também `apparmor=unconfined`). As paredes do contêiner ficam um pouco mais finas.

## Segurança

- Só este computador e a sua conta de usuário podem usar a linha de comando.
- Desbloquear conquistas exige `--yes` toda vez e pode ser totalmente proibido nas configurações.
- Nunca abra a porta 6080 para a internet: quem entrar estará diante da sua conta Steam. De outro computador, use `ssh -L 6080:localhost:6080 user@server`.
- Chaves e senhas nunca são mostradas. Digite-as com `steam-idle config set KEY --stdin`, assim não ficam no histórico de comandos.
