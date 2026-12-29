package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The mods from the Steam Workshop, `GET /api/v1/mods` (PC v3.5.9). The PC asks Steam and keeps the copies; the phone sees names, states and sizes, never a folder.

/** What the page wants to see: all mods on the PC, those in one state, those changed since the game was played last, those without a current copy, or those that are only left in the copies. */
data class ModAsk(val show: String = ALL, val words: String = "") {
    fun query(offset: Int, limit: Int, opened: Boolean = false): Map<String, String> = buildMap {
        putAll(SaveAsk(show, words).query(offset, limit))
        if (opened) put("open", "1")
    }

    companion object {
        const val ALL = "all"; const val GONE = "gone"; const val WAITS = "waits"; const val FRESH = "fresh"; const val SINCE = "since"; const val OPEN = "open"; const val LEFT = "left"
        val SHOWS = listOf(ALL, GONE, WAITS, FRESH, SINCE, OPEN, LEFT)
    }
}

/** One mod. [item] is its number in the Workshop, [here]: its files are on the PC, [copy]: none, old or good, [moved]: when it vanished or was changed last, 0 = not known. */
data class ModRow(val item: String, val name: String, val game: String, val state: String, val sure: Boolean, val moved: Long, val size: String, val here: Boolean, val copy: String, val copied: Long, val since: Boolean) {
    constructor(j: JSONObject) : this(
        j.text("item"), j.text("name"), j.text("game"), j.text("state"), j.optBoolean("sure"), j.optLong("gone_at").takeIf { it > 0 } ?: j.optLong("changed"), j.text("size"), j.optBoolean("here"),
        j.text("copy").takeIf { it in copies } ?: "none", j.optLong("copied"), j.optBoolean("since"),
    )

    val stateKey get() = when {
        state == ModAsk.GONE && !sure -> "mo_state_unsure"
        state == ModAsk.GONE && !here -> "mo_state_lost"
        state in states -> "mo_state_$state"
        else -> "mo_state_unknown"
    }
    /** Its page in the Workshop; nothing but a number becomes an address. */
    val url get() = if (item.isNotEmpty() && item.all { it in '0'..'9' }) "https://steamcommunity.com/sharedfiles/filedetails/?id=$item" else ""

    private companion object { val copies = setOf("none", "old", "good"); val states = setOf("gone", "waits", "fresh", "ok", "left") }
}

/** One answer: the numbers and one part of the list. [at] 0 = Steam has never been asked, [copied]: mods with a current copy, [mod]: the one being copied right now. */
class ModPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running"); val copying = j.optBoolean("copying"); val done = j.optInt("done"); val todo = j.optInt("todo"); val mod = j.text("mod")
    val error = j.text("error").let { if (it.isEmpty() || it in errors) it else "failed" }
    val mods = j.optInt("mods"); val games = j.optInt("games"); val size = j.text("size"); val gone = j.optInt("gone"); val copied = j.optInt("copied")
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::ModRow)

    companion object {
        private val errors = setOf("net", "limit", "page", "doubt", "nosteam", "inside", "full", "failed")
        /** The text for an error; the reason itself may hold a folder of the PC, so it stays there. */
        fun errorKey(error: String) = when (error) { "net", "limit" -> "go_err_$error"; "page", "doubt", "nosteam" -> "mo_err_$error"; else -> "mo_err_failed" }
    }
}
