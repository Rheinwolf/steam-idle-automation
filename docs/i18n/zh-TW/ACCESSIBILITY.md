# 無障礙

> 🌍 [English](../../../ACCESSIBILITY.md) · [Deutsch](../de/ACCESSIBILITY.md) · [Français](../fr/ACCESSIBILITY.md) · [Español](../es/ACCESSIBILITY.md) · [Italiano](../it/ACCESSIBILITY.md) · [Português (BR)](../pt-BR/ACCESSIBILITY.md) · [Nederlands](../nl/ACCESSIBILITY.md) · [Polski](../pl/ACCESSIBILITY.md) · [Русский](../ru/ACCESSIBILITY.md) · [Українська](../uk/ACCESSIBILITY.md) · [Türkçe](../tr/ACCESSIBILITY.md) · [日本語](../ja/ACCESSIBILITY.md) · [简体中文](../zh-CN/ACCESSIBILITY.md) · **繁體中文** · [한국어](../ko/ACCESSIBILITY.md) · [العربية](../ar/ACCESSIBILITY.md) · [हिन्दी](../hi/ACCESSIBILITY.md)

> ℹ️ 這是翻譯版本，以英文版本為準。

我們希望每個人都能使用 Steam Idle Automation。

## 我們的做法
- **顏色：** 文字對比度高的深色設計；Flutter 程式提供三種主題（Steam Neon、Arcade Trophy、Minimal Studio）。
- **鍵盤：** 主要功能可以用鍵盤操作（Tab、Enter、空白鍵，表格中用方向鍵）。
- **清楚的文字：** 簡短易懂的語言，滑鼠停留時顯示說明。
- **語言：** 程式支援英文和德文；文件有 17 種語言。
- **縮放：** 程式跟隨 Windows、macOS 和 Linux 的顯示縮放。
- **手機 App：** 跟隨 Android 和 iPhone 的系統字體大小。

## 支援的環境
- Windows 10/11、macOS 12+（Apple Silicon）、Linux（x86_64、arm64）。
- 手機 App 支援 Android 7+ 和 iPhone（iOS 15+）。

## 已知限制
- Python/Tkinter 程式只有一種深色設計，對螢幕閱讀器（NVDA、JAWS、朗讀程式、VoiceOver）只有基本支援，因為 Tkinter 提供的無障礙資訊很少。
- 大表格用螢幕閱讀器操作較困難；Flutter 程式在這方面較好。
- 部分狀態顏色（綠/紅）需要搭配旁邊的文字，色盲使用者才能看清楚。

## 回報障礙
用 **Bug report** 表單建立 issue，並加上 `accessibility` 一詞。說明程式、使用的輔助科技以及出了什麼問題。我們把障礙當作錯誤處理。
