"""Texts of the Qt pages that have no counterpart in the classic window (all 17 languages).

Same layout as :mod:`i18n_qt_design`: one line per language, in the order of :data:`KEYS`.
"""
from __future__ import annotations

KEYS = "qt_log_search".split()

_LINES = {
    "en": "Search the log …",
    "de": "Log durchsuchen …",
    "fr": "Rechercher dans le journal …",
    "es": "Buscar en el registro …",
    "it": "Cerca nel registro …",
    "pt-BR": "Pesquisar no registro …",
    "nl": "Zoeken in het logboek …",
    "pl": "Szukaj w dzienniku …",
    "ru": "Поиск в журнале …",
    "uk": "Пошук у журналі …",
    "tr": "Günlükte ara …",
    "ja": "ログを検索 …",
    "zh-CN": "搜索日志 …",
    "zh-TW": "搜尋記錄 …",
    "ko": "로그 검색 …",
    "ar": "البحث في السجل …",
    "hi": "लॉग में खोजें …",
}

TEXTS = {lang: dict(zip(KEYS, line.split("|"), strict=True)) for lang, line in _LINES.items()}
