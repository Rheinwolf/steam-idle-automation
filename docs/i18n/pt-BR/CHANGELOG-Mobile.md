# Registro de alterações – Steam Idle Remote (app de celular, Android + iPhone)

> 🌍 [English](../../../CHANGELOG-Mobile.md) · Português (BR)

O app de celular tem o mesmo número de versão dos programas do PC e é recompilado a cada release. Se uma versão não aparece aqui, ela não traz mudanças no app.

## [3.0.8] – 2026-12-19

### Novo – O app de celular para Android e iPhone
- **Um app para os dois celulares:** escrito em Flutter (`mobile/`), para que Android e iPhone tenham sempre as mesmas funções e a mesma versão. Reaproveita código do programa Flutter de desktop (regras do código de pareamento, versão da API, regras de busca).
- **Pareamento:** leia o código QR de *Configurações → Controle pelo celular* ou digite o link / endereço e o código. Vários PCs funcionam; endereço, porta e código ficam no cofre do celular (Android Keystore / Chaves do iPhone).
- **Tudo o que o controle web faz:** visão geral com progresso e tempo restante, iniciar/parar Tempo de jogo, Conquistas (com confirmação) e Pacotes grátis, recarregar a biblioteca, as listas com filtros e busca (as mesmas regras das tabelas do PC: `>20`, `!demo`, `a | b`, `5..10`), iniciar/parar jogos com um toque, jogos ao mesmo tempo, o log. Os botões só aparecem para o que o PC oferece.
- **Notificações:** consulta cada PC mais ou menos a cada 15 minutos em segundo plano e avisa execuções concluídas ou paradas, jogos que atingiram a meta e novos pacotes grátis.
- **17 idiomas**, o visual escuro do Steam dos programas do PC.
- **Downloads em cada release:** `…-Android.apk` (assinado com a chave do projeto, atualizações instalam por cima) e `…-iOS-unsigned.ipa` (instale com o Sideloadly e seu Apple ID).
- **Testes:** 18 testes, 3 deles contra o servidor remoto Python real (`mobile/tool/fake_pc.py`); eles encontraram e corrigiram um `Content-Length` ausente nos comandos.
