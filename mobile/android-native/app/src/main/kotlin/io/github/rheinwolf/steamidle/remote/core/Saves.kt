package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The savegame backups of the PC, `GET /api/v1/saves` (PC v3.3.4). Names, dates and sizes only: no file comes to the phone, and nothing is put back from here.

/** What the page wants to see. [show]: all, auto = made by the program after playing, hand = made by the person or before a restore. */
data class SaveAsk(val show: String = ALL, val words: String = "") {
    fun query(offset: Int, limit: Int): Map<String, String> = buildMap {
        put("show", show)
        if (words.isNotBlank()) put("q", words.trim())
        put("offset", "$offset"); put("limit", "$limit")
    }

    companion object { const val ALL = "all"; const val AUTO = "auto"; const val HAND = "hand"; val SHOWS = listOf(ALL, AUTO, HAND) }
}

/** One backup. [tag]: the text key of its kind. */
data class SaveCopy(val at: Long, val tag: String, val files: Int, val size: Long) {
    constructor(j: JSONObject) : this(j.optLong("at"), when (j.text("tag")) { "auto" -> "sv_tag_auto"; "before-restore" -> "sv_tag_before"; else -> "sv_tag_manual" }, j.optInt("files"), j.optLong("size"))
}

/** One game with its backups, the newest first. [count] may be more than [copies] holds. */
data class SaveRow(val appid: Int, val name: String, val last: Long, val count: Int, val auto: Int, val size: Long, val copies: List<SaveCopy>) {
    constructor(j: JSONObject) : this(j.optInt("appid"), j.text("name"), j.optLong("last"), j.optInt("n"), j.optInt("auto"), j.optLong("size"), j.list("copies").map(::SaveCopy))
}

/** How the last look of the PC ended. [at] 0 = none since the program started. */
data class SaveLast(val at: Long, val done: Int, val same: Int, val size: Long, val bad: Int) {
    constructor(j: JSONObject?) : this(j?.optLong("at") ?: 0, j?.optInt("done") ?: 0, j?.optInt("same") ?: 0, j?.optLong("size") ?: 0, j?.optInt("bad") ?: 0)
}

/** One answer: the counts and one part of the list. [on]: the PC backs up by itself, [watch]: it can tell which game runs, [loaded]: it has read its folder. */
class SavePage(j: JSONObject) {
    val on = j.optBoolean("on"); val watch = j.optBoolean("watch", true); val loaded = j.optBoolean("loaded"); val running = j.optBoolean("running")
    val error = j.text("error").let { if (it.isEmpty() || it == "nosteam") it else "failed" }
    val playing = j.optInt("playing"); val games = j.optInt("games"); val auto = j.optInt("auto"); val hand = j.optInt("hand"); val size = j.optLong("size")
    val last = SaveLast(j.optJSONObject("last"))
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::SaveRow)
    /** The PC is still at it: ask again soon. */
    val busy get() = running || (!loaded && error.isEmpty())
}

/** "1.2 MB", counted like on the PC. */
fun sizeText(bytes: Long): String {
    var v = maxOf(0L, bytes).toDouble(); val units = listOf("B", "KB", "MB", "GB", "TB"); var i = 0
    while (v >= 1024 && i < units.size - 1) { v /= 1024; i++ }
    return String.format(Texts.locale, if (i < 2) "%.0f" else "%.1f", v) + " " + units[i]
}
