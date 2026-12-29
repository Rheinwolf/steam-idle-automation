package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The DLCs of the own games, `GET /api/v1/addons` (PC v3.4.9). The PC asks Steam's shop; the phone keeps nothing and buys nothing.

/** What the page wants to see: missing DLCs, only those on sale or free, new ones, or the games. [game]: only the DLCs of this one, 0 = of all. */
data class AddonAsk(val show: String = ALL, val words: String = "", val game: Int = 0) {
    fun query(offset: Int, limit: Int, opened: Boolean = false): Map<String, String> = buildMap {
        putAll(SaveAsk(show, words).query(offset, limit))
        if (game > 0 && show != GAMES) put("game", "$game")
        if (opened) put("open", "1")
    }

    companion object { const val ALL = "all"; const val SALE = "sale"; const val FREE = "free"; const val NEWS = "news"; const val GAMES = "games"; val SHOWS = listOf(ALL, SALE, FREE, NEWS, GAMES) }
}

/** One line: a DLC, or a game in the list of the games. [price] and [full] are finished texts, empty = free, unknown or without a discount. */
data class AddonRow(
    val appid: Int, val name: String, val game: String, val state: String, val price: String, val full: String, val cut: Int, val ends: Long, val at: Long,
    val have: Int, val all: Int, val left: Int, val percent: Int, val isGame: Boolean,
) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("title").ifEmpty { j.text("name") }, j.text("game"), j.text("state").let { if (it in STATES) it else "off" }, j.text("price"), j.text("full"), j.optInt("cut"), j.optLong("ends"), j.optLong("at"),
        j.optInt("have"), j.optInt("all"), j.optInt("left"), j.optInt("percent"), j.has("have"),
    )
    /** a DLC can belong to two games */
    val id get() = "$appid/$game/$isGame"

    companion object { val STATES = listOf("paid", "free", "soon", "off") }
}

/** One answer: the numbers and one part of the list. [at] 0 = Steam has never been asked, [known]: the PC knows which DLCs are on the account, [left]: games with a missing one. */
class AddonPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running"); val done = j.optInt("done"); val todo = j.optInt("todo")
    val error = j.text("error").let { if (it.isEmpty() || it in errors) it else "net" }
    val asked = j.optInt("asked"); val known = j.optBoolean("known", true); val left = j.optInt("left"); val cost = j.text("cost"); val full = j.text("full")
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::AddonRow)

    private companion object { val errors = setOf("nogames", "net", "limit", "changed") }
}
