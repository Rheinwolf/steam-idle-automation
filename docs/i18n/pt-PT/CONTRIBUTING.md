# Como contribuir

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · **Português (Portugal)** · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Esta é uma tradução. A versão em inglês é a que prevalece.

Obrigado por querer ajudar! Cada comunicação de erro, ideia e tradução é bem-vinda.

## Comunicar um erro ou pedir uma função
1. Preencha o formulário: [Comunicar um erro](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) ou [Sugerir uma ideia](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Não tem conta no GitHub? Escreva para [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Indique o programa (Python ou app de telemóvel), a versão e o seu sistema.
3. Anexe, se puder, o `steam_idle.log` de `Documentos/Steam Idle Automation` – **remova antes chaves de API, cookies e palavras-passe.**

Problemas de segurança nunca vão numa mensagem comum nem numa publicação pública: veja [SECURITY.md](SECURITY.md).

## Fazer uma alteração
Neste repositório só o responsável pode abrir pull requests, porque cada número de pull request é um número de versão. Mesmo assim, pode alterar o código na sua própria cópia e mostrá-lo:
1. Faça um fork do repositório e crie um branch a partir de `main`.
2. Corra os testes:
   - Python: `python -m unittest discover -s tests` (testes novos como `unittest.TestCase`).
   - App de telemóvel: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Publique o link do seu branch: [Iniciar uma discussão](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Regras do projeto
- **Idioma:** código, comentários e documentação em inglês. Textos e documentação também existem em 40 traduções (`docs/i18n/<idioma>/`); atualize-as ou diga na sua publicação que ainda faltam.
- **Números de versão:** cada mudança em `main` é uma versão e o número é a contagem: a 306ª é 3.0.6, a 1648ª é 16.4.8. O pull request tem o mesmo número, por isso o responsável só o abre quando for o próximo.
- **Só a sua própria conta:** nada de recursos para contas de outras pessoas, batota no multijogador ou para burlar anti-cheat.
- **As proezas continuam desativadas por predefinição.**
- **Nenhum segredo no repositório:** nunca faça commit de chaves, cookies, palavras-passe ou ficheiros de assinatura.

## Código de conduta
Ao participar, aceita o [Código de conduta](CODE_OF_CONDUCT.md).
