# FAQ e solução de problemas

## Perguntas

**Posso ser banido?**
Sim, isso pode acontecer. A seção 4 do [Acordo de Assinatura do Steam](https://store.steampowered.com/subscriber_agreement/) proíbe programas automatizados e cita o tempo de jogo simulado como exemplo. Por isso a Valve pode restringir ou encerrar uma conta, mesmo sem aviso. Alguns jogos também têm regras próprias. Use o programa somente com a **sua própria** conta e **nunca com jogos que têm proteção anti-cheat**: nesses, pode dar banimento. O desbloqueio de conquistas vem desativado de fábrica.

**O jogo precisa estar instalado?**
Não. Só *um* jogo instalado é útil, porque o `steam_api64.dll` dele é emprestado – e desde a 0.7.3 nem isso é necessário (`steamclient64.dll` da Steam).

**Posso jogar normalmente enquanto isso?**
Sim. Desde a 0.7.2 o idle pausa enquanto você joga. Amigos podem ver o jogo em idle como «jogando». Desde a 1.5.2 também quando você joga em outro dispositivo, por exemplo um Steam Deck.

**Posso usar várias contas Steam?**
Sim, desde a 1.5.9: *Configurações → Contas Steam* troca sem senha entre as contas que a Steam já lembra. Só uma conta fica conectada por vez, então só uma faz idle por vez.

**Por que 30 jogos e não mais?**
A Steam permite 32 ao mesmo tempo por conta. 30 deixa folga para você.

**O PC precisa ficar ligado?**
Sim, o tempo só conta enquanto o programa roda. Pare e continue quando quiser – o progresso é salvo.

**O programa Flutter para PC foi encerrado**
A última versão é a v2.2.8 e continua disponível em [uma página própria](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Uma cópia instalada continua funcionando, mas não recebe mais atualizações. As configurações e o progresso são compartilhados: instale o programa desta versão e continue. Os apps de celular ficam e vêm em cada versão.

**Para onde foi o programa quando o fechei?**
Com *Botão X da janela: continuar ao lado do relógio* ele continua o idle e fica como um pequeno ícone na área de notificação, no canto inferior direito da barra de tarefas (talvez atrás da seta ^). Clique para ver o resumo; o menu reabre a janela ou *Sair*. Altere em *Configurações → Extras*.

**Encontrei um bug / um problema de segurança.**
Bugs: escreva para nós, veja [Ajuda e contato](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/pt-BR/SUPPORT.md). Problemas de segurança: relate em particular, veja a [política de segurança](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/pt-BR/SECURITY.md).

**Posso perguntar o estado ao Claude, ChatGPT ou outra IA?**
Sim: *Configurações → Assistentes de IA (MCP)*, veja [Assistentes de IA](pt-BR-AI-Assistants).

**Quais idiomas o programa fala?**
O programa Python fala 17: inglês, alemão, francês, espanhol, italiano, português (Brasil), holandês, polonês, russo, ucraniano, turco, japonês, chinês (simplificado e tradicional), coreano, árabe e hindi (1.4.0). Com *Configurações → Idioma: Auto / System* ele segue o idioma de exibição do Windows e usa inglês se esse idioma faltar. Uma troca vale depois de reiniciar. **Mude de ideia quando quiser:** em “Configurações → Idiomas → Gerenciar idiomas” você baixa mais idiomas com um clique ou remove os que não precisa, sem novo Setup e sem administrador. Um idioma escolhido que falta é baixado sozinho; isso pode ser desligado. (3.6.0) **35 idiomas em vez de 17:** o programa agora também fala Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Os aplicativos para Android e iPhone e a extensão do navegador também, e cada idioma tem seu próprio README. (3.6.3) **Colocou, está lá:** ponha um arquivo de idioma em `languages` ou uma fonte em `fonts` e você poderá escolhê-los na próxima inicialização. Apague e eles somem. Nada mais precisa ser mudado. (3.6.5)

## Problemas

| Problema | Solução |
|---|---|
| Duas Atividades ao Vivo no iPhone, uma delas congelada | Abra o app uma vez e a antiga desaparece. (3.9.9) |
| Comprar cartas que faltam: preço desconhecido | O PC agora lê aos poucos os preços de todos os conjuntos que servem, com o celular aberto ou não. Ele pergunta devagar o bastante para a Steam, então uma lista longa leva algumas horas. Depois de reiniciar, continua de onde parou. (3.9.8) |
| A janela não pode ser movida depois que um monitor foi ligado | Ela volta sozinha depois de cerca de três segundos. Se não voltar: Esc e depois Windows + seta para a esquerda. (3.9.4) |
| A janela cobre a tela inteira | **Sair da tela cheia** – Voltar à janela: este botão, F11, Esc, clique duplo na barra de título ou arraste a barra de título. (3.7.7) |
| O teste não mostra nada na Steam | A Steam está aberta e logada? Mesmo usuário do Windows? Veja a aba 📜 Registro. |
| «Steam init failed» (código 3) | A Steam não está aberta, ou este jogo recusa (alguns jogos). Ele é pulado. |
| «Problema de DLL» (código 2) | `steamclient64.dll` da Steam não encontrado → confira a pasta da Steam nas configurações, ou coloque `steam_library` em `game` e instale algum jogo pequeno da Steam. |
| Só ~600 jogos em vez de todos | Atualize para 0.5.4+ (novos fragmentos appinfo da Steam). Adicione uma chave de API para precisão total. |
| Tempos de jogo altos demais | Só na exibição – corrigido na 0.7.9. O número da Steam está certo. |
| Free Packages: «rate limited» | Limite da Steam (≈30 a cada 90 min). O programa espera sozinho. |
| Free Packages: HTTP 403 | Pacote bloqueado para sua conta/região; é pulado. Se *todos* falharem: faça login de novo. |
| A janela de login fecha na hora | Atualização do Edge/Chrome; tente de novo ou use outro navegador. |
| A janela trava em *Procurar atualização* (Python, 1.2.5–1.4.3) | Corrigido na 1.4.4. Instale a 1.4.4 uma vez com o Setup do Windows da página de versões (não pela janela de atualização). |
| A verificação do perfil da Steam recomeça na minha biblioteca sem parar | Corrigido na 1.4.6: as respostas valem por pelo menos 7 dias. *Temas e configurações → Cache e catálogo da Steam* ③ mostra as duas etapas. |
| Número de conquistas alto demais durante uma execução (Python, até 2.1.7) | Corrigido na 2.1.8. Só a exibição estava errada, nada a mais foi desbloqueado. |
| O cache "Detalhes de apps" tem só algumas dezenas de entradas | Normal: só se enche quando necessário ao resgatar pacotes gratuitos, para apps que o catálogo da Steam não consegue responder. |
| O celular não conecta | Mesmo Wi-Fi? Firewall liberado? Controle ligado? Endereço certo (não 127.0.0.1)? Fora de casa: *Fora de casa: pela Cloudflare (sem VPN)* / Tailscale. |
| O navegador avisa sobre o certificado | Normal (certificado autoassinado). Continue uma vez. |
| Defender / SmartScreen / antivírus avisa ("Trojan", "Wacatac") | Alarme falso: o programa não tem assinatura de código e é empacotado com PyInstaller. Baixe só da página oficial de Releases e compare o SHA-256 mostrado. Depois *Permitir* na Segurança do Windows e informe em [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: «o app está danificado» | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Logs

Aba 📜 Registro → *Abrir arquivo de log*. Coloque o nível em *Tudo* (`debug_log_level: all`) para ver cada passo. Segredos são escondidos automaticamente, então você pode enviar trechos, veja [Ajuda e contato](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/pt-BR/SUPPORT.md).
