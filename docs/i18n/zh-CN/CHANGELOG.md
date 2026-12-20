# 更新日志

> 🌍 [English](../../../CHANGELOG.md) · 简体中文

同时涉及两个程序的更改只在这里列出**一次**，最新的在前。下面两个程序的更新日志只列出该程序独有的更改。

Steam Idle Automation 由两个独立程序组成，每个程序都有自己的更新日志：

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.4] – 2026-12-20

### 更改 – 一份共同的更新日志
- 同时涉及两个程序的更改现在只在 `CHANGELOG.md` 和发布说明顶部（*两个程序的新内容*）写**一次**。Python 和 Flutter 的更新日志只列出各自的更改，没有时写 *没有单独的更改*。

## [3.6.3] – 2026-12-20

### 新增 – 目录收录 Steam 上的一切，附统计窗口
- **每个应用、每种类型：** Steam 目录现在列出游戏、试玩版、DLC、模组、软件、原声音乐、视频和硬件，并为每一项保存商店信息——类型、是否免费、价格、折扣、礼包、本体游戏、试玩版、成就和集换式卡牌（`IStoreBrowseService/GetItems`，无需密钥，每次请求 200 个应用）。超过一天的信息会重新获取；在游戏页面上发现的试玩版也会加入目录。
- **成就：** 只对真正有成就的应用查询成就数量和 Steam 个人资料检查，因此完整一轮会短得多。
- **Free Packages** 先从目录读取本体游戏和付费/免费判断，并把目录中你尚未拥有的免费候选（带礼包的 0 €、免费开玩）加入列表。
- **目录统计 …：** 新窗口显示 Steam 上每种类型各有多少应用，目前有多少免费、免费开玩、赠送（100 % 折扣）或打折，多少有成就和卡牌，其中你拥有多少，以及个人资料检查进行到哪里。
- **成就潜力：** 成就标签页现在还会显示：如果领取所有 free package 并解锁其中每个成就，你一共能有多少成就（*潜力 …*：你的成就、尚未拥有的 free package、它们的成就、总数、尚未解锁的数量以及成就最多的 free package）。已拥有的应用只计算一次。
- **测试：** Python +6（`tests/test_catalog.py`、`tests/test_ach_potential.py`），Flutter +2（`test/catalog_test.dart`、`test/ach_potential_test.dart`）
