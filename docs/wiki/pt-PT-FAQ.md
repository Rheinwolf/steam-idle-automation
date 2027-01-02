# FAQ e solução de problemas

## Perguntas

**Posso ser banido?**
Sim, isso pode acontecer. A secção 4 do [Acordo de Subscrição do Steam](https://store.steampowered.com/subscriber_agreement/) proíbe programas automatizados e dá o tempo de jogo simulado como exemplo. Por isso, a Valve pode restringir ou encerrar uma conta, mesmo sem aviso. Alguns jogos têm ainda regras próprias. Use o programa apenas com **a sua própria** conta e **nunca com jogos que têm proteção anti-cheat**: nesses, pode ser banido. O desbloqueio de proezas vem desativado de fábrica.

**O jogo precisa de estar instalado?**
Não. Só *um* jogo instalado é útil, porque o `steam_api64.dll` dele é emprestado – e desde a 0.7.3 nem isso é necessário (`steamclient64.dll` do Steam).

**Posso jogar normalmente enquanto isso?**
Sim. Desde a 0.7.2 o idle pausa enquanto joga. Amigos podem ver o jogo em idle como «a jogar». Desde a 1.5.2 também quando joga noutro dispositivo, por exemplo uma Steam Deck.

**Posso usar várias contas Steam?**
Sim, desde a 1.5.9: *Definições → Contas Steam* troca sem palavra-passe entre as contas que o Steam já lembra. Só uma conta fica ligada de cada vez, por isso só uma faz idle de cada vez.

**Por que 30 jogos e não mais?**
O Steam permite 32 ao mesmo tempo por conta. 30 deixa folga para si.

**O PC precisa de ficar ligado?**
Sim, o tempo só conta enquanto o programa corre. Pare e continue quando quiser – o progresso é guardado.

**O programa Flutter para PC foi encerrado**
A última versão é a v2.2.8 e continua disponível em [uma página própria](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Uma cópia instalada continua a funcionar, mas já não recebe atualizações. As definições e o progresso são partilhados: instale o programa desta versão e continue. As apps de telemóvel ficam e vêm em cada versão.

**Para onde foi o programa quando o fechei?**
Com *Botão X da janela: continuar ao lado do relógio* ele continua o idle e fica como um pequeno ícone na área de notificação, no canto inferior direito da barra de tarefas (talvez atrás da seta ^). Clique para ver o resumo; o menu reabre a janela ou *Sair*. Altere em *Definições → Extras*.

**Encontrei um erro / um problema de segurança.**
Bugs: escreva-nos, veja [Ajuda e contacto](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/pt-PT/SUPPORT.md). Problemas de segurança: relate em particular, veja a [política de segurança](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/pt-PT/SECURITY.md).

**Posso perguntar o estado ao Claude, ChatGPT ou outra IA?**
Sim: *Definições → Assistentes de IA (MCP)*, veja [Assistentes de IA](pt-PT-AI-Assistants).

**Quais idiomas o programa fala?**
O programa Python fala 17: inglês, alemão, francês, espanhol, italiano, português (Brasil), neerlandês, polaco, russo, ucraniano, turco, japonês, chinês (simplificado e tradicional), coreano, árabe e hindi (1.4.0). Com *Definições → Idioma: Auto / System* ele segue o idioma de apresentação do Windows e usa inglês se esse idioma faltar. Uma troca vale depois de reiniciar. **Mude de ideias quando quiser:** em “Definições → Idiomas → Gerir idiomas” transfere mais idiomas com um clique ou remove os que não precisa, sem novo Setup e sem administrador. Um idioma escolhido que falta é transferido sozinho; isso pode ser desligado. (3.6.0) **35 idiomas em vez de 17:** o programa agora também fala Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. As aplicações para Android e iPhone e a extensão do navegador também, e cada idioma tem o seu próprio README. (3.6.3) **Colocou, está lá:** ponha um ficheiro de idioma em `languages` ou uma fonte em `fonts` e poderá escolhê-los no próximo arranque. Apague e eles desaparecem. Nada mais precisa de ser mudado. (3.6.5)

## Problemas

| Problema | Solução |
|---|---|
| Duas Atividades em direto no iPhone, uma delas parada | Abra a app uma vez e a antiga desaparece. (3.9.9) |
| Comprar cartas que faltam: preço desconhecido | O PC lê agora pouco a pouco os preços de todos os conjuntos adequados, com o telemóvel aberto ou não. Pergunta devagar o suficiente para a Steam, por isso uma lista longa demora algumas horas. Depois de reiniciar, continua onde parou. (3.9.8) |
| Não é possível mover a janela depois de ligar um monitor | Ela volta sozinha após cerca de três segundos. Se não voltar: Esc e depois Windows + seta para a esquerda. (3.9.4) |
| A janela cobre o ecrã inteiro | **Sair do ecrã inteiro** – Voltar à janela: este botão, F11, Esc, clique duplo na barra de título ou arraste a barra de título. (3.7.7) |
| O teste não mostra nada no Steam | O Steam está aberto e com sessão iniciada? Mesmo utilizador do Windows? Veja o separador 📜 Registo. |
| «Steam init failed» (código 3) | O Steam não está aberto, ou este jogo recusa (alguns jogos). É saltado. |
| «Problema de DLL» (código 2) | `steamclient64.dll` do Steam não encontrado → verifique a pasta do Steam nas definições, ou coloque `steam_library` em `game` e instale algum jogo pequeno do Steam. |
| Só ~600 jogos em vez de todos | Atualize para 0.5.4+ (novos fragmentos appinfo do Steam). Adicione uma chave de API para precisão total. |
| Tempos de jogo demasiado altos | Só na apresentação – corrigido na 0.7.9. O número do Steam está certo. |
| Free Packages: «rate limited» | Limite do Steam (≈30 a cada 90 min). O programa espera sozinho. |
| Free Packages: HTTP 403 | Pacote bloqueado para a sua conta/região; é saltado. Se *todos* falharem: faça início de sessão de novo. |
| A janela de início de sessão fecha de imediato | Atualização do Edge/Chrome; tente de novo ou use outro navegador. |
| A janela bloqueia em *Procurar atualização* (Python, 1.2.5–1.4.3) | Corrigido na 1.4.4. Instale a 1.4.4 uma vez com o Setup do Windows da página de versões (não pela janela de atualização). |
| A verificação do perfil do Steam recomeça na minha biblioteca sem parar | Corrigido na 1.4.6: as respostas valem por pelo menos 7 dias. *Temas e definições → Cache e catálogo do Steam* ③ mostra as duas etapas. |
| Número de proezas demasiado alto durante uma execução (Python, até 2.1.7) | Corrigido na 2.1.8. Só a apresentação estava errada, nada a mais foi desbloqueado. |
| A cache "Detalhes de apps" tem só algumas dezenas de entradas | Normal: só se enche quando necessário ao resgatar pacotes gratuitos, para apps que o catálogo do Steam não consegue responder. |
| O telemóvel não liga | Mesmo Wi-Fi? Firewall libertado? Controlo ligado? Endereço certo (não 127.0.0.1)? Fora de casa: *Fora de casa: pela Cloudflare (sem VPN)* / Tailscale. |
| O navegador avisa sobre o certificado | Normal (certificado autoassinado). Continue uma vez. |
| Defender / SmartScreen / antivírus avisa ("Trojan", "Wacatac") | Alarme falso: o programa não tem assinatura de código e é empacotado com PyInstaller. Transfira só da página oficial de Releases e compare o SHA-256 mostrado. Depois *Permitir* na Segurança do Windows e indique em [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: «a app está danificada» | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Registos

Separador 📜 Registo → *Abrir ficheiro de registo*. Coloque o nível em *Tudo* (`debug_log_level: all`) para ver cada passo. Segredos são escondidos automaticamente, por isso pode enviar trechos, veja [Ajuda e contacto](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/pt-PT/SUPPORT.md).
