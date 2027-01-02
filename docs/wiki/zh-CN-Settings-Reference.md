# 设置参考

所有设置都保存在数据文件夹中的 `config.json` 里。`code` 中的名称就是文件中的键。

在宽屏上，设置页面最多把分组排成三列：Python 约从 2100 px 窗口宽度起（1300 px 起两列）。更窄的窗口保持一列。

## 常规
| 键 | 默认值 | 含义 |
|---|---|---|
| `api_key` | 空 | Steam Web API 密钥（可选，32 个字符） |
| `steam_id` | 自动 | 你的 17 位 SteamID64 |
| `language` | 自动 | 程序语言：留空 = 系统语言（否则英语），或 `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga` 之一；重新启动后生效 (1.4.0) |
| `language_autofetch` | 开 | 自动获取缺少的语言. 包括所选语言、更新后过期的语言，以及手机请求的语言。关闭后只在你要求时获取。 (3.6.0) |
| `setup_show` | `first` | 显示设置助手: `first` (仅第一次), `always` (每次启动), `never` (从不). 它会一步一步带你设置最重要的选项。开机自启和更新后绝不会自动打开。 (2.9.1) |
| `steam_path` | 自动 | Steam 文件夹 |
| `steam_library` | `steamclient` | `steamclient` = Steam 自己的 `steamclient64.dll`（推荐）；`game` = 调试：某款游戏的 `steam_api64.dll`，否则用 Steam 自己的。旧值 `auto` 会变为 `steamclient` |
| `check_updates` | 开 | `update_mode` = `off`: 仍然检查新版本，但只通知我 |
| `update_mode` | `load` | 自动更新: `off` = 关闭, `load` = 仅下载，准备好后通知我（推荐）, `auto` = 自动安装，正在运行的游戏继续运行 (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | 程序启动时检查更新 / 运行期间检查更新: `every` = 按固定间隔反复检查（推荐）, `push` = 新版本一发布就通知（推送） (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | 检查间隔 (1–999) / 单位: `minutes` = 分钟, `hours` = 小时, `days` = 天, `weeks` = 周, `months` = 个月（30天） (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | 推送：为保险起见仍每隔多久检查（小时） / 推送：收到消息后随机等待，最多（秒） (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | 合适的时机: `unused` = 我有一段时间没使用本程序时（推荐）, `away` = 电脑前没有人时（无鼠标和键盘操作）, `no_games` = 此处没有游戏运行时, `start` = 仅在程序启动后不久, `now` = 下载完成后立即 / 闲置多久后安装（分钟） (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | 仅在一天中的特定时段安装 / 从（时，0–23） / 到（时，0–23） (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | 提前多久通知（秒，0 = 不通知） / “稍后”表示：多久后再试（小时） / 安装后告诉我装了什么 (1.7.7) |
| `qt_update_note` | `system` | 更新提示显示在: `system` = Windows 通知, `window` = 程序窗口内, `both` = 两者都显示. 如果 Windows 不显示通知（已关闭、专注时段），则会显示在窗口中。 (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | 标题栏中的更新按钮 / 标题栏中的更新日志按钮 (2.3.5) |
| `qt_title_click` | `now` | 点击“更新到 v…”时: `now` = 立即更新, `window` = 先显示新内容 (2.3.5) |
| `qt_update_card` | true | 窗口因更新消失时显示小卡片. 告诉你正在更新。如果窗口已隐藏或最小化，则不显示。 (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | 仅安装已发布至少这么久的版本（小时） / 两次自动更新之间至少间隔（小时） (1.7.7) |
| `update_unfinished` | `previous` | 最新版本仍在生成时: `previous` = 使用最新的完整版本（推荐）, `wait` = 等待最新版本, `early` = 本机所需文件一就绪就使用 (1.7.1) |
| `update_pending_minutes` | 15 | 版本生成期间的复查间隔（分钟） (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | 更新日志的语言 ("" = 与程序相同) / 更新日志：同时显示手机应用 / 更新日志：同时显示新测试的条目 (1.7.1) |
| `update_back_updates` | "stay" | 降级后的自动更新: `stay` = 关闭，但仍通知新版本 / `quiet` = 关闭，也不查找新版本 / `keep` = 保持不变（可能马上又升级回去） (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | 降级前复制设置和列表 / 保留多少份副本, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | 允许你自己启动的安装程序在程序运行时更新：游戏继续运行，程序自动重启. 关闭：安装程序会像以前一样先询问并关闭程序，游戏也会随之停止。 / 最长等待安装程序的时间（分钟）, 1–60 (1.7.3) |
| `autostart` | 关 | 随电脑启动（每个版本一个登录启动项） |
| `autostart_resume` | 开 | 重启后继续之前运行的模式 |
| `autostart_minimized` | 开 | 随电脑启动时最小化 |
| `autostart_delay` | 60 | 登录后继续前等待的秒数（0–900）；也会等待 Steam |
| `start_order` | `staged` | `staged` = 先窗口和概览，其余逐个加载，`together` = 全部同时加载 (2.0.4) |
| `start_wait_seconds` | `3` | `staged`：概览显示后等待的秒数 (0–120) |
| `start_pause_seconds` | `2` | `staged`：两部分之间的秒数 (0–60) |
| `start_limit_seconds` | `90` | `staged`：超过此秒数后没有概览也继续 (10–600) |
| `start_pages` | `quiet` | 概览之外的页面: `quiet` = 启动后在空闲时准备（推荐） · `needed` = 仅在我打开时（节省内存） · `together` = 在窗口出现之前全部准备 (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: 准备下一页前鼠标需静止（秒） (0–30) (2.5.6) |
| `close_action` | 询问 | 窗口 X 的作用：`ask`（询问）、`tray`（在时钟旁继续运行）或 `quit`（退出） |
| `minimize_to_tray` | 关 | 最小化按钮也会把窗口隐藏到时钟旁 |
| `tray_always` | 开 | 程序运行时始终在时钟旁显示图标 (1.8.7) |
| `tray_keep_shown` | 开 | 让图标在任务栏设置中保持开启 (2.7.0) |
| `remember_window` | 开 | 像上次一样在同一显示器、同一位置和大小打开，最大化/全屏 |
| `stop_all_buttons` | `both` | 窗口中的按钮 (1.9.7): `both` = 两个都显示（推荐） / `stop` = 仅“全部停止” / `quit` = 仅“全部停止并退出” / `none` = 都不显示（时钟旁的菜单中仍有） |
| `stop_all_hold` | `manual` | 之后的自动启动: `manual` = 暂停，直到我手动启动（推荐） / `minutes` = 暂停固定时间 / `none` = 立即允许（计划可能再次启动） |
| `stop_all_hold_minutes` | 60 | 暂停分钟数 |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | “全部停止”会停止哪些内容: `playtime` = 游戏时间 / `achievements` = 成就 / `free` = Free Packages / `cards` = 集换式卡牌 / `tools` = 市场、密钥和许可证清理 / `events` = 活动助手 / `pictures` = 加载商店图片 / `scans` = 搜索（目录、免费列表、价格、愿望单） |
| `stop_all_ask` | `never` | 停止前询问: `never` = 从不，点一下即可（推荐） / `running` = 仅在有任务运行时 / `always` = 始终 |
| `stop_quit_ask` | `never` | 停止并退出前询问: `never` = 从不，点一下即可（推荐） / `running` = 仅在有任务运行时 / `always` = 始终 |
| `stop_quit_wait_seconds` | 15 | 留给游戏正常结束的秒数 |
| `stop_quit_resume` | 开 | 下次自动启动时继续之前运行的内容 |
| `stop_quit_server` | 开 | 同时结束后台的服务器模式 |
| `ui_window` | `qt` | Python（1.5.8 至 2.2.7）：打开哪个窗口。自 2.2.8 起无效，只有 Qt 窗口 |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8)：设计、自定义颜色和环绕光（位置、样式、颜色、速度、宽度等） |
| `rgb_sync` (2.0.9) | 关 | Python: 让电脑灯光与应用同步。实验性功能：尚未用真实的 RGB 设备测试。无论是否能用，请通过 GitHub Issue 告诉我们。 |
| `rgb_source` | `auto` | 连接方式: `auto` = 自动：OpenRGB，否则 Windows, `openrgb` = 仅 OpenRGB, `windows` = 仅 Windows 动态照明 |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB 服务器地址 / OpenRGB 服务器端口 |
| `rgb_effect` | `app` | 效果: `app` = 与窗口相同, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | 颜色: `app` = 与窗口相同, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | 灯光如何分布: `device` = 每个设备显示完整一圈, `chain` = 一道光穿过所有设备, `same` = 所有灯珠颜色相同 |
| `rgb_when` | `always` | 电脑何时亮起: `always` = 始终, `window` = 仅当此窗口位于最前面时, `games` = 仅当有游戏运行时 |
| `rgb_brightness` | 100 | 亮度（百分比）, 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | 每圈秒数（0 = 与窗口相同） / 每秒画面数（推荐 30） |
| `rgb_reverse` / `rgb_restore` | 关 / 开 | 反方向运行 / 之后恢复原来的灯光 |
| `rgb_skip` | [] | 参与的设备: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8)：流畅滚动、停在整行、每格滚轮行数、行高、文字大小 |
| `qt_font` | `""` | 字体 – 正文字体 (3.6.1) |
| `qt_font_title` | `""` | 字体 – 标题字体 (3.6.1) |
| `qt_font_list` | `""` | 字体 – 列表字体 (3.6.1) |
| `qt_font_mono` | `""` | 字体 – 代码和数字字体 (3.6.1) |
| `font_folders` | `[]` | 字体 – 自己的文件夹 (3.6.1) |
| `font_web` | 开 | 字体 – 显示可下载的自由字体 (3.6.1) |
| `font_shuffle` | `false` | 字体 – 随机更换字体 (3.6.6) |
| `font_shuffle_every` | `1` | 字体 – 更换间隔 (3.6.6) |
| `font_shuffle_unit` | `"days"` | 字体 – 单位 (3.6.6) |
| `font_shuffle_from` | `"program"` | 字体 – 从哪些字体中选 (3.6.6) |
| `font_shuffle_parts` | `"one"` | 字体 – 更换哪些部分 (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | 字体 – 哪些类型 (3.6.6) |
| `font_shuffle_start` | `false` | 字体 – 每次启动程序时也更换 (3.6.6) |
| `font_shuffle_fair` | `true` | 字体 – 全部轮过一遍之前不重复 (3.6.6) |
| `font_shuffle_tell` | `true` | 字体 – 简短提示当前是哪个字体 (3.6.6) |
| `font_favourites` | `[]` | 字体 – 收藏 (3.6.6) |
| `font_sample` | `""` | 字体 – 你的试写文字 (3.6.6) |
| `font_sample_size` | `22` | 字体 – 你的试写文字 (px) (3.6.6) |
| `font_sample_list` | `false` | 字体 – 列表中也显示 (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9)：列表和整个窗口的缩放百分比、带名称的菜单 |
| `qt_zoom_snap` | `true` | 缩放步进对齐整行（推荐） (3.0.5) |
| `qt_zoom_rows` | `1` | 每级缩放增减的行数（推荐 1）, 1–5 (3.0.5) |
| `review_top` | 8 | 年度回顾: 任务列表中的游戏数 (3–12) (Python, 1.9.8) |
| `review_ach_runs` | 开 | 年度回顾: 计入仅解锁成就的运行 (Python, 1.9.8) |
| `review_names` | 开 | 年度回顾: 显示游戏名称（保存的图片中也显示） (Python, 1.9.8) |
| `review_humor` | 开 | 年度回顾: 带点幽默的推荐信 (Python, 1.9.8) |
| `review_animate` | 开 | 年度回顾: 页面和印章带动画 (Python, 1.9.8) |
| `review_remind` | 开 | 年度回顾: 新年前后提醒 (Python, 1.9.8) |
| `review_steam` | 开 | 年度回顾: 显示 Steam Replay 数字的页面. 打开年度回顾时向 Steam 获取您的 Replay，不会保存任何内容。 (2.6.8) |
| `review_steam_compare` | 开 | 年度回顾: 并排显示本应用的数字 (2.6.8) |
| `review_steam_months` | 开 | 年度回顾: 每月小时数（Steam 统计） (2.6.8) |
| `review_steam_top` | 5 | 年度回顾: 玩得最多的游戏（Steam 统计） (0–10) (2.6.8) |
| `review_steam_open` | `browser` | 年度回顾: 打开 Steam 页面的位置: `browser` = 在浏览器中, `steam` = 在 Steam 中 (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / 开 | Python: 滑动手感: `direct` = 立即开始，柔和停下（推荐）, `soft` = 柔和开始，柔和停下 / 保留已绘制的行（滚动更流畅，推荐） (1.7.2) |
| `row_numbers` | 开 | Python: 为游戏列表的行编号（仅供滚动时参考，不影响排序） (1.7.6) |
| `test_appid` | 480 | 测试按钮使用的游戏 |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | 开 / 关 / 关 | 切换前询问 / 显示登录名 / 也允许未记住登录的账户（Steam 会询问密码） |
| `account_after` | `none` (`same`, `last`) | Steam 账户 – 切换之后: `none` = 不启动任何功能, `same` = 继续之前运行的功能, `last` = 启动该账户上次运行的功能 |
| `account_parts` | `lists, free, targets, library` | 每个账户分开保存: `lists` = 已完成的游戏, `free` = Free Packages 历史, `targets` = 游戏时长和成就设置, `library` = 排除项和库筛选 |
| `account_start_steam` / `account_silent` / `account_go_online` | 开 / 开 / 开 | 之后重新启动 Steam / 最小化启动 Steam / 为该账户关闭 Steam 离线模式 |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | 关 / 60 / 120 / 10 | Steam 无法关闭时强制结束（云存档可能不完整） / 等待 Steam 关闭的秒数 / 等待登录的秒数 / 保留的备份数（0 = 全部） |
| `shots_show` | `all` | 截图: `all` = 所有图片, `local` = 仅未上传的, `uploaded` = 仅已上传的, `unlisted` = 仅 Steam 列表中缺少的 |
| `shots_sort` | `newest` | 截图 – 顺序: `newest` = 最新的在前, `oldest` = 最旧的在前, `largest` = 最大的在前, `smallest` = 最小的在前 |
| `shots_double` / `workshop_double` | `open` / `web` | 双击: `open` = 打开, `folder` = 打开文件夹, `steam` = Steam 截图管理器 / `web` = 创意工坊页面, `steam` = 在 Steam 中打开, `folder` = 打开文件夹 |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / 开 / 关 | 预览宽度（像素） / 打开页面时读取 / 显示这台电脑上的所有 Steam 账户 |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / 开 / 开 | 导出: `zip` = 一个 ZIP 文件, `folder` = 一个文件夹 / 按游戏和日期命名文件 / 每个游戏一个文件夹 |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | 添加图片: `file` = 使用文件的日期, `now` = 使用今天的日期 / JPG 质量（百分比） / 最长边（像素，0 = Steam 允许的最大值） |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | 备份文件夹 / 保留的备份数（0 = 全部） |
| `workshop_show` / `workshop_titles` | `all` / 开 | 创意工坊: `all` = 所有物品, `outdated` = 仅等待更新的, `problems` = 仅有问题的, `orphan` = 仅未安装的游戏 / 向 Steam 查询名称和最新版本 |
| `event_mode` | `remind` (`off`, `auto`) | Steam 活动 – 允许应用做什么: `off` = 什么都不做, `remind` = 仅提醒（不更改 Steam 上的任何内容）, `auto` = 自动浏览队列并领取免费物品 |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam 活动 – 哪个队列: `new` = 为您推荐的新品, `soon` = 即将推出, `releases` = 所有新品 |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | 开 / 关 / 开 / 开 / 开 | Steam 活动 – 特卖有奖励时浏览探索队列 / 没有特卖时也浏览（没有奖励） / 如果特卖提供，领取每日免费贴纸 / 在这台电脑上显示消息 / 在手机上显示消息 |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam 活动 – 两次检查之间的小时数 [1–48] / 不早于这个钟点（0–23） [0–23] / 每天最多队列数 [1–10] / 每个游戏的停顿秒数 [1–60] / 提前多少天预告（0 = 仅开始时） [0–14] / 结束前多少天提醒（0 = 从不） [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam 活动 – 提醒内容: `sale` = 大型特卖开始, `open` = 今天尚未领取的物品, `ending` = 特卖即将结束且仍有物品未领, `awards` = Steam 大奖, `nextfest` = 提供免费试玩的 Next Fest, `fest` = 主题游戏节 |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | 开 / 开 / 开 / 开 / 开 | 其他商店的免费游戏 – 查看其他商店的免费游戏 / 预告的游戏开始后不久再次查看 / 同时显示已预告的游戏 / 在这台电脑上显示消息 / 在手机上显示消息 |
| `gw_stores` | `epic, gog, prime` | 其他商店的免费游戏 – 商店: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | 其他商店的免费游戏 – 通知内容: `new` = 新的免费游戏, `ending` = 即将结束的赠送, `next` = 已预告的游戏 |
| `gw_hours` / `gw_end_hours` | 6 / 6 | 其他商店的免费游戏 – 查看间隔（小时） [1–168] / “即将结束”的界限（结束前小时数） [1–72] |
| `gw_prime_days` | 34 | 其他商店的免费游戏 – Prime 游戏在列表中保留（天） [7–120]. Amazon 只公布游戏开始的日期，从不公布结束日期。超过这个天数后游戏会从列表中消失，但可能仍可领取。 |
| `gw_extras` / `gw_hide_done` | 关 / 关 | 其他商店的免费游戏 – 同时显示免费附加内容（DLC） / 隐藏已领取的游戏 |
| `gw_country` | – | 其他商店的免费游戏 – 商店国家/地区. 两个字母，决定货币（DE = 欧元）。 |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | 开 / 开 / 开 / 开 | 发售日历 – 关注愿望单的发售日期 / 在计划发售时间后不久再检查一次 / 在这台电脑上显示消息 / 在手机上显示消息 |
| `cal_tell` | `soon, out, moved, dated` | 发售日历 – 通知内容: `soon` = 即将发售, `out` = 已发售, `moved` = 日期已变更, `dated` = 日期已公布 |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | 发售日历 – 提前多少天提醒 [1–60] / 额外提醒，提前天数（0 = 无） [0–180] / 提醒不早于（时） [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | 开 / 开 / 开 / 开 | 发售日历 – 包括 DLC、原声音乐和软件 / 包括抢先体验发售 / 包括只有月份、季度或年份的游戏 / 包括没有任何日期的游戏 |
| `cal_hours` / `cal_past_days` | 12 / 30 | 发售日历 – 查看间隔（小时） [1–168] / 已发售游戏继续显示（天） [0–365] |
| `cal_view` | `month` | 发售日历 – 日历打开时显示为: `month` = 月, `list` = 列表 |
| `cal_week` | `auto` | 发售日历 – 每周开始于: `auto` = 与系统相同, `monday` = 星期一, `sunday` = 星期日 |
| `gn_on` | 开 | 你的游戏的新闻 – 收集我的游戏的新闻 (3.2.4) |
| `gn_games` | `all` | 你的游戏的新闻 – 查看: `all` = 库中的所有游戏 / `played` = 我玩过的游戏 / `recent` = 最近两周的游戏 (3.2.4) |
| `gn_notify` | `star` | 你的游戏的新闻 – 有新闻时通知我: `off` = 不通知 / `star` = 带星标的游戏 / `recent` = 最近两周的游戏和带星标的游戏 / `played` = 我玩过的所有游戏 / `all` = 所有游戏 (3.2.4) |
| `gn_tell` | `patch, news` | 你的游戏的新闻 – 通知内容: `patch` = 补丁说明 / `news` = 新闻 / `press` = 媒体 (3.2.4) |
| `gn_hours_recent` | 6 | 你的游戏的新闻 – 带星标和最近两周的游戏：每隔（小时） [1–168] (3.2.4) |
| `gn_hours_played` | 24 | 你的游戏的新闻 – 其他玩过的游戏：每隔（小时） [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | 你的游戏的新闻 – 其余所有游戏：每隔（小时） [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | 你的游戏的新闻 – 每小时最多询问 Steam 的次数 [10–1200] (3.2.4) |
| `gn_pause` | 2 | 你的游戏的新闻 – 两次询问之间的间隔（秒） [1–60] (3.2.4) |
| `gn_each` | 5 | 你的游戏的新闻 – 每个游戏的最新文章数 [1–20] (3.2.4) |
| `gn_keep_days` | 90 | 你的游戏的新闻 – 文章在列表中保留（天） [7–730] (3.2.4) |
| `gn_bundle` | 60 | 你的游戏的新闻 – 把新闻合并为一条消息（分钟，0 = 立即） [0–1440] (3.2.4) |
| `gn_press` | 关 | 你的游戏的新闻 – 也包括媒体文章 (3.2.4) |
| `gn_guess` | 开 | 你的游戏的新闻 – “Update 1.2”之类的标题即使没有 Steam 标记也算补丁说明 (3.2.4) |
| `gn_translate` | 开 | 你的游戏的新闻 – 有译文时显示译文 (3.2.4) |
| `gn_open_reads` | 开 | 你的游戏的新闻 – 打开文章即标为已读 (3.2.4) |
| `gn_unread` | 关 | 你的游戏的新闻 – 开始时只显示未读 (3.2.4) |
| `gn_view` | `all` | 你的游戏的新闻 – 首先显示: `all` = 全部 / `patch` = 补丁说明 / `news` = 新闻 / `press` = 媒体 (3.2.4) |
| `gn_desktop` | 开 | 你的游戏的新闻 – 在这台电脑上显示消息 (3.2.4) |
| `gn_phone` | 开 | 你的游戏的新闻 – 在手机上显示消息 (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | 开 / 开 / 开 | 绊线 – 监视游戏时间（推荐） / 当 Steam 没有增加游戏时间时提醒 / 当应用与 Steam 显示的时长不同时提醒 |
| `tripwire_minutes` | 120 | 绊线 – 提醒前没有新增时间的分钟数（30–1440，推荐 120） |
| `tripwire_diff_hours` | 3 | 绊线 – 允许的小时差（0.5–100，推荐 3） |
| `tripwire_check_minutes` | 10 | 绊线 – 每隔 … 分钟查询 Steam（5–120，推荐 10） |
| `tripwire_confirm` | 3 | 绊线 – 提醒前连续异常的检查次数（1–20，推荐 3） |
| `tripwire_repeat_hours` | 24 | 绊线 – … 小时后再次提醒同一问题（0 = 从不，推荐 24） |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | 开 / 开 / 开 / 开 | 绊线 – 学习 Steam 平时的延迟，必要时等待更久（推荐） / 恢复正常时也提醒 / 在这台电脑上显示消息 / 在手机上显示消息 |
| `tripwire_restart` | 开 | 绊线 – 结束并重启 Steam 不再计时的游戏 (2.8.6) |
| `tripwire_catch_up` | 开 | 绊线 – 补上 Steam 缺少的时间 (2.8.6) |
| `tripwire_tries` | 2 | 绊线 – 放弃前每个游戏的尝试次数 (2.8.6) |
| `tripwire_done_minutes` | 30 | 绊线 – 已结束的游戏：允许的偏差（分钟） (2.8.6) |
| `tripwire_ignore` | 空 | 绊线 – 从不检查这些游戏（AppID，用逗号分隔） |
| `dice_state` | `any` | 今天玩什么？ – 哪些游戏 (2.8.0): `any` = 全部, `new` = 从未真正玩过, `started` = 已开始玩, `forgotten` = 被遗忘的 |
| `dice_players` | `any` | 今天玩什么？ – 谁来玩: `any` = 无所谓, `solo` = 单人, `coop` = 合作, `couch` = 同屏一起, `multi` = 多人 |
| `dice_installed` / `dice_genres` | `any` / `[]` | 今天玩什么？ – 已安装: `any`, `yes`, `no` / 游戏类型 |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | 今天玩什么？ – 最多 … 小时通关 [0–500] / 至少 … 小时通关 [0–500] / 好评率至少 … % [0–100]; 0 = 无所谓 |
| `dice_count` | 1 | 今天玩什么？ – 每次掷出的游戏数 [1–6] |
| `dice_weight` | `equal` | 今天玩什么？ – 更常出现: `equal` = 一视同仁, `new` = 玩得少的, `reviews` = 评价好的, `short` = 很快通关的, `forgotten` = 很久没玩的 |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | 今天玩什么？ – “从未真正玩过”：不超过 … 小时 [0–100] / “被遗忘”：… 天没玩 [1–3650] / 不重复最近 … 个建议 [0–500] |
| `dice_real` / `dice_free` / `dice_family` | 开 / 开 / 开 | 今天玩什么？ – 只算真正玩过的时间：扣除本应用挂机的时长 / 包括免费游戏 / 包括 Steam 家庭的游戏 |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | 关 / 关 / 关 / 关 / 关 / 开 | 今天玩什么？ – 包括软件 / 包括工具 / 包括试玩版 / 包括原声音轨和其他附加内容 / 包括资料不全的游戏 / 显示骰子滚动动画 |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | 追赶计算器 – 我每天的小时数 (3.0.8): `nonstop` = 全天不停, `weeks` = 与最近两周相同, `own` = 自定数值 [1–24] |
| `chase_lead` | 1 | 追赶计算器 – 领先多少小时算超过 |
| `chase_still` / `chase_same` / `chase_nonstop` | 开 / 开 / 开 | 追赶计算器 – 显示这些情况: 如果对方停下 / 如果对方照旧 / 如果对方全天运行 |
| `chase_sort` | `hours` | 追赶计算器 – 排序: `hours` = 时长最多的在前, `soon` = 最快超过的在前 |
| `chase_refresh_hours` | 12 | 追赶计算器 – … 小时后重新读取公开的个人资料（0 = 仅用按钮） |
| `chase_game` / `chase_rivals` | 0 / `{}` | 追赶计算器 – 查找游戏 (AppID) / 玩家 |
| `dice_conds` / `dice_match` | `[]` / `all` | 今天玩什么？ – 自定义条件 / 游戏符合的要求：: `all` = 满足所有条件, `any` = 至少满足一个条件 |
| `dice_never` / `dice_last` | `[]` / `[]` | 今天玩什么？ – 永不建议 (AppIDs) / 不重复最近 … 个建议 (AppIDs) |
| `awake_on` | 开 | 电脑睡眠 – 有任务运行时保持电脑唤醒 (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | 电脑睡眠 – 为以下功能保持唤醒: `playtime` = 游戏时长, `achievements` = 成就, `free` = 免费包, `cards` = 挂卡 |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | 关 / 开 / 关 / 关 | 电脑睡眠 – 同时保持屏幕常亮 / 仅在等待时也保持唤醒（自己的游戏、计划、网络、Steam） / 只等待新游戏时也保持唤醒 / 使用电池时也保持 |
| `awake_battery_min` | 30 | 电脑睡眠 – 使用电池时的下限（%） [5–100] |
| `inv_on` | 关 | 对好友隐身 – 挂机时对好友隐藏我 (3.2.9) |
| `inv_status` | `invisible` | 对好友隐身 – 挂机时的状态: `invisible` = 隐身，聊天仍可用（推荐） / `offline` = 离线，无聊天 (3.2.9) |
| `inv_after` | `before` | 对好友隐身 – 之后的状态: `before` = 和之前一样（推荐） / `online` = 在线 / `away` = 离开 / `busy` = 忙碌 / `nothing` = 保持隐藏 (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | 对好友隐身 – 在以下功能运行时隐藏: `playtime` = 游戏时长 / `achievements` = 成就 / `cards` = 挂卡 (3.2.9) |
| `inv_paused` | 开 | 对好友隐身 – 暂停期间也保持隐藏 (3.2.9) |
| `inv_own` | 关 | 对好友隐身 – 我自己玩游戏时显示我 (3.2.9) |
| `inv_delay` | 60 | 对好友隐身 – 最后一个游戏结束后恢复（秒） [0–3600] (3.2.9) |
| `inv_respect` | 开 | 对好友隐身 – 如果我中途改过状态，就不再更改 (3.2.9) |
| `inv_strict` | 关 | 对好友隐身 – 隐藏后才启动游戏 (3.2.9) |
| `inv_window` | 关 | 对好友隐身 – 仅在特定时段 (3.2.9) |
| `inv_from` | 8 | 对好友隐身 – 从（点） [0–23] (3.2.9) |
| `inv_to` | 18 | 对好友隐身 – 到（点） [0–23] (3.2.9) |
| `inv_tell` | `trouble` | 对好友隐身 – 电脑和手机上的通知: `trouble` = 仅在出错时 / `all` = 每次 / `none` = 从不 (3.2.9) |
| `after_action` | `none` | 电脑睡眠 – 全部完成后: `none` = 保持开机, `sleep` = 睡眠, `hibernate` = 休眠, `shutdown` = 关机 |
| `after_parts` | `playtime, achievements, free, cards` | 电脑睡眠 – 以下功能必须完成 |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | 电脑睡眠 – 鼠标键盘无人操作（分钟，0 = 不检查） [0–240] / 可取消的倒计时（秒） [30–3600] / “稍后”等待（分钟） [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | 关 / 开 / 关 | 电脑睡眠 – 计划时段结束视为完成 / 其他程序保持唤醒时等待（影片、下载） / 每次都执行（否则仅一次，之后保持开机） |
| `after_window` / `after_from` / `after_to` | 关 / 22 / 7 | 电脑睡眠 – 仅在特定时段 / 从（点） / 到（点） |
| `after_desktop` / `after_phone` | 开 / 开 | 电脑睡眠 – 在这台电脑上显示消息 / 在手机上显示消息 |
| `cost_on` | 开 | 电费 – 显示电费 (3.0.9) |
| `cost_watts` | 60 | 电费 – 挂机时电脑的功耗（瓦） [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | 电费 – 每千瓦时电价 [0–10000] / 货币 (3.0.9) |
| `cost_anyway` | `never` | 电费 – 电脑本来就会开着吗？: `never` = 不会，只为挂机而开, `hours` = 会，在特定时段, `always` = 会，一直开着 (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | 电费 – 本来就开着：从（点） / 本来就开着：到（点） (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | 电费 – 在这些日子: `0` = 一, `1` = 二, `2` = 三, `3` = 四, `4` = 五, `5` = 六, `6` = 日 (3.0.9) |
| `cost_extra_watts` | 5 | 电费 – 电脑本来就开着时挂机的额外功耗（瓦） [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | 电费 – 计入内容: `playtime` = 游戏时长, `achievements` = 成就 (3.0.9) |
| `cost_main` | `month` | 电费 – 大号数字: `today` = 今天, `week` = 最近 7 天, `month` = 本月, `year` = 今年, `all` = 全部记录 (3.0.9) |
| `cost_night` | 关 | 电费 – 特定时段的第二电价（夜间电价） (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | 电费 – 第二电价（每千瓦时） [0–10000] / 第二电价：从（点） / 第二电价：到（点） (3.0.9) |
| `net_watch` | 开 | 网络中断 – 检测网络中断（推荐） (2.5.1) |
| `net_check_minutes` | 1 | 网络中断 – 每隔几分钟检查网络（1–60，推荐 1） (2.5.1) |
| `net_compare` | 开 | 网络中断 – 恢复后与 Steam 核对（推荐） (2.5.1) |
| `net_compare_minutes` | 120 | 网络中断 – 等待 Steam 更新的分钟数（30–720，推荐 120） (2.5.1) |
| `net_catch_up` | 开 | 网络中断 – 补上缺少的游戏时间和成就（推荐） (2.5.1) |
| `net_min_minutes` | 2 | 网络中断 – 中断至少几分钟才提醒（0–120，推荐 2） (2.5.1) |
| `net_note_back` | 开 | 网络中断 – 网络恢复时提醒（推荐） (2.5.1) |
| `net_note_result` | 开 | 网络中断 – 通知核对结果（推荐） (2.5.1) |
| `net_board` | 开 | 网络中断 – 在手机应用中显示一次结果（推荐） (2.5.1) |
| `net_desktop` | 开 | 网络中断 – 在这台电脑上显示消息 (2.5.1) |
| `net_phone` | 开 | 网络中断 – 在手机上显示消息 (2.5.1) |
| `net_keep` | 开 | 网络中断 – 保存网络中断历史. 每次中断都会连同开始、结束、时长以及与 Steam 核对的结果写入这台电脑的缓存数据库。电脑和手机在“网络和 IP 地址”中显示。 (2.8.5) |
| `net_keep_days` | 365 | 网络中断 – 中断记录保留（天）. 0 = 永久。最多保留最新的 5,000 次中断。 (2.8.5) |
| `net_keep_short` | 开 | 网络中断 – 也记录没有提醒的短暂中断 (2.8.5) |
| `net_public_ip` | 开 | 网络中断 – 查询互联网上的地址. 向 Cloudflare 询问这台电脑来自哪个地址，仅在有人在电脑或手机上查看概览时进行。不会发送其他内容。 (2.8.5) |

## 库
| 键 | 默认值 | 含义 |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | 开 | 哪些算作库 |
| `include_demos` | 关 | 试玩版. 关闭：无论以何种方式启动，试玩版都不会获得游戏时间。是否为试玩版由 Steam 自己说明，而不是看名称。 (4.0.6) |
| `include_unclear` | 关 | Steam 未说明类型的项目. Steam 没有说明这些是否为试玩版。关闭时，它们不会获得游戏时间。 (4.0.6) |
| `extra_appids` | 空 | 手动添加的 AppID |
| `excluded` | 反作弊游戏 | 永不启动 |
| `hidden_games` | `[]` | 已隐藏的游戏 (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | 隐藏位置： `library` = 游戏时长和成就, `tools` = 统计、报告和工具, `files` = 存档、截图和创意工坊, `phone` = 手机应用、语音和 AI (3.2.2) |
| `hide_running` | off | 隐藏的游戏在运行时仍然显示 (3.2.2) |
| `hide_alone` | off | 不为隐藏的游戏挂时长，也不解锁成就 (3.2.2) |
| `hide_sums` | on | 将隐藏的游戏计入总计和进度 (3.2.2) |
| `hide_note` | on | 在列表下方显示隐藏了多少游戏 (3.2.2) |
| `auto_refresh_minutes` | 3 | 运行时重新加载库，0 = 关 |
| `watch_for_new_games` | 开 | 待机而不是结束 |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | 开 / 开 / 开 | 游戏图片 – 在库列表中显示图片 / 在 Steam 查找较新游戏的图片 / 用 SteamGridDB 补全缺失图片 (1.6.8) |
| `sgdb_key` | 空 | SteamGridDB 密钥. 免费：在该网站用 Steam 登录，并从 API 页面复制密钥。密钥会加密保存。 |
| `pic_sgdb_style` | `any` | SteamGridDB 图片的风格: `any` = 评分最高，任意风格, `alternate` = 其他美术图, `blurred` = 模糊背景, `white_logo` = 白色标志, `material` = 扁平简洁, `no_logo` = 无标志 |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | 关 / 关 | 允许搞笑图片 / 允许标记为成人的图片 |
| `pic_retry_days` | 14 | 多少天后重新查找缺失图片, 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | 开 / 开 / 256 | Python: 启动后将所有已保存的图片读入内存（推荐） / 在后台从 Steam 获取整个库缺少的图片（推荐） / 图片占用内存（MB，推荐 256）, 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | 开 | 在商店搜索和 Free Packages 中也显示图片 (1.7.4) |
| `spic_on` / `spic_paused` | 关 / 关 | 整个 Steam 商店的图片 / 已由你暂停 (1.7.4) |
| `spic_scope` | `store` | 哪些图片: `store` = 整个商店（先加载游戏库和愿望单）, `library` = 仅我的游戏库, `wishlist` = 仅我的愿望单 (1.7.4) |
| `spic_size` | `normal` | 图片大小: `small` = 小，231 x 87（每张约 12 KB）, `normal` = 普通，460 x 215（每张约 42 KB，推荐）, `large` = 大，920 x 430（每张约 95 KB） (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | 开 / 开 / 开 / 开 / 开 / 开 | 游戏的图片 / DLC 的图片 / 试玩版的图片 / 软件的图片 / 其他一切（原声音轨、视频、模组、硬件） / 包括尚未发行的 (1.7.4) |
| `spic_min_reviews` | 0 | 仅限评测数至少为此值的游戏（0 = 全部） (1.7.4) |
| `spic_folder` | "" | 这些图片的保存位置 (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | 这些图片最多占用（GB，0 = 不限） / 磁盘始终保留的可用空间（GB） (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | 同时加载的图片数（推荐 6） / 每秒最多图片数（推荐 20，减轻 Steam 服务器负担） / 限速（Mbit/s，0 = 无） (1.7.4) |
| `spic_when` | `always` | 何时加载: `always` = 始终在后台（推荐）, `idle` = 仅当应用没有其他任务时, `window` = 仅在特定时段 (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | 从（小时，0–23） / 到（小时，0–23） (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | 开 / 90 | 我玩游戏时暂停（推荐） / 多少天后检查更改的图片（0 = 从不） (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | 开 / 开 / 开 / 开 / 开 | Steam 家庭（借用的游戏） (1.6.9) – 读取 Steam 家庭 / 家庭（借用） / 也列出我从未玩过的可借用游戏 / 在库中显示“拥有者”列 / 读取谁在何时玩过什么 |
| `family_idle` / `family_achievements` | 关 / 关 | 挂机借用的游戏（游戏时间） / 在借用的游戏中解锁成就 |
| `family_quiet_days` | 14 | 若他人在最近 … 天内玩过，则不碰该游戏（0 = 关闭） [0–365] |
| `family_min_copies` | 1 | 仅限家庭至少拥有 … 份的游戏 [1–6] |
| `family_max_parallel` | 0 | 同时运行的借用游戏（0 = 无单独限制） [0–32] |
| `family_guard_own_days` | 0 | 若他人在最近 … 天内玩过，也不碰我自己共享的游戏（0 = 关闭） [0–365] |
| `family_skip_members` | 空 | 绝不挂机这些人的游戏 (名称或 SteamID64，用逗号分隔) |
| `family_refresh_hours` | 24 | 每隔 … 小时重新询问 Steam [1–720] |

## 游戏时间
| 键 | 默认值 | 含义 |
|---|---|---|
| `skip_above_hours` | 100 | 目标游戏时间，0 = 无目标 |
| `hours_per_game` | 12 | 每次运行的上限，0 = 无 |
| `max_parallel` | 30 | 同时运行的游戏数（1–32） |
| `slot_share` | 关 | 将空闲的成就位置用于游戏时间 |
| `slot_share_total` | 32 | 两种模式合计的位置数（1–32） |
| `slot_share_pick` | `most_left` | 由哪个游戏让出位置：`most_left` = 离目标最远的 / `least_left` = 离目标最近的 / `newest` = 最后启动的 / `longest_run` = 运行时间最长的 |
| `slot_share_same_game` | 开 | 如果等待的游戏本身正在挂机，则使用它自己的位置 |
| `playlist_active` | `""` | 运行内容 (2.0.8): `""` = 整个库 / `@paid` = 仅付费游戏 / `@free` = 仅免费游戏 / `@free_first` = 先免费游戏，后付费游戏 / `@paid_first` = 先付费游戏，后免费游戏 / `@touch` = 每款游戏运行几分钟 (3.0.3) / `id` = 播放列表 |
| `playlists` | `[]` | 播放列表: `name`, `games` (≤ 32), `goal` = `endless` (直到您停止) / `total` (直到每款游戏达到 X 小时) / `each` (每款游戏 X 小时后停止) / `app` (设置中的目标), `hours`, `parallel` (同时运行数（0 = 自动）), `order` = `list` (按此列表) / `app` (按库上方所选), `excluded` (也运行排除列表中的游戏) |
| `playlist_paid` | `goal: app` | 仅付费游戏: `goal`, `hours`, `parallel`, `unsold` (也包括 Steam 已下架的游戏（价格未知）) |
| `playlist_split` | `goal: app` | 先免费游戏，后付费游戏 / 先付费游戏，后免费游戏 / 仅免费游戏: `goal`, `hours`, `parallel`, `fill` (下方表格可使用上方表格空出的位置), `unknown` (没有价格的游戏), `family` (从家庭借来的游戏) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | 每款游戏运行几分钟: 每款游戏的分钟数, 1–600 (3.0.3) |
| `touch_games` | `all` | 哪些游戏: `all` = 所有游戏一起 / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | 额外分钟数, 0–30. Steam 按整分钟计算且略有延迟。留一点余量就能确保达到目标。 (3.0.3) |
| `touch_parallel` | `0` | 每款游戏运行几分钟: 同时运行数（0 = 自动）, 0–32 (3.0.3) |
| `run_save_restart` | `all` | 游戏运行时保存: `all` = 停止所有游戏，然后重新开始 / `needed` = 仅重启时间有变化的游戏. 适用于带“保存”按钮的设置。无论哪种方式，已运行的时间都会计入。 (3.1.6) |
| `plan_active` | `""` | 运行哪个计划： `id` (3.1.7) |
| `plans` | `[]` | 计划由依次运行的区块组成。每个区块决定哪些游戏、运行多久、按什么顺序。 `name`, `blocks`： `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | 视图的首个列表: `all` = 全部 / `open` = 未完成 / `done` = 已完成 / `skipped` = 已跳过 (3.0.3) |
| `list_start_when` | `switch` | 何时选中: `switch` = 每次切换视图时 / `start` = 仅在程序启动时，之后每个视图记住自己的列表 (3.0.3) |
| `list_start_playtime` | `""` | 视图的首个列表 – 游戏时长: `""` = 与所有视图相同 (3.0.3) |
| `list_start_achievements` | `""` | 视图的首个列表 – 成就: `""` = 与所有视图相同 / `checked` = 已检查 (3.0.3) |
| `list_start_free` | `""` | 视图的首个列表 – 免费包: `""` = 与所有视图相同 (3.0.3) |
| `slot_share_resume` | `first` | 暂停的游戏如何继续：`first` = 最先，优先于其他游戏 / `queue` = 按正常顺序 |
| `slot_share_batch` | 1 | 等待的游戏达到此数量时让出位置 |
| `slot_share_wait_minutes` | 60 | ……或等待这么多分钟后（0 = 从不） |
| `slot_share_keep_minutes` | 5 | 不暂停将在此时间内完成的游戏（分钟） |
| `slot_share_min_run_minutes` | 0 | 每个游戏至少运行（分钟） |
| `slot_share_return_seconds` | 30 | 多久后归还位置（秒） |
| `slot_share_slow_minutes` | 30 | 解锁达到此时长即视为缓慢（每个游戏的分钟数） |
| `slot_share_slow_max` | 0 | 同时进行的缓慢解锁数（0 = 无单独限制） |
| `playtime_order` | `least_left` | 顺序 |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / 空 | 每小时价格目标 |
| `paid_on` | 关 | 实付价格 – 自动读取购买记录 (3.3.0) |
| `paid_days` | 1 | 实付价格 – 几天后重新读取 [1–30] (3.3.0) |
| `paid_else` | `regular` | 实付价格 – 没有已知购买记录的游戏: `regular` = 使用 Steam 原价 / `current` = 使用今天的 Steam 价格 / `none` = 不计入 (3.3.0) |
| `paid_split` | `price` | 实付价格 – 一次购买多个游戏: `price` = 按原价比例分摊 / `even` = 平均分摊 (3.3.0) |
| `paid_dlc` | 关 | 实付价格 – 将 DLC 和原声带计入游戏价格 (3.3.0) |
| `paid_gifts` | 开 | 实付价格 – 把送给他人的礼物计入支出 (3.3.0) |
| `paid_ingame` | 开 | 实付价格 – 把游戏内购买计入支出 (3.3.0) |
| `paid_guard` | 开 | 实付价格 – 退款保护从实际购买日算起 (3.3.0) |
| `paid_tell` | `deadline, cheaper` | 实付价格 – 通知内容: `deadline` = 退款期限即将结束 / `cheaper` = 仍可退款的游戏降价了 (3.3.0) |
| `paid_tell_days` | 2 | 实付价格 – 到期前几天提醒 [1–13] (3.3.0) |
| `paid_cheaper` | 20 | 实付价格 – 便宜多少百分比时提醒 [1–90] (3.3.0) |
| `paid_desktop` | 开 | 实付价格 – 在这台电脑上显示消息 (3.3.0) |
| `paid_phone` | 开 | 实付价格 – 在手机上显示消息 (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | 以通关时间为目标 (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB 访问、库中的列、多少天后重新询问 IGDB (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | 开 / 14 / 2.0 | 退款保护 |
| `licence_check` / `licence_retry_days` | 开 / 7 | 跳过没有许可证的游戏 / 多少天后再次询问 Steam [1–365] (1.7.5) |
| `dlc_check` | 开 | 跳过账户中没有的 DLC 的成就 (2.4.5) |
| `dlc_archived` | 开 | 也跳过已归档的成就 (2.4.5) |
| `dlc_button` | 开 | 在列表上方显示“缺少的 DLC” (2.4.5) |
| `dlc_prices` | 开 | 查询缺少的 DLC 的价格 (2.4.5) |
| `dlc_retry_days` | 7 | 多少天后重新检查此类游戏 (2.4.5) |
| `dlc_click_minutes` | 10 | 在 Steam 中打开 DLC 后多久重新检查（分钟） (2.4.5) |
| `dlc_price_hours` | 24 | 缺少的 DLC 价格保留（小时） (2.4.5) |
| `achs_on` | 开 | 成就窗口中的“组”页面 (2.5.9) |
| `achs_run` | 开 | 自动运行遵守目标 (2.5.9) |
| `achs_goal` | 100 | 每组目标（%） (2.5.9) |
| `achs_goal_dlc` | 100 | 每个 DLC 组的目标（%） (2.5.9) |
| `achs_pick` | common | 低于 100 % 时先解锁哪些: `common` = 先解锁最常见的（推荐）, `rare` = 先解锁最稀有的, `order` = 按游戏中的顺序, `random` = 随机 (2.5.9) |
| `achs_sort` | steam | 组的顺序: `steam` = 与 Steam 相同, `name` = 按名称, `least` = 进度最少的在前, `most` = 进度最多的在前, `size` = 最大的组在前 (2.5.9) |
| `achs_show` | all | 打开时显示的组: `all` = 所有组, `open` = 未完成, `done` = 已达目标, `closed` = 无法达成 (2.5.9) |
| `achs_single` | 开 | 只有一组的游戏也显示 (2.5.9) |
| `achs_column` | 开 | 成就列表中的“组”列 (2.5.9) |
| `achs_english` | 关 | 组名使用英文 (2.5.9) |
| `pause_when_playing` / `pause_ignore` | 开 / 空 | 你玩时暂停 |
| `limit_watch` | 开 | 当我自己启动游戏而 Steam 位置已满时通知我 (1.9.9) |
| `limit_watch_action` | `room` | 此时的处理: `tell` = 仅通知 / `room` = 通知，并由一个挂机游戏让出位置 |
| `limit_watch_pick` | `most_left` | 由哪个游戏让出位置: `most_left` = 离目标最远的 / `least_left` = 离目标最近的 / `newest` = 最后启动的 / `longest_run` = 运行时间最长的 |
| `limit_watch_total` | 32 | 超过此游戏数即视为已满（1–32） |
| `limit_watch_seconds` | 5 | 检查间隔（秒） |
| `limit_watch_after_seconds` | 0 | 仅当我的游戏已运行（秒） |
| `limit_watch_repeat_minutes` | 0 | 再次提醒间隔（分钟，0 = 每个游戏一次） |
| `limit_watch_desktop` | 开 | 在此电脑上通知 |
| `limit_watch_phone` | 开 | 在手机应用中通知 |
| `limit_watch_room_default` | 开 | 一次性切换到 `room`（2.1.7）已完成 |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | 开 / `pause` (`notify`) / `playtime, achievements, cards` | 在其他设备上玩游戏 |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | 两次检查的间隔（秒） / 游戏结束后的等待时间（分钟） / 无响应多少分钟后继续（0 = 一直等待） |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | 开 / 开 / 关 / 空 | 查询我已登录的 Steam 设备（Steam 登录） / 查询 Steam 个人资料（Web API 密钥） / 也计入非 Steam 游戏（仅设备列表） / 不计入的设备 |
| `rank_card` | 开 | 在统计页面显示排名猎人 (1.9.5) |
| `rank_cards_first` | 开 | 在排名猎人上方显示数字卡片 (3.0.1) |
| `rank_view` | `all` | 倒计时和目标针对: `all` = 全部 / `paid` = 仅付费游戏 / `known` = Steam 计入 (2.4.9) |
| `rank_table` | 开 | 显示“全部 / 仅付费游戏”表格 (2.4.9) |
| `rank_goal_mode` | `list` | 目标: `list` = 来自列表 / `step` = 每隔若干小时 |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | 目标列表. 用分号分隔,也可以写 50k。加上名字就成了对手:Friend = 40k。对手在两种方式中都有效。 |
| `rank_step_hours` | 2000 | 每 … 小时一个目标 |
| `rank_step_rows` | 5 | 显示几个 |
| `rank_far_goal` | 100000 | 旁边的第二个目标（小时） (0–100000000). 一个较远的目标，有自己的倒计时，显示在下一阶段的倒计时旁边。0 为关闭；达到后自动消失。 |
| `rank_stripes` | `rows` | 名次与目标列表交替着色: `rows` = 隔行 / `columns` = 隔列 / `both` = 行和列 / `off` = 不着色 (3.0.1) |
| `rank_clock` | `seconds` | 倒计时: `seconds` = 精确到秒 / `minutes` = 精确到分钟 / `days` = 按天 |
| `rank_titles` | 开 | 显示我的称号 |
| `rank_decimals` | 3 | 总游戏时间的小数位数 (0–20). 用于统计页面和手机应用中的大数字；小卡片保持简短。Steam 本身只按分钟计，更细的部分由程序实时累加。程序的时钟只到纳秒：再往下的 ps、fs 和 as 纯属表演。 |
| `rank_split` | 开 | 从 4 位小数起拆分为小时、分钟、秒、毫秒等 |
| `rank_live_rate` | 10 | 拆分时每秒更新次数 (1–30) |
| `rank_days` | `total` | 在下方将总游戏时间换算为天: `total` = 带一位小数的天数（730.4 天） / `split` = 天、小时、分钟和秒 / `off` = 关闭 |
| `rank_pace` | `auto` | 速度: `auto` = 自动 / `measured` = 由应用测量 / `two_weeks` = Steam 的最近两周 / `plan` = 最佳情况(所有位置全天运行) |
| `rank_window_days` | 7 | 测量最近 … 天 |
| `rank_min_hours` | 12 | … 小时后信任测量 |
| `rank_history_days` | 0 | 测量历史保留 … 天. 0 = 永久。历史是每小时一个数字,之后每天一个。 |
| `rank_count_free` | 开 | 计入免费游戏 |
| `rank_count_apps` | 开 | 计入软件 |
| `rank_count_tools` | 开 | 计入工具 (4.0.6) |
| `rank_count_family` | 关 | 计入从家庭借来的游戏 |
| `rank_paid_unsold` | 关 | 将已停售的游戏算作付费游戏 (2.4.9) |
| `rank_ladder` | 关 | 向 Steam Ladder 询问我的名次. 只把你的 Steam ID 和密钥发送给 steamladder.com。以上所有功能不用它也能工作。 (2.1.2) |
| `ladder_key` | `""` | Steam Ladder 密钥. 来自你在 steamladder.com 的账户。加密保存。 |
| `rank_ladder_area` | `country` | 对手来自:`country` = 我的国家 / `region` = 我的地区 (3.0.0) / `world` = 全世界 |
| `rank_ladder_minutes` | 10 | 每 … 分钟重新加载 Steam Ladder 的数据. 0 = 仅用按钮。 (3.0.0) |
| `rank_ladder_rows` | 5 | 显示几个对手 |
| `rank_ladder_patron` | 关 | 我是 Steam Ladder 的 Patreon 赞助者。此时 Steam Ladder 每小时会自动更新你的个人资料。应用不再触发更新，只加载数据。 (4.0.7) |
| `rank_ladder_refresh` | 开 | 查询前让 Steam Ladder 重新读取我的个人资料. 否则你的名次可能基于旧的时长。最多每 4 小时一次。 (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | 每 … 小时让它重新读取我的时长. 在固定时刻进行，从午夜算起。4 = 0、4、8、12、16 和 20 点。如果 Steam Ladder 拒绝，应用会每分钟重试一次。 (3.0.0) |
| `rank_places` | 开 | 显示接下来的名次，即使远在前 100 名之外 (2.9.2) |
| `rank_place_rows` | 5 | 显示多少个接下来的名次 (2.9.2) |
| `rank_place_step` | 0 | 名次之间的间隔. 1 = 每一个名次。0 = 自动：适合你名次的整数。 (2.9.2) |
| `rank_place_since` | `day` | 将我的名次与以下时间比较: `day` = 前一天, `week` = 一周前, `month` = 一个月前, `start` = 第一次查询时 (2.9.2) |
| `party_on` | 开 | 总游戏时间达到目标时庆祝 (3.0.7) |
| `party_goals` | `20000` | 要庆祝的目标. 用 ; 分隔，也可以取名字：20k; 半程 = 50000 (3.0.7) |
| `party_source` | `own` | 庆祝: `own` = 仅这些目标 / `countdown` = 倒计时的目标 / `both` = 两者都要 (3.0.7) |
| `party_view` | `all` | 计入的总时间: `all` = 全部 / `paid` = 仅付费游戏 / `known` = Steam 计入 (3.0.7) |
| `party_late_days` | 7 | 最多可在 … 天内补办庆祝. 适用于应用还来不及庆祝就已达成的目标。0 = 从不。 (3.0.7) |
| `party_show` | `note` | 在电脑上: `note` = 带按钮的小提示 / `open` = 窗口在最前面时直接显示图片 / `off` = 不提示，只在统计中显示一行 (3.0.7) |
| `party_animate` | 开 | 撒一点彩纸 (3.0.7) |
| `party_wait_play` | 开 | 我自己在玩时先等等 (3.0.7) |
| `party_quiet` | 开 | 安静时段内先等等 (3.0.7) |
| `party_quiet_from` | 22 | 安静开始（点） (3.0.7) |
| `party_quiet_to` | 8 | 安静结束（点） (3.0.7) |
| `party_phone` | 开 | 同时通知手机应用 (3.0.7) |
| `party_humor` | 开 | 数字下方加一句冷幽默 (3.0.7) |
| `party_pic_form` | `wide` | 格式: `wide` = 宽幅 (1920 × 1080) / `square` = 方形 (1080 × 1080) / `story` = 竖幅 (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | 颜色: `auto` = 与窗口相同 / `dark` = 深色 / `light` = 浅色 (3.0.7) |
| `party_pic_name` | – | 图片上的名字. 留空则图片上没有名字。 (3.0.7) |
| `party_pic_date` | 开 | 图片上显示日期 (3.0.7) |
| `party_pic_days` | 开 | 图片上显示不间断的天数 (3.0.7) |
| `party_pic_games` | 开 | 图片上显示游戏数量 (3.0.7) |

## 成就
| 键 | 默认值 | 含义 |
|---|---|---|
| `achievements_max_parallel` | 1 | 同时运行的游戏数 |
| `achievements_max` | 0 | 每款游戏最多，0 = 全部 |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | 成就之间的停顿 |
| `achievements_natural` | 关 | 常见的优先 |
| `ach_pace_mode` | `manual` | 顺序和间隔: `manual` = 手动（自定义秒数） / `global` = 根据全球解锁率 / `friend` = 参照好友的公开个人资料 |
| `ach_pace_basis` | `game` | 时间设定方式 `game` = 每个游戏的小时数 / `achievement` = 每个成就的平均分钟数 |
| `ach_pace_hours` | 10 | 一个游戏全部成就的小时数 |
| `ach_pace_minutes` | 15 | 每个成就的分钟数（平均） |
| `ach_pace_even_share` | 25 | 平均分配的时间比例（%） |
| `ach_pace_jitter` | 30 | 每次间隔的随机浮动（± %） |
| `ach_pace_min_gap_seconds` | 20 | 最短间隔（秒） |
| `ach_pace_max_gap_minutes` | 180 | 最长间隔（分钟，0 = 不限） |
| `ach_pace_first_delay_minutes` | 5 | 第一个成就之前的等待时间（分钟） |
| `ach_pace_friend` | – | 好友（SteamID64、个人资料链接或自定义名称） |
| `ach_pace_friend_speed` | 1 | 速度（2 = 比好友快一倍） |
| `ach_pace_missing` | `global` | 好友没有的成就: `global` = 之后按全球解锁率解锁 / `blend` = 插在中间，放到全球解锁率合适的位置 / `skip` = 保持锁定 |
| `ach_pace_fallback` | `global` | 个人资料中没有某个游戏的数据时: `global` = 使用全球解锁率 / `skip` = 不处理该游戏 |
| `ach_pace_more` | – | 更多个人资料（用逗号分隔） (2.5.4) |
| `ach_pace_pick` | `first` | 有多个个人资料时：: `first` = 使用第一个合适的 / `most` = 使用成就最多的 (2.5.4) |
| `ach_pace_take` | `both` | 从个人资料中采用：: `both` = 顺序和间隔 / `order` = 仅顺序 (2.5.4) |
| `ach_pace_stretch` | `speed` | 每个游戏的时长：: `speed` = 与个人资料相同，按速度调整 / `total` = 拉长或缩短到下方设置的时间 (2.5.4) |
| `ach_pace_min_cover` | 20 | 个人资料中至少要有解锁时间的成就（%，0 = 不限） (2.5.4) |
| `ach_pace_max_bulk` | 50 | 同一时刻解锁的超过此比例则跳过该个人资料（%，100 = 从不） (2.5.4) |
| `ach_pace_keep_days` | 30 | 保留模板（天，0 = 每次都询问 Steam） (2.5.4) |
| `ach_pace_night` | 关 | 夜间不解锁 (2.5.4) |
| `ach_pace_night_from` | 23 | 安静开始（点） (2.5.4) |
| `ach_pace_night_to` | 7 | 安静结束（点） (2.5.4) |
| `ach_pace_night_spread` | 45 | 夜间结束后随机推迟最多 … 分钟再继续 (2.5.4) |
| `ach_pace_games` | – | 此游戏专用的个人资料 (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 最快 100 %：排序（`effort`、`rarest`、`open`、`progress`、`hours`）、未解锁成就上限、最低解锁率、最低进度、排除哪些游戏、稀有成就的权重 |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | 全球解锁率的有效期、同时读取的游戏数、两次请求之间的间隔 |
| `ach_guide_*` | `steam` | 指南搜索：网站（`steam`、`google`、`duckduckgo`、`bing`、`youtube`、`custom`）、自定义地址、附加词语、精确短语、Steam 上的排序 |
| `ach_chart_*` | 90, `day`, `auto` | 图表：时间段天数（0 = 全部）、每柱为 `day`/`week`/`month`/`year`、来源、对数刻度、累计总数 |
| `ach_count_library` | 开 | 统计库中所有成就 |
| `ach_count_steam` | 开 | 按 Steam 个人资料统计 (1.0.9) |
| `ach_table_on` | 开 | 在成就标签页显示“游戏库、免费礼包、整个 Steam”表格 (2.2.1) |
| `ach_table_games` | 开 | 显示游戏数量列 (2.2.1) |
| `ach_table_have` | 开 | 显示已获得列 (2.2.1) |
| `ach_table_gone` | 关 | 也计算已停售的游戏 (2.2.1) |
| `ach_table_only_games` | 关 | “Steam 上的所有游戏”：只算真正的游戏，不含试玩版和软件 (2.2.1) |
| `perfect_on` | `true` | 关注已达 100 % 的游戏 (3.2.0) |
| `perfect_hours` | `12` | 查看间隔（小时） (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | 通知内容： `new` 新增了成就 / `gone` 成就被重置 / `back` 游戏重新达到 100 % (3.2.0) |
| `perfect_min` | `1` | 新成就达到此数量才通知 (1–100) (3.2.0) |
| `perfect_again` | `"run"` | 成就模式何时解锁新成就： `run` 下次运行时 / `wait` 几天之后 / `hand` 仅在我指定时 (3.2.0) |
| `perfect_wait_days` | `7` | 等待天数 (1–90) (3.2.0) |
| `perfect_family` | `false` | 也包括从 Steam 家庭借用的游戏 (3.2.0) |
| `perfect_keep_days` | `365` | 重新达到 100 % 的游戏保留在列表中（天） (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | 在这台电脑上显示消息 (3.2.0) |
| `perfect_phone` | `true` | 在手机上显示消息 (3.2.0) |
| `catalog_cache` | 关 | 为 Steam 上的每个应用缓存结果，而不仅是你的库 (1.1.9) |
| `cache_dir` | 空 | 所有缓存的独立文件夹；空 = `<数据文件夹>\cache` (1.1.9) |
| `log_dir` | 空 | 日志文件的单独文件夹；留空 = 数据文件夹 (1.8.3) |
| `move_compare` | `content` | 移动后的副本如何比较：`content`（内容）或 `size`（大小） (1.8.3) |
| `move_originals` | `delete` | 移动后的原文件：`delete`（删除）或 `keep`（保留） (1.8.3) |
| `connect_settings` | `old` | 连接旧文件夹时以哪一方的设置为准：`old`（文件夹中的）或 `new`（这台电脑的） (2.1.5) |
| `achievements_order` | `progress` | 顺序 |

## Free Packages
| 键 | 默认值 | 含义 |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | 开/关/开/开/关/关 | 类型 |
| `free_only_achievements` / `free_only_trading_cards` | 开 / 关 | 特性 |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | 开 | 领取前检查 |
| `free_only_wishlist` / `free_only_promos` | 关 | 缩小范围 |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | 开 / 开 / 开 / 关 | 🔄 重新加载对话框：要清除的内容（记住上次的选择） |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steam 的激活限制 |
| `free_random_checks` | 2 | 被拒绝后用来判断的随机礼包数，0 = 直到有一个成功 |
| `free_request_delay` | 1.5 | 请求之间的秒数 |
| `free_include_playtests` / `free_playtest_request` | 关 / 关 | Playtest 作为类型；申请封闭 Playtest 的访问 |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / 关 / 开 | 最低评价（%）、最少评测数、保留没有评测的条目、使用本体游戏的评价 |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | 想要 / 不想要的 Steam 标签 ID；`any`（任一）或 `all`（全部） |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / 关 / 开 | Steam 语言编号；`any` 或 `all`、仅完整配音、保留没有信息的条目 |
| `free_pause_when_playing` / `free_pause_resume_minutes` | 开 / 0 | 你玩游戏时暂停领取；关闭游戏后额外等待的分钟数 |
| `free_watch_hours` / `free_watch_claim` | 0 / 开 | 监视器 |
| `free_live` / `free_live_minutes` | 开 / 5 | 读取 Steam 的变更列表；两次查看之间的分钟数（1–1440） |
| `free_live_first` / `free_live_tell` | all / all | 哪些排到最前 / 哪些要通知：`all`、`timed`（仅有截止日期的）、`off` |
| `free_live_claim` | 关 | 即使 Free Packages 未运行，也立即添加新发现 |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | 开 / 6 / 30 | 记住尚未发行的包；每 … 小时重新查看；… 天后忘记 |
| `free_live_catalog` | 开 | 把已变更的游戏写入 Steam 目录（需要 `catalog_cache`） |
| `free_dlc` | 开 | 为每款游戏查找免费 DLC (2.4.6) |
| `free_dlc_own` | 开 | 也包括已拥有的游戏 (2.4.6) |
| `free_dlc_first` | new | 排到队列最前面: `new` = 刚添加的游戏的 DLC, `all` = 所有免费 DLC, `off` = 无，保持列表顺序 (2.4.6) |
| `free_dlc_claim` | new | 无需“开始”即添加: `new` = 在其游戏添加后立即, `all` = 全部, `off` = 从不，仅在 Free Packages 运行时 (2.4.6) |
| `free_dlc_always` | 开 | 即使上方未勾选 DLC (2.4.6) |
| `free_dlc_steam` | 关 | 在 Steam 中打开只能由 Steam 自身添加的 DLC (2.4.6) |
| `free_dlc_tell` | 开 | 找到时通知我 (2.4.6) |
| `free_dlc_days` | 14 | 多少天后再次检查游戏 (2.4.6) |
| `free_dlc_pause_ms` | 1000 | 两次查询间隔（毫秒） (2.4.6) |
| `pipeline_loop` | 开 | 连续循环:冷却后领取下一批(其余流水线步骤已在 1.0.5 中移除) |

## 工具
| 键 | 默认值 | 含义 |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | 集换式卡牌 |
| `cards_order` | fewest_drops | 顺序: `fewest_drops` 剩余掉落最少的优先, `most_drops` 剩余掉落最多的优先, `least_played` 游玩最少的优先, `most_played` 游玩最多的优先, `name` 按名称, `appid` 按 AppID, `random` 随机 (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | 预热：先一起运行低于此小时数的游戏（0 = 关闭） / 预热时同时运行的游戏数 (1.6.1) |
| `cards_mode` | `sweep` | 集换式卡牌 – 方式: `sweep` = 一口气完成（推荐） / `all` = 全部同时 / `own` = 自定义数值 (3.0.4) |
| `cards_sweep_hours` | 3.0 | 集换式卡牌 – 游戏需先达到的小时数 (3.0.4) |
| `cards_quick_minutes` | 5 | 集换式卡牌 – 每隔多久查看新卡牌（分钟） (3.0.4) |
| `cards_skip_hours` | 6.0 | 集换式卡牌 – 多少小时没有卡牌就先换其他游戏 (3.0.4) |
| `cards_hold_others` | 开 | 集换式卡牌 – 期间暂停游戏时长和成就 (3.0.4) |
| `cards_tell` | `card` | 集换式卡牌 – 手机通知: `card` = 每张卡牌 / `game` = 每个完成的游戏 / `end` = 仅在全部完成时 / `off` = 从不 (3.0.4) |
| `cw_on` | 关 | 卡牌看守 – 自动查找剩余卡牌 (3.3.1) |
| `cw_hours` | 12 | 卡牌看守 – 查看间隔（小时） [1–168] (3.3.1) |
| `cw_do` | `start` | 卡牌看守 – 有剩余卡牌时: `start` = 收集 / `tell` = 仅通知我 (3.3.1) |
| `cw_which` | `all` | 卡牌看守 – 计入哪些卡牌: `all` = 所有剩余卡牌 / `new` = 仅上次查看后新增的 (3.3.1) |
| `cw_only` | 关 | 卡牌看守 – 只收集有新卡牌的游戏 (3.3.1) |
| `cw_min` | 1 | 卡牌看守 – 达到这么多张卡牌才开始 [1–100] (3.3.1) |
| `cw_busy` | `now` | 卡牌看守 – 正在挂时长或成就时: `now` = 仍然开始收集卡牌 / `wait` = 等它们结束 (3.3.1) |
| `cw_refund` | 开 | 卡牌看守 – 不动仍可退款的游戏 (3.3.1) |
| `cw_desktop` | 开 | 卡牌看守 – 在这台电脑上显示消息 (3.3.1) |
| `cw_phone` | 开 | 卡牌看守 – 在手机上显示消息 (3.3.1) |
| `market_sell_enabled` | off | 允许出售（始终有预览和确认） (1.6.1) |
| `market_strategy` | lowest | 价格规则: `lowest` 与最低报价相同, `undercut` 略低于最低报价, `median` 近期成交的中位数, `higher` 报价与中位数中较高者 (1.6.1) |
| `market_undercut` | 1 | 低于最低价（百分之一单位） (1.6.1) |
| `market_adjust_percent` | 0 | 提高或降低价格（%） (1.6.1) |
| `market_min_price` | 0.05 | 买家支付的最低价格 (1.6.1) |
| `market_review_above` | 2 | 高于此价格只能逐件出售（0 = 关闭） (1.6.1) |
| `market_keep_copies` | 1 | 每种物品保留的数量 (1.6.1) |
| `market_keep_foil` | on | 从不出售闪亮卡牌 (1.6.1) |
| `market_kinds` | card | “推荐选择”包括: `card` 卡牌, `foil` 闪亮卡牌, `booster` 补充包, `background` 背景, `emoticon` 表情, `gems` 宝石, `other` 其他 (1.6.1) |
| `market_exclude` | "" | 从不出售这些游戏的物品（AppID） (1.6.1) |
| `market_daily_items` | 50 | 每天最多件数（0 = 不限） (1.6.1) |
| `market_daily_value` | 0 | 每天最多金额（0 = 不限） (1.6.1) |
| `market_price_pause` | 4 | 价格查询间隔（秒） (1.6.1) |
| `market_sell_pause` | 10 | 出售间隔（秒） (1.6.1) |
| `market_sell_block` | 0 | 每出售多少件后休息较长时间（0 = 从不） (3.2.5) |
| `market_sell_rest` | 5 | 该休息的时长（分钟） (3.2.5) |
| `market_sell_waiting` | 0 | 未确认的上架达到此数量时等待（0 = 不检查） (3.2.5) |
| `market_sell_order` | `list` | 出售顺序： `list` = 按列表顺序, `dear` = 最贵的优先, `cheap` = 最便宜的优先, `game` = 按游戏 (3.2.5) |
| `market_backoff_minutes` | 5 | “请求过多”后的等待时间（分钟） (1.6.1) |
| `market_price_hours` | 12 | 价格有效时间（小时） (1.6.1) |
| `market_currency` | 3 | 钱包未知时使用的货币 (1.6.1) |
| `market_destroy_enabled` | off | 允许宝石、徽章和补充包操作（无法撤销） (1.6.1) |
| `market_orders_with_prices` | off | “获取价格”时也查询最高求购价 (1.8.9) |
| `market_order_min_percent` | 70 | 仅当求购价达到最低售价的此比例时才卖（%，0 = 始终） (1.8.9) |
| `market_order_levels` | 1 | 使用多少档求购价格 (1.8.9) |
| `market_reprice_raise` | on | 新价格也可以更高 (1.8.9) |
| `market_reprice_max_drop` | 50 | 降价幅度绝不超过（%） (1.8.9) |
| `market_reprice_min_change` | 1 | 忽略更小的价格变动（分） (1.8.9) |
| `market_reprice_min_days` | 0 | 仅限上架至少这么多天的物品 (1.8.9) |
| `market_booster_keep` | 0 | 每款游戏保留不打开的补充包 (1.8.9) |
| `market_booster_gems_keep` | 0 | 保留的宝石 (1.8.9) |
| `market_booster_untradable` | off | 也使用会产生不可交易补充包的宝石 (1.8.9) |
| `market_booster_max` | 10 | 单次最多制作的补充包（0 = 不限） (1.8.9) |
| `market_trade_bot` | on | 显示交换机器人处的缺失卡牌（SteamCardExchange） (1.9.1) |
| `market_trade_filter` | all | 徽章列表显示: `all` 所有徽章, `some` 仅机器人有卡牌的徽章, `complete` 仅机器人有全部缺失卡牌的徽章 (1.9.1) |
| `market_trade_max_missing` | 0 | 使用此筛选时：最多缺失卡牌数（0 = 不限） (1.9.1) |
| `market_trade_max_credits` | 0 | 使用此筛选时：每张卡牌最多积分（0 = 不限） (1.9.1) |
| `market_trade_auto` | off | 每次载入徽章时也查询交换机器人 (1.9.1) |
| `market_trade_details` | on | “缺少的卡牌”同时读取机器人的游戏页面 (1.9.1) |
| `market_trade_hours` | 6 | 机器人库存有效时间（小时） (1.9.1) |
| `inventory_filter` | {} | 筛选 (1.9.3) |
| `inventory_protect` | [] | 保护 / 取消保护 (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “全部出售”包括 (1.9.3) |
| `inventory_keep_copies` | 0 | 每种物品保留的数量 (1.9.3) |
| `inventory_keep_foil` | off | 从不出售闪亮卡牌 (1.9.3) |
| `inventory_min_price` | 0.03 | 买家支付的最低价格 (1.9.3) |
| `inventory_review_above` | 2.0 | 高于此价格只能逐件出售（0 = 关闭） (1.9.3) |
| `inventory_daily_items` | 0 | 每天最多件数（0 = 不限） (1.9.3) |
| `inventory_daily_value` | 0.0 | 每天最多金额（0 = 不限） (1.9.3) |
| `inventory_fresh_hours` | 6 | 出售前重新查询早于以下时长的价格（小时） (1.9.3) |
| `inventory_autoload` | on | 打开此页面时加载库存 (1.9.3) |
| `inventory_autoprice` | off | 加载后立即查询价格 (1.9.3) |
| `inventory_skip_games` | "" | 不加载这些游戏的库存（AppID） (1.9.3) |
| `inventory_load_pause` | 3.0 | 两个库存之间的间隔（秒） (1.9.3) |
| `inventory_double` | market | 双击 (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | 列 (1.9.3) |
| `inventory_old_prices` | on | 在有新价格之前继续显示旧价格（灰色） (2.3.8) |
| `inventory_worth` | on | 每天记录一次库存的价值 (2.3.8) |
| `inventory_history_auto` | off | 与价格一起加载走势（每件物品多问一次） (2.3.8) |
| `inventory_update_days` | 1 | 我的物品（内容和价格） (2.4.4) |
| `inventory_history_hours` | 168 | 多少小时后重新询问走势 (2.3.8) |
| `inventory_history_days` | 0 | 每件物品保留的走势天数（0 = 全部） (2.3.8) |
| `inventory_log_keep` | off | 保存多久 (2.4.0) |
| `inventory_log_own_days` | 60 | 自定天数（更早的记录会被删除） (2.4.0) |
| `inventory_log_counts` | on | 数量变化时记录 (2.4.0) |
| `inventory_log_prices` | on | 价格变化时记录 (2.4.0) |
| `inventory_log_step` | change | 价格跟踪的细致程度 (2.4.0) |
| `inventory_log_auto_hours` | 24 | 每隔多少小时自动读取库存（0 = 仅在按“加载”时） (2.4.0) |
| `inventory_log_auto_prices` | off | 同时也询问价格（每件物品询问一次） (2.4.0) |
| `inventory_log_items` | {} | 保存此物品 (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / 自动 | 折扣提醒 |
| `wp_scope` | `all` | 愿望单和打折提醒 – 提醒范围: `all` = 愿望单中的所有游戏 / `own` = 仅设定了心愿价的游戏 (3.3.3) |
| `wp_low` | `off` | 愿望单和打折提醒 – 所有游戏：达到最低价时也提醒: `off` = 否 / `match` = 达到时 / `new` = 仅在创新低时 (3.3.3) |
| `wp_ends` | 0 | 愿望单和打折提醒 – 优惠结束前 … 小时提醒（0 = 否） [0–168] (3.3.3) |
| `wp_desktop` | 开 | 愿望单和打折提醒 – 在这台电脑上显示消息 (3.3.3) |
| `wp_phone` | 开 | 愿望单和打折提醒 – 在手机上显示消息 (3.3.3) |
| `savegame_dir` / `savegame_keep` | 数据文件夹 / 10 | 存档 |
| `asv_on` | 关 | 自动备份存档 – 游戏结束后备份 (3.3.4) |
| `asv_keep` | 5 | 自动备份存档 – 每个游戏的自动备份数（0 = 全部） [0–999] (3.3.4) |
| `asv_scope` | `all` | 自动备份存档 – 哪些游戏: `all` = 我玩的所有游戏 / `only` = 仅列表中的游戏 / `except` = 除列表外的所有游戏 (3.3.4) |
| `asv_games` | `[]` | 自动备份存档 – 游戏列表（AppID） (3.3.4) |
| `asv_wait` | 20 | 自动备份存档 – 游戏结束后等待的秒数 [5–600] (3.3.4) |
| `asv_start` | 关 | 自动备份存档 – 游戏启动时也备份 (3.3.4) |
| `asv_every` | 0 | 自动备份存档 – 游戏过程中也每隔 … 分钟（0 = 否） [0–240] (3.3.4) |
| `asv_min` | 0 | 自动备份存档 – 仅在至少玩了 … 分钟后 [0–120] (3.3.4) |
| `asv_days` | 0 | 自动备份存档 – … 天后删除自动备份（0 = 从不） [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | 自动备份存档 – 跳过存档超过 … MB 的游戏 [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | 自动备份存档 – 所有自动备份的总空间，MB（0 = 不限） [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | 自动备份存档 – 关于自动备份的消息: `trouble` = 仅在出错时 / `all` = 每次备份后 / `none` = 从不 (3.3.4) |
| `asv_desktop` | 开 | 自动备份存档 – 在这台电脑上显示消息 (3.3.4) |
| `asv_phone` | 开 | 自动备份存档 – 在手机上显示消息 (3.3.4) |
| `lv_on` | 关 | Steam 等级 – 定期查看我的等级 (3.3.5) |
| `lv_hours` | 12 | Steam 等级 – 查看间隔（小时） [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam 等级 – 目标: `next` = 下一级 / `ten` = 下一个整十级（新展柜） / `own` = 自定等级 (3.3.5) |
| `lv_own` | 100 | Steam 等级 – 我的目标等级 [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam 等级 – 徽章最多升到此级 [1–5] (3.3.5) |
| `lv_foil` | 关 | Steam 等级 – 也包括闪亮徽章（较贵） (3.3.5) |
| `lv_skip_drops` | 开 | Steam 等级 – 排除仍会免费掉落卡牌的游戏 (3.3.5) |
| `lv_step` | 0 | Steam 等级 – 每级徽章最多花费（0 = 不限） [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam 等级 – 总共最多花费（0 = 不限） [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam 等级 – 一次计算多少套 [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam 等级 – 提醒我: `up` = 每次升级时 / `goal` = 仅在达到我的目标时 / `none` = 从不 (3.3.5) |
| `lv_desktop` | 开 | Steam 等级 – 在这台电脑上显示消息 (3.3.5) |
| `lv_phone` | 开 | Steam 等级 – 在手机上显示消息 (3.3.5) |
| `sc_on` | 关 | Steam 检查 – 定期检查 Steam (3.3.7) |
| `sc_tell` | `changed` | Steam 检查 – 通知内容: `changed` = 仅当 Steam 有改动时 / `all` = 登录过期、密钥错误或故障时也通知 / `none` = 从不 (3.3.7) |
| `sc_hours` | 24 | Steam 检查 – 查看间隔（小时） [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam 检查 – 连续多少次后才通知 [1–5] (3.3.7) |
| `sc_well` | 开 | Steam 检查 – 恢复正常时也通知 (3.3.7) |
| `sc_pause` | 1 | Steam 检查 – 两个问题之间的间隔（秒） [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam 检查 – 回答超过多少秒算慢（0 = 从不） [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam 检查 – 向 Steam 询问的内容: `price` = 商店价格 / `dlcs` = 游戏的 DLC (3.4.9) / `details` = 游戏详情 / `page` = 游戏商店页面 / `search` = 免费游戏搜索 / `tags` = 标签名称 / `rare` = 成就稀有度 / `sets` = 成就列表及分组 / `news` = 游戏新闻 / `players` = 有多少人在玩某款游戏 (3.5.2) / `mods` = 创意工坊模组的版本 (3.5.9) / `servers` = Steam 服务器列表 / `market` = 市场价格 / `library` = 您的游戏和时长 / `counts` = 每个游戏的成就 / `trophies` = 您的成就有多稀有 (3.4.3) / `level` = 您的等级和徽章 / `profile` = 您的个人资料 / `wishes` = 您的愿望单 / `friends` = 您的好友列表 / `owned` = 您的账户拥有的内容 / `licences` = 您的许可 / `history` = 您的购买记录 / `cloud` = Steam 云中的文件 (3.5.3) / `badges` = 您的徽章页面和卡牌 / `inventory` = 您的库存 / `wallet` = 您钱包的货币和手续费 / `listings` = 您在市场上的出售 / `boosters` = 补充包制作页面 / `family` = 您的 Steam 家庭 / `devices` = 已登录 Steam 的设备 (3.3.7) |
| `sc_desktop` | 开 | Steam 检查 – 在这台电脑上显示消息 (3.3.7) |
| `sc_phone` | 开 | Steam 检查 – 在手机上显示消息 (3.3.7) |
| `ssg_on` | 关 | 自动复制截图 – 自动复制新截图 (3.3.8) |
| `ssg_dir` | `""` | 自动复制截图 – 副本文件夹. 留空 = 图片文件夹中的“Steam-Screenshots”。如果选择由云端同步的文件夹（例如 Proton Drive 或 OneDrive），图片会自动同步过去。 (3.3.8) |
| `ssg_layout` | `game` | 自动复制截图 – 副本的分类方式: `game` = 每个游戏一个文件夹 / `game_year` = 游戏，其下按年份 / `year_game` = 年份，其下按游戏 / `month` = 每月一个文件夹 / `flat` = 全部放在一个文件夹 (3.3.8) |
| `ssg_scope` | `all` | 自动复制截图 – 哪些游戏: `all` = 我玩的所有游戏 / `only` = 仅列表中的游戏 / `except` = 除列表外的所有游戏 (3.3.8) |
| `ssg_games` | `[]` | 自动复制截图 – 游戏列表（AppID） (3.3.8) |
| `ssg_play` | 开 | 自动复制截图 – 我退出游戏时检查 (3.3.8) |
| `ssg_wait` | 10 | 自动复制截图 – 游戏结束后等待的秒数 [5–600] (3.3.8) |
| `ssg_every` | 60 | 自动复制截图 – 另外每隔 … 分钟检查一次（0 = 否） [0–1440] (3.3.8) |
| `ssg_start` | 开 | 自动复制截图 – 程序启动后也检查 (3.3.8) |
| `ssg_past` | 开 | 自动复制截图 – 也复制较早的图片 (3.3.8) |
| `ssg_readable` | 开 | 自动复制截图 – 按游戏和日期命名文件 (3.3.8) |
| `ssg_hidden` | 关 | 自动复制截图 – 也复制已隐藏游戏的图片 (3.3.8) |
| `ssg_accounts` | 关 | 自动复制截图 – 这台电脑上所有 Steam 账户的图片 (3.3.8) |
| `ssg_free_mb` | 1000 | 自动复制截图 – 驱动器至少保留 … MB 可用空间（0 = 不检查） [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | 自动复制截图 – 关于已复制截图的消息: `trouble` = 仅在出错时 / `all` = 每次复制后 / `none` = 从不 (3.3.8) |
| `ssg_desktop` | 开 | 自动复制截图 – 在这台电脑上显示消息 (3.3.8) |
| `ssg_phone` | 开 | 自动复制截图 – 在手机上显示消息 (3.3.8) |
| `room_on` | 关 | 为快满的硬盘腾出空间 – 监视硬盘，快满时通知我 (3.4.0) |
| `room_mode` | `gb` | 为快满的硬盘腾出空间 – 硬盘何时算快满: `gb` = 低于指定的 GB / `percent` = 低于硬盘的一定比例 (3.4.0) |
| `room_gb` | 50 | 为快满的硬盘腾出空间 – 剩余少于 … GB 时通知 [1–100000] (3.4.0) |
| `room_percent` | 10 | 为快满的硬盘腾出空间 – 剩余少于百分之 … 时通知 [1–90] (3.4.0) |
| `room_goal` | 100 | 为快满的硬盘腾出空间 – 最终应空出的 GB [1–100000]. 程序只标记达到目标所需的游戏。对于小硬盘，最多要求 90%。 (3.4.0) |
| `room_order` | `mix` | 为快满的硬盘腾出空间 – 优先建议: `mix` = 体积大且久未玩 / `old` = 最久未玩 / `size` = 体积最大 / `hours` = 自己游玩时间最少 (3.4.0) |
| `room_real` | 开 | 为快满的硬盘腾出空间 – 先扣除我的挂机时间. 只能扣除本程序记录过的运行。关闭后，昨天挂机的游戏会算作昨天玩过。 (3.4.0) |
| `room_rest` | 90 | 为快满的硬盘腾出空间 – 保留最近 … 天真正玩过的游戏（0 = 不限） [0–3650] (3.4.0) |
| `room_fresh` | 14 | 为快满的硬盘腾出空间 – 从未玩过的游戏在安装或更新后保留 … 天 [0–365] (3.4.0) |
| `room_hours` | 0 | 为快满的硬盘腾出空间 – 保留自己玩了 … 小时以上的游戏（0 = 不限） [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | 为快满的硬盘腾出空间 – 不建议小于 … MB 的游戏 [0–1000000] (3.4.0) |
| `room_leftovers` | 开 | 为快满的硬盘腾出空间 – 先计算 Steam 遗忘的文件. 已卸载游戏的着色器缓存、创意工坊文件和下载。可在残留标签页中移到回收站，这样需要删除的游戏就更少。 (3.4.0) |
| `room_never` | `[]` | 为快满的硬盘腾出空间 – 从不建议这些游戏. 用逗号分隔的 AppID。窗口中的列表和手机应用里都有对应的按钮。 (3.4.0) |
| `room_skip` | `""` | 为快满的硬盘腾出空间 – 忽略这些硬盘. 例如 D: 或 /media/games，多个用分号分隔。 (3.4.0) |
| `room_every` | 60 | 为快满的硬盘腾出空间 – 每隔 … 分钟检查一次 [5–1440] (3.4.0) |
| `room_again` | 7 | 为快满的硬盘腾出空间 – … 天后再次提醒（0 = 仅一次） [0–365] (3.4.0) |
| `room_desktop` | 开 | 为快满的硬盘腾出空间 – 在这台电脑上显示消息 (3.4.0) |
| `room_phone` | 开 | 为快满的硬盘腾出空间 – 在手机上显示消息 (3.4.0) |
| `diary_on` | 开 | 游戏日记 – 记日记 (3.4.1) |
| `diary_min` | 3 | 游戏日记 – 短于此时长的不计（分钟） [0–120] (3.4.1) |
| `diary_gap` | 10 | 游戏日记 – 休息不超过 … 分钟仍算同一次 [0–240]. 用于重启或崩溃。休息本身不计入游玩时间。 (3.4.1) |
| `diary_break` | 0 | 游戏日记 – … 分钟后提醒休息（0 = 从不） [0–1440] (3.4.1) |
| `diary_limit` | 0 | 游戏日记 – 一天玩满 … 分钟时告诉我（0 = 从不） [0–1440] (3.4.1) |
| `diary_report` | `none` | 游戏日记 – 发送总结: `none` = 从不 / `week` = 每周一 / `month` = 每月一号 (3.4.1) |
| `diary_max` | 24 | 游戏日记 – 长于此时长的不计（小时） [0–168]. 有人忘了关游戏。0 = 全部计入。 (3.4.1) |
| `diary_day` | 0 | 游戏日记 – 一天从 … 点开始 [0–12]. 设为 5 时，玩到凌晨四点仍算前一晚。 (3.4.1) |
| `diary_never` | `[]` | 游戏日记 – 不写入日记. AppID，用逗号分隔：例如整天运行的 Steam 软件。 (3.4.1) |
| `diary_keep` | 0 | 游戏日记 – … 天后忘记记录 [0–36500]. 0 = 永久保留。忘记的内容无法恢复。 (3.4.1) |
| `diary_break_again` | 30 | 游戏日记 – … 之后每 … 分钟再提醒（0 = 只一次） [0–1440] (3.4.1) |
| `diary_hour` | 9 | 游戏日记 – 总结不早于 … 点 [0–23] (3.4.1) |
| `diary_desktop` | 开 | 游戏日记 – 在这台电脑上显示消息 (3.4.1) |
| `diary_phone` | 开 | 游戏日记 – 在手机上显示消息 (3.4.1) |
| `trophy_own` | 关 | 奖杯柜 – 仅限未借助本程序的游戏. 排除成就模式曾运行过或已完成的所有游戏，以本程序的记录为准。 (3.4.3) |
| `trophy_on` | 关 | 奖杯柜 – 自动查找新的成就 (3.4.3) |
| `trophy_hours` | 24 | 奖杯柜 – 每隔 … 小时查看 [1–336] (3.4.3) |
| `trophy_tell` | `none` | 奖杯柜 – 获得稀有成就时通知: `none` = 从不 / `own` = 仅限未借助本程序的游戏 / `all` = 所有游戏 (3.4.3) |
| `trophy_rare` | 5 | 奖杯柜 – 通知的稀有标准：至多 … % 的玩家 [0.1–50] (3.4.3) |
| `trophy_secret` | 开 | 奖杯柜 – 显示隐藏成就的说明 (3.4.3) |
| `trophy_zero` | 开 | 奖杯柜 – 计入 0.0 % 的成就. 成就刚推出或数据有误时，Steam 也会显示 0.0 %。 (3.4.3) |
| `trophy_per_game` | 0 | 奖杯柜 – 列表中每个游戏最多 … 个 [0–50]. 0 = 每个游戏最稀有的 50 个。总数始终计入全部。 (3.4.3) |
| `trophy_most` | 0 | 奖杯柜 – 排除成就超过 … 个的游戏 [0–10000]. 0 = 不限制。有些游戏会白送上千个成就。 (3.4.3) |
| `trophy_skip` | `[]` | 奖杯柜 – 排除这些游戏. AppID，用逗号分隔。既不计入列表也不计入总数。 (3.4.3) |
| `trophy_days` | 30 | 奖杯柜 – … 天后重新读取百分比 [1–365]. 期间只查询有新成就的游戏。游戏库很大时可省去大量等待。 (3.4.3) |
| `trophy_batch` | 50 | 奖杯柜 – 每次向 Steam 查询的游戏数 [5–100] (3.4.3) |
| `trophy_pause` | 1 | 奖杯柜 – 两次查询的间隔（秒） [0.5–30] (3.4.3) |
| `trophy_desktop` | 开 | 奖杯柜 – 在这台电脑上显示消息 (3.4.3) |
| `trophy_phone` | 开 | 奖杯柜 – 在手机上显示消息 (3.4.3) |
| `pile_on` | 开 | 吃灰游戏堆 – 关注这堆游戏. 每天查看几次，并每天记录一次堆有多高，供图表和消息使用。不会为此向 Steam 查询。 (3.4.4) |
| `pile_touch` | 15 | 吃灰游戏堆 – 真正玩过不到 … 分钟 = 从没碰过 [0–600] (3.4.4) |
| `pile_rest` | 60 | 吃灰游戏堆 – … 天没玩就算搁置 [1–3650] (3.4.4) |
| `pile_time` | `main` | 吃灰游戏堆 – 采用哪种通关时长: `main` = 主线（推荐） / `extra` = 主线加支线 / `full` = 全部（100 %）. 如果没有，就用最接近的另一种。你自己填写的时长始终优先。 (3.4.4) |
| `pile_done` | 100 | 吃灰游戏堆 – 达到通关时长的 … % 即算通关 [10–500]. Steam 不会说明你是否看过片尾字幕，所以只能看时长。如果某个游戏不对，请在列表中手动设置。 (3.4.4) |
| `pile_full` | 开 | 吃灰游戏堆 – 全部成就 = 精通. 仅限你自己解锁的。由本程序解锁过成就的游戏不算，从没玩过的游戏也不算。 (3.4.4) |
| `pile_guess` | 0 | 吃灰游戏堆 – 没有已知时长的游戏：按 … 小时计（0 = 保持未知） [0–1000]. 用于剩余时间和“已通关”。这类时长带有 ~。 (3.4.4) |
| `pile_igdb` | 开 | 吃灰游戏堆 – 向 IGDB 查询缺少的时长. 仅在你有自己的免费 IGDB 密钥时，与游戏库通关时长用的是同一个。没有时只用已保存的和你自己的时长。 (3.4.4) |
| `pile_going` | 开 | 吃灰游戏堆 – 我正在玩的游戏也算在堆里 (3.4.4) |
| `pile_free` | 关 | 吃灰游戏堆 – 计入免费游戏 (3.4.4) |
| `pile_family` | 关 | 吃灰游戏堆 – 计入从 Steam 家庭借来的游戏 (3.4.4) |
| `pile_never` | `[]` | 吃灰游戏堆 – 不放进堆里. AppID，用逗号分隔：例如跑分软件和工具。 (3.4.4) |
| `pile_order` | `near` | 吃灰游戏堆 – 接下来通关什么: `near` = 进度最高的优先 / `short` = 最快能通关的优先 / `old` = 等得最久的优先 / `long` = 剩余最长的优先 (3.4.4) |
| `pile_next_max` | 0 | 吃灰游戏堆 – 只推荐剩余不超过 … 小时的游戏（0 = 不限） [0–10000] (3.4.4) |
| `pile_pace` | 0 | 吃灰游戏堆 – 我每周玩 … 小时（0 = 自动计算） [0–168]. 根据你的游戏日记计算；日记还不够久时，用 Steam 最近两周的数据。挂机不算玩。 (3.4.4) |
| `pile_pace_days` | 30 | 吃灰游戏堆 – 根据最近 … 天计算 [7–365] (3.4.4) |
| `pile_cheer` | 关 | 吃灰游戏堆 – 我通关游戏时通知我 (3.4.4) |
| `pile_report` | `none` | 吃灰游戏堆 – 发送总结: `none` = 从不 / `week` = 每周一 / `month` = 每月一号 (3.4.4) |
| `pile_hour` | 9 | 吃灰游戏堆 – 总结不早于 … 点 [0–23] (3.4.4) |
| `pile_desktop` | 开 | 吃灰游戏堆 – 在这台电脑上显示消息 (3.4.4) |
| `pile_phone` | 开 | 吃灰游戏堆 – 在手机上显示消息 (3.4.4) |
| `gone_on` | 开 | 已停售 – 自动留意商店. 只有这样才能知道游戏消失的日期。每 200 个游戏向 Steam 询问一次，无需密钥或登录。 (3.4.7) |
| `gone_tell` | `none` | 已停售 – 发送消息: `none` = 从不 / `gone` = 游戏消失时 / `both` = 游戏消失或回归时 (3.4.7) |
| `gone_order` | `newest` | 已停售 – 列表顺序: `newest` = 最近消失的在前 / `name` = 按名称 / `hours` = 游玩最多的在前 (3.4.7) |
| `gone_wishes` | 关 | 已停售 – 也留意我的愿望单. 从那里消失的游戏，你在 Steam 上就再也买不到了。列表中会用爱心标记。 (3.4.7) |
| `gone_elsewhere` | 开 | 已停售 – 检查其他国家是否仍在出售. 向美国商店（在美国则向英国商店）查询缺失的游戏。那里仍在出售的会标为"你所在国家不售"。国家以愿望单的设置为准。 (3.4.7) |
| `gone_apps` / `gone_tools` | 关 / 关 | 已停售 – 包括软件 / 包括工具 (4.0.6) |
| `gone_demos` | 关 | 已停售 – 包括试玩版和测试版. 它们从未单独出售。商店页面消失后，只能从名称判断，例如"Playtest"或"Demo"。 (4.0.6) |
| `gone_family` | 关 | 已停售 – 计入从 Steam 家庭借来的游戏 (3.4.7) |
| `gone_sure` | 12 | 已停售 – … 小时后再次确认才算数 [0–72]. Steam 商店偶尔会出状况。0 = 第一次查看就算数。 (3.4.7) |
| `gone_hours` | 24 | 已停售 – 每隔 … 小时查看 [6–336] (3.4.7) |
| `gone_batch` | 200 | 已停售 – 每次向 Steam 查询的游戏数 [20–200] (3.4.7) |
| `gone_pause` | 2 | 已停售 – 两次查询的间隔（秒） [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | 已停售 – 排除这些游戏. AppID，用逗号分隔。既不计入列表也不计入总数。 (3.4.7) |
| `gone_desktop` | 开 | 已停售 – 在这台电脑上显示消息 (3.4.7) |
| `gone_phone` | 开 | 已停售 – 在手机上显示消息 (3.4.7) |
| `addon_on` | 开 | 你的游戏的 DLC – 自动更新价格. 每 200 个游戏和每 200 个 DLC 向 Steam 查询一次，无需密钥或登录。 (3.4.9) |
| `addon_tell` | `none` | 你的游戏的 DLC – 发送消息: `none` = 从不 / `sale` = 缺少的 DLC 打折时 / `new` = 有新 DLC 时 / `both` = 两者都通知 (3.4.9) |
| `addon_cut` | 50 | 你的游戏的 DLC – 折扣达到此百分比起 [1–100] (3.4.9) |
| `addon_max` | 0 | 你的游戏的 DLC – 仅限此价格以内（0 = 不限） [0–1000]. 以你的商店货币计。仅影响通知，列表始终显示全部。 (3.4.9) |
| `addon_order` | `cut` | 你的游戏的 DLC – 列表顺序: `cut` = 折扣最大的在前 / `price` = 最便宜的在前 / `name` = 按名称 / `game` = 按游戏 / `newest` = 最新发布在前 (3.4.9) |
| `addon_games_order` | `near` | 你的游戏的 DLC – 游戏排序: `near` = 缺得最少的在前 / `cost` = 补齐花费最少的在前 / `name` = 按名称 / `hours` = 游玩最多的在前 (3.4.9) |
| `addon_music` | 开 | 你的游戏的 DLC – 计入原声音乐 (3.4.9) |
| `addon_soon` | 关 | 你的游戏的 DLC – 也显示已公布的 DLC (3.4.9) |
| `addon_off` | 关 | 你的游戏的 DLC – 也显示无法购买的 DLC. 它们从不算作缺少，否则没人能补齐一个游戏。 (3.4.9) |
| `addon_family` | 关 | 你的游戏的 DLC – 计入从 Steam 家庭借来的游戏 (3.4.9) |
| `addon_played` | 0 | 你的游戏的 DLC – 仅限至少玩了 … 小时的游戏 [0–10000] (3.4.9) |
| `addon_hours` | 24 | 你的游戏的 DLC – 每隔 … 小时查看 [6–336] (3.4.9) |
| `addon_days` | 7 | 你的游戏的 DLC – 每隔 … 天查找新 DLC [1–90] (3.4.9) |
| `addon_batch` | 200 | 你的游戏的 DLC – 每次向 Steam 查询的游戏数 [20–200] (3.4.9) |
| `addon_pause` | 2 | 你的游戏的 DLC – 两次查询的间隔（秒） [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | 你的游戏的 DLC – 排除这些游戏. 游戏或单个 DLC 的 AppID，用逗号分隔。它们既不出现在列表中，也不计入总和。 (3.4.9) |
| `addon_desktop` | 开 | 你的游戏的 DLC – 在这台电脑上显示消息 (3.4.9) |
| `addon_phone` | 开 | 你的游戏的 DLC – 在手机上显示消息 (3.4.9) |
| `lo_on` | 开 | 启动选项 – 自动查看. 只读取这台电脑上的一个文件，不向 Steam 查询。 (3.5.0) |
| `lo_auto` | 开 | 启动选项 – Steam 一关闭就写入修改. 关闭时，会等到你按下“立即写入”。绝不会为此关闭 Steam。 (3.5.0) |
| `lo_notice` | 开 | 启动选项 – 记录在本程序之外的修改. 关闭后，Steam 忘掉的内容就无法找回。 (3.5.0) |
| `lo_order` | `name` | 启动选项 – 列表顺序: `name` = 按名称 / `hours` = 游玩最多的在前 / `changed` = 最近修改的在前 (3.5.0) |
| `lo_minutes` | 60 | 启动选项 – 每 … 分钟查看一次 [5–1440] (3.5.0) |
| `lo_wait` | 10 | 启动选项 – Steam 关闭后等待 … 秒 [0–120] (3.5.0) |
| `lo_hints` | 开 | 启动选项 – 提示看起来像笔误的内容. 引号没闭合、词语重复、缺少 %command%。仅供参考：游戏能识别什么，只有它自己知道。 (3.5.0) |
| `lo_tools` | 关 | 启动选项 – 也包括不在库中的内容. 退款的游戏和工具常会留下启动选项。Steam 在这里只给出编号。 (3.5.0) |
| `lo_keep` | 365 | 启动选项 – 修改记录保留 … 天（0 = 永久） [0–3650] (3.5.0) |
| `lo_backups` | 10 | 启动选项 – Steam 文件的副本数 [1–50]. 每次写入前都会做一份。超过数量时删除最旧的。 (3.5.0) |
| `lo_desktop` | 开 | 启动选项 – 在这台电脑上显示消息 (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | 启动选项 – 保存为模板 (3.5.0) |
| `players_on` | 开 | 玩家人数 – 自动查看. Steam 每次提问只回答一款游戏。因此较大的库会分成小批、分散在一天内查询，无需密钥或登录。 (3.5.2) |
| `players_hours` | 24 | 玩家人数 – 每隔 … 小时查看 [3–336] (3.5.2) |
| `players_tell` | `none` | 玩家人数 – 发送消息: `none` = 从不 / `wake` = 有游戏苏醒时 / `fall` = 有游戏沉寂时 / `both` = 两者都要 (3.5.2) |
| `players_order` | `most` | 玩家人数 – 列表顺序: `most` = 人数最多的在前 / `least` = 人数最少的在前 / `change` = 差别最大的在前 / `name` = 按名称 / `hours` = 游玩最多的在前 (3.5.2) |
| `players_tiny` | 20 | 玩家人数 – 寥寥无几：少于 … 人 [2–1000] (3.5.2) |
| `players_big` | 10000 | 玩家人数 – 人山人海：… 人起 [100–1000000] (3.5.2) |
| `players_rise` | 200 | 玩家人数 – 苏醒：比平常至少多 … % [20–5000] (3.5.2) |
| `players_fall` | 70 | 玩家人数 – 沉寂：比平常至少少 … % [20–95] (3.5.2) |
| `players_least` | 50 | 玩家人数 – … 且至少相差这么多人 [1–100000]. 否则从一个人变成四个人就算是 300 % 的热潮了。 (3.5.2) |
| `players_days` | 14 | 玩家人数 – 平常人数取最近 … 天的中位数 [3–60]. 程序需要先积累三天自己的记录，才能说出一款游戏的平常人数。 (3.5.2) |
| `players_sure` | 3 | 玩家人数 – … 小时后仍如此才算数 [0–72]. 凌晨四点每款游戏都很安静。0 = 第一次查看就算数。 (3.5.2) |
| `players_played` | 关 | 玩家人数 – 只看我玩过的游戏 (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | 关 / 关 / 关 | 玩家人数 – 包括软件 / 包括工具 / 包括试玩版 (4.0.6) |
| `players_family` | 开 | 玩家人数 – 计入从 Steam 家庭借来的游戏 (3.5.2) |
| `players_skip` | `[]` | 玩家人数 – 排除这些游戏. AppID，用逗号分隔。既不计入列表也不计入总数。 (3.5.2) |
| `players_batch` | 200 | 玩家人数 – 每次查看的游戏数 [20–2000]. 自动查看每次询问这么多游戏，其余的 15 分钟后继续。按钮会询问全部游戏。 (3.5.2) |
| `players_pause` | 1.5 | 玩家人数 – 两次查询的间隔（秒） [0.5–30] (3.5.2) |
| `players_keep` | 60 | 玩家人数 – 每日人数保留 … 天 [7–365] (3.5.2) |
| `players_desktop` | 开 | 玩家人数 – 在这台电脑上显示消息 (3.5.2) |
| `players_phone` | 开 | 玩家人数 – 在手机上显示消息 (3.5.2) |
| `cl_on` | 开 | Steam 云中的存档 – 保持列表最新. 需要免费礼包所用的网页登录，每次只向 Steam 查询一次。 (3.5.3) |
| `cl_days` | 3 | Steam 云中的存档 – 每 … 天查看一次 [1–90] (3.5.3) |
| `cl_copy` | 关 | Steam 云中的存档 – 自动复制新的和更改过的文件. 第一次可能需要一些时间：每个游戏查询一次，每个文件下载一次。 (3.5.3) |
| `cl_dir` | `""` | Steam 云中的存档 – 副本文件夹. 留空 = 文档中的“Steam-Cloud”。每个游戏都有自己的文件夹。 (3.5.3) |
| `cl_scope` | `all` | Steam 云中的存档 – 哪些游戏: `all` = 所有在云端有文件的游戏 / `only` = 仅列表中的游戏 / `except` = 除列表外的所有游戏 / `absent` = 仅限未安装在这台电脑上的游戏 (3.5.3) |
| `cl_games` | `[]` | Steam 云中的存档 – 游戏列表（AppID）. 用逗号分隔的数字，例如 620, 440。AppID 在商店页面的网址中。 (3.5.3) |
| `cl_hidden` | 关 | Steam 云中的存档 – 也复制隐藏游戏的文件. 这样它们的名称会显示在文件夹上，任何人都看得到。 (3.5.3) |
| `cl_keep` | 3 | Steam 云中的存档 – 每个文件保留的旧版本数 [0–50]. 它们在该游戏的“_old”文件夹中。0 = 新版本替换旧版本。 (3.5.3) |
| `cl_recheck` | 14 | Steam 云中的存档 – … 天后重新查看每个游戏 [1–365]. Steam 的列表只显示数量和取整后的大小。这样也能发现大小没变但内容已更改的文件。 (3.5.3) |
| `cl_file_mb` | 500 | Steam 云中的存档 – 忽略大于 … MB 的文件 [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Steam 云中的存档 – 驱动器至少保留 … MB 可用空间（0 = 不检查） [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Steam 云中的存档 – 两次查询的间隔（秒） [0.5–30] (3.5.3) |
| `cl_order` | `size` | Steam 云中的存档 – 列表顺序: `size` = 最大的在前 / `name` = 按名称 / `files` = 文件最多的在前 / `copied` = 最近复制的在前 (3.5.3) |
| `cl_tell` | `trouble` | Steam 云中的存档 – 关于已复制文件的消息: `trouble` = 仅在出错时 / `all` = 每次复制后 / `none` = 从不 (3.5.3) |
| `cl_desktop` | 开 | Steam 云中的存档 – 在这台电脑上显示消息 (3.5.3) |
| `cl_phone` | 开 | Steam 云中的存档 – 在手机上显示消息 (3.5.3) |
| `jot_tell` | `none` | 游戏笔记 – 提醒我: `none` = 从不 / `start` = 游戏开始时 / `stop` = 游戏结束时 / `both` = 两者都要. 游戏开始时会显示它的笔记，结束时会问你玩到哪里。由本程序挂机的游戏不算。 (3.5.5) |
| `jot_scale` | `stars` | 游戏笔记 – 评分方式: `stars` = 五星（可半星） / `ten` = 1 到 10 / `hundred` = 1 到 100 (3.5.5) |
| `jot_order` | `changed` | 游戏笔记 – 列表顺序: `changed` = 最近修改的在前 / `name` = 按名称 / `rating` = 评分最高的在前 / `hours` = 游玩最多的在前 (3.5.5) |
| `jot_pinned` | 关 | 游戏笔记 – 只提醒置顶的游戏 (3.5.5) |
| `jot_known` | 关 | 游戏笔记 – 结束时只在游戏已有笔记时询问 (3.5.5) |
| `jot_after` | 10 | 游戏笔记 – 玩满多少分钟后才询问 [0–600] (3.5.5) |
| `jot_again` | 60 | 游戏笔记 – 同一条笔记至少隔多少分钟再显示 [0–1440] (3.5.5) |
| `jot_show` | 300 | 游戏笔记 – 通知中显示的笔记字数 [20–1000] (3.5.5) |
| `jot_never` | `[]` | 游戏笔记 – 从不提醒这些游戏（AppID，用逗号分隔） (3.5.5) |
| `jot_desktop` | 开 | 游戏笔记 – 在这台电脑上显示消息 (3.5.5) |
| `jot_phone` | 关 | 游戏笔记 – 在手机上显示消息. 通知只写游戏名称和有笔记这件事，不包含你写的内容。 (3.5.5) |
| `shops_on` | 关 | 其他商店的游戏 – 自动读取列表. 只有需要通知时才用得上。关闭时，打开页面才会读取文件。 (3.5.6) |
| `shops_hours` | 24 | 其他商店的游戏 – 每隔 … 小时查看 [1–336] (3.5.6) |
| `shops_tell` | `none` | 其他商店的游戏 – 发送消息: `none` = 从不 / `double` = 当我重复拥有一个游戏时 / `wish` = 当我在别处已拥有愿望单中的游戏时 / `both` = 两者都要 (3.5.6) |
| `shops_order` | `name` | 其他商店的游戏 – 列表顺序: `name` = 按名称 / `shop` = 按商店 / `hours` = 游玩最多的在前 (3.5.6) |
| `shops_epic` | 开 | 其他商店的游戏 – Epic Games Launcher. 知道你已安装的游戏，通常也知道 Epic 库中的其余游戏。 (3.5.6) |
| `shops_galaxy` | 开 | 其他商店的游戏 – GOG Galaxy (3.5.6) |
| `shops_linked` | 开 | 其他商店的游戏 – 也包括与 GOG Galaxy 关联的. 如果你在 Galaxy 中关联了 Epic、Xbox、Ubisoft 等，它们的游戏也会列出。Steam 除外。 (3.5.6) |
| `shops_heroic` | 开 | 其他商店的游戏 – Heroic Games Launcher. 支持 Epic、GOG 和 Amazon，在 Linux 和 Mac 上也可用。 (3.5.6) |
| `shops_amazon` | 开 | 其他商店的游戏 – Amazon Games (3.5.6) |
| `shops_loose` | 开 | 其他商店的游戏 – 比较时忽略版本名称. 名称后的“Ultimate Edition”或“GOTY”不计入。这类匹配会标注“可能”。重制版仍算作独立的游戏。 (3.5.6) |
| `shops_family` | 关 | 其他商店的游戏 – 计入从 Steam 家庭借来的游戏 (3.5.6) |
| `shops_wishes` | 开 | 其他商店的游戏 – 与我的 Steam 愿望单比较. 使用本程序上次读取的愿望单，不会为此询问 Steam。 (3.5.6) |
| `shops_apart` | `[]` | 其他商店的游戏 – 从不比较这些游戏. 用逗号分隔的名称，适用于只是碰巧同名的游戏。在列表中右键点击效果相同。 (3.5.6) |
| `shops_desktop` | 开 | 其他商店的游戏 – 在这台电脑上显示消息 (3.5.6) |
| `shops_phone` | 开 | 其他商店的游戏 – 在手机上显示消息 (3.5.6) |
| `comp_on` | 开 | 随游戏启动的程序 – 自动启动和关闭程序. 关闭：不再启动任何程序。已打开的仍会在游戏后关闭。 (3.5.8) |
| `comp_linger` | 15 | 随游戏启动的程序 – 游戏结束后等待（秒） [0–600]. 若游戏在此时间内崩溃或重启，程序保持打开。 (3.5.8) |
| `comp_grace` | 10 | 随游戏启动的程序 – 关闭等待时间（秒） [1–120]. 超时即视为未关闭。只有为该程序选择了强制时才会强制。 (3.5.8) |
| `comp_keep` | 100 | 随游戏启动的程序 – 历史记录条数（0 = 不保留） [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | 随游戏启动的程序 – 发送消息: `none` = 从不 / `trouble` = 仅在出错时 / `all` = 每次启动和关闭 (3.5.8) |
| `comp_never` | `[]` | 随游戏启动的程序 – 从不启动程序的游戏（AppID，以逗号分隔） (3.5.8) |
| `comp_desktop` | 开 | 随游戏启动的程序 – 在这台电脑上显示消息 (3.5.8) |
| `comp_phone` | 关 | 随游戏启动的程序 – 在手机上显示消息 (3.5.8) |
| `mods_on` | 开 | 创意工坊模组 – 关注我的模组. 每 100 个模组向 Steam 查询一次，不需要密钥也不需要登录。 (3.5.9) |
| `mods_hours` | 12 | 创意工坊模组 – 每 … 小时查看一次 [1–336] (3.5.9) |
| `mods_fresh` | 14 | 创意工坊模组 – 更新后 … 天内算作最近更新 [1–365] (3.5.9) |
| `mods_sure` | 6 | 创意工坊模组 – 模组消失 … 小时后才通知 [0–72]. 届时第二次查看必须得出同样的结果。有些作者只是在修改时暂时隐藏模组。 (3.5.9) |
| `mods_skip` | `[]` | 创意工坊模组 – 忽略这些游戏的模组. 用逗号分隔的数字，例如 620, 440。AppID 在商店页面的网址中。 (3.5.9) |
| `mods_copy` | 关 | 创意工坊模组 – 自动复制新的和有变化的模组. 需要再占用与模组本身一样多的空间。具体多少见列表。 (3.5.9) |
| `mods_dir` | `` | 创意工坊模组 – 副本文件夹. 留空 = 文档中的“Steam-Workshop”。其中每个游戏一个文件夹，里面每个模组一个文件夹。 (3.5.9) |
| `mods_scope` | `all` | 创意工坊模组 – 复制哪些游戏的模组: `all` = 所有有模组的游戏 / `only` = 仅列表中的游戏 / `except` = 除列表外的所有游戏 (3.5.9) |
| `mods_games` | `[]` | 创意工坊模组 – 游戏列表（AppID）. 用逗号分隔的数字，例如 620, 440。AppID 在商店页面的网址中。 (3.5.9) |
| `mods_gone_only` | 关 | 创意工坊模组 – 只复制已消失的模组. 能省下很多空间，但 Steam 可能更快，在程序发现之前就把文件删掉。 (3.5.9) |
| `mods_hidden` | 关 | 创意工坊模组 – 也复制已隐藏游戏的模组. 这样它们的名称会显示在文件夹上，任何人都看得到。 (3.5.9) |
| `mods_keep` | 1 | 创意工坊模组 – 每个模组保留的旧版本数 [0–20]. 它们在该游戏的“_old”文件夹里：更新弄坏存档时的退路。0 = 新版本替换旧版本。 (3.5.9) |
| `mods_item_mb` | 5000 | 创意工坊模组 – 忽略超过 … MB 的模组 [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | 创意工坊模组 – 驱动器至少保留 … MB 可用空间（0 = 不检查） [0–1000000] (3.5.9) |
| `mods_order` | `state` | 创意工坊模组 – 列表顺序: `state` = 需要留意的在前 / `changed` = 最近更改的在前 / `name` = 按名称 / `game` = 按游戏 / `size` = 最大的在前 (3.5.9) |
| `mods_tell` | `none` | 创意工坊模组 – 关于模组的通知: `none` = 从不 / `gone` = 仅在有模组消失时 / `update` = 仅在有更新时 / `both` = 两者都通知 (3.5.9) |
| `mods_desktop` | 开 | 创意工坊模组 – 在这台电脑上显示消息 (3.5.9) |
| `mods_phone` | 开 | 创意工坊模组 – 在手机上显示消息 (3.5.9) |
| `dl_on` | 开 | Steam 下载 – 关注 Steam 的下载. 读取 Steam 本来就写在这台电脑上的内容，并保存一份已完成的列表。不会为此联网询问 Steam。 (3.4.6) |
| `dl_yield` | 关 | Steam 下载 – 挂机为下载让路. 仅当 Steam 因挂机而搁置下载时。游戏时长、成就和集换式卡牌会暂停，直到全部下载完，然后自动继续。如果你在 Steam 中允许游戏时下载，就不需要它。 (3.4.6) |
| `dl_power` | `wait` | Steam 下载 – 下载与电脑睡眠: `off` = 互不相关 / `wait` = 电脑保持唤醒，直到全部下载完（推荐） / `alone` = ……仅有下载时，之后也可以关机. 结束后怎么做由你在“电脑睡眠”中决定；那里没有选择时，电脑只是保持唤醒。你暂停的或 Steam 计划稍后进行的下载不算在内。 (3.4.6) |
| `dl_tell` | `none` | Steam 下载 – 完成时通知我: `none` = 从不 / `each` = 每个游戏 / `all` = 全部完成时通知一次 (3.4.6) |
| `dl_held` | 关 | Steam 下载 – Steam 搁置下载时通知我 (3.4.6) |
| `dl_unit` | `bytes` | Steam 下载 – 速度单位: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam 下载 – 被搁置 … 分钟后处理 [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam 下载 – 最多让路 … 分钟 [5–1440]. 之后挂机继续，只有出现其他下载时才会再次让路。如果让路后仍没有下载，15 分钟后继续。 (3.4.6) |
| `dl_yield_from` | 0 | Steam 下载 – 仅从 … 点起让路 [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam 下载 – ……到 … 点 [0–23]. 两个相同的钟点表示全天。 (3.4.6) |
| `dl_every` | 15 | Steam 下载 – 有未完成项时：每 … 秒查看一次 [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam 下载 – 其他时候：每 … 秒查看一次 [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam 下载 – 仅在达到 … MB 时通知 [0–1000000] (3.4.6) |
| `dl_tools` | 关 | Steam 下载 – 计入 Steam 自带工具（Proton、可再发行组件） (3.4.6) |
| `dl_never` | `[]` | Steam 下载 – 忽略这些游戏. AppID，用逗号分隔。既不显示也不通知，挂机也不为它们让路。 (3.4.6) |
| `dl_keep` | 365 | Steam 下载 – 列表保留 … 天（0 = 永久） [0–3650] (3.4.6) |
| `dl_desktop` | 开 | Steam 下载 – 在这台电脑上显示消息 (3.4.6) |
| `dl_phone` | 开 | Steam 下载 – 在手机上显示消息 (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | 存档 (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | 同时查找它们的存档（推荐） (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | 你自己添加到 Steam 的游戏 (2.5.5) |
| `savegame_nonsteam_hidden` | true | 包括在 Steam 中隐藏的 (2.5.5) |
| `savegame_nonsteam_unknown` | true | 即使存档位置未知也列出 (2.5.5) |
| `savegame_nonsteam_match` | folder | 在数据库中查找方式 (2.5.5) |
| `savegame_nonsteam_steam_places` | false | 同时检查仅适用于 Steam 版的位置 (2.5.5) |
| `savegame_nonsteam_folders` | [] | 其他游戏的文件夹（以 ; 分隔） (2.5.5) |
| `savegame_own_games` | [] | 自定义游戏 (2.5.5) |
| `savegame_registry_machine` | true | 包括适用于所有用户的键（恢复需要管理员权限） (2.5.5) |
| `savegame_registry_mode` | merge | 恢复时 (2.5.5) |
| `savegame_registry_max_kb` | 10240 | 安全限制 – 每个游戏最多 KB (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | 存档编辑器 (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 存档 (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | 明文存档、作弊菜单和模组 (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | 整理收藏夹 |
| `collections_auto_rules` | [] | 收藏夹的自定义自动规则（1.5.3） |
| `collections_min_size` | 2 | 内置规则的最小收藏夹（1.5.3） |
| `store_search_facts_limit` | 200 | 在商店搜索中点击一次“加载通关时间和 ProtonDB”查询的游戏数 (1.9.0) |
| `proton_cache_days` | 30 | 再次向 ProtonDB 查询同一游戏前的天数 (1.9.0) |
| `proton_pause_ms` | 300 | 两次查询 ProtonDB 之间的停顿（毫秒） (1.9.0) |
| `bundles_auto` | 开 | 列表过旧时自动更新 (2.1.1) |
| `bundles_cache_hours` | 24 | 多少小时后算过旧 (2.1.1) |
| `bundles_full_days` | 14 | 多少天后重新遍历全部编号 (2.1.1) |
| `bundles_pause_ms` | 500 | 两次询问的间隔（毫秒） (2.1.1) |
| `bundles_limit` | 5000 | 最多显示行数（0 = 全部，推荐 5000） (2.1.1) |
| `bundles_double` | store | 双击 (2.1.1) |
| `cart_max_items` | 50 | 每次点击最多 (2.1.1) |
| `cart_batch` | 10 | 一起发送 (2.1.1) |
| `cart_pause_ms` | 1000 | 两批之间的间隔（毫秒） (2.1.1) |
| `cart_confirm` | 开 | 先显示今天价格的列表 (2.1.1) |
| `cart_warn_total` | 50 | 超过此金额再次询问（€，0 = 从不） (2.1.1) |
| `cart_unmark` | 开 | 之后清除标记 (2.1.1) |
| `cart_open` | browser | 之后 (2.1.1) |
| `pkgs_on` | off | 缓存整个礼包目录 (2.1.9) |
| `pkgs_scope` | hidden | 范围 (2.1.9) |
| `pkgs_stream` | 开 | 根据 Steam 的变更列表刷新有变化的礼包 (2.1.9) |
| `pkgs_minutes` | 5 | 查看变更列表的间隔（分钟） (2.1.9) |
| `pkgs_full_days` | 30 | 全部重新查一遍的间隔（天） (2.1.9) |
| `pkgs_recent` | 100000 | 短轮次中最新的礼包编号数量 (2.1.9) |
| `pkgs_pause_ms` | 500 | 两次询问的间隔（毫秒） (2.1.9) |
| `pkgs_single` | off | 在礼包搜索中也显示只含一款游戏的礼包 (2.1.9) |
| `mkt_on` | off | 在缓存中保存整个 Steam 市场 (2.3.8) |
| `mkt_scope` | all | 加载什么 (2.3.8) |
| `mkt_auto` | on | 自动更新 (2.3.8) |
| `mkt_days` | 7 | 更新间隔（天） (2.3.8) |
| `mkt_pause` | 5 | 两次询问之间的间隔（秒） (2.3.8) |
| `mkt_rest_minutes` | 5 | “请求过多”后的休息（分钟，每次加倍） (2.3.8) |
| `mkt_only` | "" | 仅这些游戏（AppID） (2.3.8) |
| `mkt_skip` | "" | 跳过这些游戏（AppID） (2.3.8) |
| `mkt_points` | 60 | 每件物品保留的以前价格数 (2.3.8) |
| `mkt_results` | 1000 | 搜索最多显示的结果数 (2.3.8) |
| `mkt_convert` | on | 把价格换算成我的货币 (2.3.8) |
| `mh_on` | off | 加载所有物品的价格历史 (2.4.4) |
| `mh_scope` | all | 加载什么 (2.4.4) |
| `mh_own_first` | on | 我自己的物品优先于其他一切 (2.4.4) |
| `mh_order` | offers | 优先顺序 (2.4.4) |
| `mh_days` | 0 | 再次向 Steam 查询历史 (2.4.4) |
| `mh_keep_days` | 0 | 保留多少历史 (2.4.4) |
| `mh_min_offers` | 0 | 仅限至少有这么多报价的物品 (2.4.4) |
| `mh_min_price` | 0.0 | 仅限不低于此价格的物品（美元） (2.4.4) |
| `mh_only` | "" | 仅这些游戏（AppID） (2.4.4) |
| `mh_skip` | "" | 跳过这些游戏（AppID） (2.4.4) |
| `mh_pause` | 8 | 两次询问之间的间隔（秒） (2.4.4) |
| `mh_adapt` | on | 出现“请求过多”后自动放慢 (2.4.4) |
| `mh_rest_minutes` | 5 | “请求过多”后的休息（分钟，每次加倍） (2.4.4) |
| `mh_cap_gb` | 10 | 此文件的最大大小（GB） (2.4.4) |
| `mh_min_free_gb` | 5 | 磁盘始终保留的可用空间（GB） (2.4.4) |
| `swap_need` | missing | 交换卡牌 – 你得到 (2.6.5) |
| `swap_fair` | missing | 交换卡牌 – 对方得到 (2.6.5) |
| `swap_keep` | 1 | 交换卡牌 – 每种卡牌你保留的张数 (2.6.5) |
| `swap_max` | 20 | 交换卡牌 – 每个报价最多交换数（0 = 全部） (2.6.5) |
| `swap_foil` | on | 交换卡牌 – 也交换闪亮卡牌（仅闪亮换闪亮） (2.6.5) |
| `swap_skip_full` | on | 交换卡牌 – 跳过已达最高等级的徽章 (2.6.5) |
| `swap_keep_theirs` | 1 | 交换卡牌 – 每种卡牌对方保留的张数 (2.6.5) |
| `swap_max_loss` | 0.0 | 交换卡牌 – 你的卡牌最多可以贵多少（0 = 不限） (2.6.5) |
| `swap_skip_games` | – | 交换卡牌 – 跳过这些游戏（AppID） (2.6.5) |
| `swap_remember_days` | 3 | 交换卡牌 – 已打开报价中的卡牌预留天数（0 = 否） (2.6.5) |
| `swap_most` | 50 | 交换卡牌 – 每次查找最多人数（0 = 全部） (2.6.5) |
| `swap_pause` | 8 | 交换卡牌 – 两次询问之间的间隔（秒） (2.6.5) |
| `swap_login` | off | 交换卡牌 – 使用你的登录读取（也显示仅好友可见的库存） (2.6.5) |
| `swap_fill` | on | 交换卡牌 – 在交易页面链接中写明卡牌 (2.6.5) |
| `swap_only` | off | 交换卡牌 – 仅显示有匹配交换的人 (2.6.5) |
| `swap_hours` | 12 | 交换卡牌 – 好友卡牌在多少小时内视为最新 (2.6.5) |
| `swap_people` | [] | 交换卡牌 – 添加用户 (2.6.5) |
| `swap_hidden` | [] | 交换卡牌 – 永不询问此人 (2.6.5) |
| `buy_goal` | `set` | 购买缺少的卡牌 – 目标: `set` = 每套各完成一次 / `level` = 直到所选徽章等级 (4.0.1) |
| `buy_level` | 5 | 购买缺少的卡牌 – 收集卡牌到此徽章等级 [1–5] (3.2.7) |
| `buy_foil` | 关 | 购买缺少的卡牌 – 也包括闪亮徽章（较贵） (3.2.7) |
| `buy_min_have` | 1 | 购买缺少的卡牌 – 仅限至少有这么多种卡牌的套组（0 = 也包括从未开始的） [0–20] (3.2.7) |
| `buy_min_share` | 0 | 购买缺少的卡牌 – 仅限完成度至少达到此百分比的套组 [0–100] (3.2.7) |
| `buy_min_hours` | 0 | 购买缺少的卡牌 – 仅限至少玩过这么多小时的游戏 [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | 购买缺少的卡牌 – 一次处理的套组数（0 = 全部） [0–500] (3.2.7) |
| `buy_order` | `fewest` | 购买缺少的卡牌 – 优先选择的套组: `fewest` = 缺少的卡牌最少 / `cheap` = 最便宜 / `played` = 游玩最多的优先 / `name` = 按名称 (3.2.7) |
| `buy_max_card` | 0 | 购买缺少的卡牌 – 排除含有单价高于此值的卡牌的套组（0 = 不限） [0–1000] (3.2.7) |
| `buy_max_set` | 0 | 购买缺少的卡牌 – 排除总价高于此值的套组（0 = 不限） [0–10000] (3.2.7) |
| `buy_budget` | 0 | 购买缺少的卡牌 – 一次花费不超过（0 = 不限） [0–100000] (3.2.7) |
| `buy_skip_drops` | 关 | 购买缺少的卡牌 – 排除仍会免费掉落卡牌的游戏 (3.2.7) |
| `buy_skip_games` | – | 购买缺少的卡牌 – 跳过这些游戏（AppID） (3.2.7) |
| `buy_again_days` | 1 | 购买缺少的卡牌 – 在 Steam 打开过的套组在这么多天内不再推荐 [0–60] (3.2.7) |
| `buy_per_page` | 15 | 购买缺少的卡牌 – 每个 Steam 页面上的卡牌种类数 [1–100] (3.2.7) |
| `buy_open` | 开 | 购买缺少的卡牌 – 打开页面时读取已过期的内容 (3.2.7) |
| `buy_pause` | 3 | 购买缺少的卡牌 – 两次询问之间的间隔（秒） [1–60] (3.2.7) |
| `buy_hours` | 6 | 购买缺少的卡牌 – 卡牌和价格在这么多小时内视为最新 [1–720] (3.2.7) |
| `buy_all` | 开 | 购买缺少的卡牌 – 在后台逐步读取所有符合的套组的价格 (3.9.8) |
| `buy_all_pause` | 8 | 购买缺少的卡牌 – 后台两次询问之间的间隔（秒） [3–120] (3.9.8) |
| `buy_all_days` | 7 | 购买缺少的卡牌 – 多少天后在后台重新读取价格 [1–90] (3.9.8) |
| `fc_by` | `total` | 与好友比较 – 名次依据：: `total` = 全部时长 / `recent` = 最近两周 (3.1.2) |
| `fc_view` | `friends` | 与好友比较 – 首先显示：: `friends` = 好友 / `together` = 单个好友 / `games` = 逐个游戏 (3.1.2) |
| `fc_open` | 开 | 与好友比较 – 打开页面时读取已过期的内容 (3.1.2) |
| `fc_free` | 开 | 与好友比较 – 计入玩过的免费游戏 (3.1.2) |
| `fc_private` | 开 | 与好友比较 – 同时列出看不到时长的好友 (3.1.2) |
| `fc_played` | 关 | 与好友比较 – 仅双方都玩过的游戏 (3.1.2) |
| `fc_min_hours` | 0 | 与好友比较 – 游戏：仅显示达到此时长的（0 = 全部）： [0–10000] (3.1.2) |
| `fc_skip_games` | – | 与好友比较 – 跳过这些游戏（AppID）： (3.1.2) |
| `fc_most` | 0 | 与好友比较 – 一次最多读取的好友数（0 = 全部）： [0–2000] (3.1.2) |
| `fc_pause` | 1 | 与好友比较 – 两次询问之间的间隔（秒）： [0–60] (3.1.2) |
| `fc_hours` | 24 | 与好友比较 – 好友时长在多少小时内视为最新： [1–720] (3.1.2) |
| `fc_hidden` | [] | 与好友比较 – 永不询问此人 (3.1.2) |
| `ng_kind` | `any` | 游戏之夜 – 玩法: `any` = 所有多人游戏 / `online` = 在线 / `coop` = 合作 / `versus` = 对战 / `couch` = 同一张沙发 / `lan` = 局域网 (3.6.7) |
| `ng_show` | `any` | 游戏之夜 – 谁有: `any` = 所有可行的 / `all` = 所有人都有 / `share` = 一份就够 / `buy` = 有人没有 (3.6.7) |
| `ng_sort` | `played` | 游戏之夜 – 排序: `played` = 共同时长最多 / `fresh` = 玩得最少的在前 / `liked` = 评价最好的在前 / `name` = 按名称 / `price` = 最便宜的在前 (3.6.7) |
| `ng_played` | `any` | 游戏之夜 – 玩过没有: `any` = 新的和玩过的 / `new` = 对所有人都是新的 / `known` = 所有人都玩过 (3.6.7) |
| `ng_missing` | 1 | 游戏之夜 – 最多这么多人缺少时建议购买（0 = 从不） [0–10] (3.6.7) |
| `ng_price` | 0 | 游戏之夜 – 每人不超过此价格时建议购买（0 = 不限） [0–500] (3.6.7) |
| `ng_reviews` | 0 | 游戏之夜 – 评价：好评至少占这个百分比（0 = 不限） [0–100] (3.6.7) |
| `ng_share` | 开 | 游戏之夜 – 计入支持 Remote Play Together、一份就够的游戏 (3.6.7) |
| `ng_free` | 开 | 游戏之夜 – 显示有人还需要添加的免费游戏 (3.6.7) |
| `ng_most` | 2000 | 游戏之夜 – 最多向商店询问这么多款游戏 [100–20000] (3.6.7) |
| `ng_open` | 开 | 游戏之夜 – 小组一变就读取缺少的内容 (3.6.7) |
| `ng_names` | 开 | 游戏之夜 – 在复制的文本中写明谁缺少游戏 (3.6.7) |
| `ng_skip` | – | 游戏之夜 – 跳过这些游戏（AppID） (3.6.7) |
| `ng_hours` | 24 | 游戏之夜 – 商店信息的有效小时数 [1–168] (3.6.7) |
| `fa_by` | `unlocked` | 比较成就 – 名次依据：: `unlocked` = 已解锁的成就 / `perfect` = 达到 100 % 的游戏 / `average` = 平均完成度 (3.2.6) |
| `fa_view` | `friends` | 比较成就 – 首先显示：: `friends` = 好友 / `together` = 单个好友 / `games` = 逐个游戏 (3.2.6) |
| `fa_show` | `all` | 比较成就 – 单个好友显示：: `all` = 所有游戏 / `theirs` = 好友更多 / `mine` = 你更多 (3.2.6) |
| `fa_open` | 开 | 比较成就 – 打开页面时读取已过期的内容 (3.2.6) |
| `fa_secret` | 关 | 比较成就 – 显示隐藏成就的说明 (3.2.6) |
| `fa_started` | 关 | 比较成就 – 只显示双方都已开始的游戏 (3.2.6) |
| `fa_min_total` | 0 | 比较成就 – 游戏：至少有这么多成就（0 = 全部）： [0–5000] (3.2.6) |
| `fa_unplayed` | 关 | 比较成就 – 也查询没有游戏时长的游戏（会向 Steam 发送更多请求） (3.2.6) |
| `fa_most` | 0 | 比较成就 – 一次最多读取的好友数（0 = 全部）： [0–2000] (3.2.6) |
| `fa_pause` | 1 | 比较成就 – 两次询问之间的间隔（秒）： [0–60] (3.2.6) |
| `fa_single` | 50 | 比较成就 – 如果 Steam 只能逐个游戏回答：每位好友最多查询的游戏数（0 = 不查询）： [0–500] (3.2.6) |
| `fa_hours` | 72 | 比较成就 – 好友成就在多少小时内视为最新： [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | 自毁模式 – 安全倒计时（秒，至少 120） (2.6.6) |
| `boom_what` | `idle` | 自毁模式 – 自毁方式. “真正启动”是指 Steam 像您点击“开始游戏”那样启动游戏。软件、工具、需要更新的游戏以及被保护规则排除的内容不会启动。通过其他启动器运行的游戏可能需要您自行关闭。 `idle` = 整个库挂机 / `real` = 真正启动所有已安装的游戏 / `both` = 两者：已安装的真正启动，其余挂机 (3.0.2) |
| `boom_phone` | off | 自毁模式 – 允许手机启动此模式. 关闭（推荐）：任何手机都不能启动，管理员手机也不行。停止始终可用。此开关只能在这台电脑上更改。 (3.0.2) |
| `boom_real_pause` | 5.0 | 自毁模式 – 真正的游戏：启动间隔（秒） (3.0.2) |
| `boom_real_max` | 0 | 自毁模式 – 真正的游戏：最多（0 = 全部） (3.0.2) |
| `boom_real_grace` | 10 | 自毁模式 – 真正的游戏：自行关闭的时间（秒） (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | 自毁模式 – 启动哪些 (2.6.6) |
| `boom_excluded` | off | 自毁模式 – 也启动已排除的游戏 (2.6.6) |
| `boom_wave` | 10 | 自毁模式 – 每波游戏数 (2.6.6) |
| `boom_wave_pause` | 1.0 | 自毁模式 – 两波之间的间隔（秒） (2.6.6) |
| `boom_minutes` | 0 | 自毁模式 – 多久后结束（分钟，0 = 直到手动停止） (2.6.6) |
| `boom_min_free_mb` | 0 | 自毁模式 – 紧急制动：可用内存低于此值时结束（MB，0 = 关） (2.6.6) |
| `boom_low_priority` | on | 自毁模式 – 处理器优先留给 Windows 和日志 (2.6.6) |
| `boom_resume` | on | 自毁模式 – 结束后继续之前运行的内容 (2.6.6) |
| `boom_backup` | on | 自毁模式 – 启动前备份设置和数据库 (2.6.6) |
| `boom_beat_seconds` | 1.0 | 自毁模式 – 日志：记录状态的间隔（秒） (2.6.6) |
| `boom_keep_logs` | 10 | 自毁模式 – 保留的日志数量 (2.6.6) |
| `mw_on` | on | 价格提醒 – 检查关注列表的价格（推荐） (2.6.1) |
| `mw_minutes` | 30 | 价格提醒 – 检查间隔（分钟） (2.6.1) |
| `mw_desktop` | on | 价格提醒 – 在这台电脑上显示消息 (2.6.1) |
| `mw_phone` | on | 价格提醒 – 在手机上显示消息 (2.6.1) |
| `mw_quiet` | off | 价格提醒 – 安静时段：此期间不提醒 (2.6.1) |
| `mw_quiet_from` | 22 | 价格提醒 – 安静开始（点） (2.6.1) |
| `mw_quiet_to` | 8 | 价格提醒 – 安静结束（点） (2.6.1) |
| `mw_quiet_do` | later | 价格提醒 – 安静时段内的提醒 (2.6.1) |
| `mw_new_drop` | 10 | 价格提醒 – 下跌多少 % 时通知（0 = 否） (2.6.1) |
| `mw_new_rise` | 0 | 价格提醒 – 上涨多少 % 时通知（0 = 否） (2.6.1) |
| `mw_new_days` | 7 | 价格提醒 – 变动的计算范围 (2.6.1) |
| `mw_new_once` | off | 价格提醒 – 只提醒一次，然后关闭 (2.6.1) |
| `mw_source` | lowest | 价格提醒 – 以哪个价格为准 (2.6.1) |
| `mw_confirm` | 1 | 价格提醒 – 连续检查到多少次才提醒 (2.6.1) |
| `mw_rearm` | 3 | 价格提醒 – 价格回调多少 % 后重新待命 (2.6.1) |
| `mw_more` | 10 | 价格提醒 – 价格再变动多少 % 时再次提醒（0 = 否） (2.6.1) |
| `mw_repeat_hours` | 0 | 价格提醒 – 持续期间每隔几小时提醒一次（0 = 否） (2.6.1) |
| `mw_min_sold` | 0 | 价格提醒 – 仅当 24 小时内至少售出这么多件时提醒 (2.6.1) |
| `mw_pause` | 8 | 价格提醒 – 两次询问之间的间隔（秒） (2.6.1) |
| `mw_adapt` | on | 价格提醒 – 出现“请求过多”后自动放慢 (2.6.1) |
| `mw_rest_minutes` | 5 | 价格提醒 – “请求过多”后的休息（分钟，每次加倍） (2.6.1) |
| `mw_log_most` | 200 | 价格提醒 – 保留多少条以往提醒 (2.6.1) |
| `cleanup_steam_leftovers` | 开 | Steam 残留 |

## 手机遥控
| 键 | 默认值 | 含义 |
|---|---|---|
| `remote_enabled` | 关 | 开/关 |
| `remote_port` | 8765 | 端口 |
| `remote_address` (2.2.3) | – | 二维码中的地址；空 = 第一个（家庭网络） |
| `remote_tls` | 开 | 加密 |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | 证书更新 |
| `remote_relay` (2.1.6) | off | 在家和外出 |
| `remote_relay_url` | – | 信箱地址 |
| `remote_relay_access` / `remote_relay_key` | – | 信箱的两个密钥，加密保存 |
| `remote_relay_actions` | on | 外出时也可控制（关闭：仅查看） |
| `remote_relay_login` | on | 外出时也可登录 Steam |
| `remote_relay_log` | on | 外出时也显示日志 |
| `remote_phones` (2.5.7) | – | 已配对的手机及其钥匙和权限，加密保存 |
| `remote_new_role` | `control` | 新配对手机的权限 (`read`, `control`) |
| `remote_relay_admin` | 开 | 管理员手机外出时也可以管理手机 |
| `remote_control_login` | 开 | 拥有“控制”权限的手机也可以登录 Steam |
| `remote_control_settings` (2.9.8) | 开 | 拥有“控制”权限的手机可以更改程序设置. 有关访问、登录和其他服务的页面始终需要管理员手机。 |
| `remote_sync_phones` (3.1.5) | 开 | 可以更改设置的已配对手机与此电脑共享设置 |
| `remote_friends` (3.2.1) | `all` | 手机可以查看与好友的比较: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 这样，好友的名字和时长会从这台电脑传到手机，始终通过加密线路。手机不会保存任何内容。 |
| `remote_friend_achievements` (3.2.6) | `same` | 手机可以查看成就比较: `same` = 与时长比较相同 / `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 这样，好友的名字和成就会从这台电脑传到手机，始终通过加密线路。这两样 Steam 本来就向所有人公开，手机也不会保存任何内容。 |
| `remote_night` (3.6.7) | `same` | 手机可以查看游戏之夜: `same` = 与时长比较相同 / `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 好友的名字和他们拥有的游戏会从这台电脑发到手机，始终走加密线路。Steam 本来就向所有人公开这两项，手机不会保存。 |
| `remote_paid` (3.3.0) | `admin` | 哪些手机可以查看实付价格: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 你买了什么、花了多少钱会从本机发送到这些手机，仅通过加密线路。不会读取或发送付款信息。 |
| `remote_wishes` (3.3.3) | `all` | 哪些手机可以查看愿望单: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 列表、价格和您的心愿会从本机发送到这些手机，仅通过加密线路。只有可以控制的手机才能修改心愿。 |
| `remote_saves` (3.3.4) | `all` | 哪些手机可以查看存档备份: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 只会向这些手机发送游戏名称以及备份的日期和大小，绝不发送文件。可以控制的手机还能启动备份。 |
| `remote_level` (3.3.5) | `all` | 哪些手机可以查看 Steam 等级: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 会向这些手机发送您的等级、XP 以及最便宜方案中的徽章。可以控制的手机还能让电脑重新询问 Steam。 |
| `remote_steam_check` (3.3.7) | `all` | 手机可以查看 Steam 检查: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 该页面只显示哪些回答符合预期，绝不显示其中内容。 |
| `remote_shots` (3.3.8) | `all` | 哪些手机可以查看截图数量: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 只会向这些手机发送游戏名称、数量、日期和大小。可以控制的手机还能让电脑复制新图片。 |
| `remote_shot_pics` (3.3.8) | `off` | 哪些手机可以查看截图缩略图: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 默认关闭，因为截图里可能有聊天或姓名。只会发送 Steam 约 200 像素宽的小预览图，通过加密连接，并且仅在你在应用中打开某个游戏时发送。手机不会保存。 |
| `remote_room` (3.4.0) | `all` | 谁能看到硬盘和已安装的游戏: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机会收到每个硬盘的简称和剩余空间，以及每个游戏的名称、大小、自己的小时数、上次游玩和存档备份时间。不含文件夹。手机无法卸载任何内容。 |
| `remote_diary` (3.4.1) | `all` | 谁能看到游戏日记: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机会收到你何时玩了哪个游戏、玩了多久，以及游戏库的真实时长。无法从手机更改或删除任何内容。 |
| `remote_trophies` (3.4.3) | `all` | 手机上的奖杯柜: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机会收到你最稀有成就的名称及其游戏、分数和总数。隐藏的游戏不会包含在内。 |
| `remote_pile` (3.4.4) | `all` | 谁能看到吃灰游戏堆: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机会收到你的游戏名称及其状态、你自己的时长、通关时长和你上次真正游玩的时间。它也可以设置游戏的状态。 |
| `remote_gone` (3.4.7) | `all` | 在手机上显示停售游戏: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机会收到这些游戏的名称、消失时间和你的游玩时长，也可选择包含愿望单中的游戏。隐藏的游戏不会发送。 |
| `remote_addons` (3.4.9) | `all` | 在手机上显示你的游戏的 DLC: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机会收到缺少的 DLC 的名称和价格，以及你每个游戏拥有的 DLC 数量。隐藏的游戏不会发送。 |
| `remote_launch` (3.5.0) | `control` | 手机上的启动选项: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 仅供查看：启动选项可以启动任何程序，所以只能在电脑上修改。其中的密码和密钥会被涂黑，隐藏的游戏不会发送。 |
| `remote_players` (3.5.2) | `all` | 手机上的玩家人数: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机会收到你的游戏名称、正在玩的人数和你自己的时长。隐藏的游戏不会发送。 |
| `remote_cloud` (3.5.3) | `all` | 手机上的 Steam 云: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机只能看到游戏及其文件的数量和大小，看不到文件名或内容。副本始终保存到电脑。隐藏的游戏不会发送。 |
| `remote_jotter` (3.5.5) | `control` | 手机上的游戏笔记: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机会收到你写的全部内容、评分、状态和时长，始终加密传输，且不会保存。允许控制的手机也可以写笔记。隐藏的游戏不会发送。 |
| `remote_shops` (3.5.6) | `all` | 手机上的其他商店游戏: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机会收到名称、商店、是否已安装、你的时长以及与 Steam 的匹配，绝不会收到文件夹。隐藏的游戏不会发送。 |
| `remote_companions` (3.5.8) | `control` | 手机上的游戏程序: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机能看到程序名称、是否打开以及最近发生的事，绝不会看到文件或文件夹。可控制的手机能开启或关闭某个程序的自动启动，但不能添加或启动程序。 |
| `remote_mods` (3.5.9) | `all` | 手机上的创意工坊模组: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机能看到模组的状态和大小，绝不会看到这台电脑的文件夹。副本始终保存在电脑上。已隐藏的游戏保持隐藏。 |
| `remote_downloads` (3.4.6) | `all` | 谁可以查看 Steam 的下载: `all` = 所有已配对的手机 / `control` = 仅拥有“控制”或“管理员”权限的手机 / `admin` = 仅管理员手机 / `off` = 不允许手机，仅这台电脑. 手机会收到 Steam 正在下载和已下载内容的名称与大小、速度，以及挂机是否在让路。不含文件夹。有控制权限的手机可以让挂机让路或继续。 |
| `remote_read_log` | 开 | “仅查看”的手机可以查看日志 |
| `remote_phone_note` | 开 | 有手机配对时在这台电脑上提示 |
| `remote_away_days` | 0 | 注销这么多天未出现的手机（0 = 从不） |
| `remote_patch_show` (2.9.4) | 开 | 显示 Android 手机的安全更新日期 |
| `remote_patch_days` | 90 | 标记早于这么多天的安全更新（0 = 从不） |
| `remote_relay_pair` (2.7.2) | 开 | 通过信箱配对新手机 |
| `remote_invite_minutes` | 10 | 从任何地方配对：二维码有效分钟数 |
| `remote_invite_phones` | 1 | 从任何地方配对：一个二维码可配对的手机数 |
| `chat_on` (2.5.8) | 开 | 此电脑与手机之间的消息功能 |
| `chat_between` | 开 | 手机之间可以互发消息 |
| `chat_read_only` | 开 | 仅可查看的手机也能发消息 |
| `chat_road` | 开 | 外出时也可用，通过你的 Cloudflare 信箱 |
| `chat_receipts` | 开 | 向他人显示已读 |
| `chat_sound` | 开 | 新消息提示音 |
| `chat_secret` | 关 | 遮住新消息（绝密） |
| `chat_enter` | 开 | Enter 发送，Shift + Enter 换行 |
| `chat_note` | `name` | 新消息通知 (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | 新消息阅后即焚 (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | 此设备上的消息保留 (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | 未送达消息保留 (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | 信件密钥更换间隔 (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | 所有设备使用相同设置: 共享的消息设置 (`note` = 新消息通知, `receipts` = 向他人显示已读, `secret` = 遮住新消息（绝密）, `burn` = 新消息阅后即焚, `keep` = 此设备上的消息保留, `keys` = 信件密钥更换间隔, `groups` = 可从任意设备更改群组) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | 所有设备使用相同设置: 共享的其他设置 (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | 保存 Ping 历史 |
| `ping_keep_days` | 365 | Ping 保存天数. 0 = 永久。最多保存最新的 4,000 次测量。 |
| `nb_way` (2.9.6) | `calm` | 消息何时到达？ `calm` = 合并，不再有新内容时（推荐）, `every` = 合并，按固定间隔, `daily` = 合并，每天一次, `each` = 立即，逐条发送（消息很多） |
| `nb_kinds` | `free, game` | 合并哪些内容: `free` = 已添加新的免费包, `game` = 某个游戏达到目标, `other` = 其他所有内容（Steam 活动、价格、断网等） |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | 无新内容持续（分钟） / 但最多等待（分钟） |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | 间隔（分钟） / 几点（0–23） |
| `nb_names` | 5 | 列出多少个包或游戏的名称（0 = 只显示数量） |
| `nb_ver_way` (4.0.2) | `pace` | 本程序的新版本: `pace` = 第一个立即通知，之后的合并通知（推荐）, `daily` = 合并，每天一次, `each` = 立即，逐条发送（消息很多） |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | 下一条通知至少间隔（小时） / 几点（0–23） |
| `push_enabled` (1.8.8) | 关 | 向手机发送消息 |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | 通知内容: `game` = 某个游戏达到目标, `finished` = 全部完成, `stopped` = 尚未完成就停止, `standby` = 等待新游戏, `free` = 已添加新的免费包, `notice` = Steam 活动（特卖、贴纸、日期）, `offline` = 警报：电脑无法连接, `started` = 有任务启动 |
| `push_topic` | – | 私人频道（像密码一样保密） |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy 服务器 / 访问令牌（可选） |
| `push_offline_minutes` / `push_offline_running` | 30 / 开 | 离线警报延迟（分钟） / 仅在有任务运行时发出离线警报 |
| `push_names` / `push_pc_name` | 开 / 关 | 写出游戏名称 / 写出这台电脑的名称 |
| `push_collect_minutes` | 5 | 汇总已完成的游戏（分钟，0 = 立即通知） |
| `push_priority` | 3 | 重要程度（1 = 无声音，5 = 紧急） |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | 关 / 22 / 8 | 安静时段：无声送达 / 安静开始（点） / 安静结束（点） |
| `push_alarm_loud` | 关 | 离线警报在此时段仍可响铃 |
| `push_day_max` | 100 | 每天最多消息数 |
| `push_click` | 开 | 点按消息会打开我们的手机应用 |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | 关 | 发送消息到 Discord、Telegram 等 – 将消息发送到这里 (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | 通知内容: `game` = 某个游戏达到目标, `finished` = 全部完成, `stopped` = 尚未完成就停止, `standby` = 等待新游戏, `free` = 已添加新的免费包, `event` = Steam 活动（特卖、贴纸、日期）, `check` = 绊线：监视游戏时间, `limit` = Steam 位置已满, `net` = 网络中断, `morning` = 早安报告, `price` = 价格提醒, `giveaway` = 其他商店的免费游戏, `release` = 发售日历, `news` = 你的游戏的新闻, `power` = 电脑睡眠, `started` = 有任务启动, `paid` = 实付价格 (3.3.0), `cards` = 卡牌看守 (3.3.1), `wish` = 愿望单和打折提醒 (3.3.3), `saves` = 自动备份存档 (3.3.4), `level` = Steam 等级 (3.3.5), `steam` = Steam 检查 (3.3.7), `shots` = 自动复制截图 (3.3.8), `room` = 为快满的硬盘腾出空间 (3.4.0), `diary` = 游戏日记 (3.4.1), `trophy` = 奖杯柜 (3.4.3), `pile` = 吃灰游戏堆 (3.4.4), `download` = Steam 下载 (3.4.6), `gone` = 已停售 (3.4.7), `addon` = 你的游戏的 DLC (3.4.9), `players` = 玩家人数 (3.5.2), `cloud` = Steam 云中的存档 (3.5.3), `mods` = 创意工坊模组 (3.5.9), `shops` = 其他商店的游戏 (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | 开 | 写出游戏名称 |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | 关 | 始终静音送达 |
| `out_discord_url` / `out_discord_card` | – / 开 | Discord: Webhook URL（请保密） / 以彩色卡片代替纯文本 |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: 你的机器人的令牌 / 聊天编号或 @频道 / 群组话题（编号，0 = 无） |
| `out_home_way` | `panel` | Home Assistant: 送达形式: `panel` = Home Assistant 内的通知, `notify` = 发给设备的消息（notify）, `event` = 供自动化使用的事件, `webhook` = Webhook（无需令牌） |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Home Assistant 的地址 / 长期访问令牌 / 服务，例如 mobile_app_my_phone / Webhook 的 ID（请保密） |
| `out_web_url` / `out_web_token` | – | 自己的地址（Webhook）: 地址（https://…） / 访问令牌（可选，以 Bearer 发送） |
| `out_web_form` | `json` | 格式: `json` = 包含全部细节的 JSON, `slack` = Slack（也适用于 Mattermost、Rocket.Chat）, `text` = 纯文本 |
| `out_home_alive` / `out_web_alive` | 0 | 存活信号间隔（分钟，0 = 无） |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | 关 / 22 / 8 | 安静时段：无声送达 / 安静开始（点） / 安静结束（点） |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / 关 / 200 | 汇总已完成的游戏（分钟，0 = 立即通知） / 写出这台电脑的名称 / 每天最多消息数 |
| `phone_login` (2.0.3) | 开 | 用手机登录 Steam： 允许用手机登录 |
| `phone_login_keep` | 开 | 加密保存此登录并自动续期 |
| `phone_login_notify` | 开 | 需要登录时通知手机 |
| `phone_login_screen` | 开 | 在电脑屏幕上显示二维码 |
| `phone_login_warn` | 开 | 登录无法再自动续期时提前提醒 |
| `phone_login_minutes` | 5 | 等待确认（分钟） (1–30) |
| `phone_login_name` | – | Steam 中显示的本机名称（留空 = 自动） |
| `morning_enabled` (1.9.6) | 开 | 早安报告: 发送报告 |
| `morning_hour` / `morning_minute` | 8 / 0 | 小时（0–23） / 分钟（0–59） |
| `morning_days` | [0,1,2,3,4,5,6] | 发送日期 |
| `morning_late_hours` | 6 | 电脑当时关机：最多延后多少小时仍然发送（0 = 仅准时） |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | 报告内容: `hours` = 游玩时长, `games` = 时长最多的游戏, `free` = 新的免费游戏, `ach` = 新的成就, `errors` = 错误, `now` = 当前正在运行的内容, `total` = 总游玩时长, `joke` = 结尾一句话 |
| `morning_top` | 3 | 每行最多显示的名称数 |
| `morning_skip_empty` | 关 | 没有任何变化时不发送 |
| `morning_phone` / `morning_desktop` | 开 / 关 | 发送到手机 / 在此电脑上显示 |
| `morning_push_names` | 关 | 也通过外部推送服务器 (ntfy) 发送游戏名称 |

## AI 助手（MCP）
| 键 | 默认值 | 含义 |
|---|---|---|
| `ai_enabled` | 关 | AI 助手 开/关 |
| `ai_control` | 关 | 允许控制（关 = 只读） |
| `ai_port` | 8766 | 端口（仅 127.0.0.1） |
| `ai_key` | – | 接口密钥 |
| `ai_blocked_tools` | `[]` | AI 可以使用什么: 取消勾选后，任何 AI 应用都不再看到它。全部勾选 = 推荐。 |
| `ai_max_page` | 200 | 每次回答的最多条目 (10–1000) |
| `ai_lock_tries` | 10 | 锁定前允许的错误密钥次数 (3–100) |
| `ai_lock_seconds` | 60 | 锁定时间，秒 (10–3600) |
| `ai_plugin_link` | 关 | 让 Claude 扩展/插件自动找到地址和密钥（仅限你的用户账户的文件） |

## 浏览器扩展 (2.7.8)

在浏览器的 Steam 页面上显示游戏在这里的进度：时长、目标、成就、是否正在运行。点一下即可启动或停止。

| 键 | 默认值 | 含义 |
|---|---|---|
| `browser_enabled` | 关 | 允许浏览器扩展连接 |
| `browser_control` | 开 | 扩展可以启动和停止游戏. 关闭：只能查看。它永远无法解锁成就，已排除的游戏也保持排除。 |
| `browser_port` | 8767 | 端口（仅 127.0.0.1） |
| `browser_key` | – | 接口密钥 |
| `browser_lock_tries` | 10 | 锁定前允许的错误密钥次数 (3–100) |
| `browser_lock_seconds` | 60 | 锁定时间，秒 (10–3600) |

## 命令行与服务器模式 (1.5.5)
| 键 | 默认值 | 含义 |
|---|---|---|
| `cli_enabled` | 开 | 此窗口响应命令行（推荐） |
| `cli_achievements` | 开 | 命令可以启动成就解锁（每次都必须加 --yes） |
| `server_start` | `playtime` | 服务器模式启动 `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | 启动时等待 Steam 及其登录的分钟数（0 = 一直等） |
| `server_check_seconds` | 60 | 检查 Steam 是否仍在运行的间隔秒数（0 = 从不） |
| `server_status_minutes` | 30 | 日志中两条状态行之间的分钟数（0 = 从不） |
| `server_exit_when_done` | 关 | 没有可做的事时结束服务器模式 |
| `server_remote` | 开 | 服务器模式也提供手机遥控（如已开启） |
| `server_ai` | 开 | 服务器模式也提供 AI 助手（如已开启） |

## 缓存
**全部位于“设置”→“缓存与 Steam 目录”：** 库存、历史、市场价格、游戏捆绑包、ProtonDB、通关时长、成就达成率、家庭、排行榜、Ping 和图片的选项以前分散在其他页面和窗口中。现在它们按主题排序集中在这里；你的所有设置值保持不变。 (2.4.3)

| 键 | 默认值 | 含义 |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`，`memory` = 仅内存，每次启动重新构建 (1.3.1) |
| `catalog_memory` | `auto` | Steam 目录有多少放在内存中：`full` = 全部，`part` = 仅活动部分，`auto` = 按已安装的内存 (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`：内存达到此 GB 数时全部放入内存 (2–1024) |
| `catalog_memory_entries` | `5000` | `part`：完整数据保留在内存中的应用数 (500–400000) |
| `cache_refresh` | `{}` | 每个缓存的刷新规则：`auto`、`never` 或完成后每 N `minutes`/`hours`/`days`；下限 60 分钟（目录、个人资料检查、Free Packages）或 15 分钟 (1.3.1) |
| `catalog_prices` | `false` | 保存目录中每个付费应用的当前价格和史低价格，每天最多一次 (1.3.1) |
| `profile_scan_scope` | `catalog` | Steam 个人资料检查覆盖哪些游戏: `library` = 仅你的库，`catalog` = 先你的库，再 Steam 目录其余部分（推荐）；无论 `cache_refresh` 如何，答案至少 7 天内保持新鲜 (1.4.6) |
| `profile_page_delay` | `2.0` | Steam 个人资料检查中两个商店页面之间的秒数，1–60 (1.4.6) |

## 挂机计划
| 键 | 默认值 | 含义 |
|---|---|---|
| `schedule_enabled` | `false` | 计划开/关（1.3.8） |
| `schedule_rules` | `[]` | 最多 50 条规则：`name`、`enabled`、`action`（`allow`/`block`）、`days`（0 = 星期一）、`start`/`end`（`HH:MM`，结束早于开始 = 跨午夜，相同 = 全天）、`modes`（`playtime`、`achievements`、`cards`、`free`）、`date_from`/`date_until`（`YYYY-MM-DD[ HH:MM]`）、`max_parallel`（0 = 不变） |
| `schedule_modes` | `{}` | 按功能：`outside`（`pause`、`stop`、`ignore`）和 `auto_start` |
| `schedule_log` | `true` | 每次切换写入日志 |
| `schedule_apply_parallel` | `true` | 规则可以降低同时运行的游戏数 |

## 日志
| 键 | 默认值 | 含义 |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | 日志达到此大小时分割，0 = 从不 |
| `log_keep_files` | 3 | 保留的旧分段数，0 = 全部 |

## 统计与成就编辑器 (1.3.7)
| 键 | 默认值 | 含义 |
|---|---|---|
| `stats_editor_enabled` | `true` | 提供统计编辑器（右键 → *编辑统计*） |
| `stats_confirm` | `always` | 保存前询问：`always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | 遵守游戏的最小/最大值 |
| `stats_respect_increment_only` | `true` | 遵守“只能增加”（`false` = 只警告） |
| `stats_respect_max_change` | `true` | 对超过游戏每次保存允许的变化发出警告 |
| `stats_edit_protected` | `false` | 仍然修改受保护的统计 |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | 显示受保护的统计 / 平均值 |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | 变化达到此百分比 / 此数值时警告，0 = 从不 |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | 保存前备份 / 每个游戏保留的备份数，0 = 全部 |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | 显示 *全部重置* / 同时重置成就 |
| `stats_save_wait_seconds` | 5 | 等待 Steam 保存完成的秒数 |
| `stats_float_decimals` | 2 | 显示的小数位数 |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | 解锁/锁定前询问 / 加载全球百分比 |
| `achv_default_filter` | `all` | 打开时的筛选：`all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | 仍然修改受保护的成就 |
| `achv_allow_closed` | `false` | 也尝试缺少的 DLC 和已归档的成就 (2.5.9) |
