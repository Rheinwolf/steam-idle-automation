# Controle pelo celular 📱

Controle o programa do PC pelo celular – sem nuvem, sem conta. O celular fala direto com o seu PC.

## Duas formas

| | Página no navegador | App de celular |
|---|---|---|
| Instalação | nada – abrir a página, *Adicionar à tela inicial* | `.apk` Android / `.ipa` iPhone da versão |
| Vários PCs | não | sim |
| Notificações em segundo plano | limitadas | sim |

## Ligar (PC)

*Configurações → Controle pelo celular → Ligar.* Aparecem um **QR code**, um **código de pareamento de 8 caracteres** e os endereços do PC. Na primeira vez no Windows: permita a pergunta do firewall.

## Parear (celular)

- **Navegador:** escaneie o QR com a câmera (mesmo Wi-Fi).
- **App:** *Adicionar PC → Escanear QR*.

## Instalar o app

- **Android:** baixe `SteamIdleAutomation-vX.Y.Z-Android.apk`, abra e permita uma vez *Instalar apps desconhecidos*. Atualizações instalam por cima.
- **iPhone:** baixe `…-iOS-unsigned.ipa` e instale com o [Sideloadly](https://sideloadly.io/) e seu Apple ID gratuito. A Apple deixa esses apps rodarem 7 dias; o Sideloadly os renova enquanto roda no PC.

## O que dá para fazer

Visão geral com progresso e tempo restante; iniciar/parar Tempo de jogo, Conquistas e Free Packages; listas com busca; iniciar um jogo só; mudar quantos jogos ao mesmo tempo; ler o log; receber notificações (alvo atingido, pacotes adicionados, rodada concluída). Conquistas só começam após confirmação no celular.

**Alarme offline:** se um PC ficar inacessível por 30 minutos (15–240, ajustável por PC), o celular avisa uma vez, e de novo quando ele voltar.

## Segurança

- **Desligado por padrão.**
- Cada pedido exige o código; 10 códigos errados bloqueiam o endereço por um minuto. *Novo código* desconecta todos os celulares.
- **Criptografado (3.2.1):** HTTPS com um certificado que o próprio PC cria. O QR traz a impressão digital, então o app só aceita o *seu* PC (pinning) – ninguém no mesmo Wi-Fi consegue escutar. Desde a 3.2.6 o certificado é criado com a biblioteca comprovada `cryptography`/OpenSSL.
- **Novo certificado:** nunca / a cada início (padrão) / a cada X dias ou semanas. Celulares pareados o assumem sozinhos.
- O navegador avisa uma vez por certificado (autoassinado) – é esperado.

## Fora de casa

Instale o [Tailscale](https://tailscale.com/) no PC e no celular e use o endereço marcado *Tailscale* (100.x.x.x). Não abra portas no roteador.

Desenvolvedores: a API está descrita em [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).
