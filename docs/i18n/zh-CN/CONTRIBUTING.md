# 贡献指南

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · **简体中文** · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ 这是翻译版本，以英文版本为准。

感谢你愿意帮忙！欢迎每一份错误报告、想法、翻译和拉取请求。

## 报告错误或请求功能
1. 先搜索[已有的 issue](https://github.com/Rheinwolf/steam-idle-automation/issues)。
2. 用 **Bug report** 或 **Feature request** 表单新建 issue。
3. 说明程序（Python/Tkinter、Flutter/Dart 或手机应用）、版本和你的系统。
4. 如果可以，请附上 `文档/Steam Idle Automation` 中的 `steam_idle.log` – **先删除 API 密钥、Cookie 和密码。**

安全问题绝不要发在公开 issue 中：见 [SECURITY.md](SECURITY.md)。

## 提交修改
1. Fork 仓库并从 `main` 创建分支。
2. 保持两个桌面程序一致：`src/steam_idle/` 中的功能通常在 `flutter_preview/lib/` 中也需要。
3. 运行测试：
   - Python：`python -m unittest discover -s tests`（新测试写成 `unittest.TestCase`）。
   - Flutter：`cd flutter_preview && flutter test`。
   - 手机应用：`cd mobile && flutter test`。
4. 在 `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md` 中添加条目。
5. 打开拉取请求并填写模板。

## 项目规则
- **语言：** 代码、注释和文档使用英语。文本和文档另有 16 种翻译（`docs/i18n/<语言>/`）；请更新它们，或在拉取请求中注明仍需翻译。
- **版本号：** 所有程序共用一个版本号，不使用两位数的部分（3.2.9 之后是 3.3.0）。小修复只增加最后一位。
- **只限自己的账号：** 不做用于他人账号、多人游戏作弊或绕过反作弊的功能。
- **成就默认保持关闭。**
- **仓库中不放任何机密：** 绝不提交密钥、Cookie、密码或签名文件。

## 行为准则
参与即表示你同意[行为准则](CODE_OF_CONDUCT.md)。
