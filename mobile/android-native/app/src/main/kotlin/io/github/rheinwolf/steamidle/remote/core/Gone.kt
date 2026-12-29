package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// Games that can no longer be bought, `GET /api/v1/gone` (PC v3.4.7). The PC asks Steam's shop; the phone keeps nothing.

/** What the page wants to see: all of them, one state, or what was noticed lately. */
data class GoneAsk(val show: String = ALL, val words: String = "") {
    fun query(offset: Int, limit: Int, opened: Boolean = false): Map<String, String> = SaveAsk(show, words).query(offset, limit) + if (opened) mapOf("open" to "1") else emptyMap()

    companion object {
        const val ALL = "all"; const val NEWS = "news"; const val BACK = "back"
        val STATES = listOf("unsold", "page", "region"); val SHOWS = listOf(ALL) + STATES + NEWS
    }
}

/** One game. [since] 0 = it was gone before the PC looked for the first time, at [seen]. [state] back = for sale again (only in the list of what is new). */
data class GoneRow(val appid: Int, val name: String, val state: String, val since: Long, val seen: Long, val minutes: Int, val wish: Boolean) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.text("state").let { if (it in GoneAsk.STATES || it == GoneAsk.BACK) it else GoneAsk.STATES[0] }, j.optLong("since"), j.optLong("seen"), j.optInt("minutes"), j.optBoolean("wish"),
    )
    val id get() = "$appid/$since/$state"
}

/** One answer: the numbers and one part of the list. [at] 0 = Steam has never been asked, [waiting]: missing right now, a second look decides. */
class GonePage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running"); val done = j.optInt("done"); val todo = j.optInt("todo")
    val error = j.text("error").let { if (it.isEmpty() || it in errors) it else "net" }
    val asked = j.optInt("asked"); val waiting = j.optInt("waiting")
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::GoneRow)

    private companion object { val errors = setOf("nogames", "net", "limit", "changed") }
}
