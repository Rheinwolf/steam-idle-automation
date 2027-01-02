package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject
import java.util.Locale

/** A game the PC thinks of; [state]: `running`, `done`, `excluded` or nothing. */
data class VoiceGame(val appid: Int, val name: String, val state: String) {
    constructor(j: JSONObject) : this(j.optInt("appid"), j.text("name"), j.text("state"))
}

/** Something that can be done with a tap: a command for the PC ([action]) or the page of a [game] (no action). */
data class Order(val title: String, val action: String, val extra: Map<String, Any> = emptyMap(), val game: VoiceGame? = null, val note: String = "") {
    /** Unlocking cannot be undone, so it never runs without a tap on its own button. */
    val careful get() = action == "achievements_start"
}

/** What the PC understood (v3.1.1): the phone shows it before anything happens. */
class Heard(j: JSONObject) {
    val text = j.text("heard")
    val kind = j.text("kind")
    /** The PC has no doubt what is meant. */
    val sure = j.optBoolean("sure")
    private val games = j.list("games").map(::VoiceGame)
    private val part = j.text("part")
    private val value = j.optInt("value")

    /** What would happen; null: nothing, because it was a question or not understood. Needs the [status] to say that something already runs. */
    fun order(status: Status?): Order? = when (kind) {
        "game_start", "game_stop", "open" -> games.firstOrNull()?.let { with(it, kind) }
        "start", "stop" -> {
            val on = kind == "start"
            val running = when (part) { "playtime" -> status?.playtime?.running; "achievements" -> status?.achievements?.running; else -> status?.free?.running }
            Order(
                t(if (on) "in_start_sum" else "in_stop_sum", t("sec_$part")), "${part}_$kind",
                if (on && part == "achievements") mapOf("confirm" to true) else emptyMap(),
                note = if (running == on) t(if (on) "vo_running" else "vo_idle") else "",
            )
        }
        "stop_all" -> Order(t("in_stop_all"), "stop_all")
        "slots" -> Order(t("vo_slots", value), "set_playtime_slots", mapOf("value" to value))
        "reload" -> Order(t("reload_library"), "library_reload")
        else -> null
    }

    /** Other games it could have been. A game may also be called like a command. */
    val others: List<Order> get() = when (kind) {
        "game_start", "game_stop", "open" -> games.drop(1).map { with(it, kind) }
        "start" -> games.map { with(it, "game_start") }
        "stop", "stop_all" -> games.map { with(it, "game_stop") }
        else -> emptyList()
    }

    private fun with(g: VoiceGame, kind: String): Order {
        if (kind == "open") return Order(t("vo_open", g.name), "", game = g)
        val on = kind == "game_start"
        val note = if (!on) if (g.state == "running") "" else "vo_idle" else when (g.state) { "running" -> "vo_running"; "excluded" -> "vo_excluded"; else -> "" }
        return Order(
            t(if (on) "in_start_sum" else "in_stop_sum", g.name), "game_toggle", mapOf("appid" to g.appid, "want" to if (on) "start" else "stop"), g,
            if (note.isEmpty()) "" else t(note),
        )
    }
}

object Voice {
    /** The languages of the app and how the speech recognition calls them. */
    val languages = linkedMapOf(
        "en" to "en-US", "de" to "de-DE", "fr" to "fr-FR", "es" to "es-ES", "it" to "it-IT", "pt-BR" to "pt-BR", "nl" to "nl-NL", "pl" to "pl-PL", "ru" to "ru-RU",
        "uk" to "uk-UA", "tr" to "tr-TR", "ja" to "ja-JP", "zh-CN" to "zh-CN", "zh-TW" to "zh-TW", "ko" to "ko-KR", "ar" to "ar-SA", "hi" to "hi-IN",
        "id" to "id-ID", "vi" to "vi-VN", "th" to "th-TH", "bn" to "bn-BD", "ur" to "ur-PK", "es-419" to "es-MX", "pt-PT" to "pt-PT", "ms" to "ms-MY", "cs" to "cs-CZ", "hu" to "hu-HU", "ro" to "ro-RO", "sv" to "sv-SE", "el" to "el-GR", "bg" to "bg-BG", "da" to "da-DK", "fi" to "fi-FI", "nb" to "nb-NO", "hr" to "hr-HR", "sk" to "sk-SK", "lt" to "lt-LT", "sl" to "sl-SI", "lv" to "lv-LV", "et" to "et-EE", "ga" to "ga-IE",
    )
    /** When a command runs: `always` after a tap, `soon` by itself after [WAIT] seconds, `unsure` at once unless the PC has doubts. */
    val asks = listOf("always", "soon", "unsure")
    const val WAIT = 3

    fun language(p: Prefs) = if (p.voiceLang in languages) p.voiceLang else Texts.language
    /** With the country of the phone, if it speaks this language: `de-AT` stays Austrian. */
    fun spoken(p: Prefs, phone: Locale = Locale.getDefault()): String {
        val lang = language(p).let { Texts.dialects[it]?.of ?: it } // no phone hears a dialect
        if (lang == "es-419") return if (Texts.code(phone) == lang && phone.country.length == 2) "es-${phone.country}" else languages.getValue(lang)
        return if (phone.country.isNotEmpty() && phone.toLanguageTag().substringBefore('-') == lang) "$lang-${phone.country}" else languages.getValue(lang)
    }
    fun name(lang: String): String = Locale.forLanguageTag(lang).let { l -> l.getDisplayName(l).replaceFirstChar { it.titlecase(l) } }

    /** Whether [order] runs by itself, and after how many seconds; null: only with a tap. */
    fun wait(p: Prefs, heard: Heard, order: Order): Int? = when {
        !heard.sure || order.careful || order.note.isNotEmpty() -> null
        p.voiceAsk == "soon" -> WAIT
        p.voiceAsk == "unsure" -> 0
        else -> null
    }

    /** How far the PC is, in one sentence. */
    fun sentence(name: String, s: Status): String {
        val pt = s.playtime
        return listOfNotNull(
            t("lv_sentence", name, (pt.progress * 100).toInt(), pt.done, pt.total),
            if (pt.running && pt.eta.isNotEmpty() && pt.eta != "–") t("lv_left", pt.eta) else null,
            if (!pt.running && !s.achievements.running && !s.free.running) t("lv_nothing") else null,
        ).joinToString(" ")
    }

    /** Sentences to begin with, with [games] of this PC: the first one runs, if any does. */
    fun examples(games: List<String>): List<String> = buildList {
        val game = games.firstOrNull()
        if (game != null) { add(t("vo_ex_start", games.last())); add(t("vo_ex_stop", game)) }
        add(t("vo_ex_all")); add(t("vo_ex_part")); add(t("vo_ex_slots"))
        if (game != null) add(t("vo_ex_open", game))
        add(t("vo_ex_status"))
    }
}
