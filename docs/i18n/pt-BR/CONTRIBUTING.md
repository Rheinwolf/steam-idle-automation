# Como contribuir

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · **Português (BR)** · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Esta é uma tradução. A versão em inglês é a que prevalece.

Obrigado por querer ajudar! Todo relato de bug, ideia, tradução e pull request é bem-vindo.

## Relatar um bug ou pedir um recurso
1. Procure primeiro nas [issues existentes](https://github.com/Rheinwolf/steam-idle-automation/issues).
2. Abra uma nova issue com o formulário **Bug report** ou **Feature request**.
3. Informe o programa (Python/Tkinter, Flutter/Dart ou app de celular), a versão e o seu sistema.
4. Anexe, se puder, o `steam_idle.log` de `Documentos/Steam Idle Automation` – **remova antes chaves de API, cookies e senhas.**

Problemas de segurança nunca vão em uma issue pública: veja [SECURITY.md](SECURITY.md).

## Fazer uma alteração
1. Faça um fork do repositório e crie um branch a partir de `main`.
2. Mantenha os dois programas de desktop iguais: um recurso em `src/steam_idle/` geralmente precisa do mesmo em `flutter_preview/lib/`.
3. Rode os testes:
   - Python: `python -m unittest discover -s tests` (testes novos como `unittest.TestCase`).
   - Flutter: `cd flutter_preview && flutter test`.
   - App de celular: `cd mobile && flutter test`.
4. Adicione uma entrada em `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md`.
5. Abra um pull request e preencha o modelo.

## Regras do projeto
- **Idioma:** código, comentários e documentação em inglês. Textos e documentação também existem em 16 traduções (`docs/i18n/<idioma>/`); atualize-as ou diga no pull request que ainda faltam.
- **Números de versão:** um único número para todos os programas, sem partes com dois dígitos (depois de 3.2.9 vem 3.3.0). Correções pequenas aumentam só a última parte.
- **Somente a sua própria conta:** nada de recursos para contas de outras pessoas, trapaça no multijogador ou para burlar anti-cheat.
- **As conquistas continuam desativadas por padrão.**
- **Nenhum segredo no repositório:** nunca faça commit de chaves, cookies, senhas ou arquivos de assinatura.

## Código de conduta
Ao participar, você aceita o [Código de conduta](CODE_OF_CONDUCT.md).
