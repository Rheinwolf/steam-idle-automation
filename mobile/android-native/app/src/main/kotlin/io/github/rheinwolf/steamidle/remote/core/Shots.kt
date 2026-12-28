package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The screenshots of the PC, `GET /api/v1/shots` (PC v3.3.8). Names, numbers and dates; Steam's small pictures only if the PC allows them. The phone stores none of it.

/** What the page wants to see. [show]: all, open = games with pictures that have no copy yet, saved = games with copies. */
data class ShotAsk(val show: String = ALL, val words: String = "") {
    fun query(offset: Int, limit: Int) = SaveAsk(show, words).query(offset, limit)

    companion object { const val ALL = "all"; const val OPEN = "open"; const val SAVED = "saved"; val SHOWS = listOf(ALL, OPEN, SAVED) }
}

/** One game. [game] is text: the number of a game that is not from Steam is too long for an Int. [kept]: copies whose picture is gone from Steam. */
data class ShotRow(val game: String, val name: String, val last: Long, val count: Int, val saved: Int, val kept: Int, val size: Long) {
    constructor(j: JSONObject) : this(j.text("game"), j.text("name"), j.optLong("last"), j.optInt("n"), j.optInt("saved"), j.optInt("kept"), j.optLong("size"))
}

/** How the last look of the PC ended. [at] 0 = none since the program started. */
data class ShotLast(val at: Long, val done: Int, val size: Long, val bad: Int) {
    constructor(j: JSONObject?) : this(j?.optLong("at") ?: 0, j?.optInt("done") ?: 0, j?.optLong("size") ?: 0, j?.optInt("bad") ?: 0)
}

/** One answer: the counts and one part of the list. [on]: the PC copies by itself, [pics]: it hands out small pictures, [loaded]: it has read Steam's folders. */
class ShotPage(j: JSONObject) {
    val on = j.optBoolean("on"); val pics = j.optBoolean("pics"); val loaded = j.optBoolean("loaded"); val running = j.optBoolean("running")
    val error = j.text("error").let { if (it.isEmpty() || it in ERRORS) it else "failed" }
    val games = j.optInt("games"); val open = j.optInt("open"); val copied = j.optInt("copied"); val shots = j.optInt("shots"); val saved = j.optInt("saved"); val size = j.optLong("size")
    val last = ShotLast(j.optJSONObject("last"))
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::ShotRow)
    /** The PC is still at it: ask again soon. */
    val busy get() = running || (!loaded && error.isEmpty())

    companion object { val ERRORS = setOf("nosteam", "account", "full") }
}

/** One screenshot. [pic]: Steam's small copy of it as base64, "" = none. */
data class Shot(val at: Long, val size: Long, val wide: Int, val high: Int, val saved: Boolean, val up: Boolean, val pic: String) {
    constructor(j: JSONObject) : this(j.optLong("at"), j.optLong("size"), j.optInt("w"), j.optInt("h"), j.optBoolean("saved"), j.optBoolean("up"), j.text("pic"))
}

/** The screenshots of one game, the newest first, a few at a time. */
class ShotAlbum(j: JSONObject) {
    val pics = j.optBoolean("pics"); val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::Shot)
}
