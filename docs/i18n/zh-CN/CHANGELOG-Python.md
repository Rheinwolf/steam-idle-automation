# 更新日志 – Steam Idle Automation (桌面应用)

> 🌍 [English](../../../CHANGELOG-Python.md) · 简体中文

此处缺少的版本表示该程序在该版本中没有变化。

## [3.6.0] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### 修复 – 笔记不再被覆盖，启动器也不会丢失游戏
- **没有人会覆盖你的笔记：** “游戏笔记”在保存之前，会先看看文件里现在是什么。如果另一台电脑或你的手机在此期间改过这条笔记，程序会告诉你，你的文字会留在窗口里。
- **关闭就是已保存：** 只有笔记真正保存好之后，窗口才会关闭。文件暂时被占用或换了 Steam 账户，都不会再让你丢失文字，文字也绝不会存到错误的账户里。
- **提醒计时准确：** 睡眠和调整过的时钟不再影响游戏时间，改写过的笔记会再次显示。
- **一个坏文件挡不住别人：** 如果某个启动器有一个文件读不出来，“其他商店的游戏”仍会显示其他文件里的全部内容，其余的沿用上次的结果。以前，该启动器的所有游戏都可能消失。
- **只有新的才算新消息：** 第一次读取的启动器、换一种比较方式，或共用同一文件夹的第二台电脑，都不会再为你拥有多年的游戏发送消息。
- **隐藏的始终隐藏：** 隐藏的游戏如果只来自家庭库，或者你的库还在加载，也不会再出现在“其他商店的游戏”里。小时数现在带一位小数，半小时不再是“0 小时”。

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### 修复 – Steam 云真正得到复制，玩家人数知道什么是平常水平
- **副本真的会自动到来：** 每隔几天打开一次“Steam 云中的存档”，自动复制就会一再推迟。出错、停止或退出程序后，现在会在几小时后或下次启动时继续，而不是几天以后。
- **一个坏页面不会拖住其他游戏：** 如果 Steam 无法显示某个游戏的文件，其他游戏照样会被复制。如果 Steam 改版页面，程序也不再声称副本是完整的。
- **两个账户，两个文件夹：** 如果一台电脑上的两个账户拥有同一款游戏，各自会得到自己的文件夹。以前一个账户可能把另一个账户的存档挤出旧版本。
- **奇怪的名字，很深的文件夹：** 地址中带有特殊字符或空格的文件可以保存，Windows 上很长的路径也可以。
- **不再无休止地等待：** 从不响应的网络驱动器不再让电脑一直开着。在仍在询问 Steam 时打开的游戏，现在会显示文件而不是空列表。
- **“玩家人数”很少查看也能学会：** 每五天或更久查看一次时，平常人数一直未知。没有回应的游戏不再拖住其他游戏，从零苏醒的游戏排在最上面。
- **关就是关：** 在查看过程中关闭“玩家人数”，会立即结束。大型游戏库保存时不再卡住窗口，退出时也不会丢失任何内容。

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### 修复 – 启动选项保持完整，密码保持隐藏，DLC 一个不漏
- **密码留在电脑上：** 单引号内、分号后或网址中的密码，“启动选项”现在也会对手机隐藏。
- **只添加缺少的内容：** 含 `-novid -nojoy` 的模板不会再把 `-novid` 写两遍。`PROTON_LOG=1` 这类变量始终留在最前面，否则游戏无法启动。
- **不会误删：** 同时编辑启动选项不同的多个游戏时，在空行按下“确定”，一切保持原样。移除某项时，不再改动从未有过该项的游戏。
- **立即可用：** 游戏库载入之前也能打开启动选项。即使还有别的修改在等待，你在 Steam 里做的改动也会被发现。
- **服务器上的“你的游戏的 DLC”：** 没有窗口时，页面总是提示无法连接 Steam。现在那里也会显示你的 DLC。
- **每个 DLC 都算：** 超过 500 个 DLC 的游戏会被截断，而 Train Simulator 有将近 900 个。即使有数千个折扣，窗口也不再卡住好几秒。
- **没有误报：** 更换商店国家后，不再把每个 DLC 都报成新折扣。检查期间修改的选项也不会再丢失。

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### 修复 – 下载后挂机总会恢复，“全部停止”能停止向 Steam 的每一个查询
- **让路总会结束：** 如果某个 Steam 文件夹不再响应，例如已关闭的网络驱动器，挂机可能会一直暂停。现在你设置的最长时间在任何情况下都有效。
- **“Steam 下载”遗漏更少：** 在两次查看之间开始并完成的小更新现在也会出现在列表中。判断 Steam 是否忙碌时，被忽略的游戏仍然计入；时钟被调回也不再打乱速度。
- **选项立即生效：** 关闭监视后，让路也会结束，电脑不再因此保持唤醒。列表的保存时间立即生效，即使监视已关闭，手动查看也会显示结果。
- **“全部停止”管到所有查询：** “已停售”的查询现在也会停止。更改其他选项不再重新开始查询你的 Steam 等级。切换帐户或离线时不会打扰商店。
- **“已停售”查询更少：** 如果商店的回答中缺少某个游戏，最早一小时后才会再次查询，而不是每 30 秒一次。只认识你少数游戏的商店不再被当成已改版。
- **记录会保留：** 如果某个游戏暂时不在你的游戏库中，它从商店消失的日期会保留 90 天。

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### 修复 – “奖杯柜”无需成就模式也会填满，“吃灰游戏堆”了解你的真实进度
- **“奖杯柜”不再是空的：** 以前它只知道成就模式统计过的游戏。现在它会查询每个游戏，最近玩过的游戏每次查看都会重新查询。
- **第一个也算：** 游戏的第一个成就，以及刚开始玩的游戏里的所有成就，现在都会出现在最新列表和通知中。以前只有已经有成就的游戏才会。
- **更少误报：** 只有一个游戏 Steam 没有回应时，不再把你的个人资料当成私密。空的游戏库不再清空奖杯柜，有五十个 0.0 % 成就的游戏也不再挡住其他成就。
- **“全部停止”有效：** 更改选项不再重新开始向 Steam 查询。停止之前读到的内容仍会通知。
- **“吃灰游戏堆”区分帐户：** 如果在读取列表时更换 SteamID，一个帐户的时长不会再进入另一个帐户的记录。
- **更真实的进度：** 你在 Steam Deck 或另一台电脑上玩的时间现在也计入“吃灰游戏堆”。新加入的游戏会立即获得通关时长，读取时输入的时长也不再丢失。

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### 修复 – “腾出空间”和“游戏日记”说法一致，不经询问什么都不会删除
- **各处的真实时长都相同：** “腾出空间”、“游戏日记”和“今天玩什么？”现在用同样的方式扣除挂机时间。以前，加载游戏库之后又挂过机的游戏真实时长会偏少，或者看起来像刚玩过。
- **先玩过、后挂机：** Steam 只保留最后的日期。“腾出空间”现在会向日记查询你真正玩的时间，这样的游戏不再被当作早已遗忘的来推荐。
- **总是先询问：** 两个已安装游戏列表在把任何东西交给 Steam 之前都会先询问，即使已有备份。不完整的存档备份不再算作备份。之后 Steam 仍会自己询问。
- **“全部停止”有效：** 手机上打开的页面不会再马上重新开始读取。超过十分钟的列表会在查看时重新读取，Steam 以两个名称记录的同一个库只算一次。
- **日记** 即使稍后才知道你的帐户也能找到它，会立即去掉过旧的记录，并在游戏库加载后自动填好。
- **手机：** 不允许查看某个页面的手机，现在也不能再按它的按钮。这适用于“腾出空间”、“游戏日记”、存档、截图、Steam 等级、Steam 检查、价格和愿望单。

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### 修复 – 更安全的截图副本和更克制的 Steam 检查
- **绝不替换任何文件：** 副本先写在目标位置旁边，与原图比对后才得到名字。如果另一个程序恰好在同一时刻放入同名文件，两个都会保留。
- **一张坏图不会拖住其他图片：** 无法读取的截图，或文件夹拒绝写入的游戏，不再耽误其他游戏的图片。磁盘已满现在会作为原因说明。
- **文件夹：** “重新复制缺少的”会先确认文件夹可以访问，然后才清除记录。位于 Steam 自己文件夹内的文件夹，即使通过链接等方式换了名字，也能认出来。
- **Steam 检查更克制：** 任何两次请求之间都有停顿。如果 Steam 表示请求太多，该地址会停用 15 分钟，即使你手动开始检查也一样。
- **第二次查看** 只询问有疑问的内容，不再全部重来。中途停止的问题不再算作“Steam 改了什么”。
- **“全部停止”** 之后，即使你马上更改 Steam 检查的某个选项，它也会保持停止。

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### 修复 – 存档始终安全
- **先检查，再算数：** 每个完成的备份在保留之前都会再读一遍。空的或损坏的不再被当作备份，无法读取的文件会被列出。
- **恢复要么全部，要么不动：** 先检查备份，等每个文件都准备好才替换你的存档。磁盘已满时不会再留下半个存档。
- **清理：** 刚做好的备份一定会保留，不完整的备份不再挤掉完整的，同一台电脑上的两个 Steam 账号也不再互相挤掉备份。
- **关机和移动：** 刚玩过的游戏备份好之后，电脑才会睡眠或关机。备份文件夹正在移动时，新的备份会等待。
- **“全部停止”**现在也会结束手动开始的备份，在处理完当前游戏之后。被停止的 Steam 等级查询不再在半分钟后重新开始。
- **心愿价格：** 免费赠送的游戏会通知你，在知道第一个价格之前设定的心愿会保留数值，更换国家后你会重新收到优惠消息。很长的愿望单也能为每个游戏查到最低价。
- **Steam 等级：** 如果 Steam 网站上登录的是另一个账号，它的卡牌不再与你的等级混在一起。

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### 修复 – 停下的就保持停下
- **卡牌看守：** 手动或用“全部停止”停下的游戏，现在会真正休息，直到有新的卡牌。以前看守可能会马上重新启动它们。
- **“全部停止”和退出**现在也会结束对失去的 100 % 的检查和实付价格的读取。被中断的一轮会稍后补上，而不是算作完成，退款期限的消息也不会再丢失。
- **切换 Steam 账号：** 一个账号的实付价格和卡牌不再出现在另一个账号里，你在好友那里的状态会在 Steam 关闭之前恢复。
- **退款保护：** 如果看守在切换账号后继续，它仍然不会碰还能退款的游戏。
- **诚实的消息：** 如果看守跳过了一些游戏，就不会再说所有卡牌都已收集。

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### 修复 – 出售不再中途被打断
- **出售库存：** 物品上架期间，电脑保持开机，更新会等待，退出前会先询问。切换 Steam 账号之前，会先妥善结束出售。
- **出售的剩余时间：** 暂停出售或需要先确认上架时，时间会停住。以前它会继续减少。
- **隐藏的游戏不会出现在消息里：** 新闻和失去的 100 % 不再提到它们，按钮上的数字也与列表一致。
- **好友的成就：** 隐藏时长的好友会重新完整读取，因此新成就会显示出来。Steam 的空回复不再被当作“没有成就”。
- **新闻：** 即使有几千篇文章，也能把旧文章重新标为未读。

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### 修复 – 更新日志重新显示正确的文字
- **从旧的 5.x 换过来之后：** 窗口显示的是过去使用相同编号的旧版本文字。现在程序会自行识别这些残留，并加载正确的文字。自动更新也不会再因为一条旧记录而一直关闭。
- **“以英文显示”的提示**只会出现在确实有英文内容的版本上。
- 版本列表下方的**新按钮“删除并重新生成”：** 只删除已保存的更新日志文字并重新加载。不会触碰设置和游戏时长，没有网络时会保留旧文字。
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### 新增 – 浏览器扩展：商店页面显示价格和历史最低价
- **价格和历史最低价：** 在你尚未拥有的游戏的商店页面上，方框会显示今天的价格、历史最低价及其日期，以及两者的差价。处于最低价时方框变为绿色。这需要在程序的价格设置中填写你自己的免费 IsThereAnyDeal 密钥。
- **没有密钥：** 方框显示程序自己见过的最低价，以及从何时开始观察。它不会声称这是历史最低价。
- **可以调整：** 在程序或扩展中关闭，也为已拥有的游戏显示，并选择接近最低价到什么程度时变绿。
- **货币：** 兹罗提、法郎、加元等多种货币的价格现在能正确识别，不再被当作欧元或美元。
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### 修复 – 游戏时间计划不再卡住
- **使用“按播放列表的设置”的区块：** 如果播放列表的目标是每小时价格或通关时间，区块会一直等待，什么都不启动。现在可以正常运行，设置中也会显示相应选项。
- **新目标适用于每款游戏：** 增加小时数、切换计划或重新掷骰子后，已经完成的游戏仍显示“完成”。现在它们会继续运行到新目标。
- **旧版手机应用和命令行：** 修改小时数只会改变小时数。以前区块可能会变成另一种类型。
- **无窗口（服务器）：** 从手机发来的以价格为目标的计划现在会立即加载价格。
- **追赶计算器：** 可以使用含有“=”的 Steam 链接。

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### 安全 – 已检查安全警报并修复漏洞
- **文件夹（Linux）：** 按照标准，`XDG_CONFIG_HOME` 或 `XDG_DATA_HOME` 中的相对路径现在会被忽略。以前，设置和密钥可能会存到启动程序时所在的文件夹。
- **来自外部的路径：** 系统变量中的文件夹、Steam 文件夹和 Steam 库文件现在都要通过同一项检查，只接受完整路径。你的数据仍在原处。
- **登录浏览器（Linux、macOS）：** 登录前只会关闭本程序遗留的登录浏览器。以前，命令中含有相似路径的其他程序也可能被关闭。
- **AppImage：** 命令行只会从真正的 `.AppImage` 文件重新启动自身。
- **Steam Deck 插件：** 修复了构建工具中报告的两个漏洞。插件本身没有变化。

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### 新增 – 每种模式的列表大小相同，并且只显示整行
- **统一大小：** 游戏时间、成就和免费包的列表现在高度完全相同，切换时不再跳动。需要时也可用于所有带大列表的页面。
- **对齐的缩放：** 每一级正好多显示或少显示一行，并且行会填满列表。无论窗口多大，底部都不再有被切掉一半的行。
- **逐行滚动：** 滚动总是停在整行上，现在拖动滚动条之后也是如此。列表末尾同样是整行。
- **一处设置：** *设置 → 外观 → 列表大小与整行显示*。在那里还可以选择所有模式的固定行数、每级缩放的行数和滚轮每格的行数。
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### 更改 – 排名猎人:名次和小时合并到一个列表,数字卡片移到最上方
- **两个列表合成一个:** 后续名次和小时目标现在在同一个列表里,按小时排序。每一行都并排显示名次和小时。像 20,000 h 这样的目标还会显示能到第几名(≈ = 估算)。
- **横向阅读更轻松:** 每隔一行着色,鼠标所在的行会突出显示。*设置 → 排名猎人 → 名次与目标列表交替着色* 可选行、列、两者或不着色。
- **先看总览:** 游戏数、总时长、账户价值和成就的卡片现在位于排名猎人上方。可以关闭(*在排名猎人上方显示数字卡片*)。
- **估算更准:** 上升过快或过慢不再使接近前 100 名的名次失真,每一行都使用列表上方显示的速度。
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### 新增 – 设置助手：一步一步完成最重要的设置
- **首次启动时**，它用九个简短的步骤逐一提问：语言、Steam 账户、游戏时间、外观、手机、AI、图片，以及关闭窗口时做什么。合适的建议已经选好，或标有“推荐”。
- **没有必填项：** 点“跳过”随时可以关闭，所有内容以后都能在设置里更改。已经在使用本程序的人不会被打扰。你随时可以在设置的“常规”中再次找到它。
- **阿拉伯语：** 选项的圆圈现在位于右侧，文字不再被截断。
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### 更改 – 手机遥控：全部集中在一个清晰的页面，只有一个二维码
- **从上到下三步：** 开启，选择在哪里使用手机，配对。已配对的手机就在下方。很少用到的内容都整理在“高级”中。
- **“仅在家中”或“在家和外出”：** Cloudflare 不再是 Wi-Fi 之外的另一个世界，而是在它之上的补充。在家时一切仍通过 Wi-Fi 运行。
- **一个二维码代替两个：** 页面始终显示与您的选择相符的那一个。选择“在家和外出”时只需扫描一次，之后手机会在 Wi-Fi 和信箱之间自动切换。

## [2.8.8] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### 更改 – 排行榜猎人：简洁的倒计时、第二个目标和以天计的总时间
- **没有方块的倒计时：** 距离下一阶段的时间现在与总游戏时间的写法相同，只有简洁的一行：3 天 · 21 h · 47 min · 49 s。整个区域也更紧凑。
- **同时显示两个目标：** 在下一阶段旁边，第二个倒计时指向一个较远的目标，默认为 100,000 小时（*设置 → 排名猎人 → 旁边的第二个目标（小时）*，0 = 关闭）。窗口较窄时两者上下排列。
- **以天计的总时间：** 总游戏时间下方显示“= 共 730.4 天”。这是同一段时间的换算，不需要相加。也可以拆分为天、小时、分钟和秒，或者关闭（*在下方将总游戏时间换算为天*）。
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### 新增 – 浏览器扩展：在 Steam 页面上显示游戏在这里的进度
- **游戏页面上的方框：** 在商店、社区和集换式卡牌页面上，可以看到时长、目标、成就以及游戏是否正在运行。点一下即可启动或停止。如果它在你的免费列表中，方框也会说明。
- **图片上的小标记：** 在搜索、列表和首页中，你库里的每个游戏都会显示时长。▶ = 运行中，✓ = 已达目标。
- **浏览器中的图标：** 显示有多少游戏正在运行。点击可查看它们、单独停止某一个，或启动和停止游戏时间。
- **如何获取：** 设置 → 浏览器扩展 → “设置扩展”会显示三个步骤。适用于 Chrome、Edge、Brave、Opera、Vivaldi 和 Firefox。它尚未在浏览器商店上架，因此需要从文件夹加载；程序更新后它会自动更新。Firefox 关闭后会忘记它。
- **隐私：** 它只与同一台电脑上的程序通信，并使用专用密钥。它看不到密码和你的 Steam 登录信息，也无法解锁成就。你也可以让它只能查看。
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### 修复 – 安装程序不再因早已结束的程序而放弃
- **残留不再阻止安装程序：** 有时 Windows 会把已结束的程序保留在列表中，直到下次重启。安装程序想关闭它却做不到，于是什么都没改就中止了。现在它会发现该程序已经结束并继续。
- **失败就显示为失败：** 最后一页现在显示叉号，写的是“失败”而不是“完成”，并说明原因和解决办法。
- **文件名更短：** 下载文件的名称中不再有“Python-Tkinter”。只有两个更新文件保留它，因为旧版本要靠它查找。发布页面上显示时不带这个词。
- **新安装**会放在“Steam Idle Automation”文件夹中。已有的安装保持原位。
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### 修复 – Windows 任务栏和开始菜单中只有一个条目
- **任务栏设置中不再有残留：** “SteamIdleAutomation.exe.sia-old7”这类条目会被删除。它们来自旧窗口的更新。其他程序的条目不受影响。
- **图标保持开启：** 如果您在任务栏设置中开启了它而 Windows 忘记了，程序会重新开启。您自己关闭后则保持关闭。新设置：“让图标在任务栏设置中保持开启”。
- **只有一个名为“Steam Idle Automation”的快捷方式：** 开始菜单、桌面和“安装的应用”中不再出现“Python/Tkinter”。已安装的程序会自行改名。卸载请通过“安装的应用”。
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### 修复 – Mac 上的自毁模式
- **现在能看到 Mac 的内存：** 红色警告和日志在 Mac 上也会显示可用内存、总内存和处理器负载。以前只有一条横线，“紧急制动”的限制也从未生效。
- **崩溃之后：** 应用在 Mac 上也能分辨是整台电脑重启了，还是只有应用崩溃了。
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### 新增 – 年度回顾中的 Steam Replay
- **第六页“Steam Replay”：** 年度回顾现在也显示 Steam 自己统计的内容：小时数、游戏、成就、连续天数、每月小时数和玩得最多的游戏，与本应用的记录并排显示。
- **不做估算：** Steam 统计 1 月 1 日至 12 月 14 日您所有设备上的数据，本应用只统计它在这台电脑上启动的内容，页面上也有说明。如果 Steam 不提供数字，页面会说明原因，并可用按钮在 Steam 的页面上打开 Replay。
- **坦诚说明：** 读取功能已用真实的公开 Replay 测试。私密的 Replay 需要您的 Steam 登录或 Web API 密钥，这一点目前只用模拟的 Steam 测试过。
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### 修复 – 设置中的标题错误
- **正确的名称回来了：** “已配对的手机”曾显示为“价格走势”，“用手机登录 Steam”曾显示为“播放列表”，说明文字也不对。应用的两个部分为不同的文本使用了同一个内部名称。
- **不会再发生：** 新的测试会找出重复使用的内部名称。
- **自毁模式：** 关闭红色警告后，其启动密钥立即失效。此前它要等窗口淡出后才失效。
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### 新增 – 与好友交换多余的集换式卡牌
- **库存中的“卡牌交换”：** 程序将您多余的卡牌与好友的公开库存比较，列出一换一的交换，始终是同一游戏、同一种类。其他人可以用他们的交易链接添加。
- **只查看：** 程序绝不发送、接受或确认报价。它显示准确的清单，并在浏览器中打开 Steam 的交易页面；报价由您自己组合、发送和确认。聊天用的消息可直接复制。
- **设置中的“交换卡牌”：** 双方可以得到什么、保留多少张、闪亮卡牌、已完成的徽章、价格上限、跳过的游戏以及读取两个库存之间的停顿。窗口较窄时，库存页现在显示下拉列表，而不是被截断的标签。
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### 修复 – 窗口打开或关闭时偶尔崩溃
- **始终在正确的地方清理内存：** 从 2.2.8 起，窗口打开期间只由绘制窗口的线程清理内存。但在启动和关闭时，仍可能由其他线程清理，并拆掉不属于它的窗口。现在这条规则从第一个窗口一直保持到最后。
- **为什么这对更新很重要：** 旧版本关闭时会把工作交给新版本。如果此刻崩溃，交接可能会失败。
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### 新增 – 带价格提醒的 Steam 市场关注列表
- **库存中的“关注列表”：** 可在库存或整个市场中右键添加物品，也可使用市场页面的链接。每件物品都可设置期望的最低价和最高价、百分比变动、时间范围以及单独的间隔。
- **只负责通知：** 提醒绝不买入或卖出任何东西，询问 Steam 时不使用您的登录。它只提醒一次，价格回调后重新待命，并发送到电脑和手机。安静时段内会等到时段结束。
- **设置中的“价格提醒”：** 检查频率、以哪个价格为准、需要连续检查多少次、重复提醒、安静时段以及两次询问之间的停顿。如果 Steam 应付不来，它会自动放慢。
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### 带目标的成就组
- **“组”标签页：** 右键点击游戏 → 成就 → “组”。Steam 列为一组的每次更新、每个 DLC 或职业都有自己的一行，显示进度条、还差多少以及无法达成的数量。
- **每组一个目标：** 50%、一个数字，或 0 表示不解锁。“解锁到目标”正好解锁这么多，默认先解锁最常见的。
- **自动运行也遵守：** 所有组达到目标后，该游戏即打勾，位置让给下一个。设定新目标会重新打开它。
- **手动也一样：** 缺少的 DLC 的成就和已归档的成就带有 🧩 标记，手动解锁时会跳过，与自动运行一致。
- **如实的结果：** 保存后程序会再查看一次，并告诉你 Steam 跳过、拒绝或撤回了多少个。
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### 新增 – 非 Steam 游戏的存档，更安全的注册表存档
- **非 Steam 游戏：** 存档标签页现在也能找到你自己添加到 Steam 的游戏，以及你指定文件夹中的游戏的存档。它会在 Ludusavi 数据库中查找（约 2,700 款不在 Steam 上的游戏，以及其他平台也有的游戏）。
- **自定义游戏：** 对于任何列表都没有的游戏，输入名称并选择文件夹或文件即可。备份和恢复与其他游戏相同。整个磁盘以及“文档”之类的文件夹会被拒绝。
- **安全恢复注册表：** 恢复之前，现在也会备份当前的注册表键，并在询问时列出这些键。只写入数据库归于该游戏的键，备份中的其他内容一律不写。如果备份的某一部分已损坏，则不会做任何更改。
- **不再截断数值：** Unity 游戏以一种特殊形式保存某些数字，过去的备份会把它们截掉一半。现在会逐字节完整保留。新选项：适用于所有用户的键、保留较新的值或完全恢复、大小上限。在 Linux 上通过 Proton 运行的游戏，其注册表存档暂不支持。
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### 修复 – 只有后台在忙，窗口却停住不动
- **Free Packages：** 该页面一直在窗口内反复读取 Steam 很长的软件包列表。现在改为在后台读取，并且只在 Steam 更改列表时才读取。
- **库存和统计：** 扣除手续费后的价格按每个价格计算一次，而不是每行计算一次。统计在窗口之外进行。
- **更新时不丢失游戏：** 如果 Windows 或清理工具清空了临时文件夹，个别游戏就无法交接给新版本。现在会直接重新创建该文件夹。
- **日志指出原因：** 如果窗口超过 1.5 秒没有响应，日志还会记录当时程序的哪个其他部分正在忙。
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### 修复 – 明明全部都在，却显示“19 个尚未加载”
- **计数正确：** 实时数据流发现的包和免费 DLC 已在列表中，却没有计入 *已加载* 的数量，于是页面一直要求加载点多少次也加载不了的包。现在列表中的所有内容都会计入，只有搜索确实未完成时才会显示缺少。
- ***全部加载* 有回应了：** 在添加包或等待 Steam 期间，点击它以前没有任何反应。现在会用一条简短消息告知结果。
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### 新功能 – 每款游戏都会带上它的免费 DLC
- **先是游戏，紧跟着是 DLC：** 每添加一款游戏，程序就会询问 Steam 它的哪些 DLC 免费，并把它们排在下一位。此时本体已在账户中，因此它们不再出现“需要本体”。
- **你已拥有的游戏：** 会在后台逐一检查，14 天后再次检查。找到的内容连同成就数量显示在列表中。收费的会被排除。
- **免费但仅限 Steam：** 有些免费 DLC 在网页上没有包，只有 Steam 自身能添加。它们留在已跳过中，右键即可在 Steam 中打开；如有需要，程序也可自动打开。
- **由你决定：** 新的“你的游戏的免费 DLC”栏中有九个选项：哪些游戏、什么排在前面、什么无需开始即可添加、通知以及多久再查一次。
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### 修复 – 卡在 1001 个中的 244 个：其余属于 DLC
- **运行继续前进：** 对于账户中没有的 DLC，Steam 不会解锁其成就，而程序之前仍逐个尝试。现在它会先询问 Steam，跳过这些成就，其他成就全部完成后将游戏标为已检查，并把位置让给下一个。开发者已归档的成就也会跳过。
- **“缺少的 DLC”：** 成就列表上方的按钮会列出每个此类 DLC 及其游戏、成就数量和价格。免费的可一键在 Steam 中打开；程序绝不会自动购买或添加任何内容。
- **自动回来：** DLC 进入账户后、在 Steam 中打开 10 分钟后或 7 天后，游戏会重新变为未完成。一切均可调整或关闭。
- **被拒绝后不再等待：** 如果 Steam 拒绝某个成就，程序不会再等待才尝试下一个。
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### 新增 – 整个市场的价格历史
- **“整个市场的价格历史”（默认关闭）：** 加载约 460,000 件物品中每一件自出现以来的价格：先加载您自己的，速度很慢，而且不使用您的登录。大约需要六到七周的运行时间和半个 GB；程序会在开始前算出这两项。每次重启后都会继续，可以暂停，并会在加载库存或市场列表时等待。范围、顺序、时间段、速度和大小都可以设置。
- **“更新频率”：** 您自己的物品（每天）和整个市场（每 7 天，以前是 30 天）现在各有自己的间隔，从每天到每年，或仅手动。在每天加载整个市场之前，程序会用数字提醒您：每月约下载 14 GB。
- **加载一次，之后免费续写：** 此后每次更新市场列表都会加上新的价格。市场视图有 30 天变化列，打开图表也无需再次询问 Steam。
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### 更改 – 所有缓存设置集中在一处
- **全部位于“设置”→“缓存与 Steam 目录”：** 库存、历史、市场价格、游戏捆绑包、ProtonDB、通关时长、成就达成率、家庭、排行榜、Ping 和图片的选项以前分散在其他页面和窗口中。现在它们按主题排序集中在这里；你的所有设置值保持不变。
- **快速找到：** 顶部的按钮可跳转到每个主题。搜索也能找到物品的历史，点击结果可直接到达对应位置。
- **更容易加载历史：** 选项旁边有按钮可查看历史、立即读取库存和加载价格历史。原来的位置保留一个通往缓存设置的按钮。
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### 修复 – 加载库存时的卡顿
- **不再停住：** 库存很大时，在加载价格或价格历史期间，窗口可能一次又一次停住几秒。在我们用 1,137 行进行的测量中，列表填充速度现在约为原来的 14 倍，并且打开其他页面时不做任何计算。
- **Steam 市场会说明为何等待：** 您的库存向 Steam 查询时它会暂停，但以前只显示正在询问哪些游戏有市场。现在会写明它在等待，并且不会丢失任何内容。
- **重启后立即继续：** 它会马上从保存的位置继续，不再重新查询游戏列表。
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **更清楚的设置：** “自动重新加载全部”现在叫“自动更新”，用于 Steam 市场和捆绑包。Steam 市场的更新不会删除任何内容。市场卡片还会显示正在读取哪款游戏：从 Steam 自身开始。
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### 新增 – 库存日志
- **每件物品都有历史（默认关闭）：** 开启后，每次读取库存都会按日期和时间记下哪些新增、没了、变多、变少、涨价或降价。如果 Steam 没有给出某个游戏的库存，不会算作没了。开启之前的情况无法补上。
- **“历史”：** 新视图列出所有变化；“某一天有什么”显示您在任意一天拥有什么，以及当时值多少钱。右键点击物品并选择“数量和价格的变化”，可查看图表、列表并导出为 CSV。
- **保存多久由您决定：** 3、7、14 或 30 天，3 或 6 个月，1 年，全部，或自定天数；可用于所有物品，也可只用于一件。改为更短的时间时，删除旧记录前会先询问。库存可以每 24 小时自动读取一次，这样不会漏掉任何一天。
- **图表**（价格和价值）现在也提供 3、7、14 天和 6 个月。

### 修复 – 罕见的崩溃
- **查找卡顿可能导致崩溃：** 自 v2.3.9 起，日志会记录窗口卡在何处。检查时，窗口中绘制到一半的部分可能存留过久，导致程序崩溃。现在只进行读取。
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### 修复 – 窗口在等待缓存
- **更新日志无需等待：** 它本来就在缓存中，但打开时窗口必须等程序的另一部分保存完一个大列表，刚启动后可能要好几秒。现在它在窗口之外读取。
- **读取不再排在保存后面：** 这适用于缓存中的所有列表，例如价格、礼包和游戏库。
- **日志会说明卡在哪里：** 如果窗口超过 1.5 秒没有响应，日志会记下它当时在做什么。
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### 新增 – 库存会记住一切
- **内容和价格都会保留：** 库存页面会立即显示最后已知的状态，没有网络或未登录时也一样。旧价格会变灰，而不是消失。绝不会按旧价格出售；出售前会重新询问 Steam。
- **“价格走势”：** 右键点击物品可查看带有售出数量的图表，另有 30 天变化列，并可导出为 CSV。“价值走势”显示您的库存每天值多少钱。
- **“整个市场”（默认关闭）：** 把约 460,000 件物品连同价格和出售数量放进缓存，并可搜索。询问得很慢，而且不使用您的登录；会记住进度，也可以暂停。所有限制都可以设置。
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### 修复 – 在日常使用的日志中发现
- **被占用的文件不再算作损坏：** 杀毒软件或同步程序短暂占用设置文件时，程序会改用较旧的备份。现在它会稍等片刻，然后重新读取该文件。
- **被 Steam 拒绝的游戏：** 账户中没有许可证的游戏每次运行都会报错。如果 Steam 在线却两次拒绝某个游戏，现在会暂时跳过它，稍后再询问。
- **库存和市场：** 如果 Steam 社区不认可你的登录，库存页面现在会显示前往登录的按钮。程序也不再一次又一次地等待最多 20 秒。
- **活动助手：** 看完列表中的最后一个游戏后，会给 Steam 一点时间发放特卖物品，然后才结束当天的工作。
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

## [2.2.8] – 2026-12-24

### 变更 – 只有一个窗口
- **经典窗口已移除：** 它用 Tkinter 绘制，会卡顿。之前使用它的人更新后无需任何操作就会得到新窗口（Qt）；设置和正在运行的游戏都会保留。可以通过更新窗口中的旧版本或告别版本返回。
- **新窗口现在也有：** 获取免费 IsThereAnyDeal 密钥的按钮、顶部的“32/32 已满”、API 密钥长度不对时的提示、保存失败时的消息，以及日志中更多的条目。
- **启动后偶尔崩溃：** 现在只在绘制窗口的线程中清理内存，绝不在绘制过程中清理。这是最可能的原因。
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

## [2.2.4] – 2026-12-24

### 修复 – 礼包搜索
- **旧礼包会消失：** 礼包目录首次完整后，搜索可能仍会显示过时的礼包。现在它们会立即消失。
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

## [2.2.2] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

## [2.2.1] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### 修复
- **新窗口中的设置：** 折叠的 *高级* 区块下方的选项会随之消失，例如缓存表。现在它们重新可见。

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### 新增 – 筛选游戏时间列表
- **游戏时间列表上方的选项卡：** *全部*、*未完成*、*已完成* 和 *已跳过*，各自显示游戏数量，与成就和 Free Packages 一样。经典窗口和新窗口都有。
- **始终实时：** 达到目标的游戏会自动从 *未完成* 移到 *已完成*。所选顺序保持不变，游戏时间和成就各自记住自己的选项卡。
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### 新增 – 电脑灯光与窗口同色
- **键盘、鼠标、风扇和内存一起参与：** 它们以相同节奏显示与窗口环绕灯光相同的流动颜色。慢速彗星会在灯珠之间平滑滑过，而不是跳动。
- **两种方式，无需安装：** 如果你已在使用 OpenRGB，就通过它（在其中打开“SDK Server”），否则通过 Windows 动态照明，后者只在窗口位于最前面时有效。
- **原来的灯光会恢复：** 关闭选项时、退出程序时，以及崩溃后的下次启动时。颜色绝不会写入设备的存储器。
- **默认关闭，选项丰富：** 效果、颜色、方向、速度、亮度、一道光穿过所有设备或每个设备完整一圈、仅当有游戏运行时，以及每个设备一个勾选框。两种窗口都有。
- 实验性功能：尚未用真实的 RGB 设备测试。无论是否能用，请通过 GitHub Issue 告诉我们。
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### 改进 – 新窗口运行流畅
- **主题和页面：** 更换主题不再让窗口卡住。可见部分立即变化，其余随后跟上。页面和菜单打开时没有缓慢的动画，较大的设置组会逐步显示。
- **流动光效：** 慢速彗星现在匀速滑动，不再一顿一顿。
- **列表：** 所有正在运行的游戏都显示为绿色。点击空白处会取消选中；列表变短或变长时，选中项仍停留在原来的游戏上。按 Enter 打开选中的游戏，游戏菜单会提示缺少许可证，复制 AppID 后会有确认提示。
- **Tests:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### 改进 – 先显示窗口，其余随后
- **启动后窗口不再卡住：** 以前每次启动都会构建看不见的设置页面，在读取游戏库期间一直卡住窗口。现在只在打开该页面时才构建。在读取游戏库需 8 秒的测试中，最长卡顿从 8 秒降到半秒（Linux）。
- **依次进行：** 先处理正在运行的游戏和概览，Steam 登录、Steam 目录和个人资料检查随后逐个进行。游戏库也不再为更新登录的隐形浏览器等待最多 20 秒。在常规设置中可以选择 *全部同时加载* 并调整间隔。
- **已修复 – 更新前一刻的启动会丢失：** 如果点击开始后，游戏库仍在读取时程序因更新而重启，新版本并不知道这件事。现在由新版本启动游戏。更新后游戏库也只读取一次，而不是两次。
- **修复 – 关闭的窗口现在真正结束:** 在一台电脑上，经典窗口的程序关闭后仍隐身残留，数小时占着 2 GB 预留内存。现在它和新窗口一样，保存后立即结束。
- **Tests:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### 改进 – 内存降到四分之一
- **内存大幅减少：** 使用整个 Steam 目录（317,000 个应用）时，窗口原来占用 1,393 MB，现在是 331 MB（在 Linux 上测量）。
- **由你决定：** “缓存与 Steam 目录”下有*自动*、*全部放在内存中*和*仅活动部分*（同一测试中为 210 MB）。*自动*在内存达到 24 GB 时保留全部；这个界限和保留的应用数都可以设置。选择*仅活动部分*时，带筛选的商店搜索需要几秒。
- **游戏进程更轻：** 每个游戏的小进程不再加载设置。同时运行 32 个游戏时很可观。
- **Tests:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### 修复
- **新窗口与服务器模式：** 对正在运行的服务器模式选择“是”来结束时，以前只显示已结束，实际并未结束。现在会真正结束。

## [2.0.1] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### 修复 – Qt
- **新窗口（Qt）卡住的次数大大减少：** 窗口绘制时，后台工作会让路。
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### 新增 – 年度回顾
- **你电脑的人事档案:** 统计页面上的 *年度回顾* 按钮会打开一份五页的档案：考勤卡、班次、任务、表彰、推荐信。每一页都可以保存为图片。
- **只展示有据可查的内容:** 只统计已记录的运行和 Steam 的成就解锁时间，不做任何估算，并注明数据从哪一天开始。首次启动时，会从程序自己的日志中读取更早的运行。如果有多个 Steam 账户则跳过，因为日志中没有写明运行属于谁。
- **六个选项:** 例如列表中的游戏数量、隐藏游戏名称，或用平实的句子代替幽默。
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### 修复 – 缓存列表
- 在缓存列表中点击标签名称或创意工坊名称时，会重新显示该缓存的用途，而不是一片空白。
- **Tests:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### 修复 – 窗口留在原来的显示器上
- **最小化时更新之后：** 小窗口之后可能会在主显示器上打开。现在会先放回原位，再最小化。
- **移动或隐藏：** 用 Win + Shift + 方向键移到另一台显示器的最大化窗口，下次会在那里打开；隐藏到时钟旁边的窗口也会保留最后的位置。
- **Tests:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### 修复 – 游戏时间只计算一次
- **停止或暂停之后：** 运行时间不再叠加到 Steam 已经更新的小时数上。以前，这类游戏会被当作已完成，在下次启动时被跳过，直到重新启动程序。
- **Tests:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### 更改 – 整洁的新窗口，支持缩放
- **每项功能都有自己的菜单项：** 游戏时长、成就和 *免费包* 现在并列显示，归类在“挂机”“游戏”和“结果”下。菜单显示名称以及正在运行的游戏数量。
- **切换真正生效：** 点击成就后，即使程序正忙，也不再停留在旧的游戏时长列表。搜索框重新对齐到各自的列上方。
- **缩放：** 用搜索框旁的按钮、Ctrl + 鼠标滚轮或 Ctrl + 和 Ctrl − 放大或缩小列表（70–250 %）。整个窗口也可以放大（80–200 %，重启后生效）。
- **像 Windows 一样的设置：** 紧凑、居中，分为五个区域，不再横跨整个屏幕。更新有了自己的页面。
- **Tests:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### 新增 – 每个游戏列表都有行号
- **最左侧的数字:** *游戏时长* 和 *成就* 列表现在也会像 Free Packages 一样为行计数：简单的数字，滚动时可看出自己在列表中的位置。每次更换排序、标签页或搜索后，都会重新从 1 开始。
- **仅供参考:** 数字不会排序任何内容，顺序仍由菜单决定。点击“#”不会有任何变化，Free Packages 中它上方那个没有用处的搜索框也已移除。
- **可以关闭:** 两个窗口的设置中都有新选项，以 `row_numbers` 保存在 `config.json` 中。
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

- **Tests:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### 修复 – 新窗口流畅并能显示列表
- **筛选重新显示游戏：** 成就中的*未完成*、*已完成*等筛选点击后一直为空。*Free Packages*、存储管理和市场也有同样的错误。现在切换只需百分之几秒。
- **滚动重新实现：** 只有一个滑动动作，立即跟随滚轮，程序繁忙时也不会变长。触控板和自由旋转的滚轮同样平滑。每行只绘制一次，之后只移动。
- **图片提前就绪：** 启动后，整个库已保存的图片会读入内存。缺少的图片在后台从 Steam 获取。
- **游戏时间与成就立即切换，** 游戏失败后 Steam 回应缓慢也不再拖住窗口。
- **可调整：** 滑动手感、已绘制的行、预读、预先获取和图片内存（`config.json` 中的 `qt_scroll_style`、`qt_row_cache`、`qt_pic_*`）。
- **Tests:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### 修复 – 小窗口
- **新窗口：** 窗口较窄时，按钮行会延续到第二行，筛选面板会收起，游戏名称保持可读，不再缩成三个字母。
- **经典窗口：** 底部状态行和 SteamDB 导入的按钮曾被挤出画面，现在重新可见。按钮行会延续到第二行，窗口较矮时 *Free Packages* 的筛选会收成一行（点击标题即可展开）。
- **命令行和服务器：** 加载库时更改的家庭和目标设置也会生效。
- **Tests:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### 更改 – 新窗口 (Qt)
- **流畅且现代：** 程序现在以新窗口打开。列表滚动流畅并停在整行上，在 Windows、macOS 和 Linux 上外观一致。所有页面和所有选项都已迁移。
- **设计与环绕光：** 可选现成设计或自定义颜色，还有彩色光环绕窗口、卡片或表格。一切均可调节，也可关闭。
- **无图形叠加层：** 窗口绘制不使用 Direct3D 和 OpenGL，因此 MSI Afterburner 和 RivaTuner 不会出现在其中。
- **经典窗口暂时保留：** 左下角的“经典窗口”会以该窗口重新启动程序，其设置中的“新窗口 (Qt)”可切换回来。正在运行的游戏会继续运行。
- **须知：** 由于附带 Qt，下载文件更大。在新窗口无法打开的系统上（例如 14 之前的 macOS），会自动打开经典窗口。
- **修复 – 暂停之后：** 当程序因您正在玩游戏、其他设备正在使用或计划要求而暂停时，被暂停的游戏在重新启动后会立即结束并退出本次运行。现在它们会继续运行。
- **Tests:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### 修复 – 更新后重新启动
- **窗口立即可用：** 商店目录和价格列表在后台读取。以前启动后程序可能会显示约十秒“未响应”。
- **正在运行的游戏不再显示为已停止：** 在新版本接管之前，程序会显示正在接管。在此期间*开始*保持锁定，避免同一游戏运行两次。
- **正确的显示器：** 最大化的窗口会在原来的显示器上打开，而不是主显示器。
- **Tests:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### 新增 – 命令行与服务器模式
- **输入代替点击：** `steam-idle status`、`start`、`stop`、`list`、`log`、`config` 等命令可控制正在运行的程序，并为脚本提供 `--json` 和退出代码。
- **服务器模式：** `steam-idle serve` 完全无窗口运行，设置、时间表、暂停、手机遥控和 AI 访问都相同。它会等待 Steam，Steam 不在时暂停，并能干净地结束。
- **Docker 镜像：** `ghcr.io/rheinwolf/steam-idle-automation:server` 含 Steam 和用于登录的浏览器窗口。登录由你自己完成。容器内的登录和挂机尚未用真实账户测试。
- **可调整：** 新设置组 *命令行与服务器模式*（`config.json` 中的 `cli_*`、`server_*`）。成就每次都需要 `--yes`。
- **Tests:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### 修复 – 鼠标滚轮同时滚动两个窗口
- **只滚动鼠标下方的窗口：** 打开 *设置* 标签页时，在第二个窗口（存档、成就、列表或任何对话框）中滚动滚轮，后面的设置页面也会一起滚动。原因是设置页面接收了整个程序的所有滚轮事件。现在只有鼠标位于页面上方时它才会滚动；页面内仍可滚动的文本框或列表会自己使用滚轮，下拉列表或数字框改变数值时也不再移动页面。
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### 已修复 – 点击“检查更新”时窗口卡死
- **不再卡死：** 当 Windows 不允许程序写入自己的文件夹时（通常是为所有用户安装在 Program Files 中），一旦发现新版本，*检查更新*（以及每 6 小时的自动检查）就会让整个窗口卡死。游戏在后台继续运行，直到程序被关闭。原因是内置更新程序的写入测试：Windows 回答“拒绝访问”，而 Python 的临时文件函数把它当成“名称已被占用”，接着尝试下一个名称——最多约二十亿次。现在测试只写一个试探文件并立即给出结果。
- **1.3.8–1.4.3 用户注意：** 请用发布页面上的 `…-Windows-Setup.exe` 安装一次 1.4.4；旧版本的更新窗口仍会卡死。
- **测试:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

## [1.4.1] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### 新增 – 程序支持 17 种语言
- **15 种新语言：** 法语、西班牙语、意大利语、葡萄牙语（巴西）、荷兰语、波兰语、俄语、乌克兰语、土耳其语、日语、中文（简体）、中文（繁体）、韩语、阿拉伯语和印地语加入英语和德语之列——程序约 1,530 条文本全部翻译，占位符保持一致（有测试逐条检查）。
- **跟随系统语言：** *设置 → 语言* 默认为 *Auto / System*（推荐）。程序会使用 Windows 的显示语言（macOS/Linux 上为系统区域设置），如果该语言不在 17 种之内则使用英语。也可以手动选择任意语言；`config.json` 中保存为 `language`（留空 = 自动）。更改在重新启动后生效，程序会给出提示。
- **数字和 Steam 文本相匹配：** 写作 1,5 的语言使用小数逗号，Steam 页面和成就名称按所选语言获取（Steam 没有印地语，因此印地语使用英语）。
- 由于 Tkinter 没有从右到左的布局，阿拉伯语从左到右显示。Flutter 程序仍只支持英语和德语。
- **Tests:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。

## [1.3.1] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **Tests:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **测试：** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

没有单独的更改 – 请看[共同更新日志](CHANGELOG.md)。
- **测试：** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### 新增 – 缓存整个 Steam 目录，缓存放在独立文件夹
- **整个 Steam 目录（可选，默认关闭）：** *设置 → 缓存整个 Steam 目录* 会加载 **Steam 上所有应用** 的应用列表和成就数量（Web API 密钥 + SteamID64），并对每个有成就的游戏进行 Steam 个人资料检查（“Steam is learning about this game”）——优先检查你自己的游戏。新游戏到来时就已经是已知的了。按 0 到 ∞ 排序保存在 `steam_catalog.json` 中。
- **更新或重建：** *更新目录* 只查询新增和变更的应用（每天也会自动执行一次）；*重建目录 …* 在确认后删除 `steam_catalog.json` 和 `profile_features_cache.json` 并从零开始。第一次完整的个人资料检查在后台大约需要两天（每 2.5 秒一个商店页面），之后只添加新游戏。
- **Free Packages** 复用目录中的成就数量，不再向 Steam 查询。
- **缓存文件夹：** 所有缓存现在都放在独立文件夹中，与设置和进度分开——默认 `<数据文件夹>\cache`，可在设置中选择任何其他文件夹。现有缓存只会移动一次，不会覆盖也不会重新下载；更新永远不会动它们。两个程序使用同一个文件夹（`config.json` 键 `cache_dir`）。
- **测试：** Python +6（`tests/test_catalog.py`），Flutter +4（`test/catalog_test.dart`）

## [1.1.8] – 2026-12-20

### 新增 – 原生 Windows ARM64 下载
- **Windows ARM64：** 面向 ARM 笔记本（如 Snapdragon X）的新下载：`…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`。窗口以原生 ARM64 代码运行，而不是在 Windows 的 x64 仿真中。
- **Steam 部分仍为 x64：** Valve 只提供 x64 版的 Steam 库（`steam_api64.dll`），ARM64 程序无法加载它。因此每个游戏的小型工作进程仍是 x64，在 Windows 的仿真中运行，就像 ARM 笔记本上的 Steam 本身一样。它以 `steam_worker_x64.exe` 的形式包含在 ARM64 下载中。
- **更新保持 ARM64：** ARM64 版只会更新为 ARM64 文件，x64 版永远不会选用它们。
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### 变更 – 每个 JSON 文件都易读且已排序
- **按 A 到 Z、0 到无穷排序:** 程序写入的每个数据文件（设置、已完成游戏列表、Steam 个人资料检查、商店缓存、价格……）现在都按阅读顺序列出条目：名称按字母顺序，AppID 按数值大小（9 在 10 之前，10 在 100 之前）。新检查的游戏会插入到它的位置，而不是追加到末尾。
- **处处易读:** 所有 JSON 文件现在都使用每行一个条目的易读格式，不再有无尽的一整行。日志文件保持不变。
- **有意义的顺序保持不变:** 顺序有意义的列表（收藏夹规则、搜索顺序、时间线）保持原有顺序。AppID 列表（排除列表、额外 AppID、暂停例外）按排序保存。
- **两个应用完全一致:** Python 版和 Flutter 版写出完全相同的文件。现有文件会在下次保存时排序。
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### 新增 – 每次发布都有软件包
- **每次发布都有软件包：** *Record a deployment* 工作流现在还会检查该版本在 ghcr.io 上是否有软件包。如果缺失，就从该版本的标签构建一次并发布。只有 0.0.3 缺失，其他所有版本都已有软件包。
- **每次发布都有部署：** 从 0.0.3 到 1.1.4 的全部 111 次发布现已记录为 GitHub 部署，并链接到各自的发布页面。
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### 变更 – Windows .exe 不再被 Microsoft Defender 误认为恶意软件
- **自建引导程序：** Microsoft Defender 的机器学习把 v1.1.4 便携版当成了“木马”——这是误报。原因是现成的 PyInstaller 引导程序（.exe 开头的小型解包器），成千上万的恶意软件与它逐字节相同。现在每个版本都从源码编译自己的引导程序，如果现成的又混进来，检查会阻止发布。
- **文件信息：** 每个 Windows .exe 现在都写明发布者（Rheinwolf）、产品、版本和版权（右键 → *属性* → *详细信息*）。
- **常见问题：** Defender 或其他杀毒软件报警时该怎么办。
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### 新增 – 完整路线图，每次发布都成为部署
- **路线图重新完整：** README 中的路线图（英文和全部 16 种翻译）重新列出从 0.0.2 到 1.1.4 的每个已发布版本。新的测试确保没有对应行的版本无法发布。
- **部署：** 每次完成的发布现在都会在所有文件上传后，作为带有发布页面链接的 GitHub 部署（环境 *release*）记录下来。旧版本可以用新的 *Record a deployment* 工作流补记。
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### 新增 – Steam 个人资料检查：在设置中说明 + 重新开始
- **设置中显示检查进度：** 在 *像 Steam 个人资料一样* 下方，一行实时文字显示进度（例如 *已检查 2,600 款游戏中的 1,514 款 – 进行中，最多约剩 45 分钟*；完成后：多少款计入、多少款被 Steam 排除、多少款没有商店页面），并简单说明为什么数字一开始是估计值、随每款游戏逐渐精确。
- **重新开始检查 …**（会先询问）会彻底删除 `profile_features_cache.json` 及其备份，并重新检查所有游戏——适用于数字看起来不对或检查因错误中断时。仍在进行的检查会停止，且无法写回旧文件。
- **修复 – Steam 个人资料数字偏高：**“超过 100 个成就”和“Steam 集换式卡牌”这两条捷径曾被当作“计入个人资料”，这对老游戏是错的（“18+”：5,000 个成就，“Deuterium Wars”：有卡牌，二者均被 Steam 排除）。现在会读取每款游戏的商店页面；旧缓存会一次性丢弃“计入”的结果并重新检查。
- **测试：** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### 新增 – 在时钟旁继续运行 + 记住窗口位置
- **X 的作用：** *设置 → 附加 → 窗口 X 按钮*：每次询问、在时钟旁继续运行或退出。询问对话框有 *记住我的选择*。
- **时钟旁的图标（通知区域）：** 左键 = 应用配色的小概览（游戏时间、成就、Free Packages 的状态、进度条、数字和剩余时间），双击 = 打开窗口，右键 = 菜单，包含状态、*打开窗口*、开始/停止游戏时间和成就以及 *退出*。提示框显示一行摘要。可选：最小化按钮也隐藏到那里。直接与 Windows 通信，无需额外软件包。
- **记住窗口位置：** 显示器、位置、大小以及最大化/全屏（**F11**）会在下次启动时恢复。若该显示器不在，窗口会在主显示器上打开，而不是跑到屏幕外。
- **自动启动 *最小化*** 在使用图标时会进入时钟旁。
- **测试：** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### 修复 – 新版 Claude Desktop 下的 *连接 Claude Desktop*
- **重新写入正确的文件：** 新版 Claude Desktop 把数据搬到了 `%LOCALAPPDATA%\Claude-Data\claude_<id>\`。按钮仍写入旧文件夹，那里只剩一张“已搬走”的便条，所以 Claude 一直看不到本程序。现在它会（直接或通过便条）找到新文件夹并写入那里；搬家之后不再改动旧文件夹。
- **“已连接”名副其实：** Claude 不再读取的文件夹里的旧条目不再算作已连接。
- 🔒 仍然只处理名为 `claude_desktop_config.json` 的文件，位于 `Claude` 文件夹或 `Claude-Data` 下的 `claude_<id>` 文件夹中。便条中只取文件夹名，绝不取路径。
- **测试：** +8（`tests/test_mcp.py`）。

## [1.1.0] – 2026-12-20

### 新增 – AI 助手（MCP）
- **AI 助手（MCP）:** 本程序使用 **MCP**（Model Context Protocol），这是 Claude、ChatGPT/Codex、Gemini CLI、Cursor、VS Code、Windsurf、LM Studio 等众多应用都能理解的开放标准。一个接口适用所有 AI——没有哪个需要单独的接口。
- *设置 → AI 助手（MCP）→ 允许 AI 助手。* 点击 **连接 Claude Desktop**——或点 **其他 AI 应用…**，选择你的应用并复制显示的文本。
- **始终可用（只读）：** 三种模式的状态和剩余时间 · 按名称、状态、进度、时长或未解锁成就搜索大列表（数千款游戏）· 列表统计 · 在所有列表中查找某款游戏 · 日志（已过滤机密）· 事件（运行结束、达到目标、新增游戏包）· 17 种语言的本手册。
- **仅在 *允许控制* 时：** 启动/停止游戏时长、成就和 Free Packages · 重新加载游戏库 · 同时运行的游戏数 · 启动/停止单个游戏。成就还需要你在聊天中说 *可以*：AI 必须先询问。
- 🔒 **只监听 127.0.0.1**——你的网络和互联网上的任何东西都访问不到它。 需要**独立的密钥**（不是手机配对码）。输错 10 次锁定一分钟。*新密钥* 会断开使用 URL 的应用；通过 `--mcp` 连接的应用会自动读取密钥。 绝不泄露 Steam Web API 密钥、登录 Cookie、手机配对码或其密钥。日志行会被过滤。
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### 新增 – 按 Steam 个人资料的方式统计成就
- **两种统计，均可单独开关：** *整个库* 统计你拥有的每款游戏的每个成就（与以前相同）。*与 Steam 个人资料一致* 会排除商店页面显示“Steam is learning about this game”的游戏——Steam 不会把它们计入个人资料的成就数和已完成游戏数，这就是个人资料显示较少的原因。两个开关都在设置中 *自然解锁* 旁边；*为什么有两个数字？* 有详细说明。
- **应用如何判断：** 成就超过 100 个或有 Steam 集换式卡牌的游戏始终计入；否则读取一次商店页面（每 2 秒一页，避免被 Steam 拦截），结果记录在 `profile_features_cache.json`（两个程序共用）。
- **测试：** 新增 9 个测试（`test_profile_features.py`），共 579 个。

## [1.0.8] – 2026-12-20

### 新增 – 组合目标：付费游戏按价格，其余按游戏时长
- **新目标模式“组合”：** 有价格的游戏运行到每小时价格目标（例如 0.00 €/小时），免费游戏、免费许可、应用、工具和没有价格的游戏运行到固定目标时长——两者在同一次运行中完成。
- **安全启动：** 价格加载期间不会启动任何内容；目标时长为 0 时只运行有价格的游戏。
- **运行中更改目标：** 在 Playtime 运行时切换固定时长、无限、每小时价格和组合（或修改小时数或 €/小时 目标）现在会先询问确认。确认后队列会重建，剩余时间发生变化的正在运行的游戏会立即以新的剩余时间重新启动——已运行的时间照样计入。
- **测试：** 新增 6 个测试（`test_price_target.py`, `test_live_retarget.py`），共 570 个。

## [1.0.7] – 2026-12-20

### 新增 – 三种模式的总剩余时间
- **一切只看一个完成时间：**概览顶部新增的“总剩余时间（所有模式）”横条会告诉你，要多久 Free Packages 才能领取完所有内容、所有成就解锁完毕、每个游戏达到目标时长。各模式同时运行，所以它不是三个 ETA 之和，而是最慢的模式完成的时刻——即日期旁标出的*瓶颈*。
- **特意按并行计算：**领取到的游戏按实测的 Free Packages 速度到达，有成就的游戏先解锁再挂机，成就和游戏时长各自保留上限并共享 Steam 的 32 个位置。你的日常作息把运行时间换算成真实日期。没有任何模式运行时，它会预览已勾选的 Free Packages 步骤。鼠标悬停可查看逐步计算过程。
- **测试：**新增 13 个测试（`test_total_eta.py`，与 Flutter 程序共用用例），共 564 个。

## [1.0.6] – 2026-12-20

### 变更 – 设置页面充分利用大屏幕的宽度
- **最多三列：** 在宽窗口中（约 2100 px 起，例如全屏的 32 英寸显示器），设置选项卡会把各分组排成三列，约 1300 px 起为两列，更窄时仍像以前一样为一列。每个分组所在的列是固定的，不会跳来跳去。
- **行会换行而不是被截断：** 在较窄的列中放不下的按钮和输入框会接到下一行，较长的提示文字也会按列宽换行。
- **测试：** 新增 3 项测试（`test_settings_layout.py`），共 551 项。

## [1.0.5] – 2026-12-19

### 修复 – 明明已登录却提示“会话已过期”
- **不再误报“会话已过期”:** 几分钟内领取约 30 个后,Steam 会把后续请求转到登录页,而登录本身没问题(每次检查都显示*已登录*)。程序误以为会话过期,反复续期,最后要求新的 Cookie。现在它会先检查登录:已登录却被转到登录页 = Steam 的激活上限,于是开始正常冷却,会话保持不动。

### 变更 – Free Packages 只负责领取包
- **取消自动流水线:** Free Packages 的*开始*现在只领取包——保留冷却,以及(若开启)冷却后自动领取下一批的连续循环。*重新加载库*、*解锁成就*、*挂机时长*这几个开关已移除:成就和游戏时长在各自的标签页里单独启动,Free Packages 不再接管。旧设置会自动关闭。
- **测试:** 新增 7 个测试（`test_login_redirect_limit.py`, `test_claim_only.py`），共 548 个。

## [1.0.4] – 2026-12-19

### 修复 – 每个发布版本只包含它自己的版本
- **发布构建正确的提交：** 发布的每个构建步骤现在都会准确获取触发它的那个提交。以前它会使用开始时 `main` 所指向的内容，因此构建期间合并的拉取请求可能以上一个版本号发布，或者某个版本被跳过（v1.0.0 因此没有下载文件）。
- **测试：** 新增 3 个测试（`test_release_workflow.py`），共 541 个。

## [1.0.3] – 2026-12-19

### 修复 – 按列表显示的顺序添加礼包
- **先领可见的最上面:** 在“商店搜索:最新”且列表按成就数排序时,程序领取的是最新的游戏(往往成就数未知,因此在列表很靠下的位置),而列表顶部一动不动。现在严格按列表显示的顺序领取:最上面的游戏被检查、添加并离开“待处理”,下一个随即上移。
- **测试:** 新增 3 个测试（`test_claim_follows_view.py`），共 538 个。

## [1.0.2] – 2026-12-19

### 修复 – 防崩溃保存，两个程序可同时使用
- **不再丢失或写坏文件：** 每个数据文件（设置、已完成游戏、免费包记录、缓存、手机遥控证书……）都会先写入名称唯一的临时文件，校验后才替换。崩溃、断电或磁盘已满都会保留之前的版本。
- **自动修复：** 上一个完好的版本保留为 `<文件>.bak`。启动时损坏的文件会从中恢复，损坏的文件保留为 `<文件>.corrupt`，程序会通知你。
- **Python 与 Flutter 同时运行：** 保存时只写入你修改过的设置，并保留另一个程序在此期间的更改（同一设置以较晚的保存为准）；已完成游戏列表会合并。
- **保存失败会提示：** 磁盘已满或没有写入权限时，现在会显示明确的提示，而不是悄悄失败。
- **日志中隐藏更多机密：** 手机遥控的令牌和配对码以及 IsThereAnyDeal 密钥也会被遮盖。
- **测试通过才发布：** 只有全部 Python 和 Flutter 测试通过后才会构建发布版本。
- **文档：** 已在全部 17 种语言中修正 README 的简介、横幅和标题；wiki 页面「数据与隐私」介绍了安全保存。
- **测试：** 新增 35 个测试（安全保存、借助共享测试数据与 Flutter 程序的设置兼容性、界面文本、安装程序 AppId），共 535 个。

## [1.0.1] – 2026-12-19

### 变更 – Design Alpha：用已复制文件列表代替旋转动画
- **Design Alpha 安装程序 – 实时文件列表：** 在安装页面上，Design Alpha 安装程序现在会在自动滚动的列表中显示刚刚复制的每个文件，并带有计数（*已复制 123 个文件*）。旋转的彗星已移除。普通安装程序不变。
- **测试：** 已更新安装程序测试，共 500 个。

## [1.0.0] – 2026-12-19

### 修复 – 抢先体验没被识别,错误的冷却
- **现在能识别抢先体验:** 0.9.8 对 Idle Medieval Tavern 仍显示“没有免费 SubID”。原因:每个 Steam 商店页面都带有一条提到购买框的样式规则,即使页面根本没有购买框,检查也把它当成了购买框。现在只认真正的购买框,所以列表显示 *没有购买选项的抢先体验 – 不再向新玩家出售*。当 `/api/appdetails` 对某个应用一无所知(已下架的游戏)时,也会读取商店页面本身,而不是显示“你的账户没有商店页面”。
- **封闭测试:** Gridiron、NightSpawn 等页面只提供 *申请访问* – 列表现在显示 *封闭测试 – 只能通过商店页面上的“申请访问”*。
- **限额由 Steam 决定,而不是我们的计数器:** 自带计数器(约每 90 分钟 30 个)只是估算 Steam 的限额;手动添加和另一个应用会让它跑在前面(它显示 32/30,而手动添加仍然可以)。当它显示“已满”时,仍会尝试下一个包:如果 Steam 接受,此后由 Steam 决定,直到它自己报告达到限额——那时才开始冷却。
- **测试:** 新增 8 个测试（`test_store_page_reason_real.py`），共 500 个。

## [0.9.9] – 2026-12-19

### 变更 – 更聪明的安装程序，可选新外观
- **先关闭正在运行的程序：** 安装前，Windows 安装程序会检查程序是否正从其安装文件夹运行，并询问是否关闭。它先温和地关闭（就像点击 X，让挂机干净地停止），6 秒后仍在运行则强制关闭。其他位置的便携版会继续运行。
- **更新时的桌面快捷方式：** 更新时会显示复选框 *保留桌面快捷方式*，如果快捷方式在桌面上则已勾选。取消勾选即会删除快捷方式。组合安装程序对两个程序都这样处理。
- **Design Alpha：** 额外的安装程序 `…-Setup-Design-Alpha.exe`，采用全新深色外观（背景图、欢迎页、淡入效果、安装时的动画）。安装的程序完全相同。
- **测试：** 新增 5 个安装程序测试（`test_combo_installer.py`），共 492 个；Windows 演练现在也会检查关闭和快捷方式。

## [0.9.8] – 2026-12-19

### 变更 – 每个没有免费许可证的游戏都有明确原因
- **用明确原因代替“没有免费 SubID”:** 商店页面上没有可添加的内容时,列表现在会说明原因:只是打折或有免费周末的游戏显示 *需付费 (17,49€, -75%)*,还有 *没有购买选项的抢先体验 – 不再向新玩家出售*、*已下架*、*尚未发售 (即将推出)*、*只能通过 Steam 客户端免费游玩* 或 *商店页面没有购买选项 – 已移除或在你的地区不出售*。付费游戏归入 *需付费* 组,一周后重新检查。 之前已跳过的条目保留旧文字,直到你使用 *重试已跳过*。
- **测试:** 新增 10 个测试（`test_no_free_sub_reason.py`），共 487 个。

## [0.9.7] – 2026-12-19

### 修复 – 搜索时的计数,窗口在正确的显示器上打开
- **搜索时的计数:** 在所有页面加载完之前,*已加载 / 总数* 用 *~* 标出 Steam 的总数(Steam 只是估算),*未完成* 只统计已经加载的游戏——和 *未完成* 标签页的数字一样,例如 *10,530 未完成 · ~13,104 尚未加载*。以前尚未加载的游戏也算作未完成(23,634 而不是 10,530)。进度行显示 *已加载: 11,600 / ~24,704*。
- **窗口在正确的显示器上打开:** 额外窗口(重新加载对话框、历史、许可证清理 …)和提示框会在程序窗口中央、同一台显示器上打开。以前 Windows 把它们放在主显示器左上角——程序在第二台显示器上全屏时,看起来就像崩溃了。
- **测试:** 新增 8 个测试（`test_dialog_place_and_counts.py`），共 477 个。

## [0.9.6] – 2026-12-19

### 变更 – 重试受保护的成就
- **按钮换了位置:** *重试受保护的* 不再夹在成就标签页中间,看起来像多了一个标签页。它现在只在 *已检查 – 受保护* 标签页中出现,隔开一点且不带数字:*🔁 重试 ▾* 会打开一个菜单,其中有 *所有受保护的游戏 (n)*。单个游戏可以右键 › *🔁 重试这个受保护的游戏* 送回 *未完成*。
- **测试:** 新增 4 个测试（`test_retry_protected_menu.py`），共 469 个。

## [0.9.5] – 2026-12-19

### 变更 – Free Packages 缓存变得易读
- **易读的缓存文件:** `free_cache.json`(Free Packages 搜索)和 `appdetails_cache.json`(价格、本体游戏)现在保存为整齐的列表:带缩进,每行一条,而不是一整行没完没了。可以用任何文本编辑器打开并向下滚动。现有文件会在下次保存时(任意搜索或 *🔄 重新加载*)变得易读。程序两种格式都能读取。
- **测试:** 新增 3 个测试（`test_readable_json.py`），共 465 个。

## [0.9.4] – 2026-12-19

### 新增 – 重试受保护成就、真正重新加载 Free Packages、行高亮
- **重试受保护:** 成就标签页新增按钮 *🔁 重试受保护 (n)*，与 Free Packages 中的 *重试已跳过* 相同。它把 *已检查 – 受保护* 中的每个游戏送回 *未完成*，下一次成就运行会按照 Steam 当前的列表重新检查。Steam 标为受保护（仅服务器）的成就仍然没有任何工具能解锁——重试只在游戏更新过或之前出过错时有用。
- **🔄 重新加载真正从零开始:** 一个小对话框会询问要清除什么：搜索缓存（列表、总数、成就数）、应用详情缓存（价格、本体游戏）、自动跳过的项目（收费、缺少本体游戏、没有免费包 …），以及可选的你自己手动跳过的项目。选择会被记住。已添加的游戏始终保留。在搜索整个商店时，计数器从 0 重新增长。而 *⚡ 全部加载* 则保留一切，只从上次搜索停下的地方继续。
- **高亮会消失:** 在列表之外任意位置（上方、按钮、另一个列表）或列表空白处点击，现在会取消高亮的行。从右键菜单中选择项目时会保留高亮。
- **更新错误重新显示:** 下载更新失败时，窗口会显示错误信息，而不是悄无声息地崩溃。
- **测试:** 新增 12 个测试（`test_retry_protected_reload.py`），共 462 个。

## [0.9.3] – 2026-12-19

### 修复 – Free Packages：免费本体、付费游戏、重试按钮
- **先领取免费本体：** 当 DLC 需要的本体游戏本身免费（免费游玩或 -100 % 限时赠送）时，程序会先添加本体，再添加 DLC，而不是永久跳过该 DLC。部分免费游戏（如 *Simutrans*）只能在 Steam 客户端中添加——此时 DLC 会注明，右键 › *在 Steam 中添加本体（客户端）* 会打开 Steam 的安装窗口（直接关闭即可，游戏会留在库中）。
- **跳过项会自动恢复：** 等待本体的 DLC 会在你拥有本体后自动回到 *待处理*。
- **不再尝试付费游戏：** Steam 的“免费”搜索也会列出免费周末或试玩中的游戏（如售价 17,49 € 的 *Battlefield 6*）。现在它们会在查找许可证之前就被标为 *需付费* 并跳过。
- **修复重试按钮：** *重试已跳过 ▾* 会打开菜单：全部已跳过的包（已拥有和手动跳过的除外）或某一类跳过原因，均显示数量。以前它只恢复“被拒绝”的包，看起来像没反应。“需付费”的项目一周后重新检查。
- **测试：** 新增 13 个测试（`test_free_base_and_paid.py`）。

## [0.9.2] – 2026-12-19

### 修复 – 缺少本体游戏的 DLC 和模组
- **正确识别本体游戏：** 现在也会检查社区模组（例如 *Turok 2: Rok Match*）——Steam 商店数据没有为它们列出本体游戏，因此程序从商店页面读取。当 Steam 的 app-details 服务繁忙时（每 5 分钟约 200 次请求），改为查询商店页面，DLC 不会再漏网。
- **空的 HTTP 500 不再被当作“可能的冷却”：** Steam 会用空的 HTTP 500 拒绝缺少本体游戏的 DLC。程序现在会立即检查商店；若缺少本体游戏，该包会被永久跳过（*needs the base game … – Steam refused the claim*），且不计入冷却判断。如果 Steam 返回了自己的提示语，会原样显示。
- **已跳过的保持跳过：** 点击 *重试所有被拒绝的* 后，已保存为跳过的包不会再带着旧的 *错误* 标签出现在 *待处理* 标签页顶部。手动领取单个包也使用相同的检查。
- **测试：** 新增 13 个测试（`test_dlc_base_game.py`），共 437 个。

## [0.9.1] – 2026-12-19

### 新增 – 随电脑启动并在重启后继续
- **开机自启：** *设置 › 随电脑启动* 会为此版本添加登录项（Windows 注册表 *Run*、Linux 自启动文件夹、macOS LaunchAgent；无需管理员权限）。选项：*然后继续挂机*（开）会等待 Steam 运行再加一段缓冲时间（60 秒，可调），并在重启前正在运行时重新启动游戏时长和/或成就；*最小化*（开）。停止按钮会清除记录（`resume.json`，两个版本共用）；关闭窗口不会，因此停电或 Windows 更新重启不再中断长时间挂机。
- **测试：** 新增 13 个测试（`test_autostart.py`），共 424 个。

## [0.9.0] – 2026-12-19

### 文档 – 完整 Wiki
- **17 种语言的 12 个 Wiki 页面：** 安装、入门、游戏时间、成就、Free Packages、附加工具、手机遥控、设置参考（每个设置及其默认值）、数据与隐私、常见问题与故障排除、开发者指南。
- **始终最新：** 每次修改功能或设置都会在同一个 pull request 中更新 Wiki；新测试（`tests/test_wiki.py`）检查每个页面都存在于所有语言中，且 Wiki 链接有效。
- **程序本身没有任何变化。**

## [0.8.9] – 2026-12-19

### 修复 – 断网后 Free Packages 会继续运行
- **不再误报错误:** 断网时，包不再被标记为失败（“store page network error”）。程序发现完全连不上 Steam，会显示“📡 无网络 0:12:34”并等待。
- **自动继续:** 每 10–60 秒检查一次，网络恢复后立即从同一个包继续；日志会记录何时断开、何时恢复。断网不再算作 Steam 拒绝，因此既不会误触冷却，也不会自动跳过正常的包。
- **商店扫描:** 断网不再耗尽扫描的重试次数——扫描会暂停，并从中断处继续。
- **测试:** 新增 10 个测试（`test_offline_resume.py`），共 406 个。

## [0.8.8] – 2026-12-19

### 文档 – Wiki 暂时撤回
- **发布得太早：** 为了让 v0.8.9 先发布，v0.8.7 的 Wiki 暂时撤回。它会在 v0.9.0 中完整回归。
- **程序本身没有任何变化。**

## [0.8.7] – 2026-12-19

### 文档 – 完整 Wiki
- **17 种语言的 12 个 Wiki 页面：** 安装、入门、游戏时间、成就、Free Packages、附加工具、手机遥控、设置参考（每个设置及其默认值）、数据与隐私、常见问题与故障排除、开发者指南。
- **始终最新：** 每次修改功能或设置都会在同一个 pull request 中更新 Wiki；新测试（`tests/test_wiki.py`）检查每个页面都存在于所有语言中，且 Wiki 链接有效。
- **程序本身没有任何变化。**

## [0.8.6] – 2026-12-19

### 文档 – 社区标准和 Wiki
- **社区文件：** 新的行为准则、贡献指南、安全策略（如何私下报告漏洞）、无障碍声明和支持页面 – 全部提供 17 种语言。
- **GitHub 模板：** 错误报告和功能请求表单、私密安全报告链接以及拉取请求检查清单。
- **Wiki：** 首页、安装和常见问题，共 17 种语言；页面位于 `docs/wiki/`，每次推送都会自动复制到 GitHub Wiki。
- **程序本身没有任何变化。**

## [0.8.5] – 2026-12-19

### 新增 – 统计仪表板
- **新的“统计”页面：** 游戏数量、已玩与从未启动、总游戏时长、每款已玩游戏的平均值和中位数、游戏时长分布图以及你玩得最多的游戏。成就：已解锁/总数、完美游戏、已开始的游戏和平均完成度。
- **像 SteamDB 一样的账户价值：** 按原价、现价和史低价（IsThereAnyDeal 密钥）计算的库价值、从未玩过的游戏价值、整体每小时价格、已舍入到 0.00 €/小时的游戏数量，以及两个列表：最贵的小时和接近 0.00 €/小时的游戏。“加载价格”无需 API 密钥即可获取商店价格；自己的价格始终优先。
- **测试：** 新增 6 个测试（`test_stats_dashboard.py`），共 396 个。

## [0.8.4] – 2026-12-19

### 安全 – 更安全的更新与手机遥控
- **经过校验的更新：** 内置更新程序只通过 HTTPS 从 GitHub 下载，核对 GitHub 为每个发布文件公布的 SHA-256 校验和，不匹配的文件会被拒绝——这一切都发生在安装程序以管理员权限启动之前。下载内容现在放进一个全新的专用临时文件夹，文件名也无法再指向文件夹之外。
- **手机遥控：** 错误响应不再包含内部错误文本（它可能暴露电脑上的文件夹名称），错误代码尝试的记录也设了上限，大量地址猜测不会占满内存。
- **已核查代码扫描：** GitHub 代码扫描（CodeQL）的全部 118 条结果都已逐一查看，均为误报：所谓“不受控”的路径来自你自己的设置、环境变量、测试和构建脚本，而且程序始终不经过 shell 启动。唯一值得加固的一处已修复：Linux AppImage 的位置只有在确实指向 `.AppImage` 文件时才会被采用。
- **测试：** 新增 6 个更新下载测试（校验和错误、外部主机、重定向、不安全的文件名）。

## [0.8.3] – 2026-12-19

### 新增 – 挂机目标“每小时价格”
- **每款游戏的新目标：**不再只用一个固定目标时长，每款游戏可以一直运行，直到每小时价格达到目标（设置 › 目标）。默认 0.00 €：游戏运行到 价格 ÷ 小时数 四舍五入为 0.00 €（低于 0.005 €），例如 0.49 € → 98 小时，1.79 € → 358 小时。可选的上限可避免昂贵游戏需要数千小时。免费游戏和没有价格的游戏不参与。
- **四种价格来源：**Steam 原价（默认）、含折扣的当前价格、Steam 史低价（IsThereAnyDeal，需要你自己的免费密钥；没有则使用原价）或仅用你自己的价格。商店价格无需 API 密钥，并在 `prices_cache.json` 中缓存一天。
- **自定义价格：**右键游戏 › “填写我的价格”或导入 CSV（`AppID;价格` 或 `名称;价格`）。自定义价格始终优先，保存在两个应用共用的 `own_prices.json` 中。概览会显示每款游戏自己的目标（例如 12.3 / 98）。
- **测试：** 新增 8 个测试（`test_price_target.py`），共 384 个。

## [0.8.2] – 2026-12-19

### 安全 – 证书改由成熟的库生成
- **不再使用自研密码学：** 手机遥控的密钥和证书现在由 `cryptography` 包（OpenSSL）生成，不再使用我们自己的椭圆曲线计算。
- **对你没有任何变化：** 文件相同，已配对的手机继续可用，只有本来就该换新证书时指纹才会改变。
- **从源码运行：** `start.bat` / `start.sh` 缺少 `cryptography` 时会自动安装；没有它时遥控以不加密方式运行，并在日志中说明。
- **测试：** 重写了证书测试（用 OpenSSL 校验），共 376 个。

## [0.8.1] – 2026-12-19

### 变更 – 更聪明的剩余时间估算（ETA）
- **分阶段计算 Free Packages：** 估算会把待处理列表分成预计领取和快速跳过（从你的运行中学习），起点不再是应用自己的计数器设置，而是 Steam 的真实上限：约每 90 分钟 30 个许可证（≈ 每小时 20 个）。之后改用你实测的速度；最近几天的权重更高。
- **每日节奏：** 程序会学习它实际在哪些时段运行。完成时间现在是真实的日历日期，而不是“假如电脑从不休眠”。
- **悬停查看说明：** 把鼠标指向 ETA 卡片即可看到每个阶段：待处理包、预计领取和跳过、实测速度、纯运行时间、你的节奏以及现实的范围。
- **游戏时长与成就：** Free Packages 运行时，卡片还会显示包含后续还会加入的游戏在内的时间。成就会从已完成的游戏中学习启动时间和每个成就的秒数（一个极小的线性模型——一个人工神经元）。
- **共享学习文件：** 两个程序读写同一个 `eta_stats.json`（版本 2），并保留彼此的数据。
- **测试：** 新增 5 个，共 376 个。

## [0.8.0] – 2026-12-19

### 新增 – 可选的库整理、更聪明的免费许可清理
- **整理收藏夹（可选）：**设置中的新按钮会按你勾选的规则额外创建 Steam 收藏夹：商店主类型、游戏时长（从未 / 不到 1 小时 / 1–10 小时 / 超过 10 小时）、已安装在本机、免费许可 / 应用、成就 100 %。默认不做任何事。你自己的收藏夹和排序绝不会被改动：应用只写入和删除它自己创建的收藏夹（以名称前缀标识）。Steam 必须关闭，每次写入前都会先备份，“恢复备份”可还原。
- **免费许可清理能识别包里是什么：**新增从 Steam 商店读取并缓存 30 天的“类型”（游戏、试玩版、DLC、软件、其他）和“成就”列，还可按类型筛选，例如只看“试玩版”。
- **有成就的游戏受保护：**“保护有成就的游戏”默认开启。这类许可显示为灰色、无法勾选，删除时会被跳过：有成就的免费游戏保留，试玩版可以删掉。
- **测试：** 新增 12 个测试（`test_collections_tidy.py, test_license_cleanup.py`），共 371 个。

## [0.7.9] – 2026-12-19

### 修复 – 运行中游戏的时长显示过高
- **运行中游戏的时长:** 游戏挂机时,概览会把整段运行时间加到 Steam 的数字上。但库每隔几分钟就会重新加载,而 Steam 的数字已经包含了部分运行时间——于是被重复计算。比如某个游戏显示 30.8 / 26 小时,实际只有 25.9 小时,看起来像是目标停止没有生效。停止本身一直是正确的(每个游戏只运行到目标 + 6 分钟)。现在列表显示 *开始时的时长 + 已运行时间*(只有 Steam 的数字更高时才采用它)。
- **测试:** 新增 3 个测试(`test_live_hours.py`),共 348 个。

## [0.7.8] – 2026-12-19

### 新增 – 存档管理
- **存档：**设置中的新按钮会列出本机上有 Steam 云存档的每个游戏（文件数、大小、最后修改）。可将所选或全部游戏以 ZIP 文件备份到你选择的文件夹，每个游戏保留最新 N 份，并可还原任意备份。要迁移到另一台电脑，复制该文件夹，在那边选中后还原。两个应用使用相同的 ZIP 格式。
- **安全还原：**每次还原前都会先备份当前文件（这些安全副本永不清理），不在备份中的文件保持不动，ZIP 中的不安全路径会被拒绝，Steam 仍在运行时应用会发出提醒。
- **修复：**自 v0.7.6 起，数据文件夹旁的“打开”按钮显示的是磁盘空间按钮的文字。
- **测试：** 新增 12 个测试（`test_savegames.py`），共 345 个。

## [0.7.7] – 2026-12-19

### 安全 – 加密的手机遥控
- **使用 PC 自有证书的 HTTPS：** 手机遥控现已加密（TLS）。程序首次启动时生成自己的证书，两个程序共用（`config.json` 旁的 `remote_tls_cert.pem`）。
- **证书固定：** 二维码包含证书指纹。应用只接受该证书，因此同一 Wi-Fi 中的任何人都无法窃听或冒充你的 PC。*设置 → 手机遥控* 显示指纹。
- **新证书由你决定：** *从不*、*每次启动*（默认）或 *每 X 天/周*。已配对的手机会凭二维码中的密钥自动接受新证书——无需重新扫码。
- **浏览器：** 网页遥控对每个证书提醒一次（自签名），这是正常的。加密可以关闭。
- **测试：** 新增 11 个，共 344 个。

## [0.7.6] – 2026-12-19

### 新增 – 磁盘空间与安装
- **磁盘空间与安装：**设置中的新按钮会打开一个窗口，显示每个 Steam 库文件夹（剩余空间和占用条）、按大小排列的已安装游戏及最后游玩日期，以及“打开文件夹”和“在 Steam 中卸载”按钮（卸载由 Steam 完成）。
- **残留：**已不再安装的游戏的着色器缓存和创意工坊文件，以及中断的下载和临时文件夹，并显示大小。选中的残留只会移到回收站（Windows、macOS、Linux），绝不会永久删除，也绝不会是游戏文件夹。
- **测试：** 新增 7 个测试（`test_storage.py`），共 333 个。

## [0.7.5] – 2026-12-19

### 新增 – 愿望单与特惠提醒
- **愿望单：**Free Packages 标签页中新的“愿望单 …”按钮会显示你的 Steam 愿望单，包括今日价格、折扣和每个特惠的结束时间，折扣最大的排在最前。双击打开商店页面。
- **特惠提醒：**可设置最低折扣（默认 50 %）和/或价格上限，以及检查间隔（小时，0 = 关闭）。新的特惠在每个价格下只写入日志一次；特惠结束后该游戏会被遗忘，下次特惠会再次提醒（`wishlist_alerts.json`）。无需 Free Packages 登录，但愿望单必须公开或填写 Web API 密钥。
- **测试：** 新增 8 个测试（`test_wishlist.py`），共 326 个。

## [0.7.4] – 2026-12-19

### 新增 – 一次激活多个 Steam 密钥
- **激活密钥：**Free Packages 标签页中新的“激活密钥 …”按钮会打开一个窗口。粘贴任意文本（邮件、捆绑包页面、列表），应用会找出其中所有 Steam 密钥，并使用 Free Packages 登录，每隔几秒依次在你的账户中激活。
- 每个密钥都会显示结果（已激活、已拥有、无效、已被使用、缺少本体游戏、锁区 …）。达到 Steam 每小时上限时应用会停止，其余保持“等待”。历史文件 `keys_redeemed.json` 只保存缩短后的密钥（`ABCDE-*****-*****`）。
- **测试：** 新增 8 个测试（`test_key_redeem.py`），共 318 个。

## [0.7.3] – 2026-12-19

### 新增 – Steam 自带的 steamclient64.dll
- **Steam 自带的库：** 除了游戏附带的 `steam_api64.dll`，应用现在也可以通过 Steam 客户端自己的 `steamclient64.dll` 与 Steam 通信（与 Steam Achievement Manager 相同）。它始终与你的 Steam 版本匹配，完全不需要安装任何游戏。
- *自动*（默认）继续使用游戏的 `steam_api64.dll`，只有找不到时才改用 Steam 自带的库。*始终使用 Steam 自带*（设置）每次都使用它。
- **测试：** 新增 8 个测试（`test_steamclient.py`），共 310 个。

## [0.7.2] – 2026-12-19

### 新增 – 你自己玩时暂停
- **你自己玩时暂停：** 应用每 10 秒检查哪些 Steam 应用正在运行（Windows 注册表，Linux 上为 registry.vdf）。如果有一个不是本应用启动的游戏在运行，游戏时间、成就和挂卡都会暂停——它们的游戏停止，被中断的游戏带着已运行的时间回到队列最前面。
- 你的游戏关闭约 20 秒后，一切自动继续。始终运行的工具（Wallpaper Engine、SteamVR、运行库、Linux 运行时）不算在内；可在 *不算作在玩* 中添加更多 AppID。默认开启，可在设置中关闭。
- **测试：** 新增 8 个测试（`test_play_detect.py`），共 302 个。

## [0.7.1] – 2026-12-19

### 新增 – 挂卡（集换式卡牌）
- **挂卡：** 游戏时间视图中的新按钮 *集换式卡牌* 会（用 Free Packages 标签页的登录）读取你在 steamcommunity.com 上的徽章页面，列出所有仍有卡牌掉落的游戏，剩余最少的排在前面。
- *开始挂卡* 会同时运行最多 N 个这些游戏（默认 4 个），每隔几分钟（默认 20 分钟）重新读取徽章页面，停止已无掉落的游戏并启动下一个，直到没有剩余掉落。已排除的游戏会被跳过；挂卡与其他模式共享 Steam 的 32 个游戏上限。
- **测试：** 新增 10 个测试（`test_card_farming.py`），共 294 个。

## [0.7.0] – 2026-12-19

### 新增 – 清理免费许可证
- **清理免费许可证：** Free Packages 选项卡中的新按钮 *清理免费许可证 …* 会列出 Steam 允许你移除的免费许可证（与 Steam › 账户 › 许可证 中的列表相同），并提供搜索和 *仅限本应用领取的* 筛选。
- 勾选若干行并确认后，它们会逐个移除，中间稍作停顿。不会自动移除任何内容。已移除的包不会再被 Free Packages 或守望模式领取；只有在仍免费时才能重新领取。
- **测试：** 新增 6 个测试（`test_license_cleanup.py`），共 289 个。

## [0.6.9] – 2026-12-19

### 新增 – 限时免费领取的守望模式
- **守望模式：** Free Packages 选项卡中新增的一行会每隔几小时（间隔由你设定，0 = 关闭）询问 Steam 商店当前哪些付费游戏正以 100 % 折扣赠送（领取后永久保留），并在应用打开期间自动领取新的。免费游玩（F2P）游戏不在其列。
- 它遵守你的激活上限，跳过你已拥有、已领取或已跳过的游戏；如果自动领取已关闭或你尚未登录，则只报告发现的内容。*立即检查* 可马上运行；这一行会显示下次和上次检查时间。默认关闭；两个应用共用 free_watch.json 文件。
- **测试：** 新增 7 个测试（`test_free_watch.py`），共 283 个。

## [0.6.8] – 2026-12-19

### 新增 – 自然地解锁成就
- **自然解锁:** 设置中的新开关会先解锁最常见的成就——按全球拥有该成就的玩家比例排序——让你的资料像真实玩家一样逐步填满,而不是按游戏内部顺序。
- **随机间隔:** “间隔”旁新增“至”字段。若它大于间隔,两次解锁之间的每次停顿都会在两者之间随机(例如 5–30 分钟)。预览和确认提示都会说明。两项默认关闭,原有行为保持不变。
- **测试：** 新增 4 个测试（`test_natural_unlock.py`），共 276 个。

## [0.6.7] – 2026-12-19

### 新增 – 每个游戏的成就视图(单独解锁或重新锁定成就)
- **右键点击游戏 → 显示成就:** 窗口列出该游戏的全部成就,包括状态、说明、你的解锁时间以及全球拥有该成就的玩家比例。带搜索和“全部 / 已解锁 / 未解锁”筛选。文字使用你的 Steam 客户端语言。
- **只解锁或重新锁定你选中的成就** —— 有确认提示,立即保存到 Steam。重新锁定(与 Steam Achievement Manager 相同)也会清除解锁时间。受保护的 🔒 成就(只有游戏服务器能修改)会被跳过。自动运行仍然永远不会自行改动成就。
- **工作原理:** worker 新增两种模式:`--list-achievements` 以及带成就名的 `--unlock` / `--lock`;读取或保存时,Steam 会显示游戏运行几秒钟。
- **测试：** 新增 8 个测试（`test_achievement_view.py`），共 272 个。

## [0.6.6] – 2026-12-19

### 新增 – Free Packages：仅限免费赠送，真正排除试玩版
- **仅限免费赠送（−100 %）：** 新筛选器会排除本来就永久免费的游戏（Free to Play），只保留限时免费赠送——领取后永久归你。程序在领取前会先询问 Steam 商店（答复在 `appdetails_cache.json` 中保存一周）。
- **真正排除试玩版：** 关闭*试玩版*后，从 Steam 搜索中漏网的试玩版现在也会根据商店信息识别并排除。两个筛选器都只是隐藏包，不会保存为已跳过；关闭即可全部恢复。
- **测试：** 新增 5 个测试（`test_cost_filter.py`），共 264 个。

## [0.6.4] – 2026-12-19

### 安全 – Steam 登录 Cookie 存入 Windows 凭据管理器
- **不再以明文保存 Cookie：** 在 Windows 上，Free Packages 所需的两个 Steam Cookie（`sessionid`、`steamLoginSecure`）现在保存在 Windows 凭据管理器中（*控制面板 › 凭据管理器 › Windows 凭据*，条目 `SteamIdleAutomation/FreePackagesCookies`），并用你的 Windows 登录加密。`config.json` 里只剩空字段，因此复制或同步的数据文件夹不再带着你的 Steam 登录。
- **自动迁移：** 旧版本留在 `config.json` 中的 Cookie 会在下次启动时移过去并从文件中删除。两个程序共用这个条目，登录一次即可。关闭*保存 Cookie* 会删除该条目。macOS 和 Linux 暂时保持原有行为。
- **测试：** 新增 7 个测试（`test_credstore.py`），共 259 个。

## [0.6.3] – 2026-12-19

### 新增 – 受保护成就与退款保护
- **跳过受保护成就：** 有些成就只能由游戏自己的服务器授予（Steam Achievement Manager 称之为*受保护*）。程序从 Steam 的本地缓存（`appcache/stats/UserGameStatsSchema_<AppID>.bin`）读取它们，不再尝试解锁，并在只剩受保护成就时把游戏算作完成。列表中显示为 `🔒 n`。
- **退款保护：** Steam 会为购买后 14 天内且游玩不足 2 小时的游戏退款。程序首次看到的游戏现在会保持不动，直到过了 14 天或达到 2 小时，因此挂机永远不会吃掉你的退款机会。程序会记住首次看到每款游戏的时间（`first_seen.json`，两个程序共用）；第一次启动时所有游戏都算旧游戏，所以不会扣留任何游戏。免费许可不计入，手动启动游戏仍然可行。设置：*退款保护*（开），天数和小时可调。
- **测试：** 新增 8 个测试（`test_refund_protected.py`），共 252 个。

## [0.6.2] – 2026-12-19

### 新增 – Free Packages：领取前检查
- **直接从 Steam 账户获取已拥有内容：** 向 Steam 发送一次请求（`/dynamicstore/userdata`）即可得到你拥有的全部应用和礼包，以及愿望单和忽略列表。已经拥有的内容不再尝试领取。设置：*从 Steam 账户获取拥有情况*（开）。
- **预先检查：** 领取前程序会询问 Steam 商店：该礼包是否是你没有本体的 DLC 或原声音乐，或者你的账户是否根本没有它的商店页面（锁区、已下架）。这类礼包会立即跳过并连同原因保存，因此不会占用每 90 分钟约 30 次的激活名额。结果缓存一周（`appdetails_cache.json`）。设置：*预先检查*（开）。
- **新筛选：** *排除已忽略的游戏*（开）和 *仅愿望单*（关）。它们只是隐藏礼包，不会保存为已跳过；关闭后全部恢复。
- **测试：** 新增 9 个测试（`test_store_userdata.py`），共 244 个。

## [0.6.1] – 2026-12-19

### 新增 – Linux 和 macOS 便携版
- **Linux AppImage:** 每个版本现在都包含 `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` 和 `…-linux-arm64-Portable.AppImage`——一个文件,`chmod +x`,双击。不安装任何东西;`.tar.gz` 和 `.deb` 保持不变。
- **macOS 便携 ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` 包含与 `.dmg` 相同的临时签名 `SteamIdleAutomation.app`,外加一份简短的 *First Launch* 说明。解压后放在任意位置并启动(首次:右键 → *打开*)。
- **数据文件夹位于 AppImage 旁边:** AppImage 从每次启动都会变化的临时文件夹运行。程序现在把 `.AppImage` 文件所在的文件夹当作自己的文件夹,因此 *数据文件夹 → 程序旁边* 以及放在旁边的 `libsteam_api.so` 都能正常工作。
- **每个拉取请求都会检查:** 新的检查会构建并测试 AppImage(x86_64 + ARM64)和 macOS ZIP。新增 4 个测试(`test_portable_builds.py`)。

## [0.6.0] – 2026-12-19

### 修复 – Free Packages：Steam 的真实上限和清晰的错误信息
- **不再循环重新登录：** Steam 返回的 HTTP 403 现在表示*此包对你的账户不可用*（区域锁定或已下架），而不是*已退出登录*。以前只要有一个这样的包（例如 SubID 105502），应用就会重新登录成千上万次。此外，如果 10 分钟内会话续期 3 次，紧急制动会停止流水线。
- **Steam 的真实上限：** 每 90 分钟约 30 个免费许可，而不是每小时 50 个。应用会自己统计激活次数（两个程序共享），并在 Steam 拒绝之前自动暂停。设置：*Steam 上限：最多激活数* 和 *每（分钟）*，0 = 关闭，可自由调整。新安装从 30 / 90 开始；已有安装保持 50 / 60，直到你修改。
- **全部 84 个 Steam 结果代码：** 每个响应先按编号归类（已拥有、上限、缺少本体游戏、不可用、临时、账户），备注列以应用语言显示 Steam 的信息；如果 Steam 返回错误页面，则逐字显示。需要本体游戏或有区域锁定的包会立即跳过，而不是反复重试。
- **更小的日志：** 超过 10 MB 时，日志文件会重命名为 `.1`（最多保留 3 个旧文件）。
- **日志上限可自选（日志页）：** 可按任意大小拆分日志或从不拆分，保留任意数量的旧分段（0 = 全部保留，最旧的先删除）。提示说明：不拆分就不会自动删除任何内容，只有“清空文件”才能腾出空间。“清空文件”现在也会删除旧分段；日志级别已从设置移到日志页。
- **测试：** 新增 21 个测试（`test_claim_limits.py`），共 231 个。

## [0.5.9] – 2026-12-18

### 新增 – 每一列都有搜索框
- **按列搜索：** 每个表格现在在列标题旁都有一排搜索框——在 *名称*、*AppID*、*游戏时间*、*状态* … 中输入，只保留匹配的行。多个框可同时使用。
- **简单的搜索规则：** 普通文字（不分大小写和词序），`!demo` 隐藏匹配项，`>20`、`<5`、`>=`、`<=`、`=` 和 `5..10` 比较单元格中的第一个数字（小时、%、成就），`a | b` 匹配任一项。*Esc* 清空搜索框；启用的搜索框会高亮。
- **位置：** 库表格（⏱ 游戏时间 / 🏆 成就）和 🎁 Free Packages 表格。设置筛选时运行中的游戏仍会实时更新；*#* 列保留在完整列表中的位置。
- **测试：** 新增 10 个测试（`test_column_filter.py`），共 209 个。

## [0.5.8] – 2026-12-18

### 新增 – Windows 组合安装程序
- **一个安装程序装两个程序：** 新的 `SteamIdleAutomation-v…-Combo-Setup.exe` 一次安装 Python/Tkinter 和 Flutter/Dart。每个程序保留各自的名称、文件夹、开始菜单项、卸载程序和更新检查——组合安装程序只是依次静默运行两个普通安装程序。
- **同时也是更新程序：** 再次运行时，会在原文件夹、为相同用户更新已安装的程序。*准备安装* 页面显示将要发生的操作，例如 *更新 0.5.7 → 0.5.8* 或 *全新安装*。
- **可选择：** 默认两个都勾选；取消不需要的那个。桌面图标和 *安装后启动* 为可选项。
- **每个安装程序也是更新程序：** Python/Tkinter 和 Flutter/Dart 安装程序现在会识别已有安装，只询问必要内容——不再显示许可、文件夹、开始菜单或任务页面。它们保留文件夹、快捷方式和安装模式，关闭正在运行的程序，并在原地更新前显示 *更新 0.5.7 → 0.5.8*。设置和进度保持不变。
- **每个 pull request 都会检查：** Windows 测试用替身安装程序构建组合安装程序，运行两次（安装、更新），并检查两个文件夹中的两个独立程序。

## [0.5.7] – 2026-12-18

### 新增 – 手机遥控
- **用手机控制：** *设置 → 手机遥控*。开启后扫描二维码，手机浏览器即显示概览：进度、剩余时间、运行中的游戏，以及 ⏱ 游戏时长、🏆 成就和 🎁 Free Packages 的启动/停止。
- **像应用一样放在主屏幕：** iPhone *分享 → 添加到主屏幕*，Android *安装应用*。深色 Steam 风格，英语和德语。
- **列表和单个游戏：** 带搜索和筛选的游戏时长、成就和 Free Packages；一键启动或停止单个游戏；修改并行游戏数量；查看日志。
- **通知：** 运行开始、完成或停止，游戏达到目标，已添加包。
- **安全：** 默认关闭。每个请求都需要 8 位配对码；输错 10 次锁定该地址一分钟；*新配对码* 断开所有手机。成就仅在手机上确认后开始。在外面：Tailscale。
- **两个程序共用一个遥控：** Python/Tkinter 和 Flutter/Dart 提供相同的页面和相同的 API。
- **为原生应用做好准备：** 有文档、带版本的 API（`docs/REMOTE_API.md`），包含功能列表、用于推送通知的事件流，以及应用可读取的二维码格式。
- **测试：** 新增 13 个测试（`test_remote_server.py`），共 191 个。

## [0.5.6] – 2026-12-18

### 修复 – 按启动顺序的单一列表，以及成就的标签页
- **启动时不再隐藏游戏：** 设置目标游戏时长时，只有 Steam 的真实时长决定是否完成。以前运行留在 `done.json` 中的游戏显示为未完成，启动时却被悄悄跳过（例如 30 个游戏停在 26 小时中的 25.x 小时）。
- **一个列表，从上到下处理：** 在 ⏱ 游戏时长中，运行中、等待中和未完成的游戏按所选顺序共用一个列表。运行中的游戏不再跳到顶部的单独区块，而是按时长排在相应位置并实时上移。
- **成就标签页：** 表格上方有 *全部 / 未完成 / 已完成 / 已检查 – 受保护 / 已跳过*，与 Free Packages 相同。它们取代了单独的“显示列表”窗口。
- **Free Packages：** “已跳过”链接打开“已跳过”标签页，而不是单独窗口；“重试被拒绝的”位于标签页旁。
- **测试：** 共 178 个。

## [0.5.5] – 2026-12-18

### 新增与修复 – 游戏时长排序，并在目标处可靠停止
- **⏱ 游戏时长的排序：** 表格上方新增“排序”框：*剩余时间最少优先*（默认 – 最接近目标的游戏先开始）、*剩余时间最多优先*、*名称 A → Z / Z → A* 和 *随机*（可*重新打乱*）。表格和启动队列按同一顺序排列，并保存为 `playtime_order`。
- **等待中的游戏按真实启动顺序显示：** 以前表格按名称排列，接下来的游戏看起来是随机的。现在下一个要启动的游戏始终在最上方。
- **新游戏保持顺序：** 自动刷新找到的游戏会插入所选顺序，而不是加到末尾。
- **绝不超过目标：** 等待中的游戏每次刷新都会获取最新游戏时长，在别处获得时长的游戏不会再以旧的、过长的剩余时间重新启动。已达到目标的游戏会被移出，永不启动。
- **测试：** 新增 12 个测试（`test_playtime_order.py`），共 175 个。

## [0.5.4] – 2026-12-18

### 修复 – 重新识别整个游戏库（1500+ 款而不是约 600 款）
- **新的 Steam 缓存格式：** 新版 Steam 客户端不再把本地应用列表保存在一个文件（`appcache/appinfo.vdf`）中，而是拆成 256 个小文件（`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`）。应用不认识这种格式，找不到任何本地游戏，只显示 Steam Web API 返回的内容（约 600 款已购买和玩过的游戏）。免费许可、从未玩过的免费游戏、本地 Steam 客户端中的工具和软件现已恢复。
- 使用单个文件的旧版 Steam 客户端仍可正常使用。
- **测试：** 新增 2 个，共 163 个。

## [0.5.3] – 2026-12-18

### 新增 – 拥有独立名称、更新日志和更新检查的独立程序
- **处处清晰的名称：** 窗口标题、Windows“应用和功能”、开始菜单和桌面快捷方式现在显示 *Steam Idle Automation v0.5.3 (Python/Tkinter)*。更新时会替换旧的“(Python)”快捷方式。
- **独立更新日志：** 即本文件。Flutter/Dart 程序有自己的日志（`CHANGELOG-Flutter.md`）。
- **更新检查：** 启动时查找更新的发布，只显示本程序的变化。*立即更新* 会下载并启动本程序自己的 Setup；便携版会打开下载页面。设置：*启动时检查新版本* 和 *立即检查更新*。
- **新文件名：** `…-Python-Tkinter-Setup.exe`、`…-Python-Tkinter-Portable.exe`、`…-Python-Tkinter-macos-arm64.dmg`、`…-Python-Tkinter-linux-….tar.gz/.deb`。
- **测试：** 新增 7 个测试（`test_updater.py`），共 161 个。

## [0.5.2] – 2026-12-16

### 修复 – 干净的 Windows 安装包、真实的成就数量和正确的版本号
- **Python 版和 Flutter 版不再互相覆盖：** 两个 Windows 安装程序使用相同的 AppId、文件夹和快捷方式名称，安装一个会替换另一个，快捷方式可能打开错误的应用。Python 版现在有自己的 AppId、文件夹和快捷方式 *Steam Idle Automation (Python)*；Flutter 版安装为 *Steam Idle Automation (Flutter)*，并清除其文件夹中旧的 Python 残留。
- **清晰的文件名：** `…-Flutter-Setup.exe`、`…-Flutter-Portable.zip`、`…-Python-Setup.exe` 和 `…-Python-Portable.exe`。
- **为整个游戏库加载成就数量：** Flutter 应用过去逐个游戏向 Steam 查询（约 1,800 个请求同时发出），Steam 限制了大部分请求，这些游戏一直显示 *待处理 (?)*。现在像 Python 应用一样每次请求 100 个游戏，被限流的请求会间隔重试，没有成就的游戏（专用服务器、工具）也能正确识别。
- **到处都是正确的版本：** 窗口标题和侧边栏曾固定显示 *v2.2* / *v2.3*，现在版本只来自一个常量。
- **测试：** 2 个新的 Flutter 测试（`ach_counts_test.dart`），共 43 个。

## [0.5.0] – 2026-12-15

### 新增 – Python 应用：Free Packages 的列表排序、状态标签和可点击卡片
- **列表排序**提供与 Flutter 应用相同的 8 种选项：成就（多/少优先）、名称 A–Z / Z–A、AppID（最新/最旧优先）、状态和随机。只重新排列已加载的内容——不会重新扫描商店。
- **状态标签**位于 Free Packages 表格上方：*全部*、*待处理*、*已添加* 和 *已跳过*，各带数量。
- **可点击卡片：** *匹配* 显示全部，*已添加* 跳到已添加的，*剩余时间* 跳到待处理的。
- **独立的商店扫描顺序**（相关性、最新、最佳评价），保存为 `free_store_sort_by`。旧设置会自动迁移，两个应用对 `free_sort_by` 的理解从此一致（列表排序）。
- **保存时保留另一个应用的设置：** Python 应用保存 `config.json` 时不再丢弃只有 Flutter 应用使用的键。
- **测试：** 8 个新测试（`test_free_view.py`），Python 测试共 154 个。

## [0.4.1] – 2026-12-14

### 修复
- **修复 Windows 10/11 HiDPI 与多显示器最大化时点击右上角关闭 (X) 穿透关闭后方窗口的问题 (`src/steam_idle/app.py`)：**
  - 在创建 `tk.Tk()` 前启用原生 Windows **Per-Monitor V2 DPI Awareness**，并通过 `get_ui_scale()` 缩放窗口尺寸与表格行高，消除混合缩放下最大化右上角命中偏差导致误关后方浏览器窗口的问题，同时让 4K 画面更清晰。
  - 在 `on_close()` 中加入防重入保护（`_closing`）及 50 ms 延迟 `root.destroy()`，确保 Windows 在销毁窗口前完整结束 `WM_NCLBUTTONUP` 事件周期。

## [0.4.0] – 2026-12-14

### 新增与改进
- **免费礼包到游戏时长与成就的实时推送 (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`)：**
  - **🎁 Free Packages** 线程成功领取的每个礼包（持续流水线、冷却提前探测或右键单个领取）现在都会**立即实时（0 ms）**同步到 **⏱ Playtime** 和 **🏆 Achievements** 的列表、统计计数和预计完成时间（ETA）中——即使处于空闲状态，也无需等待手动刷新或 Steam Web API 缓存。
  - 运行中的调度器会直接将新游戏加入实时队列（保持当前成就排序），而处于 **⏸ Standby** 的调度器会在 2.5 秒的短暂本地许可同步延迟后自动唤醒。
  - `_merge_live_library()` 会在 Steam Web API 延迟返回时保留刚刚实时推送的游戏，仅含 SubID 的导入则会自动安排后台库同步。

## [0.3.9] – 2026-12-14

### 新增与改进
- **失焦后依然保持深色的 Windows 10/11 标题栏 (`src/steam_idle/app.py`)：** 为主窗口及所有对话框应用原生 DWM 属性（`DWMWA_USE_IMMERSIVE_DARK_MODE`、`DWMWA_CAPTION_COLOR = #171a21`），不再在切换窗口时变白。
- **更干净的下拉框显示（无残留蓝色选中高亮）(`src/steam_idle/app.py`)：** 统一 `TCombobox` 选中背景/前景色并在选择后自动清除文本高亮。
- **全部 3 种模式支持右键单独启动/领取 (`app.py`, `scheduler.py`)：** **⏱ 游戏时长**、**🏆 成就**与 **🎁 Free Packages** 均支持右键直接启动单个游戏或单独领取单个免费包。

## [0.3.8] – 2026-12-14

### 新增 – 首个跨平台稳定正式版（Windows x64、macOS Apple Silicon ARM64、Linux x86_64 与 ARM64）
- **全面支持 macOS Apple Silicon (ARM64) 与 Linux (x86_64 + ARM64)：**
  - **跨平台 Steamworks 自动发现（`steamworks.py`）：** 自动查找并校验匹配架构的库——Windows PE64 `steam_api64.dll`、macOS Mach-O `arm64` / Universal2 `libsteam_api.dylib`（支持深入 `.app`/`.bundle` 目录）及 Linux ELF64（`x86_64` / `aarch64`）`libsteam_api.so`。
  - **Steam 路径、配置、清理与登录（`library.py`, `config.py`, `cleanup.py`, `steam_login.py`）：** 自动识别 macOS（`~/Library/Application Support/Steam`）与 Linux（原生、Flatpak、Snap）Steam 目录，支持 macOS/Linux 重启 Steam 及 POSIX 迷你浏览器清理。
  - **macOS 与 Linux 界面优化（`virtual_table.py`, `app.py`, `start.sh`）：** 支持 macOS 右键（`<Button-2>` / `Ctrl+点击`）、触控板与 Linux X11 滚轮滚动、PNG 窗口图标及 `start.sh` 启动脚本。
- **全平台自动打包与 4 系统 CI：** 自动生成 `.ico`/`.png`/`.icns` 图标并在每次发布中构建上传 **8 个发行资产**：Windows 便携版/安装版 `.exe`、macOS ARM64 `.dmg`、Linux x86_64 与 ARM64 `.tar.gz`（含 `install.sh`）与 `.deb`、源码 ZIP 及 GHCR 镜像。

## [0.3.7] – 2026-12-14

### 修复
- **成就总览表与启动队列现已 1:1 完全一致（点击开始不再跳变） (`src/steam_idle/progress.py`, `src/steam_idle/app.py`)：**
  - 此前已记录在 `achievements_done.json` 中但仍有服务器保护/DLC 成就的游戏，在开始前仍以 **`○ 未完成`** 排在顶部，点击开始后被跳过导致列表突然跳变。
  - 现在这类游戏会在真正未完成的游戏下方显示专属状态 **`✔ 已检查（受保护）`**（`ROW_CHECKED`），开始前后的排序与统计完全一致。
- **总览表右键菜单 (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`)：**
  - 在 **🏆 成就**中右键已检查/已完成的游戏可选择 **↻ 重新检查成就**（支持实时重新加入运行中的队列），以及打开 Steam 商店页和复制 AppID。

## [0.3.6] – 2026-12-14

### 新增
- **可自定义成就列表与解锁顺序 (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`)：**
  - 在 **🏆 成就**表格上方新增**顺序**下拉菜单（与**设置 → 附加项**同步，保存为 `config.json` 中的 `achievements_order`），支持 **7 种排序模式**：
    - **📈 进度（最接近 100 % 优先）** *(默认)*
    - **🏆 成就最多优先（多 → 少）**
    - **🏆 成就最少优先（少 → 多）**
    - **🎯 未解锁成就最多优先**
    - **🔤 名称（A → Z）** 与 **🔤 名称（Z → A）**
    - **🎲 随机** – 刷新时顺序稳定，并提供专属**🔀 重新随机**按钮
  - **实时重排与精确同步：** 切换顺序或重新随机后，会立即更新总览表、队列预览以及**正在运行**的成就队列（`Scheduler.reorder_pending`），不会中断当前运行的游戏。

## [0.3.5] – 2026-12-14

### 修复
- **失败的随机探测与冷却探测立即回到原始排名位置（不再出现卡在顶部的绿色行） (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`)：**
  - 此前 `run_deep_sanity_probe()` 中的随机探测会发出 `CLAIM_CLAIMING`（绿色置顶）但在失败时未重置，导致被拒绝的随机探测项不断堆积在列表顶部。
  - 现在失败的随机探测（`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`）以及后台冷却探测会立即发出 `waiting`，让该包立刻返回其原始排序位置（`○ 等待中`）。
  - 修复了 `_upsert_free_row(..., update_state=False)` 中工作线程与 UI 线程的竞态条件，并在冷却结束重启或停止流水线时自动清理残留的 `CLAIM_CHECKING` / `CLAIM_CLAIMING` 状态。
- **Free Packages 表格状态颜色更清晰 (`src/steam_idle/app.py`)：**
  - **琥珀色（`#f0b429`）**用于表示正在进行的请求（`⏳ 检查中…` / `▶ 添加中…`），**绿色（`#a4d007`）**仅用于**真正已添加**的软件包（`✔ 已添加`）。

## [0.3.4] – 2026-12-14

### 改进
- **针对连续 3+ 个锁区/异常包的全列表随机抽检 (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`)：**
  - 连续 3 次 `HTTP 500` 后进入冷却前，先从**整个未领取目录中随机抽取最多 2 个全新包测试**（每次更换新随机包）；只要成功即证实非冷却并自动推进 3 次跳过，彻底打破 10+ 连续锁区包死锁（冷却探测同步随机采样）。

## [0.3.3] – 2026-12-14

### 新增
- **Free Packages 右键手动跳过菜单 (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`)：**
  - 在 **🎁 Free Packages** 列表中右键任意行即可 **⏭ 跳过此包**（或撤销）、打开 Steam 商店页或复制 AppID/SubID；即使在冷却期间也能实时生效，并在 **`X 已跳过 ↗`** 窗口中显示为 **👤 手动跳过**。

## [0.3.2] – 2026-12-14

### 改进
- **超大列表常驻、更大、高对比度滚动条 (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`)：**
  - 即使面对 25,000–100,000+ 行，滑块最小高度也保持 10%（约 35–45 px），升级为约 19 px 宽钢蓝色高对比度常驻滚动条（带抓握纹），防止被宽列挤出并替换**📜 日志**页自动隐藏滚动条。

## [0.3.1] – 2026-12-14

### 新增
- **单个无法领取/锁区免费包连续 3 次确认拒绝后自动跳过 (`src/steam_idle/freepackages.py`)：**
  - 若单个免费包在非冷却期间被 Steam 拒绝 3 次（由后续成功领取证实非 50/小时冷却，如锁区 `HTTP 500`，可在**设置 → Free Packages**调整次数），将自动跳过并记录到 `claimed_free.json`，且冷却探测会自动轮换避免卡住。
- **「已添加」下方可点击的「X 已跳过 ↗」详情窗口 (`src/steam_idle/app.py`)：**
  - 点击即可查看所有被跳过包的名称、分类、具体原因与时间，支持分类筛选、搜索、双击打开 Steam 商店页以及一键 **↻ 重试**。

## [0.3.0] – 2026-12-14

### 新增
- **可配置的连续调试日志系统 (`src/steam_idle/debug_log.py`)：**
  - **三级日志级别**可在**设置 → 附加项**及**📜 日志**标签页工具栏中实时切换并保存：`off`（不写文件）、`important`（默认，仅记录重要事件与错误）、`all`（完整调试追踪，涵盖 `worker --debug`、HTTP、CDP、32 槽位池及未捕获异常）。
  - **单文件连续追加并在每次重启插入空行：** 所有日志持续追加到 `steam_idle.log`（绝不覆盖），每次重启自动插入 **3 行空行**与清晰的会话标题栏。
  - **敏感信息自动脱敏**（API 密钥、`sessionid`、`steamLoginSecure`）以及升级版**📜 日志**工具栏（一键打开日志文件/文件夹、可选在窗口显示调试细节、实时文件大小与清空）。

## [0.2.9] – 2026-12-14

### 修复
- **修复 Windows 11 Microsoft Edge 迷你浏览器登录 Cookie 抓取（`src/steam_idle/steam_login.py`）：**
  - 传入 `--edge-skip-compat-layer-relaunch` 解决 Edge 兼容层重启导致误判取消的问题，改由 CDP 检测窗口存活并通过 `Browser.close` 干净关闭（无残留进程），登录后跳转至 Steam 商店主页而非 `/account/licenses/`。

## [0.2.8] – 2026-12-14

### 新增
- **内置 Steam 迷你浏览器登录与 24 小时会话自动续期（`src/steam_idle/steam_login.py`）：**
  - 在 **🎁 Free Packages** 和 **设置** 中新增一键 **`🌐 Steam Login`** 按钮，再也不用打开浏览器 F12 手动复制 `sessionid` 和 `steamLoginSecure`！
  - 使用独立隔离配置（`steam_login_profile`）以无边框迷你浏览器（Edge/Chrome/Brave）直接打开官方 `store.steampowered.com/login/`，支持密码/令牌/手机扫码登录，自动抓取并验证 Cookie 后自动关闭窗口。
  - **夜间 24 小时自动续期：** 登录时勾选“记住我”后，24 小时 Cookie 过期时流水线会在后台静默（`--headless=new`）自动刷新并继续运行。同时提供清除登录配置按钮。

## [0.2.7] – 2026-12-14

### 新增
- **单击整行高亮与双击打开 Steam 商店页面（`VirtualTable`）：**
  - 在 **🎁 Free Packages**、**⏱ 游戏时长** 或 **🏆 成就** 列表中单击任意行即可整行高亮（`#2e5c8a`），滚动或实时重排时高亮始终跟随该游戏。
  - 双击行（或按 `Enter`）可直接用浏览器打开对应的 Steam 商店页面（`/app/<appid>/` 或 `/sub/<subid>/`）。

### 修复
- **修复 `.exe` 后台进程 `UnicodeEncodeError: 'charmap'` 崩溃（`entry.py`、`worker.py`）：** 强制为 `stdout`/`stderr` 启用 UTF-8（`errors="replace"`），包含中文/日文/表情符号的成就名不再触发 PyInstaller 报错弹窗。
- **Free Packages 100 % 完整目录扫描：** 改用确定性的 `Released_DESC` 分页消除默认相关性排序导致的 15–35 % 跨页重复漏抓，并自动补全旧的不完整缓存。
- **夜间会话过期非阻塞提醒与 `sessionid` 自动刷新：** 中止前先调用 `verify_session()` 复核，真正过期时改为内联提示而不弹窗卡死界面。

## [0.2.6] – 2026-12-14

### 修复
- **修复 Free Packages 扫描在数千条后意外停止的问题（`src/steam_idle/freepackages.py`）：**
  - **带实时倒计时的 `HTTP 429` 自动续扫：** 触发 Steam 商店搜索限流时立即保存缓存、动态放缓翻页节奏（基础 `0.4 秒`），自动耐心等待限流解除（`15 秒 → 30 秒 → 60 秒 …`）并在状态栏显示倒计时，无缝跑满 100 %。
  - **`5xx`、`IncompleteRead` 与中途空页自动恢复：** 捕获 `http.client.HTTPException`，自动重试临时网络/JSON 故障及目录中途空响应，杜绝扫描静默中断。

## [0.2.5] – 2026-12-14

### 新增
- **自动刷新（启动时与运行中）+ 等待新游戏的待机/暂停模式：**
  - **启动即刷新：** 在 **⏱ 游戏时长** 或 **🏆 成就** 点击 **▶ 开始** 时，始终先获取最新 Steam 库（含成就进度），第一时间纳入新增游戏。
  - **运行中定时自动刷新（`auto_refresh_minutes`，默认 `3 分钟`，`0 = 关闭`）：** 运行或待机期间自动在后台刷新游戏库（安全合并进度、不重复计数），发现新游戏立即加入队列。
  - **Free Packages 即时唤醒：** 当 **🎁 Free Packages** 成功领取新游戏后，自动触发后台刷新并唤醒 **🏆 成就** 与 **⏱ 游戏时长**。
  - **待机/暂停模式（`watch_for_new_games`，默认开启）：** 全部待处理游戏完成后自动进入 **⏸ 待机**（琥珀色状态徽章 + 下次检查倒计时）持续等待新游戏，直至手动点击 **■ 停止**。运行期间也支持随时点击 **重新加载**。

## [0.2.4] – 2026-12-14

### 新增
- **虚拟化完整目录表格（`src/steam_idle/virtual_table.py`）– 60 FPS 流畅滚动查看全部免费包：**
  - **🎁 Free Packages：** 彻底移除旧的 450 行显示上限。所有已加载与导入的免费包（10,000–66,000+ 条）现全部进入可滚动列表——按“进行中 → 全部待领取 → 全部已添加/跳过 → 全部已拥有”排序——新增 **`#`** 序号列及实时可见行范围显示。
  - **⏱ 游戏时长与 🏆 成就：** 游戏库总览表同步升级为 `VirtualTable`，即使拥有 10,000+ 款游戏依然流畅不卡顿。
  - **本地拥有状态缓存：** 对 `packageinfo.vdf` 查询增加 30 秒缓存，实时流式加载 66,000+ 个免费包时界面零卡顿。

## [0.2.3] – 2026-12-14

### 新增
- **全 3 种模式的自适应学习 ETA（`eta.py` + 持久化 `eta_stats.json`）：**
  - **⏱ 游戏时长：** 启动前与运行中均显示剩余时间及预计完成日期/时间（结合 32 槽位池，无限模式显示 `∞`）。
  - **🏆 成就：** 结合未解锁成就数、延迟设置及实测开销计算，并从`粗略` → `学习中` → `精确`持续收敛。
  - **🎁 Free Packages：** 专属 **ETA** 卡片，初始提供粗略估算，前 90 秒内置防突刺保护，并将多小时/多日真实节奏持久化到 `eta_stats.json`（重启不丢失），同时在 `⚡ Load ALL` 期间显示实时扫描 ETA。

## [0.2.2] – 2026-12-13

### 新增
- **共享 32 槽位池（`SteamSlotPool`）与完全独立启停：** **⏱ 游戏时长**、**🏆 成就** 与 **🎁 Free Packages** 现可分别独立启动和停止；当占用达到 `32 / 32` 时，设置与顶部状态栏会实时警告额外启动的真实游戏将不再记录时长。
- **单轮最大时长 `0 = 关闭` 与无限模式（`∞`）：** 设为 `0` 时仅按目标时长运行；两者皆为 `0` 时进入无限模式直至手动停止（附明确提醒）。
- **实时流式加载全部 Free Packages + 本地磁盘缓存（`free_cache.json`）：** 移除 250 条与 `x/50` 限制，实时拉取并动态排序所有匹配包，缓存至“文档”目录实现秒开。

### 变更
- **移除了 设置 → 附加选项 中旧的“解锁成就”复选框：** 挂时长与刷成就彻底分离。

## [0.2.1] – 2026-12-13

### 新增
- **冷却自动检测（`free_cooldown_probe_enabled`，默认每 60 秒一次）：**
  - 在 Steam 滚动 50 个/小时冷却期间定期用首个被拒项目测试是否已恢复，如提前解锁（例如此前在浏览器/SteamDB 添加过）则立即继续，无需干等 61 分钟。
- **冷却结束后从头无损重试：** 所有因冷却或连续 HTTP 500 被拒的游戏均会被保留，冷却结束后按成就数降序从列表最开头重新开始，不遗漏任何游戏。

### 变更
- **🎁 Free Packages 移入概览作为第 3 个子视图（`⏱` / `🏆` / `🎁`）：** 概览与搜索筛选区更紧凑；Web 会话及自动流水线/冷却设置统一移至**设置**页（附一键跳转按钮）。

## [0.2.0] – 2026-12-13

### 新增
- **🎁 免费包详细实时总览：** 6 列彩色实时表格（含具体原因/详情）、进度条和醒目的冷却倒计时横幅。
- **`🏆 最多成就优先` 排序：** 快速获取未拥有免费游戏的精确成就总数并按降序优先领取。
- **✔ 测试会话按钮：** 直接验证 `store.steampowered.com/account/licenses/` 登录状态并显示账号名。

### 修复
- **改用真正的 `CookieJar`：** 修复导致商店页面全部被跳过的 302 重定向死循环，准确解析每个免费游戏的 `AddFreeLicense(subid)`。
- **可靠的 50/小时 冷却检测：** 识别 HTTP 429、错误码 53/84 及连续 3 次拒绝，绝不把被限流项目永久写入 `claimed_free.json`。

## [0.1.9] – 2026-12-13

### 新增
- **🎁 免费包与自动流水线标签页（后台持续运行，绝不像浏览器标签页那样暂停）：**
  - 详细 Steam 商店搜索与一键预设（**全部免费包**、**全部不含试玩**、**不含试玩 + 含成就**、**仅游戏 + 含成就**），支持类型、成就/集换式卡牌、关键词筛选与实时预览。
  - 支持粘贴 **SteamDB**（`steamdb.info/freepackages/`）脚本或 SubID 列表，并通过 `packageinfo.vdf` 秒速跳过已拥有包。
  - 遵守 Valve 每小时 **50 个**上限与自动冷却，串联 **1. 添加免费包 → 2. 刷新库 → 3. 解锁成就 → 4. 挂游戏时长** 及可选连续循环；Cookie 默认仅存于内存。

## [0.1.8] – 2026-12-13

### 新增
- **自动清理 Steam 残留（`cleanup_steam_leftovers`，默认开启）：** 未安装的游戏运行结束后，自动删除空目录 `steamapps/shadercache/<appid>`（0 个文件）和孤立注册表项 `HKCU\Software\Valve\Steam\Apps\<appid>`，绝不触碰已实际安装的游戏。
- **设置中的一键维护按钮：** **🧹 立即清理 Steam 残留** 与 **🔄 重启 Steam**（不退出登录的安全重启，立即清除 Steam 内存中临时的“已安装”显示）。
- 在总览、设置和日志中添加清晰提示：未安装游戏仅在 Steam 客户端内存中临时显示为已安装（磁盘占用 0 字节），重启 Steam 即可恢复。

### 变更
- 后台 Worker 不再设置 `SteamOverlayGameId`，避免 Steam 叠加层无故挂钩后台进程。

## [0.1.7] – 2026-12-13

### 新增
- **API 密钥与 SteamID64 改为可选（免配置开箱即用）：**
  - 未填写 Steam Web API 密钥时，应用会自动从 `config/loginusers.vdf`（或 `userdata/`）识别当前账号，直接从本地 Steam 客户端缓存加载完整游戏库，并在 1 秒内从 `appcache/stats/*.bin` 读取本地缓存的成就计数。
  - 填写 API 密钥后仍保持**混合模式**（Web API + 本地缓存），获取跨设备云端时长与 100% 完整成就数量。
- 在设置中新增实时**当前模式**指示器和 **ℹ️ 优缺点对比** 弹窗，并在 `README.md` 中补充对比说明。

### 变更
- 未配置 API 密钥的首次启动不再强制跳转到设置页，而是直接加载本地 Steam 游戏库。

## [0.1.6] – 2026-12-13

### 新增
- 为成就模式新增独立的**同时运行游戏数（1–32）**设置（`achievements_max_parallel`，默认：**1**），与挂时长模式的并行数完全分离。
- 实时预览、确认弹窗和**正在运行**卡片现均会反映成就模式专属的并行上限。

## [0.1.5] – 2026-12-13

### 修复
- 在 **🏆 成就** 视图下点击 **Start** 现在会直接启动成就解锁模式（不再跳回时长视图），按钮文字也会随当前视图自动切换。
- 在 **设置 → 成就解锁节奏** 下方新增实时预览提示，一目了然区分 `每款上限（0 = 全部）` 与 `间隔（秒）`。
- 开启成就的挂时长模式现在会自动跳过无未解锁成就的游戏，且受服务器保护的成就不再导致游戏永久无法标记完成。

## [0.1.4] – 2026-12-13

### 新增
- 与时长总览并列的完整**成就总览**，可在总览页一键切换（**⏱ 时长** | **🏆 成就**）：
  - 展示游戏库全部标题（运行中、仍有未解锁成就且接近 100% 优先、已完成 100%、无成就、已排除和已筛选），显示 `已解锁 / 总数`、单游戏进度条与状态。
  - 通过 Steam 批量接口（`GetTopAchievementsForGames`）后台快速拉取全库成就进度，并在每次解锁时实时更新总进度条与列表。
- **显示列表**现会根据当前视图模式自动显示时长队列或仍有未解锁成就的游戏列表。

### 变更
- **🏆 仅解锁成就**模式会自动跳过已达 100%（以及 0 成就）的游戏，不再启动多余后台进程，并自动切换至 **🏆 成就** 视图。

## [0.1.3] – 2026-12-13

### 新增
- 成就解锁节奏设置（同时适用于**仅解锁成就**与挂时长模式）：
  - **每款游戏上限**（`--achievements-max`，`0 = 全部`）：限制单次运行中每款游戏最多解锁的成就数量；仍有未解锁成就的游戏不会被写入 `achievements_done.json`，下次运行可继续。
  - **间隔（秒）**（`--achievements-delay`，`0 = 立即`）：每解锁一个成就后等待指定秒数，并在每次单独解锁后立即调用 `StoreStats()` 以记录不同时间戳，同时点击停止可立即响应。
- 设置中可自由切换的共享**数据目录**（默认 `Documents\Steam Idle Automation`，安装版、便携版 `.exe` 和源码运行共用同一套配置），支持**文档（共享）**、**程序旁（便携）**、**AppData** 和**自定义目录…**，附带**浏览**与**打开**按钮，并在首次启动时自动导入已有配置与进度。

### 变更
- 设置页现支持垂直滚动，确保在小屏幕或高 DPI 缩放下保存与重置按钮始终可见。

## [0.1.2] – 2026-12-13

### 修复
- 成就解锁现已支持未导出 `SteamAPI_SteamUserStats_v011` 或 `SteamUserStats()` 的 SDK 1.35–1.49 `steam_api64.dll`：封装层现在会根据 DLL 导出符号精确识别 ABI 版本，并通过 `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` 获取 `ISteamUserStats`。
- `load_stats()` 现在会等待 Steam 返回用户真实的成就状态（而非仅返回数量），必要时会在处理回调后重试一次 `StoreStats()`，且自动查找 DLL 时会跳过缺少扁平 API 的极旧 DLL。

## [0.1.1] – 2026-12-13

### 修复
- Windows 发布工作流现改用 `python packaging/build.py --smoke-test`（`subprocess.run`）替代 PowerShell 运行可执行文件冒烟测试，确保便携版 `.exe` 与安装版 `Setup.exe` 稳定上传至 GitHub Releases。

## [0.1.0] – 2026-12-13

### 新增
- 本地 Steam 客户端缓存读取器（`appcache/appinfo.vdf`、`appcache/packageinfo.vdf` 与 `userdata/<id>/config/localconfig.vdf`）：可发现 Steam Web API 遗漏的免费许可、未游玩或游玩时间很少的游戏以及已拥有的应用/工具，并附带真实本地游玩时长与成就信息。
- 开箱即用的 Windows 可执行文件——无需安装 Python：
  - **便携版（Portable）**（`SteamIdleAutomation-v0.1.0-portable.exe`）：单个独立 `.exe`，将设置、进度和日志直接保存在同目录。
  - **安装版（Installer）**（`SteamIdleAutomation-v0.1.0-setup.exe`）：带开始菜单快捷方式、可选桌面图标与卸载程序的 Inno Setup 安装包，用户数据规范保存在 `%APPDATA%\Steam Idle Automation`。
- 从已安装的 Steam 游戏中自动查找 `steam_api64.dll`（优先选择支持成就的现代 64 位 DLL；手动放在程序旁的 DLL 仍具有最高优先级）。
- 应用图标（`assets/icon.ico`）、本地打包脚本（`packaging/build.py`）以及 GitHub Actions 中的自动 Windows 发布构建。

### 变更
- 打包后的可执行文件使用 `--worker` 启动后台工作进程，而非 `python -m steam_idle.worker`。
- 日志中的游戏库摘要现统计所有本地发现的应用与工具，不再仅限已安装项。

## [0.0.9] – 2026-12-13

### 新增
- 更多来源：免费许可（`include_free_sub`）、尚未经 Valve 审核的游戏、任意 Steam 库文件夹中已安装的所有应用/工具/软件，以及自定义 AppID。
- 概览中的筛选：游戏、免费、应用和工具、自定义 AppID，以及名称搜索。只有通过筛选的条目才会运行。
- 🔄 重新加载按钮；打开窗口时自动加载游戏库。

### 变更
- 概览始终显示整个游戏库：每个条目的类型、小时数（已玩 / 目标）、百分比进度和状态（运行中、等待中、未开始、已完成、已排除、已筛除）。运行中的排在最前。
- 总体进度条现在覆盖整个游戏库（已排除和已筛除的条目不计入）。

### 修复
- 加载游戏库时的错误消息可能导致窗口崩溃而不是显示出来。

## [0.0.8] – 2026-12-13

### 新增
- “🏆 仅成就”按钮：为每个有成就的游戏解锁全部成就，不刷游戏时长。每个游戏只打开几秒，同时运行数不超过设定值。排除列表仍然有效；没有成就的游戏会被跳过。
- 独立的进度文件 `achievements_done.json`；完成列表显示每个游戏解锁的成就，日志显示本轮总数。
- Worker 选项 `--achievements-only`。

## [0.0.7] – 2026-12-13

### 变更
- “超过以下时长则跳过”现为 **目标游戏时长**：每个游戏只运行到略超目标（+6 分钟缓冲），例如已玩 12.5 小时、目标 13 小时 → 运行 0.6 小时。“每个游戏的小时数”现为单轮上限。
- 队列从最接近目标的游戏开始。列表显示每个游戏将运行多久，剩余时间估算使用每个游戏各自的时长。
- 被上限截断的游戏不会标记为已完成，下一轮继续运行。

## [0.0.6] – 2026-12-13

### 新增
- 实时概览：显示运行中游戏的状态、已运行时间、剩余时间和进度条的表格；运行中、等待中、已完成和总剩余时间卡片；总体进度条；“接下来”和“本轮已完成”列表。
- 带标签页（概览、设置、日志）的现代深色设计。

### 变更
- 设置已分组并附说明；测试 AppID 字段明确标注仅用于测试按钮，概览页说明“开始”会自动加载整个游戏库。

## [0.0.5] – 2026-12-13

### 新增
- 图形界面（`start.bat`）：API 密钥（隐藏）、SteamID64、每款游戏时长、同时运行数量、时长上限、排除列表、成就和语言等字段；测试、显示列表、开始、停止和重置已完成列表等按钮；实时日志和状态栏。
- 通过 `IPlayerService/GetOwnedGames` 加载游戏库（包括玩过的免费游戏），密钥错误或资料私密时给出清晰提示。
- 最多同时运行 32 款游戏的队列，跳过已完成、已排除和游玩时长过长的游戏；进度保存在 `done.json`，设置保存在 `config.json`。
- 列表视图中显示预计总时长。
- 点击停止或关闭窗口时正常结束所有游戏。
- 日志文件 `steam_idle.log`（界面）和 `test_worker.log`（测试脚本）。

## [0.0.4] – 2026-12-13

### 新增
- 后台工作进程 `steam_idle.worker`：通过 `steam_api64.dll`（ctypes）以游戏的 AppID 向 Steam 注册，运行设定时间后正常关闭。
- 支持不同的 SDK 版本（`SteamAPI_InitFlat`、`SteamAPI_Init`、`SteamInternal_SteamAPI_Init`；ISteamUserStats v010–v013 及旧版访问方式；可选的 `RequestCurrentStats`）。
- 可选解锁全部成就（`--achievements`，默认关闭）。
- 可通过停止文件、父进程监控或 Ctrl+C 停止。
- `test_worker.bat`：双击即可用 AppID 480（Spacewar）测试 2 分钟。
- 使用模拟 Steam 库的自动化测试及测试工作流。

## [0.0.3] – 2026-12-13

### 修复
- 由于 `actions/checkout` 不支持 SHA-256 仓库，发布工作流现改为直接使用 git 拉取代码。

## [0.0.2] – 2026-12-13

### 新增
- 项目框架：README、MIT 许可证、`.gitignore`、更新日志。
- 自动发布与打包工作流（GitHub Actions）。
- 安装指南和路线图。
- README 和更新日志的 16 种语言翻译（`docs/i18n/`）。

## [0.0.1] – 2026-12-13

### 新增
- 首次提交：包含 README 的仓库。
