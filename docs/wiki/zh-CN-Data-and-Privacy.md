# 数据与隐私

## 我的数据在哪里？

默认在 **`文档/Steam Idle Automation`** ——由所有版本共享。*设置 → 数据文件夹* 可以切换到：程序旁边（便携）、系统的应用数据文件夹，或任意你选择的文件夹。现有文件会被复制过去，不会删除任何东西。

## 文件

| 文件 | 内容 |
|---|---|
| `config.json` | 所有设置 |
| `done.json` / `achievements_done.json` | 已完成的游戏（以便停止后继续） |
| `claimed_free.json` | 已领取和已跳过的免费包、激活计数器 |
| `free_cache.json`、`appdetails_cache.json`、`license_kinds_cache.json`、`store_tags_cache.json`、`prices_cache.json` | Steam 商店数据缓存;`free_cache.json` 和 `appdetails_cache.json` 以易读格式保存,每行一条(0.9.5) |
| `steam_catalog.json` (1.1.9) | 所有缓存，放在独立文件夹（默认 `<数据文件夹>\cache`，可在设置中更改）；1.1.9 新增：`steam_catalog.json` = Steam 上每个应用及其成就数量 |
| `steam_cache.db` (1.3.1) | 缓存文件夹中的一个 SQLite 文件包含所有缓存（目录、个人资料检查、Free Packages 搜索、商店详情、价格、标签、许可类型）；上面的 JSON 缓存会被接管一次，然后删除。*设置 → 缓存管理*：刷新、删除、导出为 JSON、仅内存 |
| `store_pictures.db` (2.1.4) | 游戏图片 (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | 游戏列表, Steam 家庭, 愿望单, 库存, 市场价格, 交换机器人的库存, 模组最新版本 |
| `ping_history` / `steam_cache.db` (2.3.3) | Ping 历史. 手机和电脑互相回应所用的时间。手机应用会显示它。它只存在于此：“刷新”不会改变任何内容，删除后无法恢复。 |
| `net_history` / `steam_cache.db` (2.8.5) | 互联网中断：开始、结束、时长以及与 Steam 比对的结果。只保存在这里，因此删除后无法恢复。 |
| `store_pictures.db` (1.7.4) | 整个 Steam 商店的图片，仅在你开启后 |
| `family.json` (1.6.9) | Steam 家庭：成员、共享游戏、最近游玩时间 |
| `changelog_cache` / `steam_cache.db` (2.1.3) | 更新日志, 从 GitHub 加载 |
| `steam_packages` / `steam_cache.db` (2.1.9) | 礼包目录: Steam 的每一个礼包：名称、价格、内容，也包括商店之外的。刷新只询问价格和变更，不删除任何内容。 |
| `price_history` / `steam_cache.db` (2.3.8) | 价格走势: 物品以前的价格以及您的库存曾值多少。刷新会把它们标为旧的，下次查看时重新询问 Steam；不会丢失任何东西。 |
| `inventory_log` / `steam_cache.db` (2.4.0) | 库存历史: 每件物品在什么时候有多少，以及价格。它只存在于这里：“刷新”不会改变任何内容，删除后无法恢复。 |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam 市场: Steam 市场的每件物品，带价格和出售数量。刷新会重新走一遍市场，不删除任何东西。 |
| `market_history.db` (2.4.4) | 市场的价格历史: Steam 市场上每件物品过去的价格，保存在单独的文件中（market_history.db）。刷新会继续加载缺少的部分。 |
| `card_swaps` / `steam_cache.db` (2.6.5) | 你的好友列表，以及你比较过的用户的集换式卡牌。 |
| `friend_hours` / `steam_cache.db` (3.1.2) | 你的好友列表以及好友在各自游戏中的时长，仅限 Steam 对所有人公开的内容。 这样，好友的名字和时长会从这台电脑传到手机，始终通过加密线路。手机不会保存任何内容。 (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | 好友在各自游戏中的成就数量，即 Steam 对所有人公开的内容。 这样，好友的名字和成就会从这台电脑传到手机，始终通过加密线路。这两样 Steam 本来就向所有人公开，手机也不会保存任何内容。 |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | 你为游戏之夜保存的小组：名称和其中好友的 SteamID，以及上次勾选了谁。商店提供的游戏信息会保留几个小时。全部留在这台电脑上。 好友的名字和他们拥有的游戏会从这台电脑发到手机，始终走加密线路。Steam 本来就向所有人公开这两项，手机不会保存。 |
| `purchases.json` (3.3.0) | 你在 Steam 的购买记录：日期、名称、价格和交易编号，以及你为某个名称选择的游戏。不含付款信息。只保存在这台电脑上。 |
| `card_watch.json` (3.3.1) | 每个 Steam 账户：上次查看的时间、哪些游戏还有卡牌，以及你手动停止了哪些。只保存在这台电脑上。 |
| `wish_prices.json` (3.3.3) | 每个 Steam 账户：你的心愿价格、愿望单中游戏的最低价，以及已经通知过的优惠。只保存在这台电脑上。 |
| `steam_level.json` (3.3.5) | 每个 Steam 帐户：你的等级、每天的 XP 以及你的徽章数量。只保存在这台电脑上。 |
| `steam_check.json` (3.3.7) | 每个向 Steam 提出的问题的结果、回答用了多久、上次正常是什么时候，以及属于哪个 Steam 帐户。绝不保存回答的内容。只保存在这台电脑上。 |
| `shot_guard.json` (3.3.8) | 复制了哪些截图、用了什么名称，以及每款游戏的文件夹。不含图片。仅保存在这台电脑上。 |
| `room_guard.json` (3.4.0) | 哪些硬盘被提醒快满了，以及时间。只保存在这台电脑上。 |
| `play_diary.json` (3.4.1) | 你自己玩了哪些游戏，从何时到何时。只保存在这台电脑上；除非你关闭，已配对的手机可以查看。 |
| `trophies.json` (3.4.3) | 你已解锁的成就及其名称和稀有度，每个 Steam 帐户一个列表。它保存在这台电脑上；只要你不关闭，已配对的手机就能查看。 |
| `shame_pile.json` (3.4.4) | 你手动设置的状态和每天的堆高，按 Steam 账号分开。文件留在这台电脑上；除非你关闭，已配对的手机可以查看。 |
| `gone_games.json` (3.4.7) | Steam 商店最近一次对你每个游戏的说法、游戏从何时起消失以及最近的变化，按 Steam 账户分别保存。文件留在这台电脑上；除非你关闭，已配对的手机可以查看列表。 |
| `addons.json` (3.4.9) | 你的游戏的 DLC、最近已知的价格、哪些已拥有、哪些是新的，按 Steam 账户分别保存。数据只留在这台电脑上；除非你关闭，已配对的手机可以查看这些列表。 |
| `launch_options.json` (3.5.0) | 程序最近一次读到的 Steam 启动选项、等待写入的内容以及最近一年的更改，按 Steam 账户分开。旁边的文件夹 `launch_backups` 保存每次写入前 Steam 文件的副本。如果你在启动选项里写过密码，两处都可能包含。它们只留在这台电脑上。 |
| `players_now.json` (3.5.2) | 你的每款游戏有多少人在玩：最近的人数、每天的最高人数、见过的最高值以及相关通知。只向 Steam 询问游戏编号，绝不使用你的账户。 |
| `cloud_saves.json` (3.5.3) | 你的哪些游戏在 Steam 云中有文件、有多少个、有多大，以及哪些在何时被复制过。副本本身在你选择的文件夹中。程序用你的网页登录查询 Steam 自己的页面，其他人不会知道。 |
| `jotter.json` (3.5.5) | 你为每个游戏写的内容、评分、是否置顶以及最后修改时间。删除的笔记只留下时间，以免旧副本把它带回来。这些都不会发送给 Steam 或其他任何地方。 |
| `other_shops.json` (3.5.6) | 上次读取到的其他商店的游戏：名称、商店、是否已安装、你在那里的时长，以及已经通知过的匹配。不含文件夹，也不含登录信息。这些都不会发送给 Steam、各商店或其他任何地方。 |
| `companions.json` (3.5.8) | 你添加的程序：名称、文件、启动选项、文件夹、游戏以及结束时的操作，还有启动和关闭的历史记录。只保存在这台电脑上；手机只会收到名称和状态。 |
| `mod_watch.json` (3.5.9) | 你的创意工坊模组：编号、名称、游戏、大小、最后更改时间、何时消失以及哪些有副本。只保存在这台电脑上；查询时只向 Steam 发送模组编号。副本位于你选择的文件夹中。 |
| `languages/` (3.6.0) | 后来获取的语言。程序从 GitHub 加载。你也可以把自己的语言文件放在这里，更新不会动它们（3.6.5）。 |
| `downloads.json` (3.4.6) | Steam 下载过哪些游戏，以及大小、用时和速度；如果你不另选，保存一年。它留在这台电脑上；除非你关闭，配对的手机可以查看。 |
| `friend_status.json` (3.2.9) | 每个 Steam 账户在运行前的 Steam 状态，这样即使崩溃后也能恢复。只保存在这台电脑上。 |
| `card_buy` / `steam_cache.db` (3.2.7) | 你的徽章、其中的卡牌以及缺少的卡牌在市场上的价格。 |
| `game_news` / `steam_cache.db` (3.2.4) | 你的游戏最新文章的标题和开头。清空后会自动重新填充；已读标记和星标会保留。 |
| `market_watch.json` (2.6.1) | 关注列表 / 价格提醒 |
| `own_games.json` (1.7.2) | 最近几分钟你自己的游戏，避免下一个程序误认为是其他设备 |
| `eta_stats.json` | 时间估算学到的内容 |
| `window_python.json` | 窗口上次的位置（显示器、位置、大小、最大化/全屏） |
| `first_seen.json` | 游戏首次出现的时间（退款保护） |
| `own_prices.json` | 你自己的价格（每小时价格目标） |
| `own_times.json` (1.6.4) | 你自己填写的通关时间 |
| `rank_hunter.json` (1.9.5) | 测得的总游戏时间和 Steam Ladder 的最后一次回复; 每次查看时的名次 (2.9.2) |
| `free_watch.json`、`wishlist_alerts.json` | 监视器和折扣提醒的记录 |
| `release_calendar.json` (2.8.1) | 发售日历的日期、已通知的内容、已静音的游戏 |
| `news_marks.json` (3.2.4) | 你的游戏的新闻: 你读过哪些文章、有星标的游戏和隐藏的游戏 |
| `perfect_games.json` (3.2.0) | 达到 100 % 的游戏及其成就数量，以及哪些游戏失去了 100 % |
| `free_live.json` (1.8.4) | 实时发现和尚未发行的免费包（Steam 的变更列表） |
| `phone_push.json` (1.8.8) | 待发送的推送消息、今日计数和离线警报的时间 |
| `morning_report.json` (1.9.6) | 用于早安报告的游戏库快照，以及上一份报告 |
| `messenger.json`, `messenger_post.json` (2.5.8) | 消息: 这台电脑的钥匙和聊天（已加密），以及还在等收件人的密封信件 |
| `rgb_restore.json` (2.0.9) | 原来的电脑灯光，以便恢复；仅在程序控制灯光期间存在 |
| `steam_login_profile/phone_login.json` (2.0.3) | 用手机登录 Steam： 加密保存此登录并自动续期 |
| `keys_redeemed.json` | 已激活的密钥，**已打码** |
| `remote_tls_cert.pem`、`remote_tls_key.pem`、`remote_tls.json` | 手机遥控证书 |
| `steam_idle.log`（+ 分段） | 日志文件 |
| `self_destruct_….log` (2.6.6) | 自毁模式：崩溃日志，每次运行一个 |
| `self_destruct_backup/` (2.6.6) | 自毁模式：最近三次启动之前的设置、列表和数据库副本 |
| `accounts/` (1.5.9) | 当前未使用的账户的列表和设置，每个账户一个文件夹，机密信息已加密；`steam_backup/` 中是 Steam 设置的备份。迁移包只包含当前使用账户的登录数据 |
| `version_backups/`, `version_back_*.json` (2.2.0) | 降级: 降级前复制设置和列表 |
| `screenshots/` (1.6.3) | 已删除截图的备份（`shots_backup_dir` 可更改文件夹）。创意工坊物品的名称在不使用你账户的情况下向 Steam 查询并缓存 |
| `control_….json` (1.5.5) | 命令行如何找到正在运行的程序（端口和一次性密钥，只有你能读取，程序结束时删除） |
| `savegames/`、`collections_backup/` | 备份，包括自动备份 (3.3.4) |
| `location.json`（每个用户） | 当前使用哪个数据文件夹 |

## 易读且已排序的文件 (1.1.7)

所有 JSON 文件都以每行一个条目的易读格式保存，并按 A 到 Z、0 到无穷排序（AppID 按数值：9、10、100）。新条目（例如新检查的游戏）会放到它的位置，而不是末尾。顺序有意义的列表（收藏夹规则、搜索结果、时间线）保持原有顺序。日志文件不会改变。

## 安全保存与恢复 (1.0.2)

- 每个文件都会先写入一个名称唯一的临时文件，经过校验后才替换原文件。程序崩溃、断电或磁盘已满都不会影响之前的版本。
- 每次保存前，上一个完好的版本会保留为 `<文件>.bak`（每个文件一份）。如果启动时发现文件损坏，程序会自动从 `.bak` 恢复，把损坏的文件保留为 `<文件>.corrupt`，并通知你。
- 如果保存失败（磁盘已满、没有写入权限），会显示明确的提示——绝不会显示为已保存。

## 数据流向

- 程序**只**与 Steam（商店、社区、Web API）通信，以及——如果你使用的话——IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder 和 GitHub（检查更新）。
- 如果你为更新选择推送（1.8.5），还会与 ntfy.sh 通信：它会看到你的 IP 地址和程序版本。程序不会向它发送其他任何内容。
- 没有遥测，没有我们这边的账户，没有云端。
- 手机遥控：手机 ↔ 电脑直连，加密。
- 外出时的手机遥控（2.1.6，仅在你设置后）：封好的消息经过你自己的 Cloudflare 账户。Cloudflare 能看到互联网地址、时间和大小，但看不到内容。
- 网络和 IP 地址 (2.8.5): 向 Cloudflare 询问这台电脑来自哪个地址，仅在有人在电脑或手机上查看概览时进行。不会发送其他内容。
- 通知 – 直接来自手机应用 (2.3.7): 通知为可选项。应用会自行向您的电脑询问新消息。只有当您把 Apple 推送密钥放入自己的 Cloudflare 信箱时，该信箱才会保存此 iPhone 的推送地址，并由 Apple 送达一条不含游戏名称的简短通用消息。独立应用 ntfy 是另一种方式，适用其规则。
- 消息 (2.5.8): 每条消息都在发送设备上加封，只能在接收设备上打开（采用 X25519 和 AES-256 的 HPKE，并以 Ed25519 签名）。Cloudflare 无法读取，两部手机之间的电脑也无法读取。 电脑能看到谁在何时给谁发消息以及大致的长度。Cloudflare 只能看到有东西经过。
- 在手机上更改程序设置 (2.9.8): **目前仍只能在电脑上：** 表格、登录、按钮、外观，以及少数可能把自己锁在外面的项目。密码和密钥绝不会传输，手机只能看到是否已保存。其余内容将逐步加入。
- 消息 (2.9.5): 使用相同设置时，已加入的设备会互相告知设置，并像每条消息一样加密封存。未在设备本身上同意，任何设备都不会加入。但已加入的设备也能更改其他设备的设置，例如何时删除旧消息。
- 发送到 Discord、Telegram、Home Assistant 或自己地址的消息（2.6.0，仅在你设置后）：消息直接从你的电脑发出。Discord 和 Telegram 可以读取内容并看到你的 IP 地址。可以不包含游戏名称。
- Epic、GOG 和 Prime Gaming 的免费游戏（2.6.4，可关闭）：应用读取 Epic、GOG 和 Amazon 的公开页面，不登录，也不使用 Cookie。商店能看到你的 IP 地址；Epic 和 GOG 还会收到你所在国家的两位字母代码。
- Steam Replay（2.6.8，可关闭）：打开年度回顾时，本应用使用您的 Steam 登录或 Web API 密钥向 Steam 请求您的 Replay。请求只发送给 Steam，回应内容不会保存。
- 加载字体 (3.6.1)：只有按下“下载”时，程序才会从 Google（fonts.gstatic.com，文件搬家时还有 fonts.google.com）获取文件。这时 Google 会看到你的 IP 地址以及是哪款字体。不点就不会询问任何人。

## 机密信息

- **Steam 密码：** 从不需要，从不保存。
- **其他所有机密**（API 密钥、手机配对、AI 密钥、IsThereAnyDeal/SteamGridDB 密钥、记住的 Steam 登录）：保存在 `config.json` 中，用 AES-256-GCM 加密（`sia1:…`）。主密钥位于系统保险库（Windows DPAPI、macOS 钥匙串、Linux Secret Service），没有保险库时位于只有你可读的密钥文件（`master_key.json`）。日志会自动隐藏密钥、Cookie 和代码。
- **新电脑或新账户（1.3.6）：** *设置 → 加密与迁移 → 创建迁移包*，选择密码，复制数据文件夹和迁移包，然后在新电脑上 *导入迁移包*。
- 不要分享 `config.json` 或设置的截图。

## 删除一切

卸载程序，然后删除 `Documents/Steam Idle Automation` 和主密钥文件夹：Windows `%LOCALAPPDATA%\SteamIdleAutomation`，macOS `~/Library/Application Support/SteamIdleAutomation`（以及钥匙串条目 `SteamIdleAutomation`），Linux `~/.config/SteamIdleAutomation`。

## 查看 steam_cache.db 的内容 (1.3.1)

`steam_cache.db` 是普通的 SQLite 文件，任何 SQLite 查看器都能打开。推荐免费的 [DB Browser for SQLite](https://sqlitebrowser.org)：

1. 安装 DB Browser for SQLite，选择 *文件 → 以只读方式打开数据库…*，然后选中缓存文件夹里的 `steam_cache.db`（*设置 → 缓存文件夹 → 打开*）。只读方式在程序运行时也很安全。
2. *浏览数据* 选项卡，表 `docs`：`doc` 是缓存（例如 `steam_catalog`），`key` 是条目（通常是 AppID），`value` 是 JSON 格式的条目。在列上方的筛选行中输入即可搜索，例如在 `doc` 下输入 `steam_catalog`，在 `key` 下输入 `620`。
3. 表 `doc_info` 显示每个缓存最后修改的时间，表 `meta` 显示格式版本和每个缓存最后一次刷新的时间。
4. *执行 SQL* 选项卡可以回答问题，例如 `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`。
5. 更喜欢普通文件？*设置 → 缓存管理 → 导出为 JSON* 会把所选缓存写入 `<缓存文件夹>\export\<缓存>.json`。程序运行时请不要编辑数据库。
