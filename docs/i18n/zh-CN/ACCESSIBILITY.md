# 无障碍

> 🌍 [English](../../../ACCESSIBILITY.md) · [Deutsch](../de/ACCESSIBILITY.md) · [Français](../fr/ACCESSIBILITY.md) · [Español](../es/ACCESSIBILITY.md) · [Italiano](../it/ACCESSIBILITY.md) · [Português (BR)](../pt-BR/ACCESSIBILITY.md) · [Nederlands](../nl/ACCESSIBILITY.md) · [Polski](../pl/ACCESSIBILITY.md) · [Русский](../ru/ACCESSIBILITY.md) · [Українська](../uk/ACCESSIBILITY.md) · [Türkçe](../tr/ACCESSIBILITY.md) · [日本語](../ja/ACCESSIBILITY.md) · **简体中文** · [繁體中文](../zh-TW/ACCESSIBILITY.md) · [한국어](../ko/ACCESSIBILITY.md) · [العربية](../ar/ACCESSIBILITY.md) · [हिन्दी](../hi/ACCESSIBILITY.md)

> ℹ️ 这是翻译版本，以英文版本为准。

我们希望每个人都能使用 Steam Idle Automation。

## 我们的做法
- **颜色：** 文字对比度高的深色设计；Flutter 程序提供三种主题（Steam Neon、Arcade Trophy、Minimal Studio）。
- **键盘：** 主要功能可以用键盘操作（Tab、Enter、空格，表格中用方向键）。
- **清楚的文字：** 简短易懂的语言，鼠标悬停时显示说明。
- **语言：** 程序支持英语和德语；文档有 17 种语言。
- **缩放：** 程序跟随 Windows、macOS 和 Linux 的显示缩放。
- **手机应用：** 跟随 Android 和 iPhone 的系统字体大小。

## 支持的环境
- Windows 10/11、macOS 12+（Apple Silicon）、Linux（x86_64、arm64）。
- 手机应用支持 Android 7+ 和 iPhone（iOS 15+）。

## 已知限制
- Python/Tkinter 程序只有一种深色设计，对屏幕阅读器（NVDA、JAWS、讲述人、VoiceOver）只有基本支持，因为 Tkinter 提供的无障碍信息很少。
- 大表格用屏幕阅读器操作较困难；Flutter 程序在这方面更好。
- 部分状态颜色（绿/红）需要配合旁边的文字，色盲用户才能看清。

## 报告障碍
用 **Bug report** 表单创建 issue，并加上 `accessibility` 一词。说明程序、使用的辅助技术以及出了什么问题。我们把障碍当作错误处理。
