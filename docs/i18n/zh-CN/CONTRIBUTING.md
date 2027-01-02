# 贡献指南

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · **简体中文** · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ 这是翻译版本，以英文版本为准。

感谢你愿意帮忙！欢迎每一份错误报告、想法和翻译。

## 报告错误或请求功能
1. 请填写表单：[报告错误](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml)或[提出想法](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml)。没有 GitHub 账号？请写信至 [support@rheinwolf.net](mailto:support@rheinwolf.net)。
2. 说明程序（Python 或手机应用）、版本和你的系统。
3. 如果可以，请附上 `文档/Steam Idle Automation` 中的 `steam_idle.log` – **先删除 API 密钥、Cookie 和密码。**

安全问题绝不要写在普通消息或公开的帖子 中：见 [SECURITY.md](SECURITY.md)。

## 提交修改
在这个仓库中，只有维护者可以打开拉取请求，因为每个拉取请求的编号就是一个版本号。你仍然可以在自己的副本中修改代码并展示出来：
1. Fork 仓库并从 `main` 创建分支。
2. 运行测试：
   - Python：`python -m unittest discover -s tests`（新测试写成 `unittest.TestCase`）。
   - 手机应用：`cd mobile/android-native && ./gradlew :app:testDebugUnitTest`。
3. 发布你的分支链接：[发起讨论](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general)。

## 项目规则
- **语言：** 代码、注释和文档使用英语。文本和文档另有 40 种翻译（`docs/i18n/<语言>/`）；请更新它们，或在帖子中注明仍需翻译。
- **版本号：** `main` 上的每次更改就是一个版本，编号就是它的序号：第 306 个是 3.0.6，第 1648 个是 16.4.8。Pull request 使用相同的编号，所以维护者会在轮到它时才打开。
- **只限自己的账号：** 不做用于他人账号、多人游戏作弊或绕过反作弊的功能。
- **成就默认保持关闭。**
- **仓库中不放任何机密：** 绝不提交密钥、Cookie、密码或签名文件。

## 行为准则
参与即表示你同意[行为准则](CODE_OF_CONDUCT.md)。
