# 数据与隐私

## 我的数据在哪里？

默认在 **`文档/Steam Idle Automation`** ——由两个程序和所有版本共享。*设置 → 数据文件夹* 可以切换到：程序旁边（便携）、系统的应用数据文件夹，或任意你选择的文件夹。现有文件会被复制过去，不会删除任何东西。

## 文件

| 文件 | 内容 |
|---|---|
| `config.json` | 所有设置 |
| `done.json` / `achievements_done.json` | 已完成的游戏（以便停止后继续） |
| `claimed_free.json` | 已领取和已跳过的免费包、激活计数器 |
| `free_cache.json`、`appdetails_cache.json`、`license_kinds_cache.json`、`store_tags_cache.json`、`prices_cache.json` | Steam 商店数据缓存;`free_cache.json` 和 `appdetails_cache.json` 以易读格式保存,每行一条(3.3.8) |
| `steam_catalog.json` (3.6.2) | 所有缓存，放在独立文件夹（默认 `<数据文件夹>\cache`，可在设置中更改）；3.6.2 新增：`steam_catalog.json` = Steam 上每个应用及其成就数量 |
| `eta_stats.json` | 时间估算学到的内容 |
| `window_python.json`、`window_flutter.json` | 窗口上次的位置（显示器、位置、大小、最大化/全屏） |
| `first_seen.json` | 游戏首次出现的时间（退款保护） |
| `own_prices.json` | 你自己的价格（每小时价格目标） |
| `free_watch.json`、`wishlist_alerts.json` | 监视器和折扣提醒的记录 |
| `keys_redeemed.json` | 已激活的密钥，**已打码** |
| `remote_tls_cert.pem`、`remote_tls_key.pem`、`remote_tls.json` | 手机遥控证书 |
| `steam_idle.log`（+ 分段） | 日志文件 |
| `savegames/`、`collections_backup/` | 备份 |
| `location.json`（每个用户） | 当前使用哪个数据文件夹 |

## 易读且已排序的文件 (3.6.0)

所有 JSON 文件都以每行一个条目的易读格式保存，并按 A 到 Z、0 到无穷排序（AppID 按数值：9、10、100）。新条目（例如新检查的游戏）会放到它的位置，而不是末尾。顺序有意义的列表（收藏夹规则、搜索结果、时间线）保持原有顺序。日志文件不会改变。

## 安全保存与恢复 (3.4.5)

- 每个文件都会先写入一个名称唯一的临时文件，经过校验后才替换原文件。程序崩溃、断电或磁盘已满都不会影响之前的版本。
- 每次保存前，上一个完好的版本会保留为 `<文件>.bak`（每个文件一份）。如果启动时发现文件损坏，程序会自动从 `.bak` 恢复，把损坏的文件保留为 `<文件>.corrupt`，并通知你。
- 两个程序可以同时运行：保存时只写入你真正修改过的设置，并保留另一个程序所做的更改（同一设置以较晚的保存为准）。已完成游戏列表会合并，不会丢失任何内容。
- 如果保存失败（磁盘已满、没有写入权限），会显示明确的提示——绝不会显示为已保存。

## 数据流向

- 程序**只**与 Steam（商店、社区、Web API）通信，以及——如果你使用的话——IsThereAnyDeal 和 GitHub（检查更新）。
- 没有遥测，没有我们这边的账户，没有云端。
- 手机遥控：手机 ↔ 电脑直连，加密。

## 机密信息

- **Steam 密码：** 从不需要，从不保存。
- **商店 Cookie：** Windows 上保存在凭据管理器中；其他系统上只有开启 *记住我* 时才保存在 `config.json` 中。
- **API 密钥：** 在 `config.json` 中。日志会自动隐藏密钥、Cookie 和代码。
- 不要分享 `config.json` 或设置页面的截图。

## 删除一切

卸载程序，然后删除 `文档/Steam Idle Automation`。在 Windows 上，删除凭据管理器中的条目 `SteamIdleAutomation/FreePackagesCookies`。
