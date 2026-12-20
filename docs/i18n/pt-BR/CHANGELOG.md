# Registro de alterações

> 🌍 [English](../../../CHANGELOG.md) · Português (BR)

Mudanças que afetam os dois programas são listadas aqui **uma única vez**, as mais novas primeiro. Os dois registros dos programas listam só o que mudou naquele programa.

O Steam Idle Automation é formado por dois programas independentes, cada um com seu próprio registro:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.4] – 2026-12-20

### Alterado – Um registro de mudanças comum
- Mudanças que afetam os dois programas agora são escritas **uma única vez** em `CHANGELOG.md` e no topo das notas da versão (*Novidades nos dois programas*). Os registros do Python e do Flutter listam só mudanças próprias e, se não houver, *Sem mudanças próprias*.

## [3.6.3] – 2026-12-20

### Adicionado – O catálogo indexa toda a Steam, com uma janela de estatísticas
- **Cada app, cada tipo:** o catálogo da Steam agora lista jogos, demos, DLC, mods, softwares, trilhas sonoras, vídeos e hardware e guarda os dados da loja de cada um – tipo, grátis ou não, preço, desconto, pacote, jogo base, demo, conquistas e cartas colecionáveis (`IStoreBrowseService/GetItems`, sem chave, 200 apps por pedido). Dados com mais de um dia são buscados de novo; demos encontradas na página de um jogo entram no catálogo.
- **Conquistas:** o número de conquistas e a verificação do perfil Steam só são pedidos para apps que realmente têm conquistas, então a passada completa fica bem mais curta.
- **Free Packages** lê primeiro do catálogo o jogo base e a verificação pago/grátis e adiciona à lista candidatos grátis do catálogo que você ainda não tem (0 € com pacote, free to play).
- **Estatísticas do catálogo …:** uma nova janela mostra quantos apps de cada tipo a Steam tem, quantos estão grátis agora, free to play, dados de graça (100 % de desconto) ou em promoção, quantos têm conquistas e cartas, quantos são seus e até onde foi a verificação do perfil.
- **Potencial de conquistas:** a aba Conquistas mostra também quantas conquistas você teria com todos os free packages resgatados e cada conquista desbloqueada (*Potencial …*: suas conquistas, os free packages que você ainda não tem, as conquistas deles, o total, o que falta e os free packages com mais conquistas). Apps que você já tem contam só uma vez.
- **Testes:** +6 Python (`tests/test_catalog.py`, `tests/test_ach_potential.py`), +2 Flutter (`test/catalog_test.dart`, `test/ach_potential_test.dart`)
