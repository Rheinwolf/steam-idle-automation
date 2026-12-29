package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The savegames in the Steam Cloud, `GET /api/v1/cloud` (PC v3.5.3). The PC asks Steam and keeps the copies; the phone sees games, numbers and sizes, never a file.

/** What the page wants to see: all games, those without a current copy, those not installed on the PC, or those that are only left in the copies. */
data class CloudAsk(val show: String = ALL, val words: String = "") {
    fun query(offset: Int, limit: Int, opened: Boolean = false): Map<String, String> = buildMap {
        putAll(SaveAsk(show, words).query(offset, limit))
        if (opened) put("open", "1")
    }

    companion object { const val ALL = "all"; const val OPEN = "open"; const val ABSENT = "absent"; const val GONE = "gone"; val SHOWS = listOf(ALL, OPEN, ABSENT, GONE) }
}

/** One game. [copied] 0 = there is no whole copy yet, [fresh]: nothing has changed in the cloud since. */
data class CloudRow(val appid: Int, val name: String, val files: Int, val size: String, val copied: Long, val fresh: Boolean, val gone: Boolean, val installed: Boolean) {
    constructor(j: JSONObject) : this(j.optInt("appid"), j.text("name"), j.optInt("files"), j.text("size"), j.optLong("copied"), j.optBoolean("fresh"), j.optBoolean("gone"), j.optBoolean("installed"))
}

/** One answer: the numbers and one part of the list. [at] 0 = Steam has never been asked, [copied]: games with a current copy, [game]: the one being copied right now. */
class CloudPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running"); val copying = j.optBoolean("copying"); val done = j.optInt("done"); val todo = j.optInt("todo"); val game = j.text("game")
    val error = j.text("error").let { if (it.isEmpty() || it in errors) it else "failed" }
    val games = j.optInt("games"); val files = j.optInt("files"); val size = j.text("size"); val copied = j.optInt("copied")
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::CloudRow)

    companion object {
        private val errors = setOf("login", "page", "net", "limit", "other", "inside", "full", "failed")
        /** The text for an error; the reason itself may hold a folder of the PC, so it stays there. */
        fun errorKey(error: String) = when (error) { "login", "other" -> "pay_err_$error"; "net", "limit" -> "go_err_$error"; "page" -> "cf_err_page"; else -> "cf_err_failed" }
    }
}
