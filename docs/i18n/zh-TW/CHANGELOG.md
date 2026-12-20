# 更新日誌

> 🌍 [English](../../../CHANGELOG.md) · 繁體中文

同時涉及兩個程式的變更只在這裡列出**一次**，最新的在前。下面兩個程式的更新日誌只列出該程式獨有的變更。

Steam Idle Automation 由兩個獨立程式組成，每個程式都有自己的更新日誌：

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.4] – 2026-12-20

### 變更 – 一份共同的更新日誌
- 同時涉及兩個程式的變更現在只在 `CHANGELOG.md` 和發行說明頂部（*兩個程式的新內容*）寫**一次**。Python 和 Flutter 的更新日誌只列出各自的變更，沒有時寫 *沒有個別的變更*。

## [3.6.3] – 2026-12-20

### 新增 – 目錄收錄 Steam 上的一切，附統計視窗
- **每個應用、每種類型：** Steam 目錄現在列出遊戲、試玩版、DLC、模組、軟體、原聲音樂、影片和硬體，並為每一項保存商店資訊——類型、是否免費、價格、折扣、套件、本體遊戲、試玩版、成就和交換卡片（`IStoreBrowseService/GetItems`，不需金鑰，每次請求 200 個應用）。超過一天的資訊會重新取得；在遊戲頁面上找到的試玩版也會加入目錄。
- **成就：** 只對真正有成就的應用查詢成就數量和 Steam 個人檔案檢查，因此完整一輪會短得多。
- **Free Packages** 先從目錄讀取本體遊戲和付費/免費判斷，並把目錄中你尚未擁有的免費候選（附套件的 0 €、免費遊玩）加入清單。
- **目錄統計 …：** 新視窗顯示 Steam 上每種類型各有多少應用，目前有多少免費、免費遊玩、贈送（100 % 折扣）或特價，多少有成就和卡片，其中你擁有多少，以及個人檔案檢查進行到哪裡。
- **成就潛力：** 成就分頁現在也會顯示：如果領取所有 free package 並解鎖其中每個成就，你總共能有多少成就（*潛力 …*：你的成就、尚未擁有的 free package、它們的成就、總數、尚未解鎖的數量以及成就最多的 free package）。已擁有的應用只計算一次。
- **測試：** Python +6（`tests/test_catalog.py`、`tests/test_ach_potential.py`），Flutter +2（`test/catalog_test.dart`、`test/ach_potential_test.dart`）
