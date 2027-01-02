# Como contribuir

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · **Português (BR)** · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Esta é uma tradução. A versão em inglês é a que prevalece.

Obrigado por querer ajudar! Todo relato de bug, ideia e tradução é bem-vindo.

## Relatar um bug ou pedir um recurso
1. Preencha o formulário: [Relatar um bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) ou [Sugerir uma ideia](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Não tem conta no GitHub? Escreva para [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Informe o programa (Python ou app de celular), a versão e o seu sistema.
3. Anexe, se puder, o `steam_idle.log` de `Documentos/Steam Idle Automation` – **remova antes chaves de API, cookies e senhas.**

Problemas de segurança nunca vão em uma mensagem comum nem em uma publicação pública: veja [SECURITY.md](SECURITY.md).

## Fazer uma alteração
Neste repositório só o mantenedor pode abrir pull requests, porque cada número de pull request é um número de versão. Mesmo assim, você pode alterar o código na sua própria cópia e mostrá-lo:
1. Faça um fork do repositório e crie um branch a partir de `main`.
2. Rode os testes:
   - Python: `python -m unittest discover -s tests` (testes novos como `unittest.TestCase`).
   - App de celular: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Publique o link do seu branch: [Iniciar uma discussão](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Regras do projeto
- **Idioma:** código, comentários e documentação em inglês. Textos e documentação também existem em 40 traduções (`docs/i18n/<idioma>/`); atualize-as ou diga na sua publicação que ainda faltam.
- **Números de versão:** cada mudança em `main` é uma versão e o número é a contagem: a 306ª é 3.0.6, a 1648ª é 16.4.8. O pull request tem o mesmo número, então o mantenedor só o abre quando for o próximo.
- **Somente a sua própria conta:** nada de recursos para contas de outras pessoas, trapaça no multijogador ou para burlar anti-cheat.
- **As conquistas continuam desativadas por padrão.**
- **Nenhum segredo no repositório:** nunca faça commit de chaves, cookies, senhas ou arquivos de assinatura.

## Código de conduta
Ao participar, você aceita o [Código de conduta](CODE_OF_CONDUCT.md).
